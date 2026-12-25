"""Immutable, integrity-checked bundles for the original model/tokenizer pair."""

from __future__ import annotations

import hashlib
import importlib.metadata
import json
import os
import shutil
import tempfile
from pathlib import Path
from typing import Any

import tokenizers
import torch

from ipad_llm.inference import load_model, save_model
from ipad_llm.model import IPADLanguageModel
from ipad_llm.tokenizer import ByteBPETokenizer

MANIFEST_NAME = "baseline-manifest.json"
FORMAT_VERSION = 1
REQUIRED_FILES = (
    "config.json",
    "model.pt",
    "tokenizer/tokenizer.json",
    "tokenizer/tokenizer_config.json",
)


class BaselineIntegrityError(ValueError):
    """Raised when a baseline bundle is incomplete, altered, or incompatible."""


def _sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def tokenizer_fingerprint(tokenizer: ByteBPETokenizer) -> str:
    """Hash the exact token-to-ID mapping using canonical UTF-8 JSON."""
    vocabulary = tokenizer._tokenizer.get_vocab(with_added_tokens=True)
    canonical = json.dumps(
        sorted(vocabulary.items(), key=lambda item: (item[0], item[1])),
        ensure_ascii=False,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()


def _dependency_versions() -> dict[str, str]:
    try:
        package_version = importlib.metadata.version("ipad-llm")
    except importlib.metadata.PackageNotFoundError:
        package_version = "0.1.0"
    version = os.sys.version_info
    return {
        "python": f"{version.major}.{version.minor}.{version.micro}",
        "torch": torch.__version__,
        "tokenizers": tokenizers.__version__,
        "ipad-llm": package_version,
    }


def _write_manifest(
    directory: Path,
    seed: int,
    model_version: str,
    tokenizer: ByteBPETokenizer,
) -> None:
    files: dict[str, dict[str, Any]] = {}
    for relative in REQUIRED_FILES:
        path = directory / relative
        if not path.is_file() or path.is_symlink():
            raise BaselineIntegrityError(
                f"Required bundle file is missing or unsafe: {relative}"
            )
        files[relative] = {
            "sha256": _sha256(path),
            "size_bytes": path.stat().st_size,
        }
    manifest = {
        "format_version": FORMAT_VERSION,
        "bundle_type": "ipad-llm-phase-2-baseline",
        "initialisation_seed": seed,
        "model_version": model_version,
        "dependency_versions": _dependency_versions(),
        "tokenizer_revision": tokenizer.revision,
        "tokenizer_fingerprint": tokenizer_fingerprint(tokenizer),
        "files": files,
    }
    content = json.dumps(manifest, indent=2, sort_keys=True) + "\n"
    (directory / MANIFEST_NAME).write_text(content, encoding="utf-8")


def _read_and_verify(directory: Path) -> dict[str, Any]:
    if not directory.is_dir() or directory.is_symlink():
        raise BaselineIntegrityError("Baseline bundle directory is missing or unsafe")
    manifest_path = directory / MANIFEST_NAME
    if not manifest_path.is_file() or manifest_path.is_symlink():
        raise BaselineIntegrityError("Baseline manifest is missing or unsafe")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise BaselineIntegrityError(
            "Baseline manifest is unreadable or corrupt"
        ) from error
    if (
        manifest.get("format_version") != FORMAT_VERSION
        or manifest.get("bundle_type") != "ipad-llm-phase-2-baseline"
    ):
        raise BaselineIntegrityError("Unsupported or unexpected baseline bundle format")
    recorded = manifest.get("files")
    if not isinstance(recorded, dict) or set(recorded) != set(REQUIRED_FILES):
        raise BaselineIntegrityError(
            "Baseline manifest has an incomplete or unexpected file list"
        )
    actual = {
        path.relative_to(directory).as_posix()
        for path in directory.rglob("*")
        if path.is_file() and path.name != MANIFEST_NAME
    }
    if actual != set(REQUIRED_FILES):
        raise BaselineIntegrityError("Bundle contains missing or unexpected files")
    for relative in REQUIRED_FILES:
        path = directory / relative
        if path.is_symlink() or not path.is_file():
            raise BaselineIntegrityError(f"Bundle file is missing or unsafe: {relative}")
        entry = recorded[relative]
        if not isinstance(entry, dict) or entry.get("size_bytes") != path.stat().st_size:
            raise BaselineIntegrityError(f"Bundle file size mismatch: {relative}")
        if entry.get("sha256") != _sha256(path):
            raise BaselineIntegrityError(f"Bundle SHA-256 mismatch: {relative}")
    return manifest


def create_baseline_bundle(
    model: IPADLanguageModel,
    tokenizer: ByteBPETokenizer,
    directory: str | Path,
    *,
    initialisation_seed: int,
    model_version: str,
) -> Path:
    """Create a new immutable bundle, verified in staging before atomic promotion."""
    destination = Path(directory).absolute()
    if not model_version or initialisation_seed < 0:
        raise ValueError("A model version and non-negative initialisation seed are required")
    if model.config.vocab_size != tokenizer.vocab_size:
        raise ValueError("Model and tokenizer vocabulary sizes do not match")
    if model.config.tokenizer_revision != tokenizer.revision:
        raise ValueError("Model and tokenizer revisions do not match")
    if model.config.pad_token_id != tokenizer.token_id("[PAD]"):
        raise ValueError("Model and tokenizer PAD token IDs do not match")

    parent = destination.parent
    parent.mkdir(parents=True, exist_ok=True)
    lock = parent / f".{destination.name}.baseline.lock"
    try:
        descriptor = os.open(lock, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
    except FileExistsError as error:
        raise FileExistsError(f"Baseline creation is locked: {lock}") from error
    os.close(descriptor)

    temporary: Path | None = None
    try:
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(f"Baseline already exists and is immutable: {destination}")
        temporary = Path(
            tempfile.mkdtemp(prefix=f".{destination.name}.tmp-", dir=parent)
        )
        save_model(model, tokenizer, temporary)
        _write_manifest(temporary, initialisation_seed, model_version, tokenizer)
        manifest = _read_and_verify(temporary)
        if manifest["tokenizer_fingerprint"] != tokenizer_fingerprint(tokenizer):
            raise BaselineIntegrityError(
                "Tokenizer fingerprint changed while creating bundle"
            )
        if destination.exists() or destination.is_symlink():
            raise FileExistsError(f"Baseline appeared during creation: {destination}")
        os.rename(temporary, destination)
        temporary = None
        _read_and_verify(destination)
        return destination
    finally:
        if temporary is not None:
            shutil.rmtree(temporary, ignore_errors=True)
        try:
            lock.unlink()
        except FileNotFoundError:
            pass


def restore_baseline_bundle(
    directory: str | Path,
    *,
    device: str | torch.device = "cpu",
) -> tuple[IPADLanguageModel, ByteBPETokenizer, dict[str, Any]]:
    """Verify every artifact before loading any model or tokenizer state."""
    source = Path(directory)
    manifest = _read_and_verify(source)
    tokenizer = ByteBPETokenizer.from_pretrained(
        source / "tokenizer",
        expected_revision=manifest["tokenizer_revision"],
    )
    if tokenizer_fingerprint(tokenizer) != manifest.get("tokenizer_fingerprint"):
        raise BaselineIntegrityError("Tokenizer token-to-ID fingerprint mismatch")
    try:
        model, loaded_tokenizer = load_model(source, device=device)
    except Exception as error:
        raise BaselineIntegrityError("Verified bundle could not be restored") from error
    if tokenizer_fingerprint(loaded_tokenizer) != manifest["tokenizer_fingerprint"]:
        raise BaselineIntegrityError("Restored tokenizer fingerprint mismatch")
    return model, loaded_tokenizer, manifest
