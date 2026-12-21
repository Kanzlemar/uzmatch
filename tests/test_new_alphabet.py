"""Letters introduced by the 2026 Uzbek Latin alphabet: Ö, Ğ, Ş and Ç."""

import unittest
from unicodedata import normalize

from uzmatch import finditer, highlight_html, search_key

# New Latin, previous Latin, Cyrillic
SPELLINGS = [
    ("Özbekiston", "Oʻzbekiston", "Ўзбекистон"),
    ("Ğijduvon", "Gʻijduvon", "Ғиждувон"),
    ("Toşkent", "Toshkent", "Тошкент"),
    ("Çirçiq", "Chirchiq", "Чирчиқ"),
]


class NewAlphabetTests(unittest.TestCase):
    def test_all_spellings_share_a_key(self) -> None:
        for new, *others in SPELLINGS:
            for form in ("NFC", "NFD"):
                for case in (str, str.lower, str.upper):
                    for loose in (False, True):
                        with self.subTest(new=new, form=form, case=case, loose=loose):
                            key = search_key(normalize(form, case(new)), loose=loose)
                            for other in others:
                                self.assertEqual(key, search_key(other, loose=loose))

    def test_any_spelling_finds_every_spelling_at_its_offsets(self) -> None:
        for words in SPELLINGS:
            for form in ("NFC", "NFD"):
                sources = [normalize(form, words[0]), *words[1:]]
                text = " | ".join(sources)
                for query in sources:
                    with self.subTest(query=query, form=form):
                        hits = list(finditer(text, query, whole_word=True))
                        self.assertEqual([hit.text for hit in hits], sources)
                        for hit in hits:
                            self.assertEqual(text[hit.start : hit.end], hit.text)

    def test_match_never_splits_a_new_letter(self) -> None:
        for text, query in [
            ("ş", "s"),
            ("ş", "h"),
            ("ç", "c"),
            ("ç", "h"),
            ("ö", "o"),
            ("ğ", "g"),
        ]:
            for form in ("NFC", "NFD"):
                with self.subTest(text=text, query=query, form=form):
                    self.assertEqual(list(finditer(normalize(form, text), query)), [])

    def test_strict_keeps_o_distinct_and_loose_ignores_the_mark(self) -> None:
        self.assertEqual([hit.text for hit in finditer("olma ölma", "olma")], ["olma"])
        self.assertEqual(
            [hit.text for hit in finditer("olma ölma", "olma", loose=True)], ["olma", "ölma"]
        )

    def test_highlight_keeps_the_original_letters(self) -> None:
        self.assertEqual(
            highlight_html("Toşkent & Çirçiq", "тошкент"), "<mark>Toşkent</mark> &amp; Çirçiq"
        )


if __name__ == "__main__":
    unittest.main()
