#!/usr/bin/env python3
"""Build the repo-owned contribution weave (dark + light SVG).

The data comes from GitHub's public contribution calendar for a profile. No
third-party widget, token or API key is involved: the public HTML calendar is
parsed, the last 365 days are aggregated, and two self-contained, theme-aware
SVGs are written.

Usage (from the repository root):

    python scripts/build_contributions.py
    python scripts/build_contributions.py --end 2026-12-18 --out-dir assets

The script uses only the Python standard library so the refresh workflow does
not need to install anything. If the network or GitHub fails, it exits non-zero
and leaves any existing SVGs untouched.
"""

from __future__ import annotations

import argparse
import datetime as dt
import html
import re
import sys
import time
import urllib.error
import urllib.request
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

USER = "youssef50505"
OUT_DIR = Path(__file__).resolve().parent.parent / "assets"

WIDTH, HEIGHT = 1440, 340
PLOT_X = 88.0
PITCH = 20.0
CELL = 12.0
PLOT_TOP = 104.0
ROWS_TOP = 108.0
PANEL_X = 1168.0
RIGHT_X = 1196.0
RIGHT_EDGE = 1396.0

MONTHS = ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"]

PALETTES = {
    "dark": {
        "bg": "#0B0D10",
        "fg": "#F2EDE2",
        "muted": "#9BA2AF",
        "cobalt": "#738BFF",
        "vermilion": "#FF5A2E",
        "rule": "rgba(242,237,226,0.20)",
        "border": "rgba(242,237,226,0.28)",
        "warp": "rgba(242,237,226,0.11)",
        "rail": "rgba(242,237,226,0.30)",
        "levels": ["#243A91", "#3152F0", "#6480FF", "#B7C7FF"],
    },
    "light": {
        "bg": "#F3EEE3",
        "fg": "#111419",
        "muted": "#5C6068",
        "cobalt": "#1B35D6",
        "vermilion": "#C93410",
        "rule": "rgba(17,20,25,0.18)",
        "border": "rgba(17,20,25,0.26)",
        "warp": "rgba(17,20,25,0.11)",
        "rail": "rgba(17,20,25,0.34)",
        "levels": ["#BDC8FF", "#8097FF", "#3E5DF2", "#162DB8"],
    },
}

MONO = "'IBM Plex Mono',ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
SANS = "'Space Grotesk','Segoe UI',Arial,sans-serif"


@dataclass(frozen=True)
class Day:
    date: dt.date
    level: int
    count: int


@dataclass(frozen=True)
class Calendar:
    days: dict[dt.date, Day]
    source: str


def fetch_year(username: str, year: int, timeout: int = 45, attempts: int = 3) -> str:
    url = (
        f"https://github.com/users/{username}/contributions"
        f"?from={year}-01-01&to={year}-12-31"
    )
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "cairo-index-contribution-weave/1.0 (+https://github.com/youssef50505)",
            "Accept": "text/html,application/xhtml+xml",
        },
    )
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                charset = resp.headers.get_content_charset() or "utf-8"
                return resp.read().decode(charset, "replace")
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            last_error = exc
            if attempt < attempts:
                time.sleep(2 * attempt)
    assert last_error is not None
    raise last_error


def parse_calendar_html(page: str) -> dict[dt.date, Day]:
    """Extract (date, level, count) from a GitHub contributions calendar page.

    Each populated day is a <td ... data-date="YYYY-MM-DD" ... data-level="N">
    followed by a <tool-tip> such as "975 contributions on December 1st." or
    "No contributions on January 4th.".
    """
    td_re = re.compile(r'<td\b([^>]*\bdata-date="(\d{4}-\d{2}-\d{2})"[^>]*)>', re.S)
    tip_re = re.compile(r"<tool-tip[^>]*>(.*?)</tool-tip>", re.S)
    days: dict[dt.date, Day] = {}
    for match in td_re.finditer(page):
        attrs, date_str = match.group(1), match.group(2)
        date = dt.date.fromisoformat(date_str)
        level_match = re.search(r'data-level="(\d)"', attrs)
        level = int(level_match.group(1)) if level_match else 0
        # The calendar is a weekday-row table; each day cell is followed by its
        # own <tool-tip>. Look only a short way ahead so a cell can never borrow
        # the next cell's tooltip.
        tail = page[match.end(): match.end() + 1500]
        tip_match = tip_re.search(tail)
        tip_text = ""
        if tip_match and tip_match.start() < 400:
            tip_text = html.unescape(re.sub(r"<[^>]+>", " ", tip_match.group(1))).strip()
        count_match = re.match(r"([\d,]+)\s+contributions?\b", tip_text, re.I)
        count = int(count_match.group(1).replace(",", "")) if count_match else 0
        if count > 0:
            level = max(1, min(4, level or 1))
        else:
            level = 0
        days[date] = Day(date=date, level=level, count=count)
    return days


