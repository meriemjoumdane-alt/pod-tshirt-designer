"""Two sample designs, exported for TeePublic and Amazon Merch on Demand.

    python3 lib.py --install-fonts
    python3 example.py out/
    python3 qc.py out/
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib import badge, statement, export, mug, sparkle, g

DARK = dict(ink="#FFF4E8", hot="#E85D75", warm="#F4B942", cool="#3FA7A0", dark="#1F5C57", deep="#0F2E2B")
LIGHT = dict(ink="#173F3B", hot="#D64561", warm="#C4870E", cool="#BFE3DF", dark="#173F3B", deep="#173F3B")

def padel_racket(P):
    o = (f'<g transform="rotate(-25 50 50)"><path d="M50 2 C76 2 84 22 84 40 C84 58 70 70 56 72 L54 92 L46 92 L44 72 '
         f'C30 70 16 58 16 40 C16 22 24 2 50 2Z" fill="{P["hot"]}"/><rect x="44" y="70" width="12" height="26" rx="4" fill="{P["warm"]}"/>')
    for r in range(5):
        for k in range(5):
            x, y = 32 + k * 9, 16 + r * 9
            if (x - 50) ** 2 + (y - 36) ** 2 < 0.75 * 900:
                o += f'<circle cx="{x}" cy="{y}" r="2.6" fill="{P["deep"]}"/>'
    return o + '</g>' + f'<circle cx="82" cy="78" r="12" fill="{P["warm"]}"/>'

def design_badge(P):
    d = dict(arc_top="PADEL CLUB", arc_bot="PLAY THE WALLS", main="Bandeja|BEFORE|Brunch", icon_size=180)
    return badge(d, P, padel_racket(P))

def design_statement(P):
    d = dict(top="Currently In My", main="OFFLINE|ERA", sub="PUZZLES BOOKS JOURNALING")
    return statement(d, P, mug(P))

if __name__ == "__main__":
    out = sys.argv[1] if len(sys.argv) > 1 else "out"
    os.makedirs(out, exist_ok=True)
    for name, fn, P in [("padel-badge-dark", design_badge, DARK), ("offline-era-light", design_statement, LIGHT)]:
        for platform in ("teepublic",):
            path = os.path.join(out, f"{name}-{platform}.png")
            export(fn(P), path, platform)
            print("wrote", path)
