"""Show the original text around each match, with the match in brackets.

Run it with: python -m examples.snippets
"""

from uzmatch import Match, finditer


def snippet(text: str, match: Match, radius: int = 5) -> str:
    """Return a short preview of `text` around one match."""
    start = max(0, match.start - radius)
    end = min(len(text), match.end + radius)
    prefix = "..." if start > 0 else ""
    suffix = "..." if end < len(text) else ""
    return f"{prefix}{text[start : match.start]}[{match.text}]{text[match.end : end]}{suffix}"


def snippets(text: str, query: str, radius: int = 5) -> list[str]:
    """Return one snippet per match, or an empty list when nothing matches."""
    return [snippet(text, match, radius) for match in finditer(text, query)]


def main() -> None:
    cases = [
        ("Toshkent is a city in Uzbekistan", "toshkent"),
        ("I live in Toshkent", "toshkent"),
        ("🚆 Тошкент", "toshkent"),
        ("🚆 Чирчиқ", "chirchiq"),
    ]
    for text, query in cases:
        for result in snippets(text, query):
            print(result)

    assert snippets("Toshkent is a city in Uzbekistan", "toshkent") == ["[Toshkent] is a..."]
    assert snippets("I live in Toshkent", "toshkent") == ["...e in [Toshkent]"]
    assert snippets("🚆 Тошкент", "toshkent") == ["🚆 [Тошкент]"]
    assert snippets("🚆 Чирчиқ", "chirchiq") == ["🚆 [Чирчиқ]"]
    assert snippets("Toshkent", "buxoro") == []


if __name__ == "__main__":
    main()
