"""Reading data shared by the GitHub profile and personal website."""

from datetime import date

from .client import HardcoverError, request_data
from .queries import GET_READING_DATA, GET_READING_STATISTICS

DEFAULT_COVER = "assets/default-book-cover.png"


def get_currently_reading_tech_books(list_id: int) -> list[dict]:
    """Return current books on the selected list, preserving reading order."""
    data = request_data(GET_READING_DATA, {"listId": list_id})
    if not data.get("me"):
        raise HardcoverError("Hardcover returned no account.")
    tech_list = data.get("lists_by_pk")
    if tech_list is None:
        raise HardcoverError(f"List {list_id} was not found or is inaccessible.")

    tech_ids = {entry["book"]["id"] for entry in tech_list["list_books"]}
    matches = []

    for entry in data["me"][0]["user_books"]:
        book = entry["book"]
        if book["id"] not in tech_ids:
            continue

        image = book.get("cached_image") or {}
        slug = book.get("slug")
        matches.append({
            "id": book["id"],
            "title": book["title"],
            "url": f"https://hardcover.app/books/{slug}" if slug else None,
            "cover": image.get("url") or DEFAULT_COVER,
        })

    return matches


def get_yearly_reading_count(user_id: int, as_of: date | None = None) -> int:
    """Count all completed reads from January 1 through as_of, including rereads."""
    end = as_of or date.today()
    variables = {
        "userId": user_id,
        "from": date(end.year, 1, 1).isoformat(),
        "to": end.isoformat(),
    }
    data = request_data(GET_READING_STATISTICS, variables)
    try:
        count = data["user_book_reads_aggregate"]["aggregate"]["count"]
    except (KeyError, TypeError) as exc:
        raise HardcoverError("Hardcover returned no completed-read count.") from exc

    if type(count) is not int or count < 0:
        raise HardcoverError("Invalid completed-read count.")
    return count
