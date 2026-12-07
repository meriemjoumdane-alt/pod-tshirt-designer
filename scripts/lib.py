"""POD t-shirt design engine: SVG helpers on a 1000 x 1100 canvas, exported to print-ready PNG.

Requirements: Python 3.9+, Pillow, and `rsvg-convert` (librsvg) on PATH.
    python3 lib.py --install-fonts     # download open-licence Google Fonts into ~/.fonts
"""
import math, os, subprocess, sys, urllib.request
from PIL import ImageFont, Image

FD = os.path.expanduser("~/.fonts/")
GF = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FONT_FILES = {
    "Alfa Slab One": ("alfaslabone/AlfaSlabOne-Regular.ttf", "AlfaSlabOne-Regular.ttf"),
    "Bebas Neue": ("bebasneue/BebasNeue-Regular.ttf", "BebasNeue-Regular.ttf"),
    "Lobster": ("lobster/Lobster-Regular.ttf", "Lobster-Regular.ttf"),
    "Shrikhand": ("shrikhand/Shrikhand-Regular.ttf", "Shrikhand-Regular.ttf"),
    "Pacifico": ("pacifico/Pacifico-Regular.ttf", "Pacifico-Regular.ttf"),
    "Courier Prime": ("courierprime/CourierPrime-Bold.ttf", "CourierPrime-Bold.ttf"),
    "Caveat Brush": ("caveatbrush/CaveatBrush-Regular.ttf", "CaveatBrush-Regular.ttf"),
    "Lora": ("lora/Lora%5Bwght%5D.ttf", "Lora[wght].ttf"),
    "Rye": ("rye/Rye-Regular.ttf", "Rye-Regular.ttf"),
}
FONTS = {k: FD + v[1] for k, v in FONT_FILES.items()}

# Canvas and export sizes. Art is drawn on 1000 x 1100.
PLATFORMS = {
    "teepublic": dict(w=5000, h=5500, viewbox="0 0 1000 1100"),
}

def install_fonts():
    os.makedirs(FD, exist_ok=True)
    for name, (src, dst) in FONT_FILES.items():
        path = FD + dst
        if not os.path.exists(path):
            urllib.request.urlretrieve(GF + src, path)
            print("installed", name)
    subprocess.run(["fc-cache", "-f"], check=False)

_cache = {}
def font(name, size):
    k = (name, size)
    if k not in _cache:
        _cache[k] = ImageFont.truetype(FONTS[name], size)
    return _cache[k]

def width(t, f, s):
    return font(f, s).getlength(t)

def fit(t, f, maxw, maxs, ls=0):
    """Largest size (<= maxs) at which text t fits maxw, letter-spacing included."""
    w = width(t, f, 100) + ls * len(t)
    return min(maxs, int(100 * maxw / max(w, 1)))

def esc(t):
    return t.replace("&", "&amp;").replace("<", "&lt;")

def text(t, x, y, f, size, fill, stroke=None, sw=0, shadow=None, sh=0, anchor="middle", ls=0, rot=None):
    tr = f' transform="rotate({rot} {x} {y})"' if rot is not None else ""
    lsp = f' letter-spacing="{ls}"' if ls else ""
    base = f'font-family="{f}" font-size="{size}" text-anchor="{anchor}"{lsp}{tr}'
    o = ""
    if shadow:
        o += f'<text x="{x + sh}" y="{y + sh}" {base} fill="{shadow}" stroke="{shadow}" stroke-width="{sw}" stroke-linejoin="round">{esc(t)}</text>'
    if stroke:
        o += f'<text x="{x}" y="{y}" {base} fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" paint-order="stroke">{esc(t)}</text>'
    else:
        o += f'<text x="{x}" y="{y}" {base} fill="{fill}">{esc(t)}</text>'
    return o

def ftext(t, x, y, f, maxw, maxs, ls=0, **kw):
    """Text sized to fit maxw. Returns (svg, size)."""
    s = fit(t, f, maxw, maxs, ls)
    return text(t, x, y, f, s, ls=ls, **kw), s

def stack(lines, f, maxw, maxs, y, gap, fills, x=500, **kw):
    """Multi-line text; each line advances by the NEXT line's size so nothing overlaps. Returns (svg, last_baseline)."""
    sizes = [fit(l, f, maxw, maxs) for l in lines]
    o = ""
    for i, l in enumerate(lines):
        if i:
            y += sizes[i] * 0.8 + gap
        o += text(l, x, y, f, sizes[i], fill=fills[i % len(fills)], **kw)
    return o, y

def arc_text(t, cx, cy, r, f, size, fill, top=True, spacing=0):
    fo = font(f, size)
    ws = [fo.getlength(c) + spacing for c in t]
    total = sum(ws) - spacing
    asc = fo.getbbox("H")[3] - fo.getbbox("H")[1]
    o = ""; s = 0
    for c, w in zip(t, ws):
        mid = s + (w - spacing) / 2 - total / 2
        if top:
            rr = r - asc / 2; th = -math.pi / 2 + mid / rr; rot = math.degrees(th) + 90
        else:
            rr = r + asc / 2; th = math.pi / 2 - mid / rr; rot = math.degrees(th) - 90
        x = cx + rr * math.cos(th); y = cy + rr * math.sin(th)
        if c != " ":
            o += f'<text x="{x:.1f}" y="{y:.1f}" font-family="{f}" font-size="{size}" text-anchor="middle" fill="{fill}" transform="rotate({rot:.2f} {x:.1f} {y:.1f})">{esc(c)}</text>'
        s += w
    return o

