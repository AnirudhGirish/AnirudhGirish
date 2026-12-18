#!/usr/bin/env python3
"""'What I work across': four quiet columns, a small mark, a title and short items.

Writes assets/areas-light.svg and assets/areas-dark.svg.
"""

from html import escape
from pathlib import Path

from logos import CLAUDE, GEMINI, OPENAI

ASSETS = Path(__file__).resolve().parent.parent / "assets"

AREAS = [
    ("Hardware", "chip", ["Circuit design", "PCB design", "Modules & sensors", "FPGA / Verilog", "Firmware & bridges",
                          "Hardware communication", "Signal-level communication"]),
    ("Software", "code", ["Web apps", "Mobile apps", "Desktop software", "CLI & TUI", "Backend & databases",
                          "System design", "Computer networks"]),
    ("AI", "ai", []),
]

THEMES = {
    "light": dict(ink="#1f2328", muted="#59636e", rule="#d1d9e0", accent="#e4572e"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", rule="#3d444d", accent="#ff7a45"),
}
SANS = "Inter,'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
W, COL, ROW = 1200, 400, 24


def mark(kind: str, x: float, y: float, c: dict) -> str:
    a = c["accent"]
    if kind == "chip":
        pins = "".join(f'<rect x="{x + 6 + k * 6}" y="{y - 3}" width="2" height="3"/><rect x="{x + 6 + k * 6}" y="{y + 20}" width="2" height="3"/>'
                       f'<rect x="{x - 3}" y="{y + 6 + k * 6}" width="3" height="2"/><rect x="{x + 20}" y="{y + 6 + k * 6}" width="3" height="2"/>'
                       for k in range(2))
        return (f'<g fill="{a}">{pins}</g><rect x="{x}" y="{y}" width="20" height="20" rx="3" fill="none" stroke="{a}" stroke-width="1.6"/>'
                f'<rect x="{x + 6}" y="{y + 6}" width="8" height="8" rx="1" fill="{a}"/>')
    if kind == "code":
        return (f'<path d="M{x + 7} {y + 4} L{x + 1} {y + 10} L{x + 7} {y + 16} M{x + 15} {y + 4} L{x + 21} {y + 10} L{x + 15} {y + 16} '
                f'M{x + 12.5} {y + 2} L{x + 9.5} {y + 18}" fill="none" stroke="{a}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>')
    if kind == "net":
        pts = [(x + 3, y + 10), (x + 11, y + 2), (x + 11, y + 18), (x + 19, y + 10)]
        lines = "".join(f'<line x1="{pts[i][0]}" y1="{pts[i][1]}" x2="{pts[j][0]}" y2="{pts[j][1]}"/>' for i, j in [(0, 1), (0, 2), (1, 3), (2, 3), (1, 2)])
        dots = "".join(f'<circle cx="{px}" cy="{py}" r="2.8"/>' for px, py in pts)
        return f'<g stroke="{a}" stroke-width="1.4">{lines}</g><g fill="{a}">{dots}</g>'
    # ai: the three marks, as in the header
    return "".join(f'<path d="{d}" fill="{col}" transform="translate({x + i * 28} {y}) scale(.8333)"/>'
                   for i, (d, col) in enumerate([(GEMINI, "#8E75B2"), (CLAUDE, "#D97757"), (OPENAI, c["ink"])]))


def svg(theme: str) -> str:
    c = THEMES[theme]
    tallest = max(len(items) for _, _, items in AREAS)
    content = 62 + (tallest - 1) * ROW + 6
    h = content + 13          # empty space under the strip, so the gap to the next section matches the others
    cols = []
    for i, (title, kind, items) in enumerate(AREAS):
        x = i * COL + (0 if i == 0 else 28)
        if i:
            cols.append(f'<line x1="{i * COL}" y1="4" x2="{i * COL}" y2="{content}" stroke="{c["rule"]}"/>')
        cols.append(mark(kind, x + 2, 6, c))
        tx = x + (0 if kind == "ai" else 34)
        if kind != "ai":
            cols.append(f'<text x="{tx}" y="22" font-family="{SANS}" font-size="19" font-weight="700" fill="{c["ink"]}">{title}</text>')
        else:
            cols.append(f'<text x="{x + 90}" y="22" font-family="{SANS}" font-size="19" font-weight="700" fill="{c["ink"]}">{title}</text>')
        for j, item in enumerate(items):
            cols.append(f'<text x="{x + 2}" y="{62 + j * ROW}" font-family="{SANS}" font-size="16" fill="{c["muted"]}">{escape(item)}</text>')
    plain = "; ".join(f"{t}: {', '.join(items)}" if items else t for t, _, items in AREAS)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{h}" viewBox="0 0 {W} {h}" role="img" aria-label="{escape(plain)}">'
            f'<title>{escape(plain)}</title>{"".join(cols)}</svg>\n')


if __name__ == "__main__":
    for t in THEMES:
        (ASSETS / f"areas-{t}.svg").write_text(svg(t))
        print(f"wrote assets/areas-{t}.svg")
