"""Controlled acquisition and integrity audit for the public EEBO-TCP XML release."""

from __future__ import annotations

import csv
import hashlib
import http.client
import io
import json
import re
import time
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from concurrent.futures import ThreadPoolExecutor, as_completed
from dataclasses import asdict, dataclass
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

from ipad_llm.datasets import DatasetError

CATALOG_REPOSITORY = "textcreationpartnership/Texts"
CATALOG_COMMIT = "c8ff5cf9a08a7b003032bf63f6b91cabec4254bb"
CATALOG_URL = (
    f"https://raw.githubusercontent.com/textcreationpartnership/Texts/{CATALOG_COMMIT}/TCP.csv"
)
EXPECTED_FREE_COUNT = 32_853
MAX_XML_BYTES = 128 * 1024 * 1024
DEFAULT_TIMEOUT = 30
DEFAULT_RETRIES = 4
DEFAULT_CHECKPOINT_EVERY = 1000
_ID_PATTERN = re.compile(r"^[A-Z][0-9]{5,8}(?:\.[0-9]{3})?$")
_XML_LANG = "{http://www.w3.org/XML/1998/namespace}lang"


@dataclass(frozen=True, slots=True)
class EeboRecord:
    tcp_id: str
    xml_url: str


@dataclass(frozen=True, slots=True)
class DownloadResult:
    tcp_id: str
    status: str
    path: str | None
    sha256: str | None
    size_bytes: int
    language: str | None
    etag: str | None
    last_modified: str | None
    error: str | None = None


def _request_bytes(
    url: str, *, timeout: int = DEFAULT_TIMEOUT, retries: int = DEFAULT_RETRIES
) -> bytes:
    """Fetch a complete response, retrying transient transport interruptions."""
    if timeout < 1 or retries < 0:
        raise DatasetError("timeout must be positive and retries cannot be negative")
    request = urllib.request.Request(
        url, headers={"User-Agent": "IPAD-LLM-EEBO-TCP-acquisition/1.0"}
    )
    retryable_http_statuses = {408, 425, 429, 500, 502, 503, 504}
    for attempt in range(retries + 1):
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                return response.read()
        except urllib.error.HTTPError as error:
            if error.code not in retryable_http_statuses or attempt == retries:
                raise
            retry_after = error.headers.get("Retry-After")
            delay = (
                min(float(retry_after), 60.0)
                if retry_after and retry_after.isdigit()
                else 2**attempt
            )
        except (http.client.HTTPException, OSError, urllib.error.URLError):
            if attempt == retries:
                raise
            delay = 2**attempt
        time.sleep(min(delay, 30))
    raise DatasetError("Could not download the pinned EEBO-TCP catalogue")


