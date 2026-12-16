# book-tracker

Collects books from three categories of [books.toscrape.com](https://books.toscrape.com) (Travel, Mystery and Science) and reports on their prices.

books.toscrape.com is a practice site built for scraping. Its prices and ratings are made up. This project shows a small, testable pipeline: collect the data once into `books.json`, then report on it offline.

## Setup

You need [uv](https://docs.astral.sh/uv/). It installs Python 3.14 and the dependencies for you:

```sh
uv sync
```

## Running the report

```sh
uv run python report.py
```

The report reads `books.json` and prints:

- the number of books
- the average price
- the cheapest book
- the number of 5-star books
- the number of books and the average price in each category

```
Books: 57
Average price: £33.61
Cheapest book: The Origin of Species (£10.01)
5-star books: 8

By category:
  Travel: 11 books, average £39.79
  Mystery: 32 books, average £31.72
  Science: 14 books, average £33.09
```

The report reads only the local file. It makes no network calls and calls neither Firecrawl nor an LLM. If `books.json` is missing, it prints a message saying how to get the file and exits with code 1. You don't get a traceback.

## Running the tests

```sh
uv run pytest            # all tests
uv run pytest tests/test_report.py::test_count_five_star_none   # one test
```

## The data file

`books.json` is a list of books. Each one looks like this:

```json
{"title": "The Origin of Species", "category": "Science", "price": 10.01,
 "rating": 4, "in_stock": true, "url": "https://books.toscrape.com/catalogue/the-origin-of-species_499/index.html"}
```

- `price` is a number in pounds, never a string.
- `rating` is a whole number from 1 to 5.

## Collecting the data again

The data comes from the Firecrawl MCP server, used from Claude Code. No script does this yet. To refresh `books.json`, follow the same steps:

1. **Map before you scrape.** Run `firecrawl_map` on `https://books.toscrape.com/catalogue/category/books/` with `search: "category"`. It lists the category pages and their page numbers without fetching any content. Never crawl the whole site.
2. **Scrape only the category listing pages.** Each listing page already has every field we need, so there's no need to open each book's own page. When the data was collected, these were the pages:
   - `travel_2/index.html` (11 books)
   - `mystery_3/index.html` and `mystery_3/page-2.html` (32 books)
   - `science_22/index.html` (14 books)

   A category with more than 20 books has more pages (`page-2.html` and so on). The map in step 1 shows them, and each listing says "Page 1 of N".
3. **Read the full title from the link's `title` attribute.** The visible link text cuts long titles short with "...". Turn `£45.17` into `45.17`, and turn the star class (`star-rating Four`) into `4`.
4. **Check the counts.** Each category page shows its total ("32 results"). The number of books in the file for each category should match it.

Only scrape books.toscrape.com.

## What the tests check

The tests in `tests/test_report.py` use a short list of made-up books, not the real `books.json`. They still pass if the data changes. They check:

- **Counting:** the number of books, including for an empty list.
- **Average price:** the right mean, and a clear `ValueError` for an empty list instead of a divide-by-zero.
- **Cheapest book:** it picks the lowest price, the first book listed wins a tie, and an empty list raises `ValueError`.
- **5-star books:** the right count, and `0` for a list with no 5-star books.
- **By category:** the count and average price for each category, in the order the categories first appear, and an empty result for an empty list.
- **Missing file:** with no `books.json`, the report prints a message that points to this README on stderr, prints nothing on stdout and returns exit code 1. It doesn't show a traceback.

When `books.json` was collected, these checks were also made by hand: 57 books in total (11 Travel, 32 Mystery, 14 Science, matching the totals on the site), no duplicate URLs, and every price a number.
