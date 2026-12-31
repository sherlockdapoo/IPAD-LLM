"""Acquire the approved EEBO-TCP Free XML release into a private data directory."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from ipad_llm.datasets import DatasetError
from ipad_llm.eebo_acquisition import acquire_eebo_tcp, load_free_catalog


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--catalog-only", action="store_true")
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--confirm-approved-source", action="store_true")
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--timeout", type=int, default=30)
    parser.add_argument("--retries", type=int, default=4)
    args = parser.parse_args()
    try:
        if args.catalog_only:
            records, digest = load_free_catalog(timeout=args.timeout)
            report = {
                "catalog_commit": "c8ff5cf9a08a7b003032bf63f6b91cabec4254bb",
                "catalog_sha256": digest,
                "free_record_count": len(records),
                "first_ids": [item.tcp_id for item in records[:5]],
                "last_ids": [item.tcp_id for item in records[-5:]],
                "note": "Catalogue inspection only; no XML records downloaded.",
            }
        elif args.download:
            report = acquire_eebo_tcp(
                args.data_root,
                confirm_approved_source=args.confirm_approved_source,
                workers=args.workers,
                timeout=args.timeout,
                retries=args.retries,
            )
        else:
            parser.error("Choose --catalog-only or --download")
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0
    except DatasetError as error:
        parser.exit(2, f"EEBO acquisition stopped safely: {error}\n")


if __name__ == "__main__":
    raise SystemExit(main())
