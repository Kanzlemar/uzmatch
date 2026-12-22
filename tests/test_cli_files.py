import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class CLIFileTests(unittest.TestCase):
    def test_bom_blank_line_and_crlf(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "city names.txt"
            path.write_bytes("Тошкент\r\n\r\n🚆 Toshkent\r\n".encode("utf-8-sig"))
            result = subprocess.run(
                [sys.executable, "-m", "uzmatch", "toshkent", str(path)],
                check=False,
                input="Buxoro\n",
                encoding="utf-8",
                capture_output=True,
            )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stderr, "")
        self.assertEqual(
            [json.loads(line) for line in result.stdout.splitlines()],
            [
                {"line": 1, "start": 0, "end": 7, "text": "Тошкент"},
                {"line": 3, "start": 2, "end": 10, "text": "Toshkent"},
            ],
        )

    def test_dash_query_after_separator(self):
        result = subprocess.run(
            [sys.executable, "-m", "uzmatch", "--", "--help"],
            check=False,
            input="a --help b\n",
            encoding="utf-8",
            capture_output=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(
            [json.loads(line) for line in result.stdout.splitlines()],
            [{"line": 1, "start": 2, "end": 8, "text": "--help"}],
        )

    def test_count_whole_words_across_mixed_scripts_in_file(self):
        with tempfile.TemporaryDirectory() as directory:
            path = Path(directory) / "mixed scripts.txt"
            path.write_text("Toshkent Тошкентда\nТошкент\n", encoding="utf-8")
            for arguments, expected in (
                (["--count"], "3\n"),
                (["--count", "--whole-word"], "2\n"),
            ):
                with self.subTest(arguments=arguments):
                    result = subprocess.run(
                        [
                            sys.executable,
                            "-m",
                            "uzmatch",
                            "toshkent",
                            str(path),
                            *arguments,
                        ],
                        check=False,
                        encoding="utf-8",
                        capture_output=True,
                    )
                    self.assertEqual(result.returncode, 0, result.stderr)
                    self.assertEqual(result.stdout, expected)
                    self.assertEqual(result.stderr, "")
