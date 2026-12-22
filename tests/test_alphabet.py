"""Cyrillic search keys, including the context-sensitive letter е."""

import unittest

from uzmatch import search_key


class CyrillicAlphabetTests(unittest.TestCase):
    def test_letters_in_both_cases(self) -> None:
        # Test е in words below, since its key depends on the preceding letter.
        pairs = [
            ("а", "a"),
            ("б", "b"),
            ("в", "v"),
            ("г", "g"),
            ("д", "d"),
            ("ё", "yo"),
            ("ж", "j"),
            ("з", "z"),
            ("и", "i"),
            ("й", "y"),
            ("к", "k"),
            ("л", "l"),
            ("м", "m"),
            ("н", "n"),
            ("о", "o"),
            ("п", "p"),
            ("р", "r"),
            ("с", "s"),
            ("т", "t"),
            ("у", "u"),
            ("ф", "f"),
            ("х", "x"),
            ("ц", "ts"),
            ("ч", "ch"),
            ("ш", "sh"),
            ("ъ", "'"),
            ("ь", ""),
            ("э", "e"),
            ("ю", "yu"),
            ("я", "ya"),
            ("ў", "o'"),
            ("қ", "q"),
            ("ғ", "g'"),
            ("ҳ", "h"),
        ]
        for letter, expected in pairs:
            for source in (letter, letter.upper()):
                with self.subTest(source=source):
                    self.assertEqual(search_key(source), expected)

    def test_initial_e_and_e_after_a_consonant(self) -> None:
        for word, expected in [("ел", "yel"), ("бел", "bel")]:
            for source in (word, word.upper()):
                with self.subTest(source=source):
                    self.assertEqual(search_key(source), expected)

    def test_loose_keys_drop_the_letter_marks(self) -> None:
        for letter, strict, loose in [("ў", "o'", "o"), ("ғ", "g'", "g")]:
            for source in (letter, letter.upper()):
                with self.subTest(source=source):
                    self.assertEqual(search_key(source), strict)
                    self.assertEqual(search_key(source, loose=True), loose)
