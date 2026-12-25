"""Provenance-aware, integrity-checked model bundles."""

from __future__ import annotations

import ctypes
import errno
import hashlib
import importlib.metadata
import json
import os
import re
import shutil
import socket
import sys
import tempfile
import time
import uuid
from pathlib import Path
from typing import Any

import tokenizers
import torch
from torch import nn

from ipad_llm.config import ModelConfig
from ipad_llm.inference import load_model, save_model
from ipad_llm.model import (
    CausalSelfAttention,
    IPADLanguageModel,
    RMSNorm,
    RotaryEmbedding,
    SwiGLU,
    TransformerBlock,
)
from ipad_llm.tokenizer import SPECIAL_TOKENS, ByteBPETokenizer

MANIFEST_NAME = "baseline-manifest.json"
FORMAT_VERSION = 2
REQUIRED_FILES = (
    "config.json",
    "model.pt",
    "tokenizer/tokenizer.json",
    "tokenizer/tokenizer_config.json",
)
PHASE2_CONFIG = {
    "vocab_size": 8192,
    "num_layers": 4,
    "hidden_size": 256,
    "num_attention_heads": 4,
    "intermediate_size": 704,
    "max_context_length": 512,
    "dropout": 0.0,
    "pad_token_id": 1,
    "tokenizer_revision": "byte-bpe-v1",
    "architecture_version": "decoder-transformer-v1",
}
_HEX = re.compile(r"^[0-9a-f]{64}$")
_MANIFEST_KEYS = {
    "format_version",
    "bundle_type",
    "model_version",
    "dependency_versions",
    "provenance",
    "architecture_identity",
    "tokenizer_metadata",
    "tokenizer_fingerprint",
    "files",
}
_PROVENANCE_KEYS = {
    "artifact_origin",
    "artifact_source",
    "initialisation_seed",
    "provenance_verified",
    "seed_verified",
    "historical_authenticity_established",
}
_ARCH_KEYS = {"architecture_version", "config", "fingerprint", "official_phase2"}
_TOKENIZER_KEYS = {
    "format_version",
    "revision",
    "vocab_size",
    "special_tokens",
    "byte_fallback",
    "pre_tokenizer",
}


class BaselineIntegrityError(ValueError):
    """Raised when a bundle is incomplete, altered, malformed, or incompatible."""


def _canonical_hash(value: Any) -> str:
    raw = json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("utf-8")).hexdigest()


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def tokenizer_fingerprint(tokenizer: ByteBPETokenizer) -> str:
    vocab = tokenizer._tokenizer.get_vocab(with_added_tokens=True)
    return _canonical_hash(sorted(vocab.items(), key=lambda pair: (pair[0], pair[1])))


def _dependencies() -> dict[str, str]:
    try:
        package = importlib.metadata.version("ipad-llm")
    except importlib.metadata.PackageNotFoundError:
        package = "0.1.0"
    version = sys.version_info
    return {
        "python": f"{version.major}.{version.minor}.{version.micro}",
        "torch": str(torch.__version__),
        "tokenizers": str(tokenizers.__version__),
        "ipad-llm": package,
    }


