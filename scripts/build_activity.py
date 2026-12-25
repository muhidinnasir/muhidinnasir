"""Draw the activity panel from the public GitHub contribution calendar.

    GITHUB_TOKEN=... python scripts/build_activity.py --user muhidinnasir --out build

Uses the last 26 weeks. The route passes through the busiest day of each week,
so its shape comes from the data. Pass --data to draw from a saved response.
"""

from __future__ import annotations

import argparse
import json
import os
import urllib.request
from datetime import date
from pathlib import Path

from svgkit import THEMES, Theme, document, rect, smooth, text, width

WEEKS = 26
W, H = 840, 292
QUERY = """query($login: String!) { user(login: $login) {
  contributionsCollection { contributionCalendar {
    weeks { contributionDays { date contributionCount weekday } } } } } }"""

RAMP = {
    "light": ("#e9e6de", "#f3c9b8", "#e79a7d", "#d6663f", "#c43c17"),
    "dark": ("#1b1d22", "#4a2418", "#8a3a20", "#cf5530", "#ff6a3d"),
}


def fetch(login: str) -> dict:
    request = urllib.request.Request(
        "https://api.github.com/graphql",
        data=json.dumps({"query": QUERY, "variables": {"login": login}}).encode(),
        headers={
            "Authorization": f"Bearer {os.environ['GITHUB_TOKEN']}",
            "Content-Type": "application/json",
            "User-Agent": "profile-activity",
        },
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return json.load(response)


def level(count: int) -> int:
    return sum(count >= floor for floor in (1, 4, 10, 20))


def draw(theme: Theme, weeks: list[list[dict]]) -> str:
    days = [d for week in weeks for d in week]
    total = sum(d["contributionCount"] for d in days)
    active = sum(d["contributionCount"] > 0 for d in days)
    ramp = RAMP[theme.name]
    left, top, step, size = 32, 96, 29.95, 24
    row = 21.5
    seconds = 13

    cells, months, stops, last_month = "", "", [], None
    for i, week in enumerate(weeks):
        x = left + i * step
        month = date.fromisoformat(week[0]["date"]).strftime("%b")
        if month != last_month and i < len(weeks) - 1:
            months += text(month, x, top - 10, 12.5, theme.subtle)
            last_month = month
        delay = seconds * i / len(weeks)
        cells += f'<g class="week" style="animation-delay:{delay:.2f}s">'
        for d in week:
            cells += rect(x, top + d["weekday"] * row, size, 16, 4, ramp[level(d["contributionCount"])])
        cells += "</g>"
        busiest = max(week, key=lambda d: d["contributionCount"])
        weekday = busiest["weekday"] if busiest["contributionCount"] else 3
        stops.append((x + size / 2, top + weekday * row + 8))

    path = smooth(stops)
    heading = f"{total} contributions"
    body = (
        rect(0.5, 0.5, W - 1, H - 1, 18, theme.bg, theme.line)
        + text(heading, 32, 48, 25, theme.fg, "title", tracking=-0.3)
        + text(f"on {active} days in the last six months",
               32 + width(heading, 25, "title", -0.3) + 10, 48, 15, theme.muted)
        + months + cells
        + f'<path d="{path}" stroke="{theme.fg}" stroke-opacity=".55" stroke-width="2" stroke-dasharray="1 6" stroke-linecap="round"/>'
        + f'<g class="moving"><circle r="11" fill="{theme.fg}" fill-opacity=".18"/><circle r="5.500" fill="{theme.fg}"/>'
        f'<animateMotion dur="{seconds}s" repeatCount="indefinite" path="{path}"/></g>'
        + text("The route links each week's busiest day.", 32, H - 21, 12.5, theme.subtle)
    )
    x = W - 32 - 5 * 20 - 36
    body += text("Fewer", x - 10, H - 21, 12.5, theme.subtle, anchor="end")
    body = body + "".join(rect(x + i * 20, H - 32, 16, 13, 3.5, c) for i, c in enumerate(ramp))
    body += text("More", W - 32, H - 21, 12.5, theme.subtle, anchor="end")
    css = (f".week{{animation:pass {seconds}s linear infinite}}"
           "@keyframes pass{0%{opacity:.45}4%,100%{opacity:1}}")
    title = f"{total} public contributions on {active} days in the last six months"
    return document(W, H, title, body, css)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--user", default="muhidinnasir")
    parser.add_argument("--out", type=Path, default=Path("build"))
    parser.add_argument("--data", type=Path)
    args = parser.parse_args()

    payload = json.loads(args.data.read_text()) if args.data else fetch(args.user)
    if payload.get("errors") or not (payload.get("data") or {}).get("user"):
        raise SystemExit(f"GitHub returned no data for {args.user}: {payload.get('errors')}")
    calendar = payload["data"]["user"]["contributionsCollection"]["contributionCalendar"]
    weeks = [w["contributionDays"] for w in calendar["weeks"]][-WEEKS:]
    for week in weeks:
        for d in week:
            d["weekday"] = date.fromisoformat(d["date"]).isoweekday() % 7
    args.out.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (args.out / f"activity-{theme.name}.svg").write_text(draw(theme, weeks), encoding="utf-8")


if __name__ == "__main__":
    main()
