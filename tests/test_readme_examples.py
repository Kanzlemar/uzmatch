"""Check the documented quickstarts without executing Markdown content."""

import contextlib
import inspect
import io
import re
import unittest
from pathlib import Path
from textwrap import dedent

ROOT = Path(__file__).resolve().parents[1]


def english_example():
    from uzmatch import finditer

    text = "Тошкент — Ўзбекистон | O‘zbekiston"
    for hit in finditer(text, "o'zbekiston"):
        print(hit.start, hit.end, text[hit.start : hit.end])


def uzbek_example():
    from uzmatch import finditer

    matn = "Yoʻnalishlar: Qo‘qon, Қўқон, Qarshi"
    for natija in finditer(matn, "qoqon", loose=True):
        print(natija.text)


QUICKSTARTS = {"README.md": english_example, "README.uz.md": uzbek_example}


class ContributingGuideTests(unittest.TestCase):
    def test_contributing_uz_linked(self):
        readme = (ROOT / "CONTRIBUTING.md").read_text(encoding="utf-8")
        self.assertIn("CONTRIBUTING.uz.md", readme)
PYTHON_BLOCK = re.compile(r"^```python\n(.*?)^```$", re.MULTILINE | re.DOTALL)
OUTPUT_BLOCK = re.compile(r"^```text\n(.*?)^```$", re.MULTILINE | re.DOTALL)


def normalize(text):
    """Normalize platform line endings and one final newline only."""
    return text.replace("\r\n", "\n").replace("\r", "\n").removesuffix("\n")


class ReadmeQuickstartTests(unittest.TestCase):
    def test_quickstarts_match_fixtures_and_run(self):
        for filename, example in QUICKSTARTS.items():
            with self.subTest(guide=filename):
                guide = (ROOT / filename).read_text(encoding="utf-8")
                code = PYTHON_BLOCK.search(guide)
                self.assertIsNotNone(code, f"no Python block found in {filename}")
                output = OUTPUT_BLOCK.search(guide, code.end())
                self.assertIsNotNone(output, f"no output block found in {filename}")

                # Each fixture has a one-line signature followed by the exact example.
                source = dedent(inspect.getsource(example).split("\n", 1)[1])
                self.assertEqual(normalize(code[1]), normalize(source), filename)

                stdout = io.StringIO()
                with contextlib.redirect_stdout(stdout):
                    example()
                self.assertEqual(normalize(stdout.getvalue()), normalize(output[1]), filename)


if __name__ == "__main__":
    unittest.main()