def _architecture(model: IPADLanguageModel) -> dict[str, Any]:
    config = model.config.to_dict()
    if not isinstance(model.token_embedding, nn.Embedding):
        raise BaselineIntegrityError("Unsupported input embedding implementation")
    if not isinstance(model.output_projection, nn.Linear):
        raise BaselineIntegrityError("Unsupported output projection implementation")
    if model.output_projection.weight is not model.token_embedding.weight:
        raise BaselineIntegrityError("Input/output embeddings are not tied")
    if not isinstance(model.final_norm, RMSNorm):
        raise BaselineIntegrityError("The final normalisation must be RMSNorm")
    if len(model.blocks) != model.config.num_layers:
        raise BaselineIntegrityError("Transformer block count does not match configuration")
    for block in model.blocks:
        if not isinstance(block, TransformerBlock):
            raise BaselineIntegrityError("Unsupported Transformer block implementation")
        if not isinstance(block.attention_norm, RMSNorm) or not isinstance(
            block.feed_forward_norm, RMSNorm
        ):
            raise BaselineIntegrityError("Transformer blocks must use pre-RMSNorm")
        if not isinstance(block.attention, CausalSelfAttention):
            raise BaselineIntegrityError("Transformer blocks must use causal self-attention")
        if not isinstance(block.attention.rope, RotaryEmbedding):
            raise BaselineIntegrityError("Attention must use rotary position embeddings")
        if (
            block.attention.heads != model.config.num_attention_heads
            or block.attention.head_dimension != model.config.head_dimension
        ):
            raise BaselineIntegrityError("Attention head dimensions do not match configuration")
        if not isinstance(block.feed_forward, SwiGLU):
            raise BaselineIntegrityError("Transformer blocks must use SwiGLU feed-forward layers")
    if any(p.dtype != torch.float32 for p in model.parameters()):
        raise BaselineIntegrityError("Only FP32 model artifacts are supported")
    if any(
        buffer.is_floating_point() and buffer.dtype != torch.float32
        for buffer in model.buffers()
    ):
        raise BaselineIntegrityError("Floating-point model buffers must use FP32")
    if any(isinstance(m, nn.Linear) and m.bias is not None for m in model.modules()):
        raise BaselineIntegrityError("Projection biases are not permitted")
    descriptor = {
        "architecture_version": model.config.architecture_version,
        "config": config,
        "implementation": "decoder-only-pre-rmsnorm-rope-causal-mha-swiglu",
        "parameter_count": sum(p.numel() for p in model.parameters() if p.requires_grad),
        "parameter_dtype": "float32",
        "projection_biases": False,
        "tied_embeddings": True,
        "head_dimension": model.config.head_dimension,
        "normalization": "pre-rmsnorm",
        "position_encoding": "rope",
        "feed_forward": "swiglu",
    }
    official = config == PHASE2_CONFIG
    if official and descriptor["parameter_count"] != 5_310_720:
        raise BaselineIntegrityError("Phase 2 parameter count differs from approved architecture")
    return {
        "architecture_version": model.config.architecture_version,
        "config": config,
        "fingerprint": _canonical_hash(descriptor),
        "official_phase2": official,
    }


def _tokenizer_metadata(tokenizer: ByteBPETokenizer) -> dict[str, Any]:
    return {
        "format_version": 1,
        "revision": tokenizer.revision,
        "vocab_size": tokenizer.vocab_size,
        "special_tokens": list(SPECIAL_TOKENS),
        "byte_fallback": True,
        "pre_tokenizer": "ByteLevel",
    }


def _validate_provenance(value: Any, bundle_type: str) -> None:
    if not isinstance(value, dict) or set(value) != _PROVENANCE_KEYS:
        raise BaselineIntegrityError("Provenance fields are incomplete or unexpected")
    for key in ("artifact_origin", "artifact_source"):
        if not isinstance(value[key], str) or not value[key].strip():
            raise BaselineIntegrityError(f"Provenance {key} must be a non-empty string")
    seed = value["initialisation_seed"]
    if seed is not None and ((isinstance(seed, bool) or not isinstance(seed, int)) or seed < 0):
        raise BaselineIntegrityError("Initialisation seed must be a non-negative integer or null")
    if value["seed_verified"] and seed is None:
        raise BaselineIntegrityError("A verified seed must have a recorded seed value")
    for key in ("provenance_verified", "seed_verified", "historical_authenticity_established"):
        if not isinstance(value[key], bool):
            raise BaselineIntegrityError(f"Provenance {key} must be boolean")
    if bundle_type == "ipad-llm-phase-2-baseline":
        if value["artifact_origin"] != "historical-recovered":
            raise BaselineIntegrityError(
                "Official identity requires recovered historical artifacts"
            )
        if not value["provenance_verified"] or not value["historical_authenticity_established"]:
            raise BaselineIntegrityError(
                "Official identity requires independently verified historical provenance"
            )


