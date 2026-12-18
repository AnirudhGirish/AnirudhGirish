#!/usr/bin/env python3
"""Contact pills for the profile README: an icon and the handle, one SVG per link and theme.

Writes assets/contact-<key>-light.svg and assets/contact-<key>-dark.svg.
"""

from pathlib import Path

ASSETS = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(ink="#1f2328", rule="#d1d9e0", fill="#f6f8fa", accent="#e4572e"),
    "dark": dict(ink="#f0f6fc", rule="#3d444d", fill="#151b23", accent="#ff7a45"),
}
MONO = "'JetBrains Mono','SFMono-Regular',Menlo,Consolas,monospace"
H, CHAR = 36, 8.45          # pill height; approximate width of one 14px monospace character
PAD = 9                     # empty space under the pill, so the gap below the row matches the other section gaps

ICONS = {
    # each icon is drawn in an 18x18 box at the origin
    "linkedin": lambda a: (f'<rect x="0" y="0" width="18" height="18" rx="3.5" fill="{a}"/>'
                           f'<rect x="3.6" y="7.2" width="2.6" height="7.4" fill="#fff"/>'
                           f'<circle cx="4.9" cy="4.6" r="1.6" fill="#fff"/>'
                           f'<path d="M8.4 7.2 H10.9 V8.4 C11.5 7.4 12.5 7 13.5 7 C15.4 7 15.6 8.4 15.6 10 V14.6 H13 V10.6 '
                           f'C13 9.8 12.9 9.2 12.1 9.2 C11.2 9.2 11 9.9 11 10.7 V14.6 H8.4 Z" fill="#fff"/>'),
    "email": lambda a: (f'<rect x="0.8" y="3" width="16.4" height="12" rx="2" fill="none" stroke="{a}" stroke-width="1.6"/>'
                        f'<path d="M1.5 4.2 L9 10 L16.5 4.2" fill="none" stroke="{a}" stroke-width="1.6" stroke-linejoin="round"/>'),
    "web": lambda a: (f'<circle cx="9" cy="9" r="7.8" fill="none" stroke="{a}" stroke-width="1.6"/>'
                      f'<ellipse cx="9" cy="9" rx="3.4" ry="7.8" fill="none" stroke="{a}" stroke-width="1.4"/>'
                      f'<path d="M1.4 9 H16.6 M2.6 5 H15.4 M2.6 13 H15.4" stroke="{a}" stroke-width="1.3"/>'),
    "x": lambda a: (f'<path d="M1.5 1.5 H6.2 L16.5 16.5 H11.8 Z" fill="none" stroke="{a}" stroke-width="1.5" stroke-linejoin="round"/>'
                    f'<path d="M16 1.5 L10.4 7.9 M7.6 10.4 L2 16.5" stroke="{a}" stroke-width="1.7" stroke-linecap="round"/>'),
}

LINKS = [  # key, icon, text shown, accessible name
    ("web", "web", "anirudhgirish.com", "Website"),
    ("linkedin", "linkedin", "in/anirudhgirish08", "LinkedIn"),
    ("email", "email", "anirudhgirish08@gmail.com", "Email"),
    ("x", "x", "@AnirudhGirish08", "X"),
]


def pill(icon: str, text: str, name: str, theme: str) -> str:
    c = THEMES[theme]
    w = round(14 + 18 + 10 + len(text) * CHAR + 16)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{H + PAD}" viewBox="0 0 {w} {H + PAD}" role="img" aria-label="{name}: {text}">'
            f'<title>{name}: {text}</title>'
            f'<rect x=".75" y=".75" width="{w - 1.5}" height="{H - 1.5}" rx="{H / 2 - 1}" fill="{c["fill"]}" stroke="{c["rule"]}" stroke-width="1.5"/>'
            f'<g transform="translate(14 9)">{ICONS[icon](c["accent"])}</g>'
            f'<text x="42" y="23" font-family="{MONO}" font-size="14" fill="{c["ink"]}">{text}</text></svg>\n')


if __name__ == "__main__":
    ASSETS.mkdir(exist_ok=True)
    for key, icon, text, name in LINKS:
        for t in THEMES:
            (ASSETS / f"contact-{key}-{t}.svg").write_text(pill(icon, text, name, t))
    print("wrote", len(LINKS) * len(THEMES), "contact pills")
