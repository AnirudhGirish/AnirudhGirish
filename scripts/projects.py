#!/usr/bin/env python3
"""'Things I've built': one card per project, shown three across and each wrapped in a link.

A project whose content isn't ready yet is drawn as a placeholder (local preview only).
Writes assets/project-<key>-light.svg and assets/project-<key>-dark.svg.
"""

import textwrap
from html import escape
from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

PROJECTS = [
    dict(key="vaidyadesk", title="VaidyaDesk", angle="Software + AI", ready=True,
         text="Open-source clinic management: patients, live queue, prescriptions, GST billing and stock, "
              "with an optional AI assistant.",
         tags="Next.js · TypeScript · Supabase · Gemini", badge="Open source",
         url="https://github.com/AnirudhGirish/Vaidyadesk"),
    dict(key="shrike", title="shrike-tui", angle="Firmware + bridge", ready=True,
         text="Verilog to FPGA without leaving the terminal: simulate, see schematics, build and flash "
              "Vicharak Shrike boards from one CLI and TUI.",
         tags="Go · Bubble Tea · Yosys · iverilog", badge="Open source",
         url="https://github.com/AnirudhGirish/shrike-tui"),
    dict(key="nas", title="Latchkey", angle="Hardware + embedded", ready=True,
         text="Tamper-aware encrypted NAS: an isolated ESP32 holds the disk key, watches the enclosure and "
              "controls power to a Raspberry Pi server.",
         tags="ESP32 · C++ · Raspberry Pi · LUKS2", badge="Open source",
         url="https://github.com/AnirudhGirish/latchkey"),
]

THEMES = {
    "light": dict(ink="#1f2328", muted="#59636e", rule="#d1d9e0", card="#f6f8fa", fill="#ffffff", accent="#e4572e", wave="#1a7f37"),
    "dark": dict(ink="#f0f6fc", muted="#9198a1", rule="#3d444d", card="#151b23", fill="#0d1117", accent="#ff7a45", wave="#3fb950"),
}
SANS = "Inter,'Segoe UI',system-ui,-apple-system,Helvetica,Arial,sans-serif"
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,monospace"
W, H = 360, 383.7
PAD_BOTTOM = 11.7
CARD_H = H - PAD_BOTTOM


def art_shrike(c) -> str:
    """A terminal running a simulation, feeding an FPGA."""
    wave = "M44 78 " + " ".join(f"H{x + 10} V{66 if k % 2 == 0 else 78}" for k, x in enumerate(range(44, 170, 12)))
    return (f'<rect x="24" y="24" width="190" height="92" rx="7" fill="{c["fill"]}" stroke="{c["ink"]}" stroke-width="1.4"/>'
            f'<line x1="24" y1="40" x2="214" y2="40" stroke="{c["rule"]}"/>'
            + "".join(f'<circle cx="{35 + i * 10}" cy="32" r="2.6" fill="{c["rule"]}"/>' for i in range(3))
            + f'<text x="36" y="58" font-family="{MONO}" font-size="11" fill="{c["ink"]}"><tspan fill="{c["accent"]}">$</tspan> shrike sim</text>'
            f'<path d="{wave}" fill="none" stroke="{c["wave"]}" stroke-width="1.6"/>'
            f'<text x="36" y="104" font-family="{MONO}" font-size="11" fill="{c["muted"]}">clk · led[0]</text>'
            # arrow to the FPGA
            f'<path d="M222 70 H268 M262 64 L268 70 L262 76" fill="none" stroke="{c["accent"]}" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/>'
            # FPGA package
            + "".join(f'<rect x="{290 + k * 13}" y="34" width="3" height="8" fill="{c["muted"]}"/><rect x="{290 + k * 13}" y="98" width="3" height="8" fill="{c["muted"]}"/>'
                      f'<rect x="276" y="{48 + k * 13}" width="8" height="3" fill="{c["muted"]}"/><rect x="352" y="{48 + k * 13}" width="8" height="3" fill="{c["muted"]}"/>'
                      for k in range(5))
            + f'<rect x="284" y="42" width="68" height="56" rx="5" fill="{c["fill"]}" stroke="{c["ink"]}" stroke-width="1.4"/>'
            f'<text x="318" y="75" text-anchor="middle" font-family="{MONO}" font-size="12" font-weight="700" fill="{c["ink"]}">FPGA</text>')


