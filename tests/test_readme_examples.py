"""Executable checks for the README quickstarts.

Each guide's first Python block is compared against a runnable fixture
below and then executed, so a renamed import or a changed output fails
the suite instead of quietly breaking the documented first run. Only
platform line endings and a single final newline are normalized.
"""

import contextlib
import io
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# filename -> (quickstart source, expected stdout)
QUICKSTARTS = {
    "README.md": (
        'from uzmatch import to_cyrillic, to_latin\n'
        '\n'
        'print(to_latin("Қўқон"))    # Qo‘qon\n'
        'print(to_cyrillic("Qo‘qon"))  # Қўқон\n',
        "Qo‘qon\nҚўқон\n",
    ),
    "README.uz.md": (
        'from uzmatch import to_cyrillic, to_latin\n'
        '\n'
        "print(to_latin(\"Қўқон\"))     # Qo'qon\n"
        "print(to_cyrillic(\"Qo'qon\"))  # Қўқон\n",
        "Qo‘qon\nҚўқон\n",
    ),
}

PYTHON_BLOCK = re.compile(r"```python\n(.*?)```", re.DOTALL)


def normalize(text):
    """Normalize platform line endings and one final newline only."""
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    if text.endswith("\n"):
        text = text[:-1]
    return text


class ReadmeQuickstartTests(unittest.TestCase):
    def test_quickstarts_match_fixtures_and_run(self):
        for filename, (source, expected_output) in QUICKSTARTS.items():
            with self.subTest(guide=filename):
                guide = (ROOT / filename).read_text(encoding="utf-8")
                match = PYTHON_BLOCK.search(guide)
                self.assertIsNotNone(match, f"no Python block found in {filename}")
                documented = match.group(1)
                self.assertEqual(
                    normalize(documented),
                    normalize(source),
                    f"quickstart in {filename} drifted from its fixture",
                )

                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    exec(compile(source, filename, "exec"), {})
                self.assertEqual(
                    normalize(stdout.getvalue()),
                    normalize(expected_output),
                    f"quickstart in {filename} printed unexpected output",
                )


if __name__ == "__main__":
    unittest.main()
  
