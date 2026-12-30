"""CLI for verifying an approved local corpus manifest and counting tokens."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from ipad_llm.corpus_audit import audit_corpus
from ipad_llm.tokenizer import ByteBPETokenizer


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--data-root", type=Path, required=True)
    parser.add_argument("--tokenizer", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()

    tokenizer = ByteBPETokenizer.from_pretrained(args.tokenizer)
    report = audit_corpus(args.manifest, args.data_root, tokenizer)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
