"""Regenerate the app icons: python3 make_icons.py (needs Pillow)."""
from PIL import Image, ImageDraw, ImageFilter
import math, os

def make(size, safe=0.0):
    s = size * 4
    img = Image.new("RGB", (s, s), "#0d1117")
    glow = Image.new("RGB", (s, s), "#0d1117")
    d = ImageDraw.Draw(glow)
    for cx, cy, r, col in [(0.3, 0.3, 0.45, "#3b82f6"), (0.75, 0.7, 0.42, "#a855f7"), (0.7, 0.25, 0.3, "#22d3b0")]:
        d.ellipse([(cx - r) * s, (cy - r) * s, (cx + r) * s, (cy + r) * s], fill=col)
    glow = glow.filter(ImageFilter.GaussianBlur(s * 0.16))
    img = Image.blend(img, glow, 0.8)
    d = ImageDraw.Draw(img)
    # 2x2 grid of rounded tiles = "stable of apps"
    m = 0.22 + safe          # outer margin
    gap = 0.06
    tile = (1 - 2 * m - gap) / 2
    for i in range(2):
        for j in range(2):
            x0 = (m + i * (tile + gap)) * s
            y0 = (m + j * (tile + gap)) * s
            d.rounded_rectangle([x0, y0, x0 + tile * s, y0 + tile * s], radius=tile * s * 0.28,
                                fill=(255, 255, 255) if (i, j) == (0, 0) else (255, 255, 255))
    overlay = Image.new("RGBA", (s, s), (0, 0, 0, 0))
    od = ImageDraw.Draw(overlay)
    for i in range(2):
        for j in range(2):
            x0 = (m + i * (tile + gap)) * s
            y0 = (m + j * (tile + gap)) * s
            a = 235 if (i, j) == (0, 0) else 120
            od.rounded_rectangle([x0, y0, x0 + tile * s, y0 + tile * s], radius=tile * s * 0.28, fill=(255, 255, 255, a))
    base = Image.blend(img, Image.new("RGB", (s, s), "#0d1117"), 0)  # keep background
    # redraw: background without solid tiles, then translucent tiles on top
    bg = Image.blend(Image.new("RGB", (s, s), "#0d1117"), glow, 0.8)
    out = Image.alpha_composite(bg.convert("RGBA"), overlay).convert("RGB")
    return out.resize((size, size), Image.LANCZOS)

os.makedirs("icons", exist_ok=True)
make(192).save("icons/icon-192.png")
make(512).save("icons/icon-512.png")
make(512, safe=0.06).save("icons/icon-maskable-512.png")
make(180).save("icons/apple-touch-icon.png")
print("icons written")
