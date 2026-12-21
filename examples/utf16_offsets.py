"""Convert Python match offsets to UTF-16 offsets for JavaScript.

Python indexes strings by code point, but JavaScript `String.slice()`
indexes by UTF-16 code unit, so an emoji before a match shifts the
offsets by one. For example, the match in "🚆 Тошкент" is at Python
offsets [2:9] and at UTF-16 offsets [3:10]:

    text.slice(3, 10)  // "Тошкент"
"""

from uzmatch import Match, finditer


def utf16_offset(text: str, python_index: int) -> int:
    """Return the UTF-16 offset for a Python string index."""
    return len(text[:python_index].encode("utf-16-le")) // 2


def utf16_span(text: str, match: Match) -> tuple[int, int]:
    """Return a match's Python span as a UTF-16 code unit span."""
    return utf16_offset(text, match.start), utf16_offset(text, match.end)


def main() -> None:
    cases = [
        ("🚆 Тошкент", "toshkent"),
        ("Toshkent", "toshkent"),
    ]
    for text, query in cases:
        for match in finditer(text, query):
            start, end = utf16_span(text, match)
            print(f"{match.text!r}: Python [{match.start}:{match.end}] UTF-16 [{start}:{end}]")
            assert (
                text.encode("utf-16-le")[start * 2 : end * 2].decode("utf-16-le") == match.text
            )

    emoji_match = next(finditer("🚆 Тошкент", "toshkent"))
    assert (emoji_match.start, emoji_match.end) == (2, 9)
    assert utf16_span("🚆 Тошкент", emoji_match) == (3, 10)


if __name__ == "__main__":
    main()
