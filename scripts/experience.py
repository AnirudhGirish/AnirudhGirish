#!/usr/bin/env python3
"""'Experience': a compact timeline. A rail with a dot per entry; period on the left,
role and organisation in bold on the right, one line of what it was under that.

Writes assets/experience-light.svg and assets/experience-dark.svg.
"""

import textwrap
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

ENTRIES = [
    ("2024 – present", "Independent software & hardware engineer", "Freelance",
     "Building web, mobile, AI, embedded firmware and electronics hardware for clients, from first sketch to deployment."),
    ("2024", "Project Engineer", "Kraftig Solutions",
     "Designed and deployed safety hardware for Indian Railways: a brake-pressure system that controls, indicates "
     "and alarms, on 20+ locomotives, from design and sourcing to approvals and field deployment."),
]

THEMES = {
    "light": dict(ink="#1f2328", muted="#59636e", rule="#d1d9e0", accent="#e4572e", page="#ffffff"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", rule="#3d444d", accent="#ff7a45", page="#0d1117"),
}
SANS = "Inter,'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,monospace"
W = 1200
RAIL_X, TEXT_X = 190, 222
PAD_BOTTOM = 22.6


def svg(theme: str) -> str:
    c = THEMES[theme]
    parts, y = [], 22
    tops = []
    for period, role, org, what in ENTRIES:
        lines = textwrap.wrap(what, 110)
        tops.append(y)
        parts.append(f'<text x="0" y="{y + 6}" font-family="{MONO}" font-size="15" fill="{c["muted"]}">{escape(period)}</text>'
                     f'<text x="{TEXT_X}" y="{y + 6}" font-family="{SANS}" font-size="21" font-weight="700" fill="{c["ink"]}">{escape(role)}'
                     f'<tspan font-weight="400" fill="{c["muted"]}">  ·  {escape(org)}</tspan></text>'
                     + "".join(f'<text x="{TEXT_X}" y="{y + 36 + i * 25}" font-family="{SANS}" font-size="17" fill="{c["muted"]}">{escape(l)}</text>'
                               for i, l in enumerate(lines)))
        y += 36 + len(lines) * 25 + 26
    content = y - 26 - 25 + 8
    h = content + PAD_BOTTOM
    rail = f'<line x1="{RAIL_X}" y1="{tops[0]}" x2="{RAIL_X}" y2="{tops[-1]}" stroke="{c["rule"]}" stroke-width="2"/>'
    dots = "".join(f'<circle cx="{RAIL_X}" cy="{t}" r="6" fill="{c["page"]}" stroke="{c["accent"] if i == 0 else c["muted"]}" stroke-width="2.2"/>'
                   + (f'<circle cx="{RAIL_X}" cy="{t}" r="2.6" fill="{c["accent"]}"/>' if i == 0 else "")
                   for i, t in enumerate(tops))
    label = " ".join(f"{p}: {r}, {o}. {w}" for p, r, o, w in ENTRIES)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(label)}">'
            f'<title>{escape(label)}</title>{rail}{dots}{"".join(parts)}</svg>\n')


if __name__ == "__main__":
    for t in THEMES:
        (ASSETS / f"experience-{t}.svg").write_text(svg(t))
        print(f"wrote assets/experience-{t}.svg")
