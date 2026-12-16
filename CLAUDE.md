# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project state

The project is a flat set of files with no package:

- `books.json`: the data, 57 books from the Travel, Mystery and Science categories. It was collected by hand through the Firecrawl MCP server. No script regenerates it; `README.md` ("Collecting the data again") lists the steps.
- `report.py`: reads `books.json` and prints the report. Each figure comes from a pure function that takes a list of book dicts (`count_books`, `average_price`, `cheapest_book`, `count_five_star`, `category_stats`). `main(path)` loads the file, prints the report and returns an exit code: 1 with a message on stderr if the file is missing. It must never call Firecrawl, an LLM or the network.
- `tests/test_report.py`: pytest tests that use a small made-up book list, never the real `books.json`.
- `main.py`: leftover `uv init` placeholder, unused.

Each book is `{"title", "category", "price", "rating", "in_stock", "url"}`. `price` is a float in pounds, `rating` is an int from 1 to 5 and `in_stock` is a bool. Use full titles, not the shortened listing text.

## Tooling

- Python **3.14** (pinned in `.python-version`; `requires-python = ">=3.14"` in `pyproject.toml`).
- Managed with **uv**. The virtualenv lives in `.venv/` and is gitignored.

## Commands

```sh
uv add <package>        # add a runtime dependency (updates pyproject.toml + uv.lock)
uv add --dev <package>  # add a dev dependency (e.g. ruff)
uv sync                 # create/refresh .venv from the lockfile
```

pytest is a dev dependency. Its settings in `pyproject.toml` set `testpaths = ["tests"]` and `pythonpath = ["."]`, so tests import `report` directly. Run one test with `uv run pytest tests/test_report.py::test_name`. No linter is configured. The report prints `£`, so `main()` switches stdout and stderr to UTF-8 for Windows consoles.

# Book tracker

Scrapes books.toscrape.com with the Firecrawl MCP server and reports on prices.

## Common commands
- Run the report: `uv run python report.py`
- Run the tests: `uv run pytest`

## Rules
- Only scrape books.toscrape.com.
- Map before you scrape. Never crawl the whole site; ask me first.
- Prices are numbers in pounds, never strings.
- Never print, log or save the Firecrawl API key.

