"""Stream matching spans as UTF-8 JSON Lines."""

import argparse
import json
import sys
from contextlib import nullcontext
from dataclasses import asdict
from importlib.metadata import PackageNotFoundError, version

from . import finditer, search_key


def main() -> int:
    if hasattr(sys.stdin, "reconfigure") and not sys.stdin.isatty():
        sys.stdin.reconfigure(encoding="utf-8-sig", errors="strict")
    if hasattr(sys.stdout, "reconfigure") and not sys.stdout.isatty():
        sys.stdout.reconfigure(encoding="utf-8")
    parser = argparse.ArgumentParser(prog="uzmatch", description=__doc__)
    try:
        release = version("uzmatch")
    except PackageNotFoundError:
        release = "source checkout"
    parser.add_argument("--version", action="version", version=f"%(prog)s {release}")
    parser.add_argument("query", help="Literal text in Uzbek Latin or Cyrillic")
    parser.add_argument(
        "file", nargs="?", default="-", help="UTF-8 input file (default: stdin)"
    )
    parser.add_argument("--loose", action="store_true", help="Ignore apostrophes")
    parser.add_argument("--whole-word", action="store_true", help="Require word boundaries")
    parser.add_argument("--count", action="store_true", help="Print only the total match count")
    args = parser.parse_args()
    if not search_key(args.query, loose=args.loose):
        parser.error("query has no searchable characters")
    count = 0
    try:
        with (
            nullcontext(sys.stdin)
            if args.file == "-"
            else open(args.file, encoding="utf-8-sig")
        ) as source:
            for line, raw in enumerate(source, 1):
                for match in finditer(
                    raw.rstrip("\r\n"), args.query, loose=args.loose, whole_word=args.whole_word
                ):
                    count += 1
                    if not args.count:
                        print(json.dumps({"line": line, **asdict(match)}, ensure_ascii=False))
    except UnicodeDecodeError:
        name = "stdin" if args.file == "-" else args.file
        parser.error(f"{name}: invalid UTF-8 input")
    except (OSError, UnicodeError) as exc:
        parser.error(str(exc))
    if args.count:
        print(count)
    return 0 if count else 1


if __name__ == "__main__":
    sys.exit(main())
