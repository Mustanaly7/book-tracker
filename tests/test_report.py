import pytest

from report import (
    average_price,
    category_stats,
    cheapest_book,
    count_books,
    count_five_star,
    main,
)

BOOKS = [
    {"title": "A", "category": "Travel", "price": 10.0, "rating": 5, "in_stock": True},
    {"title": "B", "category": "Travel", "price": 20.0, "rating": 3, "in_stock": True},
    {"title": "C", "category": "Science", "price": 5.5, "rating": 5, "in_stock": True},
    {"title": "D", "category": "Mystery", "price": 30.0, "rating": 1, "in_stock": True},
]


def test_count_books():
    assert count_books(BOOKS) == 4
    assert count_books([]) == 0


def test_average_price():
    assert average_price(BOOKS) == pytest.approx(16.375)


def test_average_price_empty():
    with pytest.raises(ValueError):
        average_price([])


def test_cheapest_book():
    assert cheapest_book(BOOKS)["title"] == "C"


def test_cheapest_book_tie_keeps_first():
    tied = [dict(BOOKS[0], title="X", price=1.0), dict(BOOKS[1], title="Y", price=1.0)]
    assert cheapest_book(tied)["title"] == "X"


def test_cheapest_book_empty():
    with pytest.raises(ValueError):
        cheapest_book([])


def test_count_five_star():
    assert count_five_star(BOOKS) == 2


def test_count_five_star_none():
    no_five = [b for b in BOOKS if b["rating"] != 5]
    assert no_five  # the fixture still has books in it
    assert count_five_star(no_five) == 0


def test_category_stats():
    stats = category_stats(BOOKS)
    assert list(stats) == ["Travel", "Science", "Mystery"]
    assert stats["Travel"] == {"count": 2, "average_price": pytest.approx(15.0)}
    assert stats["Science"] == {"count": 1, "average_price": pytest.approx(5.5)}
    assert stats["Mystery"] == {"count": 1, "average_price": pytest.approx(30.0)}


def test_category_stats_empty():
    assert category_stats([]) == {}


def test_main_missing_file(tmp_path, capsys):
    code = main(tmp_path / "books.json")
    out, err = capsys.readouterr()
    assert code == 1
    assert out == ""
    assert "Can't find books.json" in err
    assert "README.md" in err
    assert "Traceback" not in err
