#!/usr/bin/env python3
"""Divider between Research and the quote: a row of dots rippling as a travelling wave,
like a signal moving along a line. The crest of the wave picks up the accent colour.

Writes assets/wave-light.svg and assets/wave-dark.svg.
"""

from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(dot="#d1d9e0", accent="#e4572e"),
    "dark": dict(dot="#3d444d", accent="#ff7a45"),
}
W = 1200
AMP = 4               # how far a dot rises, in SVG units
R = 2.2                 # dot radius
GAP = 16              # spacing between dots
PERIOD = 3.6          # seconds for one dot to rise and fall
WAVELENGTH = 40       # dots in one full wave
TOP_PAD = 21.5
BOTTOM_PAD = 40.1        # tuned so the gaps above and below match the other section gaps
H = TOP_PAD + AMP * 2 + R * 2 + BOTTOM_PAD
MID = TOP_PAD + R + AMP


def svg(theme: str) -> str:
    c = THEMES[theme]
    n = W // GAP
    dots = "".join(
        f'<circle cx="{R + i * (W - 2 * R) / (n - 1):.1f}" cy="{MID}" r="{R}" '
        f'style="animation-delay:{-(i % WAVELENGTH) / WAVELENGTH * PERIOD:.3f}s"/>'
        for i in range(n))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">
<style>
  circle{{fill:{c["dot"]};animation:wave {PERIOD}s ease-in-out infinite}}
  @keyframes wave{{0%,100%{{transform:translateY({AMP}px)}}50%{{transform:translateY(-{AMP}px);fill:{c["accent"]};fill-opacity:.45}}}}
  @media (prefers-reduced-motion:reduce){{circle{{animation:none}}}}
</style>
{dots}
</svg>
"""


if __name__ == "__main__":
    for t in THEMES:
        (ASSETS / f"wave-{t}.svg").write_text(svg(t))
        print(f"wrote assets/wave-{t}.svg")