def _json_object(path: Path, label: str) -> dict[str, Any]:
    try:
        value = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise BaselineIntegrityError(f"{label} is unreadable or malformed JSON") from error
    if not isinstance(value, dict):
        raise BaselineIntegrityError(f"{label} must be a JSON object")
    return value


def _validate_manifest(value: Any) -> dict[str, Any]:
    if not isinstance(value, dict) or set(value) != _MANIFEST_KEYS:
        raise BaselineIntegrityError("Manifest must be an object with exactly the required fields")
    if (
        isinstance(value["format_version"], bool)
        or not isinstance(value["format_version"], int)
        or value["format_version"] != FORMAT_VERSION
    ):
        raise BaselineIntegrityError("Unsupported manifest format version")
    kind = value["bundle_type"]
    if not isinstance(kind, str) or kind not in {
        "ipad-llm-model-bundle",
        "ipad-llm-phase-2-baseline",
    }:
        raise BaselineIntegrityError("Unsupported bundle type")
    if not isinstance(value["model_version"], str) or not value["model_version"].strip():
        raise BaselineIntegrityError("Invalid model_version")
    deps = value["dependency_versions"]
    if (
        not isinstance(deps, dict)
        or set(deps) != {"python", "torch", "tokenizers", "ipad-llm"}
        or any(
            not isinstance(k, str) or not k or not isinstance(v, str) or not v
            for k, v in deps.items()
        )
    ):
        raise BaselineIntegrityError("Invalid dependency_versions")
    _validate_provenance(value["provenance"], kind)
    arch = value["architecture_identity"]
    if not isinstance(arch, dict) or set(arch) != _ARCH_KEYS:
        raise BaselineIntegrityError("Architecture identity is incomplete")
    if not isinstance(arch["architecture_version"], str) or not arch["architecture_version"]:
        raise BaselineIntegrityError("Invalid architecture version")
    if not isinstance(arch["config"], dict):
        raise BaselineIntegrityError("Architecture config must be an object")
    if not isinstance(arch["fingerprint"], str) or not _HEX.fullmatch(arch["fingerprint"]):
        raise BaselineIntegrityError("Invalid architecture fingerprint")
    if not isinstance(arch["official_phase2"], bool):
        raise BaselineIntegrityError("official_phase2 must be boolean")
    if (kind == "ipad-llm-phase-2-baseline") != arch["official_phase2"]:
        raise BaselineIntegrityError("Bundle type and architecture identity disagree")
    tok = value["tokenizer_metadata"]
    if not isinstance(tok, dict) or set(tok) != _TOKENIZER_KEYS:
        raise BaselineIntegrityError("Tokenizer metadata is incomplete")
    if (
        isinstance(tok["format_version"], bool)
        or not isinstance(tok["format_version"], int)
        or tok["format_version"] != 1
    ):
        raise BaselineIntegrityError("Unsupported tokenizer metadata format")
    if not isinstance(tok["revision"], str) or not tok["revision"]:
        raise BaselineIntegrityError("Invalid tokenizer revision")
    if (
        isinstance(tok["vocab_size"], bool)
        or not isinstance(tok["vocab_size"], int)
        or tok["vocab_size"] <= 0
    ):
        raise BaselineIntegrityError("Invalid tokenizer vocabulary size")
    if tok["special_tokens"] != list(SPECIAL_TOKENS):
        raise BaselineIntegrityError("Tokenizer special tokens mismatch")
    if tok["byte_fallback"] is not True or not isinstance(tok["byte_fallback"], bool):
        raise BaselineIntegrityError("Tokenizer byte fallback must be true")
    if tok["pre_tokenizer"] != "ByteLevel":
        raise BaselineIntegrityError("Tokenizer pre-tokenizer mismatch")
    fp = value["tokenizer_fingerprint"]
    if not isinstance(fp, str) or not _HEX.fullmatch(fp):
        raise BaselineIntegrityError("Invalid tokenizer fingerprint")
    files = value["files"]
    if not isinstance(files, dict) or set(files) != set(REQUIRED_FILES):
        raise BaselineIntegrityError("File records are incomplete or unexpected")
    for name, record in files.items():
        if not isinstance(record, dict) or set(record) != {"sha256", "size_bytes"}:
            raise BaselineIntegrityError(f"Malformed file record: {name}")
        if not isinstance(record["sha256"], str) or not _HEX.fullmatch(record["sha256"]):
            raise BaselineIntegrityError(f"Invalid file hash: {name}")
        if (
            isinstance(record["size_bytes"], bool)
            or not isinstance(record["size_bytes"], int)
            or record["size_bytes"] < 0
        ):
            raise BaselineIntegrityError(f"Invalid file size: {name}")
    return value