def fetch_window(username: str, end: dt.date) -> Calendar:
    start = end - dt.timedelta(days=364)
    days: dict[dt.date, Day] = {}
    for year in sorted({start.year, end.year}):
        days.update(parse_calendar_html(fetch_year(username, year)))
    missing = [start + dt.timedelta(days=i) for i in range(365) if start + dt.timedelta(days=i) not in days]
    if missing:
        raise RuntimeError(
            f"GitHub calendar did not return {len(missing)} day(s) in the window, "
            f"first missing: {missing[0].isoformat()}"
        )
    return Calendar(days=days, source=f"https://github.com/users/{username}/contributions")


def sunday_on_or_before(day: dt.date) -> dt.date:
    return day - dt.timedelta(days=(day.weekday() + 1) % 7)


def saturday_on_or_after(day: dt.date) -> dt.date:
    return day + dt.timedelta(days=(6 - ((day.weekday() + 1) % 7)) % 7)


def sunday_index(day: dt.date) -> int:
    """Sunday = 0 ... Saturday = 6 (the column layout GitHub uses)."""
    return (day.weekday() + 1) % 7


def esc(text: str) -> str:
    return html.escape(text, quote=True)


def fmt_date(day: dt.date) -> str:
    return f"{day.day} {MONTHS[day.month - 1]} {day.year}"


def fmt_num(n: int) -> str:
    return f"{n:,}"


def text(x: float, y: float, value: str, *, size: float, fill: str, weight: int = 400,
         spacing: float = 0.0, anchor: str = "start", family: str = MONO) -> str:
    attrs = [
        f'x="{x:g}"',
        f'y="{y:g}"',
        f'font-family="{family}"',
        f'font-size="{size:g}"',
        f'font-weight="{weight}"',
        f'fill="{fill}"',
        f'text-anchor="{anchor}"',
    ]
    if spacing:
        attrs.append(f'letter-spacing="{spacing:g}"')
    return f"<text {' '.join(attrs)}>{esc(value)}</text>"


