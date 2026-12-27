# -*- coding: utf-8 -*-
"""Render the last year of GitHub contributions as a 3D skyline.

Writes assets/skyline-{light,dark}.svg, shown in the README.
Standard library only. update_readme.py calls this daily, and pushing a change to
this file starts the same workflow, so a new look is rendered with real data.
"""

import json
import subprocess
from datetime import date
from pathlib import Path

from dashboard import ASSETS, FONT, THEMES, WIDTH, esc

HEIGHT = 400
ORIGIN = (74, 92)     # screen position of the first week's back corner
WEEK = (14.2, 3.7)    # screen step per week
DAY = (-7.2, 5.4)     # screen step per weekday
FILL = 0.8            # bar footprint, the rest is the gap
MAX_H = 105
MIN_H = 4             # shortest bar for a day with any activity

# One hue, quiet to busy; the busy end is the one that stands out on the surface.
RAMPS = {
    "light": ["#a5cdf7", "#6fb0f2", "#3f91e8", "#1f6fcb", "#0b4a94"],
    "dark": ["#123f73", "#1b5ea9", "#2f81db", "#62a8f5", "#b0d5ff"],
}
EMPTY = {"light": "#eaeef2", "dark": "#1b222b"}

QUERY = """query($login:String!){user(login:$login){contributionsCollection{
contributionCalendar{totalContributions weeks{contributionDays{
date weekday contributionCount}}}}}}"""


def fetch(login: str) -> dict | None:
    """The contribution calendar shown on the profile, or None if unreachable."""
    result = subprocess.run(
        ["gh", "api", "graphql", "-f", f"query={QUERY}", "-f", f"login={login}"],
        capture_output=True, text=True, timeout=120,
    )
    if result.returncode != 0:
        print(f"  Contribution calendar unavailable: {result.stderr.strip()}")
        return None
    try:
        cal = json.loads(result.stdout)["data"]["user"][
            "contributionsCollection"]["contributionCalendar"]
    except (KeyError, TypeError, ValueError):
        return None
    return cal if cal["totalContributions"] else None


def _shade(color: str, factor: float) -> str:
    return "#" + "".join(
        f"{int(int(color[i:i + 2], 16) * factor):02x}" for i in (1, 3, 5)
    )


def _level(count: int, peak: int) -> float:
    """0..1 on a square-root scale, so one huge day does not flatten the rest."""
    return (count / peak) ** 0.5


def render(cal: dict, theme: str) -> str:
    c, ramp = THEMES[theme], RAMPS[theme]
    weeks = cal["weeks"]
    days = [d for w in weeks for d in w["contributionDays"]]
    best = max(days, key=lambda d: d["contributionCount"])
    peak = best["contributionCount"]
    active = sum(d["contributionCount"] > 0 for d in days)

    def at(week, day, up=0.0):
        return (ORIGIN[0] + week * WEEK[0] + day * DAY[0],
                ORIGIN[1] + 40 + week * WEEK[1] + day * DAY[1] - up)

    def poly(points, fill):
        path = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
        return f'<polygon points="{path}" fill="{fill}"/>'

    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{WIDTH}" height="{HEIGHT}"'
        f' viewBox="0 0 {WIDTH} {HEIGHT}" role="img"'
        f' aria-label="{cal["totalContributions"]:,} contributions in the last year">',
        f"<style>text{{font-family:{FONT}}}"
        "@keyframes drop{from{opacity:0;transform:translateY(-46px)}}"
        ".w{animation:drop .6s cubic-bezier(.2,.8,.3,1) backwards}"
        "@media(prefers-reduced-motion:reduce){.w{animation:none}}</style>",
        f'<rect x="0.5" y="0.5" width="{WIDTH - 1}" height="{HEIGHT - 1}" rx="10"'
        f' fill="{c["bg"]}" stroke="{c["border"]}"/>',
        f'<text x="20" y="30" font-size="15" font-weight="600"'
        f' fill="{c["text"]}">A year of building</text>',
        f'<text x="20" y="48" font-size="11" fill="{c["muted"]}">'
        "one bar per day · height on a square-root scale</text>",
    ]

    last_month, last_label = None, -9
    for wi, week in enumerate(weeks):
        out.append(f'<g class="w" style="animation-delay:{wi * 0.03:.2f}s">')
        for d in week["contributionDays"]:
            n, y = d["contributionCount"], d["weekday"]
            a, b = wi + FILL, y + FILL
            if not n:
                out.append(poly([at(wi, y), at(a, y), at(a, b), at(wi, b)], EMPTY[theme]))
                continue
            lv = _level(n, peak)
            h = max(MIN_H, lv * MAX_H)
            color = ramp[min(4, int(lv * 5))]
            out.append(poly([at(wi, b, h), at(a, b, h), at(a, b), at(wi, b)],
                            _shade(color, 0.78)))
            out.append(poly([at(a, y, h), at(a, b, h), at(a, b), at(a, y)],
                            _shade(color, 0.58)))
            out.append(poly([at(wi, y, h), at(a, y, h), at(a, b, h), at(wi, b, h)], color))
        out.append("</g>")
        first = date.fromisoformat(week["contributionDays"][0]["date"])
        if first.month != last_month:
            if last_month is not None and wi - last_label >= 3 and wi < len(weeks) - 1:
                x, y = at(wi, 7)
                out.append(f'<text x="{x:.1f}" y="{y + 14:.1f}" font-size="11"'
                           f' fill="{c["muted"]}">{first:%b}</text>')
                last_label = wi
            last_month = first.month

    best_day = date.fromisoformat(best["date"])
    stats = [
        (f'{cal["totalContributions"]:,}', "contributions"),
        (str(active), "active days"),
        (str(peak), f"busiest day, {best_day:%b} {best_day.day}"),
    ]
    for i, (value, label) in enumerate(stats):
        x = 20 + i * 128
        out.append(f'<text x="{x}" y="{HEIGHT - 36}" font-size="25" font-weight="700"'
                   f' fill="{c["accent"]}">{esc(value)}</text>')
        out.append(f'<text x="{x}" y="{HEIGHT - 18}" font-size="12"'
                   f' fill="{c["muted"]}">{esc(label)}</text>')
    out.append("</svg>")
    return "\n".join(out) + "\n"


def write(login: str) -> list[Path]:
    """Refresh the skyline files. Old files stay when the calendar is unreachable."""
    cal = fetch(login)
    if cal is None:
        return []
    written = []
    for theme in THEMES:
        path = ASSETS / f"skyline-{theme}.svg"
        path.write_text(render(cal, theme), encoding="utf-8")
        written.append(path)
    return written


if __name__ == "__main__":
    for p in write("yasumorishima"):
        print(f"Wrote {p.name}")