def _verify(directory: Path, expected_type: str | None = None) -> dict[str, Any]:
    if not directory.is_dir() or directory.is_symlink():
        raise BaselineIntegrityError("Bundle directory is missing or unsafe")
    manifest_path = directory / MANIFEST_NAME
    if not manifest_path.is_file() or manifest_path.is_symlink():
        raise BaselineIntegrityError("Manifest is missing or unsafe")
    manifest = _validate_manifest(_json_object(manifest_path, "Manifest"))
    if expected_type and manifest["bundle_type"] != expected_type:
        raise BaselineIntegrityError(f"Expected {expected_type}, found {manifest['bundle_type']}")
    actual_files, actual_dirs = set(), set()
    for path in directory.rglob("*"):
        if path.is_symlink():
            raise BaselineIntegrityError("Symbolic links are not allowed in bundles")
        if path.is_file():
            actual_files.add(path.relative_to(directory).as_posix())
        elif path.is_dir():
            actual_dirs.add(path.relative_to(directory).as_posix())
    if actual_files != set(REQUIRED_FILES) | {MANIFEST_NAME} or actual_dirs != {"tokenizer"}:
        raise BaselineIntegrityError("Bundle has missing or unexpected files/directories")
    for name in REQUIRED_FILES:
        path, record = directory / name, manifest["files"][name]
        if path.stat().st_size != record["size_bytes"] or _sha256(path) != record["sha256"]:
            raise BaselineIntegrityError(f"Bundle file integrity mismatch: {name}")
    config = _json_object(directory / "config.json", "Model config")
    try:
        parsed = ModelConfig.from_dict(config)
    except (TypeError, ValueError) as error:
        raise BaselineIntegrityError("Model config is malformed or unsupported") from error
    arch = manifest["architecture_identity"]
    if config != arch["config"] or parsed.architecture_version != arch["architecture_version"]:
        raise BaselineIntegrityError("Architecture identity does not match model config")
    if arch["official_phase2"] and config != PHASE2_CONFIG:
        raise BaselineIntegrityError(
            "Official Phase 2 architecture differs from approved specification"
        )
    tokenizer_config = _json_object(
        directory / "tokenizer" / "tokenizer_config.json", "Tokenizer config"
    )
    if tokenizer_config != manifest["tokenizer_metadata"]:
        raise BaselineIntegrityError("Tokenizer metadata differs from manifest")
    if (
        tokenizer_config["revision"] != parsed.tokenizer_revision
        or tokenizer_config["vocab_size"] != parsed.vocab_size
    ):
        raise BaselineIntegrityError("Tokenizer metadata is incompatible with model config")
    return manifest


def _acquire_lock(lock: Path) -> str:
    token = uuid.uuid4().hex
    metadata = {
        "token": token,
        "pid": os.getpid(),
        "host": socket.gethostname(),
        "created_unix": time.time(),
    }
    try:
        fd = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as error:
        try:
            owner = _json_object(lock, "Existing lock")
        except BaselineIntegrityError:
            owner = {"warning": "lock metadata is malformed"}
        raise BaselineIntegrityError(
            f"Creation lock exists at {lock}; inspect owner/process before manual "
            f"stale-lock recovery: {owner}"
        ) from error
    with os.fdopen(fd, "w", encoding="utf-8") as stream:
        json.dump(metadata, stream)
        stream.flush()
        os.fsync(stream.fileno())
    return token


