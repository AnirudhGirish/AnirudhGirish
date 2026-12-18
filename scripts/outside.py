#!/usr/bin/env python3
"""'Outside the terminal': four interests with small line icons, then a playful closing line.
Tiny motion: the shuttle floats, the pot steams, the chart line redraws. All still for reduced motion.

Writes assets/outside-light.svg and assets/outside-dark.svg.
"""

from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

INTERESTS = [
    ("shuttle", "Badminton", "smashes · rallies · footwork"),
    ("pot", "Cooking", "recipes · experiments · flavours"),
    ("design", "Design", "interiors · construction · product"),
    ("chart", "Markets", "sales · marketing · stocks"),
]
CLOSING = [
    [("Got a problem that crosses hardware and software? That’s my favourite kind.", False)],
    [("Bring it broken, and I’ll find out ", False),
     ("which layer", True), (".", False)],
]

THEMES = {
    "light": dict(ink="#1f2328", muted="#59636e", accent="#e4572e"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", accent="#ff7a45"),
}
SANS = "Inter,'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
W = 1200
COL = 300
PAD_BOTTOM = 35.3       # tuned so the gap to the footer is 40px


def icon(kind: str, c) -> str:
    s = f'fill="none" stroke="{c["ink"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    a = f'fill="none" stroke="{c["accent"]}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"'
    if kind == "shuttle":
        return (f'<g class="float"><path d="M5 4 L11 19 M23 4 L17 19 M14 3 V18 M5 4 Q14 8 23 4 M8 12 Q14 15 20 12" {s}/>'
                f'<circle cx="14" cy="22" r="4" fill="{c["accent"]}"/></g>')
    if kind == "pot":
        return (f'<path d="M5 14 H23 V22 a3 3 0 0 1 -3 3 H8 a3 3 0 0 1 -3 -3 Z M2 14 H5 M23 14 H26" {s}/>'
                + "".join(f'<path d="M{x} 10 q-2 -2.5 0 -5 q2 -2.5 0 -5" {a} class="steam" style="animation-delay:{i * .5:g}s"/>'
                          for i, x in enumerate((10, 14, 18))))
    if kind == "design":
        return (f'<path d="M4 25 V4 L25 25 Z M9 20 V15 L14 20 Z" {s}/>'
                f'<path d="M20 3 L26 9 L15 20 L10 21 L11 16 Z" {a}/>')
    return (f'<path d="M3 3 V25 H26" {s}/>'
            f'<path d="M7 19 L12 13 L16 16 L24 7 M19 7 H24 V12" {a} pathLength="1" class="draw"/>')


def svg(theme: str) -> str:
    c = THEMES[theme]
    items = []
    for i, (kind, label, sub) in enumerate(INTERESTS):
        x = i * COL
        items.append(f'<g transform="translate({x} 6)">{icon(kind, c)}</g>'
                     f'<text x="{x + 42}" y="27" font-family="{SANS}" font-size="20" font-weight="600" fill="{c["ink"]}">{escape(label)}</text>'
                     + (f'<text x="{x + 42}" y="52" font-family="{SANS}" font-size="15" fill="{c["muted"]}">{escape(sub)}</text>' if sub else ""))
    lines = []
    for n, parts in enumerate(CLOSING):
        bold = ' font-weight="700"'
        spans = "".join(f'<tspan fill="{c["accent"] if hot else c["ink"]}"{bold if hot else ""}>{escape(t)}</tspan>'
                        for t, hot in parts)
        lines.append(f'<text x="0" y="{112 + n * 36}" font-family="{SANS}" font-size="24" font-weight="500">{spans}</text>')
    content = 112 + (len(CLOSING) - 1) * 36 + 7
    h = content + PAD_BOTTOM
    label = "Outside the terminal: " + ", ".join(l + (f" ({s})" if s else "") for _, l, s in INTERESTS) + ". " + \
            " ".join("".join(t for t, _ in parts) for parts in CLOSING)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(label)}">
<title>{escape(label)}</title>
<style>
  .float{{animation:float 2.8s ease-in-out infinite}}
  @keyframes float{{0%,100%{{transform:translateY(0)}}50%{{transform:translateY(-3px)}}}}
  .steam{{animation:steam 2.4s ease-in-out infinite;opacity:.2}}
  @keyframes steam{{0%,100%{{opacity:.15}}50%{{opacity:.9}}}}
  .draw{{stroke-dasharray:1;animation:draw 4s ease-in-out infinite}}
  @keyframes draw{{0%{{stroke-dashoffset:1}}35%,85%{{stroke-dashoffset:0}}100%{{stroke-dashoffset:-1}}}}
  @media (prefers-reduced-motion:reduce){{.float,.steam,.draw{{animation:none;opacity:1;stroke-dashoffset:0}}}}
</style>
{"".join(items)}
{"".join(lines)}
</svg>
"""


if __name__ == "__main__":
    for t in THEMES:
        (ASSETS / f"outside-{t}.svg").write_text(svg(t))
        print(f"wrote assets/outside-{t}.svg")
