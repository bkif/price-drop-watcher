"""CLI for Price Drop Watcher."""

from __future__ import annotations

import argparse
from pathlib import Path
from watcher.extractor import extract_price


def main() -> int:
    parser = argparse.ArgumentParser(prog="price-watcher")
    parser.add_argument("html_file")
    parser.add_argument("--selector", default=None)
    args = parser.parse_args()
    price = extract_price(Path(args.html_file).read_text(encoding="utf-8"), args.selector)
    print(f"Extracted price: {price}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