def g(inner, x, y, s, rot=0):
    """Place a 100 x 100 icon centred at (x, y) with size s."""
    k = s / 100
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({k}) translate(-50 -50)">{inner}</g>'

# ---- icons (100 x 100) ----
def star(c):
    pts = []
    for i in range(10):
        r = 48 if i % 2 == 0 else 20; a = -math.pi / 2 + i * math.pi / 5
        pts.append(f"{50 + r * math.cos(a):.1f},{52 + r * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{c}" stroke="{c}" stroke-width="4" stroke-linejoin="round"/>'

def heart(c):
    return f'<path d="M50 88 C20 66 6 50 6 32 C6 17 18 8 30 8 C40 8 47 14 50 22 C53 14 60 8 70 8 C82 8 94 17 94 32 C94 50 80 66 50 88Z" fill="{c}"/>'

def sparkle(c):
    return f'<path d="M50 0 Q56 44 100 50 Q56 56 50 100 Q44 56 0 50 Q44 44 50 0Z" fill="{c}"/>'

def snowflake(c):
    o = ""
    for i in range(6):
        o += (f'<g transform="rotate({i * 60} 50 50)"><line x1="50" y1="50" x2="50" y2="6" stroke="{c}" stroke-width="7" stroke-linecap="round"/>'
              f'<polyline points="38,18 50,28 62,18" fill="none" stroke="{c}" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return o + f'<circle cx="50" cy="50" r="8" fill="{c}"/>'

def mug(P):
    return (f'<path d="M14 36 L72 36 L68 84 Q67 94 56 94 L30 94 Q19 94 18 84Z" fill="{P["ink"]}"/>'
            f'<path d="M72 46 Q92 46 90 62 Q88 76 69 76" fill="none" stroke="{P["ink"]}" stroke-width="8"/>'
            f'<rect x="20" y="52" width="46" height="10" fill="{P["hot"]}"/>'
            + "".join(f'<path d="M{x} 28 C{x - 8} 20 {x + 8} 14 {x} 4" fill="none" stroke="{P["warm"]}" stroke-width="5" stroke-linecap="round"/>' for x in (30, 44, 58)))

# ---- layouts ----
def badge(d, P, icon_svg):
    """Vintage round badge. d: arc_top, arc_bot, main ('small|BIG|small'), optional icon_size."""
    cx, cy = 500, 560
    o = f'<circle cx="{cx}" cy="{cy}" r="440" fill="none" stroke="{P["ink"]}" stroke-width="16"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="335" fill="none" stroke="{P["warm"]}" stroke-width="8"/>'
    o += arc_text(d["arc_top"], cx, cy, 388, "Bebas Neue", 92, P["ink"], top=True, spacing=6)
    o += arc_text(d["arc_bot"], cx, cy, 388, "Bebas Neue", 92, P["warm"], top=False, spacing=6)
    o += g(sparkle(P["hot"]), cx - 388, cy, 56) + g(sparkle(P["hot"]), cx + 388, cy, 56)
    o += g(icon_svg, cx, 345, d.get("icon_size", 170))
    l = d["main"].split("|")
    o += ftext(l[0], cx, 525, "Lobster", 520, 92, fill=P["warm"], stroke=P["deep"], sw=6)[0]
    o += ftext(l[1], cx, 650, "Alfa Slab One", 560, 130, fill=P["ink"], shadow=P["hot"], sh=8)[0]
    o += ftext(l[2], cx, 760, "Lobster", 520, 92, fill=P["warm"], stroke=P["deep"], sw=6)[0]
    return o

def statement(d, P, icon_svg=None):
    """Stacked statement: icon, script setup line, heavy lines, spaced sub line."""
    o = g(icon_svg, 500, 220, 300) if icon_svg else ""
    o += ftext(d["top"], 500, 480, "Lobster", 760, 130, fill=P["hot"], stroke=P["deep"], sw=8, rot=-3)[0]
    t, y = stack(d["main"].split("|"), "Alfa Slab One", 880, 160, 660, 30, [P["ink"]], shadow=P["cool"], sh=10)
    o += t
    if d.get("sub"):
        o += ftext(d["sub"], 500, y + 110, "Bebas Neue", 620, 84, ls=8, fill=P["warm"])[0]
    return o

def export(svg_body, out_png, platform="teepublic", svg_path=None):
    """Render SVG body (1000 x 1100 canvas) to a transparent 300 DPI PNG at the platform's size."""
    spec = PLATFORMS[platform]
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{spec["viewbox"]}" '
           f'width="{spec["w"]}" height="{spec["h"]}">{svg_body}</svg>')
    svg_path = svg_path or os.path.splitext(out_png)[0] + ".svg"
    with open(svg_path, "w") as fh:
        fh.write(svg)
    subprocess.run(["rsvg-convert", "-w", str(spec["w"]), "-h", str(spec["h"]), "-o", out_png, svg_path], check=True)
    Image.open(out_png).convert("RGBA").save(out_png, dpi=(300, 300), optimize=True)
    return out_png

if __name__ == "__main__":
    if "--install-fonts" in sys.argv:
        install_fonts()
    else:
        print(__doc__)