def _release_lock(lock: Path, token: str) -> None:
    try:
        owner = _json_object(lock, "Creation lock")
    except BaselineIntegrityError:
        return
    if owner.get("token") == token:
        lock.unlink(missing_ok=True)


def _promote(staging: Path, destination: Path) -> None:
    """Atomically publish without replacing any existing destination."""
    if sys.platform.startswith("linux"):
        libc = ctypes.CDLL(None, use_errno=True)
        renameat2 = getattr(libc, "renameat2", None)
        if renameat2 is None:
            raise BaselineIntegrityError("Atomic no-replace directory promotion is unavailable")
        renameat2.argtypes = [
            ctypes.c_int,
            ctypes.c_char_p,
            ctypes.c_int,
            ctypes.c_char_p,
            ctypes.c_uint,
        ]
        renameat2.restype = ctypes.c_int
        result = renameat2(-100, os.fsencode(staging), -100, os.fsencode(destination), 1)
        if result == 0:
            return
        code = ctypes.get_errno()
        if code == errno.EEXIST:
            raise FileExistsError(code, os.strerror(code), str(destination))
        if code in {errno.ENOSYS, errno.EINVAL}:
            raise BaselineIntegrityError("Filesystem does not support atomic no-replace promotion")
        raise OSError(code, os.strerror(code), str(destination))
    if os.name == "nt":
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(f"Destination already exists: {destination}")
        os.rename(staging, destination)
        return
    raise BaselineIntegrityError(
        "Safe atomic no-replace directory promotion is not implemented on this platform"
    )


