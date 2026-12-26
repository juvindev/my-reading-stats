"""Generate a transparent, theme-aware GitHub bookshelf with no dependencies."""

from pathlib import Path

OUTPUT = Path(__file__).resolve().parents[1] / "output" / "reading-stats.svg"
COLORS = ("#50866c", "#527b8b", "#90835f", "#c79e59",
          "#709b75", "#ba8051", "#996558")


def _spine(x: float, base: int, step: float, index: int, row: int) -> str:
    height = 48 if index % 2 == 0 else 61
    color = COLORS[(index + row * 3) % len(COLORS)]
    # Draw each book in local coordinates so both rows use the same scale.
    scale = step / 18
    label = ('<rect x="4" y="15" width="6" height="14"/>' if index % 3 == 0 else '')
    return f'''<g class="book" transform="translate({x:.4f} {base-height}) scale({scale:.6f} 1)">
      <rect width="15" height="{height}" fill="{color}"/>
      <rect width="2.5" height="{height}" fill="#fff" opacity=".21"/>
      <rect x="13.5" width="1.5" height="{height}" fill="#000" opacity=".15"/>
      <g fill="#f3d9a8" opacity=".85">
        <rect x="2.5" y="8" width="10" height="4"/>
        {label}
        <rect x="2.5" y="{height-12}" width="10" height="3"/>
      </g>
    </g>'''


def render_shelves(year: int, current: int, previous: int) -> str:
    """Compare this year's reads to the previous calendar year's total."""
    if min(current, previous) < 0:
        raise ValueError("Counts cannot be negative")
    step = 528 / max(30, current, previous)
    parts = [f'''<svg xmlns="http://www.w3.org/2000/svg" width="700" height="304"
      viewBox="0 0 700 304" role="img" aria-labelledby="heading description">
      <title id="heading">Books read</title>
      <desc id="description">{year} so far: {current}. {year-1}: {previous}. All genres.</desc>
      <style>
        text {{font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Arial, sans-serif;
               fill: #24292f; font-size: 23px}}
        .bold {{font-size: 25px; font-weight: 600}}
        .note {{font-size: 18px; fill: #59636e}}
        @media (prefers-color-scheme: dark) {{
          text {{fill: #eee}} .note {{fill: #a4a4a4}}
        }}
      </style>
      <text x="8" y="30" class="bold">Books read</text>''']
    for row, count in enumerate((current, previous)):
        base = 128 + row * 104
        parts.append(f'<text x="8" y="{base-24}">{year-row}</text>')
        parts.append(f'<text class="bold" x="685" y="{base-24}" text-anchor="end">{count}</text>')
        for i in range(count):
            parts.append(_spine(90 + i * step, base, step, i, row))
        parts.append(f'''<g transform="translate(84 {base})">
          <rect width="540" height="10" fill="#79583f"/>
          <rect width="540" height="6" fill="#a77c53"/>
          <rect width="540" height="1" fill="#cfaa7b"/>
        </g>''')
    parts.append('<text class="note" x="8" y="291">One book per completed read · All genres</text></svg>')
    return "\n".join(parts)


def save_shelves(year: int, current: int, previous: int) -> Path:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(render_shelves(year, current, previous), encoding="utf-8")
    return OUTPUT
