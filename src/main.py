"""Print the current technical reading list and two annual Hardcover totals."""

import sys
from datetime import date

from src.client import HardcoverError
from src.config import TECH_LIST_ID, USER_ID
from src.markdown_generator import save_markdown
from src.reading import get_currently_reading_tech_books, get_yearly_reading_count
from src.svg_generator import save_shelves


def main() -> int:
    today = date.today()
    previous_year_end = date(today.year - 1, 12, 31)

    try:
        books = get_currently_reading_tech_books(TECH_LIST_ID)
        current_count = get_yearly_reading_count(USER_ID, as_of=today)
        previous_count = get_yearly_reading_count(USER_ID, as_of=previous_year_end)
    except HardcoverError as error:
        print(f"Could not load reading data: {error}", file=sys.stderr)
        return 1

    print("Currently reading · Tech Books")
    if not books:
        print("No technical books in progress.")
    for book in books:
        print(f"- {book['title']}")
        if book["url"]:
            print(f"  {book['url']}")

    print("\nCompleted reads across all genres")
    print(f"{today.year} (year to date): {current_count}")
    print(f"{previous_year_end.year} (full year): {previous_count}")
    output = save_shelves(today.year, current_count, previous_count)
    print(f"Saved {output}")
    preview = save_markdown(books, today.year, current_count, previous_count)
    print(f"Saved {preview}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