def render_svg(window: list[Day], start: dt.date, end: dt.date, theme: str) -> str:
    p = PALETTES[theme]
    total = sum(d.count for d in window)
    active = [d for d in window if d.count > 0]
    active_days = len(active)
    peak = max(window, key=lambda d: (d.count, d.date)) if window else None
    peak_count = peak.count if peak else 0
    peak_label = f"{peak.date.day:02d} {MONTHS[peak.date.month - 1]} {peak.date.year}" if peak and peak.count else "—"

    grid_start = sunday_on_or_before(start)
    grid_end = saturday_on_or_after(end)
    weeks = (grid_end - grid_start).days // 7 + 1
    week_of = lambda d: (d - grid_start).days // 7

    title = (
        f"Contribution weave, {fmt_date(start)} to {fmt_date(end)}: "
        f"{fmt_num(total)} contributions across {active_days} active days; "
        f"busiest day {fmt_date(peak.date)} with {fmt_num(peak_count)} contributions."
        if peak and peak.count
        else f"Contribution weave, {fmt_date(start)} to {fmt_date(end)}."
    )

    out: list[str] = []
    add = out.append
    add(
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {WIDTH} {HEIGHT}" '
        f'width="{WIDTH}" height="{HEIGHT}" role="img" aria-labelledby="weave-title weave-desc">'
    )
    add(f'  <title id="weave-title">{esc(title)}</title>')
    add(
        '  <desc id="weave-desc">'
        + esc(
            "Each of the 53 vertical threads is one week of GitHub's public contribution calendar. "
            "Each rounded block marks a day with contributions; four colour steps encode GitHub's "
            "own contribution level. Quiet stretches are shown as bare threads. The weave "
            "draws itself once when the plate loads; without animation the finished weave is shown."
        )
        + "</desc>"
    )
    add(f'  <rect width="{WIDTH}" height="{HEIGHT}" fill="{p["bg"]}"/>')
    add(
        f'  <rect x="0.75" y="0.75" width="{WIDTH - 1.5:g}" height="{HEIGHT - 1.5:g}" '
        f'fill="none" stroke="{p["border"]}" stroke-width="1.5"/>'
    )

    # Masthead line.
    add(f'  <rect x="44" y="32" width="9" height="9" fill="{p["vermilion"]}"/>')
    add(text(64, 46, "03 / CONTRIBUTION WEAVE", size=17, fill=p["cobalt"], weight=500, spacing=2.4))
    range_label = f"PUBLIC GITHUB CALENDAR  ·  {fmt_date(start).upper()} — {fmt_date(end).upper()}"
    add(text(RIGHT_EDGE, 45, range_label, size=13, fill=p["muted"], spacing=1.2, anchor="end"))
    add(f'  <line x1="44" y1="64" x2="{RIGHT_EDGE}" y2="64" stroke="{p["rule"]}" stroke-width="1"/>')

    # Month labels, anchored at the week that contains the first visible day of the month.
    cursor = dt.date(start.year, start.month, 1)
    if cursor < start:
        cursor = start
    while cursor <= end:
        wk = week_of(cursor)
        x = PLOT_X + wk * PITCH
        add(text(x, 90, MONTHS[cursor.month - 1], size=13, fill=p["muted"], spacing=1.3))
        add(
            f'  <line x1="{x:g}" y1="97" x2="{x:g}" y2="104" '
            f'stroke="{p["rail"]}" stroke-width="1"/>'
        )
        if cursor.month == 12:
            cursor = dt.date(cursor.year + 1, 1, 1)
        else:
            cursor = dt.date(cursor.year, cursor.month + 1, 1)

    # Weekday markers.
    for row, label in ((1, "MON"), (3, "WED"), (5, "FRI")):
        cy = ROWS_TOP + row * PITCH + CELL / 2
        add(text(74, cy + 4, label, size=11.5, fill=p["muted"], spacing=1.0, anchor="end"))

    # Loom rails.
    plot_right = PLOT_X + (weeks - 1) * PITCH + CELL
    add(
        f'  <g fill="none" stroke="{p["rail"]}" stroke-width="1">'
        f'<line x1="{PLOT_X:g}" y1="{PLOT_TOP + 4:g}" x2="{plot_right:g}" y2="{PLOT_TOP + 4:g}"/>'
        f'<line x1="{PLOT_X:g}" y1="248" x2="{plot_right:g}" y2="248"/>'
        f"</g>"
    )

    # Warp threads: one vertical hairline per week, plus faint weft guides per weekday.
    warps: list[str] = []
    for wk in range(weeks):
        x = PLOT_X + wk * PITCH + CELL / 2
        warps.append(f'<line x1="{x:g}" y1="{PLOT_TOP + 4:g}" x2="{x:g}" y2="248"/>')
    for row in range(7):
        y = ROWS_TOP + row * PITCH + CELL / 2
        warps.append(f'<line x1="{PLOT_X:g}" y1="{y:g}" x2="{plot_right:g}" y2="{y:g}" opacity="0.42"/>')
    add(f'  <g stroke="{p["warp"]}" stroke-width="1">' + "".join(warps) + "</g>")

    # Active days: one block per day, sitting on its week's warp thread.
    cells: list[str] = []
    for day in active:
        wk = week_of(day.date)
        row = sunday_index(day.date)
        x = PLOT_X + wk * PITCH
        y = ROWS_TOP + row * PITCH
        colour = p["levels"][max(1, min(4, day.level)) - 1]
        cells.append(
            f'<rect x="{x:g}" y="{y:g}" width="{CELL:g}" height="{CELL:g}" rx="2.6" '
            f'fill="{colour}"><title>{esc(fmt_date(day.date))}: {fmt_num(day.count)}</title></rect>'
        )
    # The weave draws itself once on load, left to right. The reveal rect's default width is
    # the full plate, so a renderer that does not run SMIL shows the finished weave, never a
    # blank one; the animation only adds the reveal.
    add(
        '  <defs><clipPath id="weave-reveal">'
        f'<rect x="0" y="0" width="{WIDTH}" height="{HEIGHT}">'
        f'<animate attributeName="width" from="0" to="{WIDTH}" dur="2.4s" begin="0.2s" '
        'fill="freeze" calcMode="spline" keyTimes="0;1" keySplines="0.22 0 0.16 1"/>'
        "</rect></clipPath></defs>"
    )
    add('  <g clip-path="url(#weave-reveal)">' + "".join(cells) + "</g>")

    # Right-hand data panel.
    add(
        f'  <line x1="{PANEL_X:g}" y1="84" x2="{PANEL_X:g}" y2="300" '
        f'stroke="{p["rule"]}" stroke-width="1"/>'
    )
    add(text(RIGHT_X, 100, "PUBLIC CALENDAR · LAST 365 DAYS", size=11, fill=p["muted"], spacing=1.15))
    add(text(RIGHT_X, 158, fmt_num(total), size=54, fill=p["fg"], weight=500, spacing=-0.5, family=MONO))
    add(text(RIGHT_X, 181, "TOTAL CONTRIBUTIONS", size=11.5, fill=p["muted"], spacing=1.15))
    add(f'  <line x1="{RIGHT_X:g}" y1="198" x2="{RIGHT_EDGE}" y2="198" stroke="{p["rule"]}" stroke-width="1"/>')
    add(text(RIGHT_X, 230, str(active_days), size=26, fill=p["fg"], weight=500, family=MONO))
    add(text(RIGHT_X + 62, 229, "ACTIVE DAYS", size=11.5, fill=p["muted"], spacing=1.05))
    add(text(RIGHT_X, 258, fmt_num(peak_count), size=26, fill=p["fg"], weight=500, family=MONO))
    add(text(RIGHT_X + 62, 257, f"PEAK · {peak_label}", size=11.5, fill=p["muted"], spacing=0.55))

    # Legend.
    add(text(RIGHT_X, 300, "LESS", size=10.5, fill=p["muted"], spacing=1.1))
    legend_x = RIGHT_X + 42
    for idx, colour in enumerate(p["levels"]):
        add(f'  <rect x="{legend_x + idx * 15:g}" y="290" width="10" height="10" rx="2.2" fill="{colour}"/>')
    add(text(legend_x + 4 * 15 + 4, 300, "MORE", size=10.5, fill=p["muted"], spacing=1.1))

    # Footer note under the plot.
    note = "ONE THREAD = ONE WEEK  ·  ONE BLOCK = ONE ACTIVE DAY  ·  BRIGHTNESS = GITHUB LEVEL"
    add(text(44, 294, note, size=11.5, fill=p["muted"], spacing=1.15))
    add("</svg>")
    return "\n".join(out) + "\n"


