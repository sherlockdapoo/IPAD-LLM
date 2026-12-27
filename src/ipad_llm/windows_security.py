"""Fail-closed Windows ACL helpers for protected dataset artifacts.

The helper deliberately relies on the Windows icacls utility and verifies the
resulting explicit DACL. If the effective ACL cannot be established and
verified, callers must stop publication.
"""

from __future__ import annotations

import csv
import os
import re
import subprocess
from pathlib import Path

_REPARSE_POINT = 0x0400


def _is_windows() -> bool:
    return os.name == "nt"


class WindowsSecurityError(RuntimeError):
    """Raised when a protected Windows path cannot be secured."""


def _run(arguments: list[str]) -> str:
    try:
        result = subprocess.run(
            arguments,
            check=True,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=15,
            shell=False,
        )
    except (OSError, subprocess.SubprocessError) as error:
        raise WindowsSecurityError("Windows ACL operation failed") from error
    return result.stdout + result.stderr


def _current_user_identity() -> tuple[str, str]:
    output = _run(["whoami", "/user", "/fo", "csv", "/nh"])
    try:
        fields = next(csv.reader([line for line in output.splitlines() if line.strip()]))
    except (StopIteration, csv.Error) as error:
        raise WindowsSecurityError("Could not identify the current Windows user") from error
    account_name = fields[0].strip() if fields else ""
    sid = next(
        (field.strip() for field in fields if re.fullmatch(r"S-1-\d+(?:-\d+)+", field.strip())),
        None,
    )
    if not account_name or sid is None:
        raise WindowsSecurityError("Could not verify the current Windows user identity")
    return account_name, sid


def _reject_reparse_path(path: Path) -> None:
    candidate = Path(os.path.abspath(path))
    for item in (candidate, *candidate.parents):
        try:
            info = os.lstat(item)
        except OSError as error:
            raise WindowsSecurityError("Could not inspect every path component") from error
        if item.is_symlink() or (getattr(info, "st_file_attributes", 0) & _REPARSE_POINT):
            raise WindowsSecurityError("Protected paths cannot contain symlinks or reparse points")


def secure_private_path(path: str | Path, *, directory: bool) -> dict[str, str]:
    """Restrict an existing file/directory to the current user and verify its DACL.

    This is an application-level DACL restriction, not protection against local
    administrators, SYSTEM, offline access, or compromise of the owning account.
    """
    if not _is_windows():
        raise WindowsSecurityError("Windows ACL enforcement was requested on a non-Windows OS")
    target = Path(path)
    _reject_reparse_path(target)
    try:
        info = os.lstat(target)
    except OSError as error:
        raise WindowsSecurityError("Protected path does not exist") from error
    if directory and not target.is_dir():
        raise WindowsSecurityError("Expected a directory for private ACL enforcement")
    if not directory and not target.is_file():
        raise WindowsSecurityError("Expected a regular file for private ACL enforcement")
    if not directory and getattr(info, "st_nlink", 1) != 1:
        raise WindowsSecurityError("Hard-linked protected files are not supported")

    account_name, sid = _current_user_identity()
    _run(["icacls", str(target), "/L", "/reset"])
    _run(["icacls", str(target), "/L", "/inheritance:r"])
    grant = f"*{sid}:(OI)(CI)F" if directory else f"*{sid}:F"
    _run(["icacls", str(target), "/L", "/grant:r", grant])
    verified = _run(["icacls", str(target), "/L"])
    _reject_reparse_path(target)
    ace_text = " ".join(
        line[len(str(target)) :].strip()
        if line.startswith(str(target))
        else line.strip()
        for line in verified.splitlines()
        if line.strip() and (line.startswith(str(target)) or ":" in line)
    )
    principal = ace_text.split(":", 1)[0].strip().lstrip("*").casefold()
    allowed_principals = {sid.casefold(), account_name.casefold()}
    if (
        ace_text.count(":") != 1
        or principal not in allowed_principals
        or "(I)" in verified
        or "(F)" not in verified
    ):
        raise WindowsSecurityError("The resulting Windows DACL is not the expected private ACL")
    if directory and ("(OI)" not in verified or "(CI)" not in verified):
        raise WindowsSecurityError("The directory ACL does not protect child files and directories")
    _run(["icacls", str(target), "/L", "/verify"])
    return {"path": str(target), "user_sid": sid, "acl": "explicit-current-user-full-control"}
