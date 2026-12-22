"""Example: distinguish a match (0), miss (1), and file error (2) from `python -m uzmatch`."""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
from pathlib import Path


def _run_cli(query: str, path: Path) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-m", "uzmatch", query, str(path)],
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def main() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp)
        sample = root / "sample.txt"
        sample.write_text("O'zbekiston poytaxti — Toshkent.\n", encoding="utf-8")

        hit = _run_cli("Ўзбекистон", sample)
        assert hit.returncode == 0, f"expected exit 0, got {hit.returncode}: {hit.stderr}"
        record = json.loads(hit.stdout.strip())
        assert record["line"] == 1
        print(f"hit (exit 0): {record}")

        miss = _run_cli("Самарқанд", sample)
        assert miss.returncode == 1, f"expected exit 1, got {miss.returncode}: {miss.stderr}"
        assert miss.stdout == ""
        print("miss (exit 1): no matches")

        missing = root / "does-not-exist.txt"
        error = _run_cli("Ўзбекистон", missing)
        assert error.returncode == 2, f"expected exit 2, got {error.returncode}: {error.stderr}"
        assert missing.name in error.stderr, f"expected filename in stderr: {error.stderr!r}"
        print(f"file error (exit 2): mentioned {missing.name}")


if __name__ == "__main__":
    main()