def _atomic_json(path: Path, payload: dict[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_name(path.name + ".tmp")
    temporary.write_text(json.dumps(payload, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    temporary.replace(path)


def load_free_catalog(
    *, expected_count: int = EXPECTED_FREE_COUNT, timeout: int = DEFAULT_TIMEOUT
) -> tuple[list[EeboRecord], str]:
    """Load the immutable TCP.csv snapshot and fail closed on scope drift."""
    try:
        raw = _request_bytes(CATALOG_URL, timeout=timeout)
        reader = csv.DictReader(io.StringIO(raw.decode("utf-8-sig", errors="strict")))
        if not reader.fieldnames or not {"TCP", "Status"}.issubset(reader.fieldnames):
            raise DatasetError("Pinned TCP catalogue has an unexpected CSV schema")
        records: list[EeboRecord] = []
        seen: set[str] = set()
        for row in reader:
            if (row.get("Status") or "").strip().casefold() != "free":
                continue
            tcp_id = (row.get("TCP") or "").strip()
            if not _ID_PATTERN.fullmatch(tcp_id):
                raise DatasetError(f"Invalid TCP identifier in catalogue: {tcp_id!r}")
            if tcp_id in seen:
                raise DatasetError(f"Duplicate TCP identifier in catalogue: {tcp_id}")
            seen.add(tcp_id)
            records.append(
                EeboRecord(
                    tcp_id,
                    "https://raw.githubusercontent.com/"
                    f"textcreationpartnership/{tcp_id}/master/{tcp_id}.xml",
                )
            )
    except (OSError, UnicodeError, csv.Error) as error:
        raise DatasetError(f"Could not load pinned EEBO-TCP catalogue: {error}") from error
    if len(records) != expected_count:
        raise DatasetError(
            f"Free catalogue count changed: expected {expected_count}, found {len(records)}"
        )
    return records, hashlib.sha256(raw).hexdigest()


def _language_evidence(root: ET.Element) -> str | None:
    values: set[str] = set()
    for element in root.iter():
        lang = element.attrib.get(_XML_LANG)
        if lang:
            values.add(lang.strip().casefold().split("-")[0])
        if element.tag.rsplit("}", 1)[-1] == "language":
            ident = element.attrib.get("ident")
            if ident:
                values.add(ident.strip().casefold().split("-")[0])
    if not values:
        return None
    return "eng" if values.issubset({"eng", "en"}) else "non_english"


def validate_tei_xml(data: bytes) -> tuple[str, str | None]:
    """Validate UTF-8 TEI XML and return its explicit language decision."""
    try:
        text = data.decode("utf-8", errors="strict")
    except UnicodeDecodeError as error:
        raise DatasetError("XML is not valid UTF-8") from error
    if "<!DOCTYPE" in text.upper() or "<!ENTITY" in text.upper():
        raise DatasetError("DTD/entity declarations are not accepted")
    try:
        root = ET.fromstring(text)
    except ET.ParseError as error:
        raise DatasetError(f"Malformed XML: {error}") from error
    if root.tag.rsplit("}", 1)[-1] != "TEI":
        raise DatasetError("XML root is not a TEI element")
    language = _language_evidence(root)
    if language == "eng":
        return "valid_english", language
    if language == "non_english":
        return "language_hold", language
    return "language_unverified", None


def _download_one(
    record: EeboRecord, data_root: Path, *, timeout: int, retries: int
) -> DownloadResult:
    destination = data_root / "xml" / f"{record.tcp_id}.xml"
    destination.parent.mkdir(parents=True, exist_ok=True)
    if destination.is_file():
        existing = destination.read_bytes()
        try:
            status, language = validate_tei_xml(existing)
            return DownloadResult(
                record.tcp_id,
                status,
                str(destination),
                hashlib.sha256(existing).hexdigest(),
                len(existing),
                language,
                None,
                None,
            )
        except DatasetError:
            return DownloadResult(
                record.tcp_id,
                "existing_file_invalid",
                str(destination),
                hashlib.sha256(existing).hexdigest(),
                len(existing),
                None,
                None,
                None,
                "Existing file failed XML validation; preserve it and move it aside manually.",
            )

    last_error = "unknown download error"
    for attempt in range(retries + 1):
        temporary = destination.with_name(destination.name + ".part")
        try:
            request = urllib.request.Request(
                record.xml_url,
                headers={"User-Agent": "IPAD-LLM-EEBO-TCP-acquisition/1.0"},
            )
            with urllib.request.urlopen(request, timeout=timeout) as response:
                content_length = response.headers.get("Content-Length")
                if content_length and int(content_length) > MAX_XML_BYTES:
                    raise DatasetError("XML exceeds the configured maximum size")
                digest = hashlib.sha256()
                size = 0
                with temporary.open("wb") as output:
                    while chunk := response.read(1024 * 1024):
                        size += len(chunk)
                        if size > MAX_XML_BYTES:
                            raise DatasetError("XML exceeds the configured maximum size")
                        digest.update(chunk)
                        output.write(chunk)
                    output.flush()
                data = temporary.read_bytes()
                if not data or data.lstrip().lower().startswith((b"<html", b"<!doctype")):
                    raise DatasetError("Response is empty or appears to be an HTML error page")
                status, language = validate_tei_xml(data)
                temporary.replace(destination)
                headers = {key.lower(): value for key, value in response.headers.items()}
                return DownloadResult(
                    record.tcp_id,
                    status,
                    str(destination),
                    digest.hexdigest(),
                    size,
                    language,
                    headers.get("etag"),
                    headers.get("last-modified"),
                )
        except urllib.error.HTTPError as error:
            last_error = f"HTTP {error.code}"
            if error.code not in {408, 425, 429, 500, 502, 503, 504}:
                break
            retry_after = error.headers.get("Retry-After")
            delay = (
                min(float(retry_after), 60.0)
                if retry_after and retry_after.isdigit()
                else 2**attempt
            )
        except OSError as error:
            last_error = str(error)
            delay = 2**attempt
        except ValueError as error:
            last_error = str(error)
            break
        finally:
            if temporary.exists():
                temporary.unlink()
        if attempt < retries:
            time.sleep(min(delay, 30))
    return DownloadResult(
        record.tcp_id, "download_failed", None, None, 0, None, None, None, last_error
    )


def acquire_eebo_tcp(
    data_root: str | Path,
    *,
    confirm_approved_source: bool,
    workers: int = 4,
    timeout: int = DEFAULT_TIMEOUT,
    retries: int = DEFAULT_RETRIES,
    checkpoint_every: int = DEFAULT_CHECKPOINT_EVERY,
) -> dict[str, Any]:
    """Download and validate the pinned Free list; persist resumable audit state."""
    if not confirm_approved_source:
        raise DatasetError(
            "Acquisition requires --confirm-approved-source; no files were downloaded"
        )
    if not 1 <= workers <= 8:
        raise DatasetError("workers must be between 1 and 8")
    if timeout < 1 or retries < 0 or checkpoint_every < 1:
        raise DatasetError("timeout, retries and checkpoint interval must be positive")
    root = Path(data_root).expanduser().resolve()
    working_tree = Path.cwd().resolve()
    if root == working_tree or working_tree in root.parents or root in working_tree.parents:
        raise DatasetError("EEBO data root must be outside the Git working tree")
    records, catalog_sha256 = load_free_catalog(timeout=timeout)
    state_path = root / "eebo-tcp-acquisition.json"
    root.mkdir(parents=True, exist_ok=True)
    previous: dict[str, dict[str, Any]] = {}
    if state_path.is_file():
        try:
            state = json.loads(state_path.read_text(encoding="utf-8"))
            if state.get("catalog_commit") != CATALOG_COMMIT:
                raise DatasetError("Existing acquisition state uses a different catalogue pin")
            previous = {
                item["tcp_id"]: item
                for item in state.get("results", [])
                if isinstance(item, dict) and isinstance(item.get("tcp_id"), str)
            }
        except (OSError, json.JSONDecodeError, KeyError, TypeError) as error:
            raise DatasetError(f"Cannot resume acquisition state: {error}") from error

    pending: list[EeboRecord] = []
    for record in records:
        prior = previous.get(record.tcp_id)
        if prior and prior.get("status") in {
            "valid_english",
            "language_hold",
            "language_unverified",
        }:
            path = root / "xml" / f"{record.tcp_id}.xml"
            actual_hash = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
            if actual_hash == prior.get("sha256"):
                continue
        pending.append(record)

    results = dict(previous)
    completed = 0
    with ThreadPoolExecutor(max_workers=workers) as executor:
        futures = {
            executor.submit(
                _download_one, record, root, timeout=timeout, retries=retries
            ): record.tcp_id
            for record in pending
        }
        for future in as_completed(futures):
            result = future.result()
            results[result.tcp_id] = asdict(result)
            completed += 1
            if completed % checkpoint_every == 0:
                _atomic_json(
                    state_path,
                    {
                        "format_version": 1,
                        "source": CATALOG_REPOSITORY,
                        "catalog_commit": CATALOG_COMMIT,
                        "catalog_sha256": catalog_sha256,
                        "expected_free_records": EXPECTED_FREE_COUNT,
                        "updated_at": datetime.now(UTC).isoformat(),
                        "results": [results[key] for key in sorted(results)],
                    },
                )

    summary = {
        "format_version": 1,
        "source": CATALOG_REPOSITORY,
        "catalog_commit": CATALOG_COMMIT,
        "catalog_sha256": catalog_sha256,
        "expected_free_records": EXPECTED_FREE_COUNT,
        "updated_at": datetime.now(UTC).isoformat(),
        "results": [results[key] for key in sorted(results)],
    }
    _atomic_json(state_path, summary)
    counts: dict[str, int] = {}
    for item in summary["results"]:
        counts[item["status"]] = counts.get(item["status"], 0) + 1
    summary["status_counts"] = dict(sorted(counts.items()))
    summary["state_file"] = str(state_path)
    return summary
