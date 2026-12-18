#!/usr/bin/env python3
"""Closing quote for the profile README, set large with an accent bar. Static.

Writes assets/quote-light.svg and assets/quote-dark.svg.
"""

from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

LINE1 = "If it runs, I want to know why."
LINE2 = ("If it doesn’t, I want to know ", "which layer broke", ".")   # middle part in the accent colour
QUOTE = LINE1 + " " + "".join(LINE2)

THEMES = {
    "light": dict(ink="#1f2328", accent="#e4572e"),
    "dark": dict(ink="#f0f6fc", accent="#ff7a45"),
}
SANS = "Inter,'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
W, H = 1200, 112.8   # bottom padding keeps the gap to the next heading at 40px
BAR_TOP = 4


def svg(theme: str) -> str:
    c = THEMES[theme]
    a, b, end = LINE2
    font = f'font-family="{SANS}" font-size="34" font-weight="600" letter-spacing="-.5"'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{QUOTE}">'
            f'<title>{QUOTE}</title>'
            f'<rect x="0" y="{BAR_TOP}" width="5" height="{H - BAR_TOP * 2}" rx="2.5" fill="{c["accent"]}"/>'
            f'<text x="28" y="42" {font} fill="{c["ink"]}">{LINE1}</text>'
            f'<text x="28" y="88" {font} fill="{c["ink"]}">{a}<tspan fill="{c["accent"]}">{b}</tspan>{end}</text></svg>\n')


if __name__ == "__main__":
    for t in THEMES:
        (ASSETS / f"quote-{t}.svg").write_text(svg(t))
        print(f"wrote assets/quote-{t}.svg")