def _create(
    model: IPADLanguageModel,
    tokenizer: ByteBPETokenizer,
    directory: str | Path,
    *,
    initialisation_seed: int | None,
    model_version: str,
    artifact_origin: str,
    artifact_source: str,
    provenance_verified: bool,
    seed_verified: bool,
    historical_authenticity_established: bool,
    official: bool,
) -> Path:
    destination = Path(directory).absolute()
    if not isinstance(model_version, str) or not model_version.strip():
        raise BaselineIntegrityError("model_version must be non-empty")
    if model.config.vocab_size != tokenizer.vocab_size:
        raise BaselineIntegrityError("Model/tokenizer vocabulary mismatch")
    if model.config.tokenizer_revision != tokenizer.revision:
        raise BaselineIntegrityError("Model/tokenizer revision mismatch")
    if model.config.pad_token_id != tokenizer.token_id("[PAD]"):
        raise BaselineIntegrityError("Model/tokenizer PAD ID mismatch")
    architecture = _architecture(model)
    if official and not architecture["official_phase2"]:
        raise BaselineIntegrityError("Only the full approved Phase 2 architecture can be official")
    kind = "ipad-llm-phase-2-baseline" if official else "ipad-llm-model-bundle"
    provenance = {
        "artifact_origin": artifact_origin,
        "artifact_source": artifact_source,
        "initialisation_seed": initialisation_seed,
        "provenance_verified": provenance_verified,
        "seed_verified": seed_verified,
        "historical_authenticity_established": historical_authenticity_established,
    }
    _validate_provenance(provenance, kind)
    parent = destination.parent
    parent.mkdir(parents=True, exist_ok=True)
    lock = parent / f".{destination.name}.bundle.lock"
    token = _acquire_lock(lock)
    staging = None
    try:
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(f"Bundle destination already exists: {destination}")
        staging = Path(tempfile.mkdtemp(prefix=f".{destination.name}.staging-", dir=parent))
        save_model(model, tokenizer, staging)
        files = {}
        for name in REQUIRED_FILES:
            path = staging / name
            if not path.is_file() or path.is_symlink():
                raise BaselineIntegrityError(f"Required artifact missing or unsafe: {name}")
            files[name] = {"sha256": _sha256(path), "size_bytes": path.stat().st_size}
        manifest = {
            "format_version": FORMAT_VERSION,
            "bundle_type": kind,
            "model_version": model_version,
            "dependency_versions": _dependencies(),
            "provenance": provenance,
            "architecture_identity": architecture,
            "tokenizer_metadata": _tokenizer_metadata(tokenizer),
            "tokenizer_fingerprint": tokenizer_fingerprint(tokenizer),
            "files": files,
        }
        (staging / MANIFEST_NAME).write_text(
            json.dumps(manifest, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
        _verify(staging, expected_type=kind)
        saved_tokenizer = ByteBPETokenizer.from_pretrained(
            staging / "tokenizer", expected_revision=tokenizer.revision
        )
        if tokenizer_fingerprint(saved_tokenizer) != manifest["tokenizer_fingerprint"]:
            raise BaselineIntegrityError("Tokenizer fingerprint changed during save")
        _promote(staging, destination)
        staging = None
        _verify(destination, expected_type=kind)
        return destination
    finally:
        if staging is not None:
            shutil.rmtree(staging, ignore_errors=True)
        _release_lock(lock, token)


def create_model_bundle(
    model: IPADLanguageModel,
    tokenizer: ByteBPETokenizer,
    directory: str | Path,
    *,
    initialisation_seed: int | None,
    model_version: str,
    artifact_origin: str,
    artifact_source: str,
    provenance_verified: bool = False,
    seed_verified: bool = False,
    historical_authenticity_established: bool = False,
) -> Path:
    """Create a generic bundle; it can never claim official Phase 2 identity."""
    return _create(
        model,
        tokenizer,
        directory,
        initialisation_seed=initialisation_seed,
        model_version=model_version,
        artifact_origin=artifact_origin,
        artifact_source=artifact_source,
        provenance_verified=provenance_verified,
        seed_verified=seed_verified,
        historical_authenticity_established=historical_authenticity_established,
        official=False,
    )


def create_phase2_baseline_bundle(
    model: IPADLanguageModel,
    tokenizer: ByteBPETokenizer,
    directory: str | Path,
    *,
    initialisation_seed: int | None,
    model_version: str,
    artifact_source: str,
    provenance_verified: bool,
    seed_verified: bool,
    historical_authenticity_established: bool,
) -> Path:
    """Create official identity only for exact architecture + authenticated historical artifacts."""
    return _create(
        model,
        tokenizer,
        directory,
        initialisation_seed=initialisation_seed,
        model_version=model_version,
        artifact_origin="historical-recovered",
        artifact_source=artifact_source,
        provenance_verified=provenance_verified,
        seed_verified=seed_verified,
        historical_authenticity_established=historical_authenticity_established,
        official=True,
    )


def _restore(directory: str | Path, expected: str, device: str | torch.device):
    manifest = _verify(Path(directory), expected_type=expected)
    try:
        tokenizer = ByteBPETokenizer.from_pretrained(
            Path(directory) / "tokenizer",
            expected_revision=manifest["tokenizer_metadata"]["revision"],
        )
        if tokenizer_fingerprint(tokenizer) != manifest["tokenizer_fingerprint"]:
            raise BaselineIntegrityError("Tokenizer token-to-ID fingerprint mismatch")
        model, loaded = load_model(directory, device=device)
        if tokenizer_fingerprint(loaded) != manifest["tokenizer_fingerprint"]:
            raise BaselineIntegrityError("Restored tokenizer fingerprint mismatch")
        if _architecture(model) != manifest["architecture_identity"]:
            raise BaselineIntegrityError("Restored architecture identity mismatch")
        return model, loaded, manifest
    except BaselineIntegrityError:
        raise
    except Exception as error:
        raise BaselineIntegrityError("Verified bundle could not be restored") from error


def restore_model_bundle(directory: str | Path, *, device: str | torch.device = "cpu"):
    """Restore only a verified generic model bundle."""
    return _restore(directory, "ipad-llm-model-bundle", device)


def restore_phase2_baseline_bundle(directory: str | Path, *, device: str | torch.device = "cpu"):
    """Restore only a verified official Phase 2 historical baseline."""
    return _restore(directory, "ipad-llm-phase-2-baseline", device)
