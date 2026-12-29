"""Private, bounded-memory snapshots for manifest-verified dataset files."""

from __future__ import annotations

import hashlib
import os
import stat
import tempfile
from collections.abc import Iterator
from contextlib import contextmanager
from pathlib import Path
from typing import BinaryIO

from ipad_llm.windows_security import secure_private_path


class SnapshotIntegrityError(ValueError):
    """Raised when copied file bytes do not match their manifest metadata."""


def _reject_symlink_components(path: Path) -> None:
    candidate = Path(os.path.abspath(path))
    for component in (candidate, *candidate.parents):
        try:
            info = os.lstat(component)
        except OSError as error:
            raise SnapshotIntegrityError(
                "Could not inspect every protected path component"
            ) from error
        if component.is_symlink() or getattr(info, "st_file_attributes", 0) & 0x0400:
            raise SnapshotIntegrityError(
                "Protected paths cannot contain symlinks or reparse points"
            )


def verify_private_directory(path: str | Path) -> None:
    """Verify a private directory and reject unsafe path components."""
    path = Path(path)
    if os.name == "nt":
        try:
            secure_private_path(path, directory=True)
        except OSError as error:
            raise SnapshotIntegrityError(
                "Could not inspect protected directory permissions"
            ) from error
        return

    _reject_symlink_components(path)
    try:
        info = os.lstat(path)
    except OSError as error:
        raise SnapshotIntegrityError("Could not inspect protected directory permissions") from error
    if not stat.S_ISDIR(info.st_mode) or stat.S_IMODE(info.st_mode) & 0o077:
        raise SnapshotIntegrityError("Published dataset directory permissions are not private")


def verify_private_file(path: str | Path) -> None:
    """Verify a private regular file and reject unsafe path components."""
    path = Path(path)
    if os.name == "nt":
        try:
            secure_private_path(path, directory=False)
        except OSError as error:
            raise SnapshotIntegrityError("Could not inspect protected file permissions") from error
        return

    _reject_symlink_components(path)
    try:
        info = os.lstat(path)
    except OSError as error:
        raise SnapshotIntegrityError("Could not inspect protected file permissions") from error
    if not stat.S_ISREG(info.st_mode) or stat.S_IMODE(info.st_mode) & 0o077:
        raise SnapshotIntegrityError("Held-out source file permissions are not private")


@contextmanager
def verified_snapshot(
    source_path: str | Path,
    expected_sha256: str,
    expected_size: int,
    *,
    require_private_source: bool = False,
) -> Iterator[BinaryIO]:
    """Yield a private temporary copy only after validating the copied bytes."""
    source_path = Path(source_path)
    try:
        temporary_directory = tempfile.TemporaryDirectory(prefix="ipad-llm-snapshot-")
    except OSError as error:
        raise SnapshotIntegrityError("Could not create a private integrity snapshot") from error

    with temporary_directory as directory_name:
        directory = Path(directory_name)
        if os.name == "nt":
            secure_private_path(directory, directory=True)
        else:
            os.chmod(directory, 0o700)
            if stat.S_IMODE(directory.stat().st_mode) & 0o077:
                raise SnapshotIntegrityError("Snapshot directory permissions are not private")

        snapshot_path = directory / "snapshot.bin"
        flags = os.O_CREAT | os.O_EXCL | os.O_RDWR | getattr(os, "O_BINARY", 0)
        try:
            snapshot_descriptor = os.open(snapshot_path, flags, 0o600)
        except OSError as error:
            raise SnapshotIntegrityError("Could not create a private integrity snapshot") from error

        with os.fdopen(snapshot_descriptor, "w+b") as snapshot:
            if os.name == "nt":
                secure_private_path(snapshot_path, directory=False)
            elif hasattr(os, "fchmod"):
                os.fchmod(snapshot.fileno(), 0o600)
                if stat.S_IMODE(os.fstat(snapshot.fileno()).st_mode) & 0o077:
                    raise SnapshotIntegrityError("Snapshot file permissions are not private")

            if source_path.is_symlink():
                raise SnapshotIntegrityError("Integrity snapshot source cannot be a symlink")
            if os.name == "nt":
                secure_private_path(source_path, directory=False)
            else:
                _reject_symlink_components(source_path)
            source_flags = os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0) | getattr(os, "O_BINARY", 0)
            try:
                source_descriptor = os.open(source_path, source_flags)
            except OSError as error:
                raise SnapshotIntegrityError(
                    "Integrity snapshot source cannot be opened safely"
                ) from error

            with os.fdopen(source_descriptor, "rb") as source:
                initial_stat = os.fstat(source_descriptor)
                if not stat.S_ISREG(initial_stat.st_mode):
                    raise SnapshotIntegrityError("Integrity snapshot source must be a regular file")
                if (
                    require_private_source
                    and os.name != "nt"
                    and stat.S_IMODE(initial_stat.st_mode) & 0o077
                ):
                    raise SnapshotIntegrityError("Held-out source file permissions are not private")
                digest = hashlib.sha256()
                size = 0
                for chunk in iter(lambda: source.read(1024 * 1024), b""):
                    digest.update(chunk)
                    size += len(chunk)
                    snapshot.write(chunk)
                final_stat = os.fstat(source_descriptor)

            if (
                digest.hexdigest() != expected_sha256
                or size != expected_size
                or initial_stat.st_size != final_stat.st_size
                or initial_stat.st_mtime_ns != final_stat.st_mtime_ns
                or initial_stat.st_ino != final_stat.st_ino
                or (
                    require_private_source
                    and os.name != "nt"
                    and stat.S_IMODE(final_stat.st_mode) & 0o077
                )
            ):
                raise SnapshotIntegrityError(
                    "Copied dataset artifact failed manifest integrity verification"
                )

            snapshot.seek(0)
            yield snapshot