def build(username: str, end: dt.date, out_dir: Path) -> None:
    start = end - dt.timedelta(days=364)
    calendar = fetch_window(username, end)
    window = [calendar.days[start + dt.timedelta(days=i)] for i in range(365)]
    out_dir.mkdir(parents=True, exist_ok=True)
    for theme in ("dark", "light"):
        svg = render_svg(window, start, end, theme)
        dest = out_dir / f"contributions-{theme}.svg"
        dest.write_text(svg, encoding="utf-8", newline="\n")
        print(f"wrote {dest} ({len(svg):,} bytes)")
    total = sum(d.count for d in window)
    active = sum(1 for d in window if d.count > 0)
    peak = max(window, key=lambda d: d.count)
    print(
        f"range {start.isoformat()}..{end.isoformat()}  total={fmt_num(total)}  "
        f"active={active}  peak={peak.count} on {peak.date.isoformat()}"
    )


def main(argv: Iterable[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--user", default=USER)
    parser.add_argument("--end", help="last day of the window (UTC, YYYY-MM-DD); defaults to today")
    parser.add_argument("--out-dir", default=str(OUT_DIR))
    args = parser.parse_args(list(argv) if argv is not None else None)
    if args.end:
        end = dt.date.fromisoformat(args.end)
    else:
        end = dt.datetime.now(dt.timezone.utc).date()
    try:
        build(args.user, end, Path(args.out_dir))
    except (urllib.error.URLError, TimeoutError, RuntimeError, OSError) as exc:
        print(f"error: could not build contribution weave: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
