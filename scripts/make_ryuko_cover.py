"""Renders the Ryuko pixel-R mark into a committed card cover.

Writes assets/cover-Ryuko.jpg (666x375) so generate-cards.py can use it
without network access: cover_for() prefers assets/cover-<repo>.jpg.
"""
import pathlib
import re

from PIL import Image, ImageDraw

SRC = pathlib.Path(__file__).resolve().parent.parent / "assets" / "ryuko-mark-dark.svg"
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "cover-Ryuko.jpg"

W, H, SCALE = 666, 375, 1.5
BG = (24, 24, 24)
MARK = (233, 234, 237)

svg = SRC.read_text(encoding="utf-8")
rects = re.findall(
    r'<rect x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)" '
    r'rx="([\d.]+)"(?: fill-opacity="([\d.]+)")?',
    svg,
)

size = 200 * SCALE
ox, oy = (W - size) / 2, (H - size) / 2
im = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(im)
for x, y, w, h, rx, op in rects:
    op = float(op) if op else 1.0
    col = tuple(round(bg + (c - bg) * op) for bg, c in zip(BG, MARK))
    d.rounded_rectangle(
        [ox + float(x) * SCALE, oy + float(y) * SCALE,
         ox + (float(x) + float(w)) * SCALE - 1, oy + (float(y) + float(h)) * SCALE - 1],
        radius=float(rx) * SCALE, fill=col,
    )
im.save(OUT, "JPEG", quality=88)
print(f"wrote {OUT.name} {im.size} from {len(rects)} rects")
