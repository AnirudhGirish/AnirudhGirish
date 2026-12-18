#!/usr/bin/env python3
"""Footer: a thin rule across the page with a short accent pulse that runs along it every few
seconds, ending in a blinking terminal cursor. No words.

Writes assets/footer-light.svg and assets/footer-dark.svg.
"""

from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(rule="#d1d9e0", accent="#e4572e"),
    "dark": dict(rule="#3d444d", accent="#ff7a45"),
}
W = 1200
TOP_PAD = 12.7            # tuned so the gap above matches the other section gaps
LINE_Y = TOP_PAD + 12
H = LINE_Y + 14
END = 1170              # where the line stops and the cursor sits
PULSE = 90              # pulse length
PERIOD = 6              # seconds per cycle; the run takes the first 45% of it


def svg(theme: str) -> str:
    c = THEMES[theme]
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" aria-hidden="true">
<style>
  .pulse{{stroke-dasharray:{PULSE} {END + PULSE * 2};animation:run {PERIOD}s cubic-bezier(.45,0,.25,1) infinite}}
  @keyframes run{{0%{{stroke-dashoffset:{PULSE};opacity:0}}6%{{opacity:1}}40%{{opacity:1}}45%,100%{{stroke-dashoffset:{-(END - PULSE)};opacity:0}}}}
  .cursor{{animation:blink 1.1s steps(1) infinite}}
  @keyframes blink{{0%,55%{{opacity:1}}56%,100%{{opacity:0}}}}
  @media (prefers-reduced-motion:reduce){{.pulse{{animation:none;opacity:0}}.cursor{{animation:none}}}}
</style>
<line x1="0" y1="{LINE_Y}" x2="{END}" y2="{LINE_Y}" stroke="{c["rule"]}" stroke-width="1.5"/>
<line x1="0" y1="{LINE_Y}" x2="{END}" y2="{LINE_Y}" stroke="{c["accent"]}" stroke-width="2.5" stroke-linecap="round" class="pulse"/>
<rect x="{END + 14}" y="{LINE_Y - 12}" width="11" height="24" rx="1.5" fill="{c["accent"]}" class="cursor"/>
</svg>
"""


if __name__ == "__main__":
    for t in THEMES:
        (ASSETS / f"footer-{t}.svg").write_text(svg(t))
        print(f"wrote assets/footer-{t}.svg")
