"""Generate a standalone reading section for local Markdown preview."""

from html import escape
from pathlib import Path

from .reading import DEFAULT_COVER

OUTPUT = Path(__file__).resolve().parents[1] / "output" / "reading.md"


def render_markdown(books: list[dict], year: int, current: int, previous: int) -> str:
    lines = []
    if books:
        multiple = len(books) > 1
        lines.extend(["## Currently reading", "", "<table><tr>" if multiple else "<p>"])
        for book in books:
            title = escape(" ".join(book["title"].split()))
            cover = book.get("cover") or DEFAULT_COVER
            if cover == DEFAULT_COVER:
                cover = "../" + DEFAULT_COVER

            image = f'<img src="{escape(cover)}" height="128" alt="{title}" title="{title}" />'
            if book.get("url"):
                image = f'<a href="{escape(book["url"])}">{image}</a>'
            item = f"{image}<br><em>{title}</em>"
            if multiple:
                item = f'<td align="center" valign="top">{item}</td>'
            lines.append("  " + item)
        lines.extend(["</tr></table>" if multiple else "</p>", ""])

    alt = f"Books read across all genres: {current} in {year} so far, {previous} in {year - 1}"
    lines.append(f"![{alt}](./reading-stats.svg)")
    return "\n".join(lines) + "\n"


def save_markdown(books: list[dict], year: int, current: int, previous: int) -> Path:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render_markdown(books, year, current, previous), encoding="utf-8")
    return OUTPUT
