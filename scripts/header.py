#!/usr/bin/env python3
"""Header for the profile README.

Name and line on the left. On the right, three boxes in a row: hardware, software, AI (with the
Gemini, Claude and ChatGPT marks). The animation cycles through how the work actually combines:
each on its own, each pair, and all three. Boxes outside the current scene fade back; links
between boxes in the scene come alive. A live link is the network (moving data) carrying the
security (a locked packet). Hardware and AI connect with an arc over the software box.

Writes assets/header-light.svg and assets/header-dark.svg (transparent, for GitHub's themes).
"""

from pathlib import Path

from logos import CLAUDE, GEMINI, OPENAI

ASSETS = Path(__file__).resolve().parent.parent / "assets"

NAME = "Anirudh Girish"
LINE1 = "Building and solving problems across"
# Second line as (text, box) pieces; a word tied to a box lights up with it.
LINE2 = [("hardware", "H"), (", ", None), ("software", "S"), (" and ", None), ("AI", "A"), (".", None)]

SCENES = ["H", "S", "HS", "SA", "HA", "HSA"]
CAPTION = {"H": "hardware", "S": "software", "HS": "hardware + software",
           "SA": "software + AI", "HA": "hardware + AI", "HSA": "hardware + software + AI"}
SCENE = 2.2
CYCLE = SCENE * len(SCENES)

