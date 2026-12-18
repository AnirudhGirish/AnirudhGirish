#!/usr/bin/env python3
"""Research card for the profile README. The whole card is wrapped in a link to the paper.

Left: an NB-IoT resource grid where critical traffic (accent) takes slots first and normal
traffic (grey) fills in after. Right: title, one-liner, venue, call to action.
The only motion is the slots filling in, in allocation order, once.

Writes assets/research-light.svg and assets/research-dark.svg.
"""

from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

TITLE = "Priority-Based Resource Allocation in Narrowband IoT Networks"
SUMMARY = ["A scheme that gives critical IoT traffic first claim on scarce NB-IoT",
           "network resources, adapting as network conditions change."]
VENUE = "Springer Nature · Lecture Notes in Networks and Systems · 2025"
CTA = "Read on Springer →"

THEMES = {
    "light": dict(ink="#1f2328", muted="#59636e", rule="#d1d9e0", card="#f6f8fa", fill="#ffffff", accent="#e4572e"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", rule="#3d444d", card="#151b23", fill="#0d1117", accent="#ff7a45"),
}
SANS = "Inter,'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
W, H = 1200, 226.7
PAD_BOTTOM = 12.7          # tuned so the gap under the card matches the other section gaps
CARD_H = H - PAD_BOTTOM


def svg(theme: str) -> str:
    c = THEMES[theme]

    # --- illustration: an NB-IoT resource grid in the 272-wide panel on the left.
    # Critical traffic (accent) is allocated first, normal traffic (grey) after, the rest is free.
    pattern = ["CCNN..", "CNN...", "CCCNN.", "CN....", "CCNNN."]
    cell, gap = 22, 6
    gw = len(pattern[0]) * cell + (len(pattern[0]) - 1) * gap
    gx, gy = (272 - gw) / 2, 30
    order = sorted(((col, row) for row, line in enumerate(pattern) for col, ch in enumerate(line) if ch != "."),
                   key=lambda p: (pattern[p[1]][p[0]] != "C", p[0], p[1]))
    rank = {p: k for k, p in enumerate(order)}
    cells = []
    for row, line in enumerate(pattern):
        for col, ch in enumerate(line):
            x, y = gx + col * (cell + gap), gy + row * (cell + gap)
            if ch == ".":
                cells.append(f'<rect x="{x:.1f}" y="{y}" width="{cell}" height="{cell}" rx="5" fill="none" stroke="{c["rule"]}" stroke-width="1.3"/>')
            else:
                col_fill = c["accent"] if ch == "C" else c["muted"]
                op = "1" if ch == "C" else ".45"
                cells.append(f'<rect x="{x:.1f}" y="{y}" width="{cell}" height="{cell}" rx="5" fill="{col_fill}" fill-opacity="{op}" '
                             f'class="slot" style="animation-delay:{.3 + rank[(col, row)] * .06:.2f}s"/>')
    ly = gy + len(pattern) * (cell + gap) + 8
    legend = (f'<rect x="{gx:.1f}" y="{ly}" width="11" height="11" rx="2.5" fill="{c["accent"]}"/>'
              f'<text x="{gx + 17:.1f}" y="{ly + 10}" font-family="{SANS}" font-size="13" fill="{c["muted"]}">critical</text>'
              f'<rect x="{gx + 82:.1f}" y="{ly}" width="11" height="11" rx="2.5" fill="{c["muted"]}" fill-opacity=".45"/>'
              f'<text x="{gx + 99:.1f}" y="{ly + 10}" font-family="{SANS}" font-size="13" fill="{c["muted"]}">normal</text>')
    art = "".join(cells) + legend

    # --- text
    x0 = 300
    text = (f'<text x="{x0}" y="52" font-family="{SANS}" font-size="14" fill="{c["muted"]}">{escape(VENUE)}</text>'
            f'<text x="{x0}" y="90" font-family="{SANS}" font-size="24" font-weight="700" letter-spacing="-.3" fill="{c["ink"]}">{escape(TITLE)}</text>'
            + "".join(f'<text x="{x0}" y="{126 + i * 26}" font-family="{SANS}" font-size="18" fill="{c["muted"]}">{escape(line)}</text>'
                      for i, line in enumerate(SUMMARY))
            + f'<text x="{x0}" y="{CARD_H - 22}" font-family="{SANS}" font-size="16" font-weight="600" fill="{c["accent"]}">{escape(CTA)}</text>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(TITLE)}. {escape(' '.join(SUMMARY))} {escape(VENUE)}.">
<style>
  .slot{{animation:slot .5s ease-out both}}
  @keyframes slot{{from{{opacity:0}}to{{opacity:1}}}}
  @media (prefers-reduced-motion:reduce){{.slot{{animation:none}}}}
</style>
<rect x=".75" y=".75" width="{W - 1.5}" height="{CARD_H - 1.5}" rx="12" fill="{c["card"]}" stroke="{c["rule"]}" stroke-width="1.5"/>
<line x1="272" y1="24" x2="272" y2="{CARD_H - 24}" stroke="{c["rule"]}"/>
{art}
{text}
</svg>
"""


if __name__ == "__main__":
    for t in THEMES:
        (ASSETS / f"research-{t}.svg").write_text(svg(t))
        print(f"wrote assets/research-{t}.svg")