def art_vaidyadesk(c) -> str:
    """A clinic queue window (medical cross in the title bar) and a prescription that doubles as a GST bill."""
    rows = ""
    for i, (tok, w, now) in enumerate((("#12", 92, True), ("#13", 70, False), ("#14", 80, False))):
        y = 50 + i * 21
        col = c["accent"] if now else c["muted"]
        pill_fill = col if now else "none"
        rows += (f'<rect x="36" y="{y}" width="34" height="15" rx="7.5" fill="{pill_fill}" stroke="{col}" stroke-width="1.3"/>'
                 f'<text x="53" y="{y + 11}" text-anchor="middle" font-family="{MONO}" font-size="9.5" font-weight="700" fill="{c["fill"] if now else c["muted"]}">{tok}</text>'
                 f'<rect x="80" y="{y + 5}" width="{w}" height="5" rx="2.5" fill="{c["rule"]}"/>'
                 + (f'<text x="{80 + w + 8}" y="{y + 11}" font-family="{MONO}" font-size="9.5" fill="{c["accent"]}">now</text>' if now else ""))
    window = (f'<rect x="24" y="24" width="190" height="92" rx="7" fill="{c["fill"]}" stroke="{c["ink"]}" stroke-width="1.4"/>'
              f'<line x1="24" y1="40" x2="214" y2="40" stroke="{c["rule"]}"/>'
              f'<path d="M33 28 h5 v4 h4 v5 h-4 v4 h-5 v-4 h-4 v-5 h4 Z" fill="{c["accent"]}" transform="translate(3 -2.5)"/>'
              f'<text x="52" y="35" font-family="{MONO}" font-size="9.5" fill="{c["muted"]}">queue</text>' + rows)
    paper = (f'<path d="M262 22 H350 V112 l-7.3 6 l-7.3 -6 l-7.3 6 l-7.3 -6 l-7.3 6 l-7.3 -6 l-7.3 6 l-7.3 -6 l-7.3 6 l-7.3 -6 l-7.3 6 l-7.4 -6 Z" '
             f'fill="{c["fill"]}" stroke="{c["ink"]}" stroke-width="1.4" stroke-linejoin="round"/>'
             f'<text x="272" y="50" font-family="Georgia,\'Times New Roman\',serif" font-size="24" font-weight="700" fill="{c["ink"]}">℞</text>'
             + "".join(f'<rect x="274" y="{60 + k * 10}" width="{w}" height="4" rx="2" fill="{c["rule"]}"/>' for k, w in enumerate((60, 46)))
             + f'<text x="274" y="99" font-family="{MONO}" font-size="9" fill="{c["muted"]}">GST ₹</text>'
             f'<rect x="308" y="93" width="30" height="6" rx="3" fill="{c["accent"]}"/>')
    spark = f'<path d="M238 34 q0 10 10 10 q-10 0 -10 10 q0 -10 -10 -10 q10 0 10 -10 Z" fill="{c["accent"]}"/>'
    return window + paper + spark


