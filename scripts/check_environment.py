"""Report the Python runtime and basic platform information."""

from __future__ import annotations

import json
import platform
import sys


def collect_environment() -> dict[str, str | bool]:
    """Return a stable, non-sensitive environment summary."""
    return {
        "python_version": platform.python_version(),
        "python_implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "supported_python": (3, 11) <= sys.version_info[:2] < (3, 14),
    }


def main() -> int:
    environment = collect_environment()
    print(json.dumps(environment, indent=2, sort_keys=True))
    return 0 if environment["supported_python"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
