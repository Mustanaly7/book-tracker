"""Print a price report for the books in books.json.

Reads the local file only: no network calls, no Firecrawl, no LLM.
"""

import json
import sys
from pathlib import Path

BOOKS_FILE = Path(__file__).parent / "books.json"


def load_books(path: Path = BOOKS_FILE) -> list[dict]:
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def count_books(books: list[dict]) -> int:
    return len(books)


def average_price(books: list[dict]) -> float:
    """Mean price in pounds. Raises ValueError for an empty list."""
    if not books:
        raise ValueError("cannot average the price of zero books")
    return sum(b["price"] for b in books) / len(books)


def cheapest_book(books: list[dict]) -> dict:
    """The lowest-priced book; the first one listed wins a tie."""
    if not books:
        raise ValueError("no books to choose from")
    return min(books, key=lambda b: b["price"])


def count_five_star(books: list[dict]) -> int:
    return sum(1 for b in books if b["rating"] == 5)


def category_stats(books: list[dict]) -> dict[str, dict]:
    """Map each category to {"count": int, "average_price": float}, in first-seen order."""
    groups: dict[str, list[dict]] = {}
    for b in books:
        groups.setdefault(b["category"], []).append(b)
    return {
        cat: {"count": len(items), "average_price": average_price(items)}
        for cat, items in groups.items()
    }


def main(path: Path = BOOKS_FILE) -> int:
    """Print the report. Returns the process exit code."""
    # Windows consoles often default to a code page without "£".
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8")

    try:
        books = load_books(path)
    except FileNotFoundError:
        print(
            f"Can't find {path.name} (looked in {path.parent}).\n"
            "Collect the book data first: see 'Collecting the data again' in README.md.",
            file=sys.stderr,
        )
        return 1

    cheapest = cheapest_book(books)

    print(f"Books: {count_books(books)}")
    print(f"Average price: £{average_price(books):.2f}")
    print(f"Cheapest book: {cheapest['title']} (£{cheapest['price']:.2f})")
    print(f"5-star books: {count_five_star(books)}")
    print()
    print("By category:")
    for cat, stats in category_stats(books).items():
        print(f"  {cat}: {stats['count']} books, average £{stats['average_price']:.2f}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