def art_nas(c) -> str:
    """An ESP32 guard holding the key, a padlocked link, and the Pi server with its encrypted disk."""
    s_ = f'stroke="{c["ink"]}" stroke-width="1.4"'
    pins = "".join(f'<rect x="{48 + k * 9}" y="44" width="3" height="6" fill="{c["muted"]}"/><rect x="{48 + k * 9}" y="84" width="3" height="6" fill="{c["muted"]}"/>' for k, _ in enumerate(range(5)))
    guard = (f'<rect x="24" y="28" width="104" height="84" rx="7" fill="{c["fill"]}" {s_}/>'
             f'<path d="M104 34 h10 v6 h-6 v6 h6 v6 h-10" fill="none" stroke="{c["muted"]}" stroke-width="1.3"/>'
             + pins +
             f'<rect x="42" y="50" width="48" height="34" rx="3" fill="{c["fill"]}" {s_}/>'
             f'<text x="66" y="71" text-anchor="middle" font-family="{MONO}" font-size="10" font-weight="700" fill="{c["ink"]}">ESP32</text>'
             f'<circle cx="104" cy="96" r="4.5" fill="none" stroke="{c["accent"]}" stroke-width="1.8"/>'
             f'<path d="M108.5 96 H120 M116 96 v4 M120 96 v4" stroke="{c["accent"]}" stroke-width="1.8" stroke-linecap="round"/>'
             f'<text x="34" y="106" font-family="{MONO}" font-size="9" fill="{c["muted"]}">guard</text>')
    link = (f'<line x1="132" y1="70" x2="222" y2="70" stroke="{c["accent"]}" stroke-width="1.6" stroke-dasharray="4 4"/>'
            f'<rect x="164" y="64" width="26" height="20" rx="4" fill="{c["accent"]}"/>'
            f'<path d="M170 64 v-5 a7 7 0 0 1 14 0 v5" fill="none" stroke="{c["accent"]}" stroke-width="2.2"/>'
            f'<circle cx="177" cy="73" r="2.4" fill="{c["fill"]}"/>')
    server = (f'<rect x="226" y="28" width="126" height="84" rx="7" fill="{c["fill"]}" {s_}/>'
              + "".join(f'<rect x="238" y="{40 + k * 18}" width="60" height="12" rx="3" fill="none" stroke="{c["muted"]}" stroke-width="1.2"/>'
                        f'<circle cx="290" cy="{46 + k * 18}" r="2" fill="{c["accent"] if k == 0 else c["muted"]}"/>' for k in range(2))
              + f'<text x="238" y="104" font-family="{MONO}" font-size="9" fill="{c["muted"]}">Pi · NAS</text>'
              f'<ellipse cx="326" cy="46" rx="14" ry="5" fill="{c["fill"]}" {s_}/>'
              f'<path d="M312 46 v30 a14 5 0 0 0 28 0 v-30" fill="{c["fill"]}" {s_}/>'
              f'<ellipse cx="326" cy="46" rx="14" ry="5" fill="none" {s_}/>'
              f'<text x="326" y="68" text-anchor="middle" font-family="{MONO}" font-size="8" font-weight="700" fill="{c["accent"]}">LUKS</text>')
    return guard + link + server


STYLE = ""   # project cards are static

ART = {"shrike": art_shrike, "vaidyadesk": art_vaidyadesk, "nas": art_nas}


def svg(p: dict, theme: str) -> str:
    c = THEMES[theme]
    frame = (f'<rect x=".75" y=".75" width="{W - 1.5}" height="{CARD_H - 1.5}" rx="12" fill="{c["card"]}" stroke="{c["rule"]}" stroke-width="1.5"'
             + ('' if p["ready"] else ' stroke-dasharray="6 6"') + '/>')
    head = (f'<text x="24" y="160" font-family="{SANS}" font-size="14" font-weight="600" fill="{c["accent"]}">{escape(p["angle"])}</text>'
            f'<text x="24" y="192" font-family="{SANS}" font-size="26" font-weight="700" letter-spacing="-.3" fill="{c["ink"]}">{escape(p["title"])}</text>')
    if not p["ready"]:
        body = (f'<text x="{W / 2}" y="80" text-anchor="middle" font-family="{SANS}" font-size="15" fill="{c["muted"]}">details coming soon</text>' + head)
        label = f'{p["title"]}: details coming soon.'
    else:
        lines = textwrap.wrap(p["text"], 36)
        body = (f'<g transform="translate(6 0) scale(.9)">{ART[p["key"]](c)}</g>' + head
                + "".join(f'<text x="24" y="{226 + i * 23}" font-family="{SANS}" font-size="17" fill="{c["muted"]}">{escape(l)}</text>'
                          for i, l in enumerate(lines))
                + f'<text x="24" y="{CARD_H - (44 if p.get("badge") else 20)}" font-family="{MONO}" font-size="13" fill="{c["muted"]}">{escape(p["tags"])}</text>'
                + (f'<text x="24" y="{CARD_H - 20}" font-family="{SANS}" font-size="13" font-weight="600" fill="{c["accent"]}">{escape(p["badge"])}</text>' if p.get("badge") else ""))
        label = f'{p["title"]} ({p["angle"]}). {p["text"]} {p["tags"]}.'
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" role="img" aria-label="{escape(label)}">'
            f'<title>{escape(label)}</title>{STYLE}{frame}{body}</svg>\n')


if __name__ == "__main__":
    for p in PROJECTS:
        for t in THEMES:
            (ASSETS / f"project-{p['key']}-{t}.svg").write_text(svg(p, t))
    print("wrote", len(PROJECTS) * len(THEMES), "project cards")