THEMES = {
    "light": dict(ink="#1f2328", muted="#59636e", rule="#d1d9e0", fill="#ffffff", accent="#e4572e", page="#ffffff"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", rule="#3d444d", fill="#151b23", accent="#ff7a45", page="#0d1117"),
}
BRAND = {"gemini": "#8E75B2", "claude": "#D97757"}   # ChatGPT's mark uses the theme ink
SANS = "Inter,'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,monospace"
W, H = 1200, 284
BW, BH, TOP = 172, 124, 96                   # box size and top edge
X = {"H": 572, "S": 797, "A": 1022}          # box left edges
MID = TOP + BH / 2


def cx(k: str) -> float:
    return X[k] + BW / 2


LINKS = {
    "HS": f"M{X['H'] + BW} {MID} H{X['S']}",
    "SA": f"M{X['S'] + BW} {MID} H{X['A']}",
    "HA": f"M{cx('H')} {TOP} C{cx('H')} {TOP - 74} {cx('A')} {TOP - 74} {cx('A')} {TOP}",
}


def frames(active, on, off, prop, name):
    """Keyframes holding `on` in active scenes and `off` otherwise, with short fades between."""
    n, fade, stops = len(active), 0.6, []
    for k, a in enumerate(active):
        s, e = k / n * 100, (k + 1) / n * 100
        stops.append(f"{s + fade:.2f}%,{e - fade:.2f}%{{{prop}:{on if a else off}}}")
    first = on if active[0] else off
    return f"@keyframes {name}{{0%,100%{{{prop}:{first}}}{''.join(stops)}}}"


def svg(theme: str) -> str:
    c = THEMES[theme]
    css = []

    def anim(name):
        return f"animation:{name} {CYCLE:g}s infinite"

    def lit(k):
        return [k in s for s in SCENES]

    box_attrs = f'fill="{c["fill"]}" stroke="{c["ink"]}" stroke-width="1.5"'

    # ---------- links
    links = []
    for key, d in LINKS.items():
        css.append(frames([key[0] in s and key[1] in s for s in SCENES], "1", "0", "opacity", f"e{key}"))
        links.append(
            f'<path d="{d}" fill="none" stroke="{c["rule"]}" stroke-width="1.5" stroke-dasharray="2 6"/>'
            f'<g style="{anim("e" + key)}">'
            f'<path d="{d}" fill="none" stroke="{c["accent"]}" stroke-width="2" class="flow"/>'
            f'<g class="pkt" style="offset-path:path(\'{d}\')">'
            f'<path d="M-4 -4 V-7 A4 4 0 0 1 4 -7 V-4" fill="none" stroke="{c["accent"]}" stroke-width="1.6"/>'
            f'<rect x="-7" y="-4" width="14" height="11" rx="2" fill="{c["accent"]}"/></g></g>')

    # ---------- boxes
    def box(k, inner):
        css.append(frames(lit(k), "1", ".3", "opacity", f"n{k}"))
        css.append(frames(lit(k), ".14", "0", "opacity", f"w{k}"))
        rect = f'x="{X[k]}" y="{TOP}" width="{BW}" height="{BH}" rx="10"'
        return (f'<rect {rect} fill="{c["page"]}"/>'
                f'<g style="{anim("n" + k)}"><rect {rect} {box_attrs}/>'
                f'<rect {rect} fill="{c["accent"]}" style="{anim("w" + k)}"/>{inner}</g>')

    def label(k, text):
        return (f'<text x="{cx(k)}" y="{TOP + BH - 18}" text-anchor="middle" font-family="{MONO}" '
                f'font-size="14" fill="{c["ink"]}">{text}</text>')

    # hardware: a chip
    hx, hy = cx("H"), TOP + 46
    pins = "".join(f'<rect x="{x:.0f}" y="{y:.0f}" width="{w}" height="{h}"/>' for k in range(3)
                   for x, y, w, h in [(hx - 14 + k * 12, hy - 31, 3, 8), (hx - 14 + k * 12, hy + 23, 3, 8),
                                      (hx - 31, hy - 14 + k * 12, 8, 3), (hx + 23, hy - 14 + k * 12, 8, 3)])
    hardware = (f'<g fill="{c["muted"]}">{pins}</g>'
                f'<rect x="{hx - 23}" y="{hy - 23}" width="46" height="46" rx="5" {box_attrs}/>'
                f'<rect x="{hx - 11}" y="{hy - 11}" width="22" height="22" rx="2" fill="none" stroke="{c["muted"]}"/>'
                f'<circle cx="{hx - 16}" cy="{hy - 16}" r="2" fill="{c["muted"]}"/>' + label("H", "hardware"))

    # software: firmware and bridges on the left, web / mobile / desktop on the right
    sx, sy = cx("S"), TOP + 46
    software = (
        f'<line x1="{sx}" y1="{TOP + 14}" x2="{sx}" y2="{TOP + 78}" stroke="{c["rule"]}" stroke-dasharray="3 3"/>'
        f'<g font-family="{MONO}" font-size="12"><text x="{sx - 70}" y="{sy - 12}" fill="{c["accent"]}">fw</text>'
        f'<text x="{sx - 50}" y="{sy - 12}" fill="{c["muted"]}">{{ }}</text></g>'
        f'<rect x="{sx - 70}" y="{sy - 3}" width="52" height="4" rx="2" fill="{c["rule"]}"/>'
        f'<rect x="{sx - 70}" y="{sy + 5}" width="36" height="4" rx="2" fill="{c["rule"]}"/>'
        f'<circle cx="{sx - 66}" cy="{sy + 22}" r="4" fill="none" stroke="{c["muted"]}" stroke-width="1.5"/>'
        f'<circle cx="{sx - 24}" cy="{sy + 22}" r="4" fill="none" stroke="{c["muted"]}" stroke-width="1.5"/>'
        f'<path d="M{sx - 61} {sy + 20} H{sx - 29} M{sx - 33} {sy + 17} L{sx - 29} {sy + 20} '
        f'M{sx - 61} {sy + 25} H{sx - 29} M{sx - 61} {sy + 25} L{sx - 57} {sy + 28}" '
        f'stroke="{c["muted"]}" stroke-width="1.3" fill="none" stroke-linecap="round"/>'
        f'<rect x="{sx + 10}" y="{sy - 26}" width="58" height="30" rx="3" fill="none" stroke="{c["muted"]}" stroke-width="1.3"/>'
        f'<line x1="{sx + 10}" y1="{sy - 19}" x2="{sx + 68}" y2="{sy - 19}" stroke="{c["muted"]}" stroke-width="1.3"/>'
        f'<rect x="{sx + 16}" y="{sy - 14}" width="20" height="6" rx="1.5" fill="{c["rule"]}"/>'
        f'<rect x="{sx + 10}" y="{sy + 9}" width="16" height="23" rx="3.5" fill="none" stroke="{c["muted"]}" stroke-width="1.3"/>'
        f'<rect x="{sx + 32}" y="{sy + 11}" width="36" height="19" rx="2.5" fill="none" stroke="{c["muted"]}" stroke-width="1.3"/>'
        f'<text x="{sx + 37}" y="{sy + 25}" font-family="{MONO}" font-size="10" fill="{c["accent"]}">$_</text>'
        + label("S", "software"))

    # AI: the word, with the marks of the assistants used
    ax = cx("A")
    marks = [(GEMINI, BRAND["gemini"]), (CLAUDE, BRAND["claude"]), (OPENAI, c["ink"])]
    logos = "".join(f'<path d="{d}" fill="{col}" transform="translate({ax - 44 + i * 34:.0f} {TOP + 76}) scale(.8333)"/>'
                    for i, (d, col) in enumerate(marks))
    ai = (f'<text x="{ax}" y="{TOP + 58}" text-anchor="middle" font-family="{SANS}" font-size="34" '
          f'font-weight="700" fill="{c["ink"]}">AI</text>' + logos)

    boxes = box("H", hardware) + box("S", software) + box("A", ai)

    captions = []
    for k, s in enumerate(SCENES):
        css.append(frames([j == k for j in range(len(SCENES))], "1", "0", "opacity", f"c{k}"))
        captions.append(f'<text x="1" y="232" font-family="{MONO}" font-size="14" fill="{c["accent"]}" '
                        f'style="{anim(f"c{k}")}">› {CAPTION[s]}</text>')

    for k in "HSA":
        css.append(frames(lit(k), c["accent"], c["ink"], "fill", f"t{k}"))
    line2 = "".join(t if k is None else f'<tspan style="{anim("t" + k)}">{t}</tspan>' for t, k in LINE2)
    plain = LINE1 + " " + "".join(t for t, _ in LINE2)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-labelledby="t d">
<title id="t">{NAME}. {plain}</title>
<desc id="d">Three boxes, hardware, software and AI (with the Gemini, Claude and ChatGPT marks), light up on their own, in pairs and all together. Live links carry moving data and a locked packet, for network and security.</desc>
<style>
  {"".join(css)}
  .flow{{stroke-dasharray:6 8;animation:flow .8s linear infinite}}
  @keyframes flow{{to{{stroke-dashoffset:-14}}}}
  .pkt{{offset-rotate:0deg;animation:pkt 1.6s linear infinite}}
  @keyframes pkt{{0%{{offset-distance:0%;opacity:0}}15%,85%{{opacity:1}}100%{{offset-distance:100%;opacity:0}}}}
  @media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<text x="-2" y="96" font-family="{SANS}" font-size="60" font-weight="700" letter-spacing="-2" fill="{c["ink"]}">{NAME}</text>
<text x="1" y="140" font-family="{SANS}" font-size="22" fill="{c["muted"]}">{LINE1}</text>
<text x="1" y="170" font-family="{SANS}" font-size="22" fill="{c["ink"]}">{line2}</text>
{"".join(captions)}
{"".join(links)}
{boxes}
</svg>
"""


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for t in THEMES:
        (ASSETS / f"header-{t}.svg").write_text(svg(t))
        print(f"wrote assets/header-{t}.svg")
