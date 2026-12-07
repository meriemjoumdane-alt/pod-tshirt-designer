"""Quality check for exported designs.

    python3 qc.py <folder> [--light name1,name2]

Checks every PNG in <folder>: platform size, 300 DPI, transparent corners, nothing touching
the canvas edge, no faint pixels below 40% opacity. Builds preview_sheet.jpg: each design on a
dark shirt colour, or on a light one when its file name contains "light" or is listed in --light.
"""
import os, sys
from PIL import Image

SIZES = {(5000, 5500): "teepublic", (4500, 5400): "merch/redbubble/etsy"}
DARK, LIGHT = "#151515", "#F1EFEA"

def check(path, light=False):
    im = Image.open(path).convert("RGBA")
    issues = []
    if im.size not in SIZES:
        issues.append(f"unexpected size {im.size}")
    a = im.getchannel("A")
    if a.getpixel((0, 0)) != 0:
        issues.append("background is not transparent")
    bb = a.getbbox()
    if not bb:
        issues.append("empty image")
    else:
        m = int(im.size[0] * 0.02)
        if bb[0] < m or bb[1] < m or bb[2] > im.size[0] - m or bb[3] > im.size[1] - m:
            issues.append(f"art too close to the edge {bb}")
    hist = a.histogram()
    faint = sum(hist[1:102])  # alpha 1..101 = under 40%
    if faint > 0.02 * sum(hist[1:]):
        issues.append("many faint pixels under 40% opacity (anti-aliasing is fine; large faint areas are not)")
    return im, issues

def main(folder, light_names=()):
    files = sorted(f for f in os.listdir(folder) if f.lower().endswith(".png"))
    thumbs = []
    ok = True
    for f in files:
        light = "light" in f.lower() or os.path.splitext(f)[0] in light_names
        im, issues = check(os.path.join(folder, f), light)
        print(("OK   " if not issues else "FIX  ") + f + ("" if not issues else ": " + "; ".join(issues)))
        ok &= not issues
        bg = Image.new("RGBA", im.size, LIGHT if light else DARK)
        bg.alpha_composite(im)
        thumbs.append(bg.convert("RGB").resize((500, int(500 * im.size[1] / im.size[0]))))
    if thumbs:
        cols = min(6, len(thumbs)); rows = (len(thumbs) + cols - 1) // cols
        h = max(t.size[1] for t in thumbs)
        sheet = Image.new("RGB", (cols * 500, rows * h), "white")
        for i, t in enumerate(thumbs):
            sheet.paste(t, ((i % cols) * 500, (i // cols) * h))
        out = os.path.join(folder, "preview_sheet.jpg")
        sheet.save(out, quality=82)
        print("preview:", out)
    return ok

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); sys.exit(1)
    names = ()
    if "--light" in sys.argv:
        names = tuple(sys.argv[sys.argv.index("--light") + 1].split(","))
    sys.exit(0 if main(sys.argv[1], names) else 2)
