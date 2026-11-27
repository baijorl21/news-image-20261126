#!/usr/bin/env python3
"""Draw the 26 November 2026 world-news front page as entry.png.

Original artwork only: every shape is drawn from scratch with PIL
primitives. No photos, no logos, no external assets.
"""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
BG = (250, 247, 240)
INK = (20, 33, 61)
PAPER_LINE = (20, 33, 61)
RED = (192, 57, 43)
GOLD = (212, 160, 32)
TEAL = (23, 107, 135)
GREEN = (39, 125, 90)
PURPLE = (95, 74, 139)
ORANGE = (217, 116, 28)
SKY = (70, 130, 180)
DARK = (43, 45, 66)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"


def font(name, size):
    return ImageFont.truetype(os.path.join(FONT_DIR, name), size)


SERIF_B = "DejaVuSerif-Bold.ttf"
SANS_B = "DejaVuSans-Bold.ttf"
SANS = "DejaVuSans.ttf"


def wrap(draw, text, fnt, max_w):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def center_text(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return y + fnt.size


# ---------------------------------------------------------------- icons
def icon_ship(d, x, y, s):
    """Container ship with a tariff % badge."""
    # hull
    d.polygon([(x, y + 0.62 * s), (x + s, y + 0.62 * s),
               (x + 0.88 * s, y + 0.85 * s), (x + 0.12 * s, y + 0.85 * s)],
              fill=DARK)
    # containers
    cols = [RED, TEAL, GOLD]
    for i, c in enumerate(cols):
        cx = x + 0.10 * s + i * 0.27 * s
        d.rectangle([cx, y + 0.34 * s, cx + 0.24 * s, y + 0.60 * s], fill=c)
        d.rectangle([cx, y + 0.12 * s, cx + 0.24 * s, y + 0.32 * s],
                    fill=cols[(i + 1) % 3])
    # waves
    for i in range(4):
        wx = x + 0.05 * s + i * 0.24 * s
        d.arc([wx, y + 0.86 * s, wx + 0.22 * s, y + 1.02 * s], 0, 180,
              fill=SKY, width=4)
    # % badge
    bx, by, r = x + 0.78 * s, y + 0.10 * s, 0.20 * s
    d.ellipse([bx - r, by - r, bx + r, by + r], fill=RED, outline=BG, width=3)
    f = font(SANS_B, int(0.24 * s))
    t = "%"
    d.text((bx - d.textlength(t, font=f) / 2, by - 0.13 * s), t, font=f, fill=BG)


def icon_refinery(d, x, y, s):
    """Oil refinery towers with a flame."""
    # towers
    for i, (tx, th) in enumerate([(0.12, 0.55), (0.38, 0.80), (0.64, 0.62)]):
        d.rectangle([x + tx * s, y + (1 - th) * s,
                     x + (tx + 0.16) * s, y + s], fill=(120, 125, 140))
        d.rectangle([x + tx * s, y + (1 - th) * s,
                     x + (tx + 0.16) * s, y + (1 - th) * s + 0.06 * s],
                    fill=DARK)
    # connecting pipes
    d.line([(x + 0.20 * s, y + 0.70 * s), (x + 0.46 * s, y + 0.70 * s),
            (x + 0.46 * s, y + 0.55 * s), (x + 0.72 * s, y + 0.55 * s)],
           fill=DARK, width=5)
    # flame on tallest tower
    fx, fy = x + 0.46 * s, y + 0.16 * s
    d.polygon([(fx, fy - 0.16 * s), (fx + 0.09 * s, fy + 0.02 * s),
               (fx + 0.03 * s, fy + 0.10 * s), (fx - 0.03 * s, fy + 0.10 * s),
               (fx - 0.09 * s, fy + 0.02 * s)], fill=ORANGE)
    d.polygon([(fx, fy - 0.05 * s), (fx + 0.05 * s, fy + 0.05 * s),
               (fx - 0.05 * s, fy + 0.05 * s)], fill=GOLD)
    # oil drop
    dx, dy = x + 0.88 * s, y + 0.30 * s
    d.polygon([(dx, dy - 0.18 * s), (dx + 0.10 * s, dy + 0.06 * s),
               (dx - 0.10 * s, dy + 0.06 * s)], fill=DARK)
    d.ellipse([dx - 0.10 * s, dy - 0.02 * s, dx + 0.10 * s, dy + 0.16 * s],
              fill=DARK)


def icon_tanker(d, x, y, s):
    """Fuel tanker truck with flames."""
    # tank
    d.rounded_rectangle([x + 0.05 * s, y + 0.38 * s, x + 0.62 * s, y + 0.72 * s],
                        radius=int(0.16 * s), fill=(170, 175, 185),
                        outline=DARK, width=3)
    d.line([(x + 0.24 * s, y + 0.38 * s), (x + 0.24 * s, y + 0.72 * s)],
           fill=DARK, width=3)
    d.line([(x + 0.43 * s, y + 0.38 * s), (x + 0.43 * s, y + 0.72 * s)],
           fill=DARK, width=3)
    # cab
    d.polygon([(x + 0.65 * s, y + 0.72 * s), (x + 0.65 * s, y + 0.45 * s),
               (x + 0.80 * s, y + 0.45 * s), (x + 0.95 * s, y + 0.62 * s),
               (x + 0.95 * s, y + 0.72 * s)], fill=RED)
    d.rectangle([x + 0.69 * s, y + 0.49 * s, x + 0.79 * s, y + 0.58 * s],
                fill=SKY)
    # wheels
    for wx in (0.18, 0.48, 0.82):
        d.ellipse([x + (wx - 0.07) * s, y + 0.72 * s,
                   x + (wx + 0.07) * s, y + 0.86 * s], fill=DARK)
    # flames above tank
    for i, fx in enumerate((0.20, 0.38, 0.54)):
        fy = y + 0.34 * s
        h = (0.30 - 0.05 * (i % 2)) * s
        d.polygon([(x + fx * s, fy - h), (x + (fx + 0.07) * s, fy),
                   (x + (fx - 0.07) * s, fy)], fill=ORANGE)
        d.polygon([(x + fx * s, fy - h * 0.55), (x + (fx + 0.04) * s, fy),
                   (x + (fx - 0.04) * s, fy)], fill=GOLD)
    # road
    d.line([(x, y + 0.92 * s), (x + s, y + 0.92 * s)], fill=DARK, width=4)


def icon_station(d, x, y, s):
    """Space station with solar panels and a capsule."""
    # solar panels
    for px in (0.02, 0.72):
        d.rectangle([x + px * s, y + 0.38 * s, x + (px + 0.26) * s,
                     y + 0.62 * s], fill=SKY, outline=DARK, width=3)
        d.line([(x + (px + 0.13) * s, y + 0.38 * s),
                (x + (px + 0.13) * s, y + 0.62 * s)], fill=DARK, width=2)
    # truss
    d.line([(x + 0.28 * s, y + 0.50 * s), (x + 0.72 * s, y + 0.50 * s)],
           fill=DARK, width=5)
    # module
    d.rounded_rectangle([x + 0.38 * s, y + 0.34 * s, x + 0.62 * s, y + 0.66 * s],
                        radius=int(0.08 * s), fill=(200, 205, 215),
                        outline=DARK, width=3)
    d.ellipse([x + 0.46 * s, y + 0.44 * s, x + 0.54 * s, y + 0.52 * s],
              fill=TEAL)
    # capsule below
    d.polygon([(x + 0.44 * s, y + 0.78 * s), (x + 0.56 * s, y + 0.78 * s),
               (x + 0.52 * s, y + 0.92 * s), (x + 0.48 * s, y + 0.92 * s)],
              fill=GOLD, outline=DARK)
    d.line([(x + 0.50 * s, y + 0.66 * s), (x + 0.50 * s, y + 0.78 * s)],
           fill=DARK, width=3)
    # stars
    for sx, sy in ((0.15, 0.12), (0.85, 0.10), (0.55, 0.06), (0.30, 0.85)):
        cx, cy, r = x + sx * s, y + sy * s, 0.03 * s
        d.line([(cx - r, cy), (cx + r, cy)], fill=GOLD, width=3)
        d.line([(cx, cy - r), (cx, cy + r)], fill=GOLD, width=3)


def icon_jet(d, x, y, s):
    """Fighter jet silhouette with a burst."""
    # fuselage
    d.polygon([(x + 0.05 * s, y + 0.55 * s), (x + 0.45 * s, y + 0.45 * s),
               (x + 0.95 * s, y + 0.30 * s), (x + 0.97 * s, y + 0.40 * s),
               (x + 0.55 * s, y + 0.58 * s), (x + 0.18 * s, y + 0.66 * s)],
              fill=(90, 100, 120))
    # wing
    d.polygon([(x + 0.38 * s, y + 0.56 * s), (x + 0.55 * s, y + 0.55 * s),
               (x + 0.42 * s, y + 0.88 * s), (x + 0.30 * s, y + 0.88 * s)],
              fill=DARK)
    # tail fin
    d.polygon([(x + 0.08 * s, y + 0.55 * s), (x + 0.20 * s, y + 0.52 * s),
               (x + 0.14 * s, y + 0.30 * s), (x + 0.06 * s, y + 0.32 * s)],
              fill=DARK)
    # canopy
    d.ellipse([x + 0.62 * s, y + 0.36 * s, x + 0.78 * s, y + 0.46 * s],
              fill=SKY)
    # burst behind
    bx, by = x + 0.16 * s, y + 0.72 * s
    for ang in range(0, 360, 45):
        rad = math.radians(ang)
        d.line([(bx, by), (bx + 0.10 * s * math.cos(rad),
                           by + 0.10 * s * math.sin(rad))],
               fill=ORANGE, width=4)
    d.ellipse([bx - 0.04 * s, by - 0.04 * s, bx + 0.04 * s, by + 0.04 * s],
              fill=RED)


def icon_chart(d, x, y, s):
    """Falling market chart over a chip."""
    # axes
    d.line([(x + 0.08 * s, y + 0.05 * s), (x + 0.08 * s, y + 0.85 * s),
            (x + 0.95 * s, y + 0.85 * s)], fill=DARK, width=4)
    # falling line
    pts = [(0.12, 0.18), (0.32, 0.30), (0.45, 0.24), (0.62, 0.48),
           (0.74, 0.42), (0.92, 0.72)]
    d.line([(x + px * s, y + py * s) for px, py in pts], fill=RED, width=6)
    # arrow head
    ax, ay = x + 0.92 * s, y + 0.72 * s
    d.polygon([(ax, ay), (ax - 0.12 * s, ay - 0.02 * s),
               (ax - 0.02 * s, ay - 0.12 * s)], fill=RED)
    for px, py in pts:
        d.ellipse([x + px * s - 5, y + py * s - 5, x + px * s + 5,
                   y + py * s + 5], fill=RED)
    # chip
    cx, cy, cs = x + 0.30 * s, y + 0.55 * s, 0.26 * s
    d.rectangle([cx, cy, cx + cs, cy + cs], fill=TEAL, outline=DARK, width=3)
    f = font(SANS_B, int(0.13 * s))
    t = "AI"
    d.text((cx + cs / 2 - d.textlength(t, font=f) / 2, cy + 0.05 * s), t,
           font=f, fill=BG)
    for i in range(3):
        px = cx + 0.04 * s + i * 0.09 * s
        d.line([(px, cy - 0.06 * s), (px, cy)], fill=DARK, width=3)
        d.line([(px, cy + cs), (px, cy + cs + 0.06 * s)], fill=DARK, width=3)


PANELS = [
    ("TRADE", "US TARIFFS HIT 14 PARTNERS",
     "China, EU, Japan & India face new duties", icon_ship, RED),
    ("GULF ENERGY", "HOUTHIS STRIKE SAUDI REFINERY",
     "Ports attacked as oil prices climb", icon_refinery, ORANGE),
    ("EGYPT", "CAIRO TANKER FIRE KILLS 31",
     "Fuel truck blaze on the ring road", icon_tanker, RED),
    ("SPACE", "PAKISTAN'S FIRST ASTRONAUT IN ORBIT",
     "Boards China's Tiangong space station", icon_station, TEAL),
    ("UKRAINE WAR", "KYIV HITS 5 RUSSIAN JETS",
     "Airbase strike; missiles hit Kyiv", icon_jet, PURPLE),
    ("MARKETS", "AI SELL-OFF SHAKES WALL STREET",
     "Nasdaq slides toward bear market", icon_chart, GREEN),
]


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # frame
    d.rectangle([10, 10, W - 11, H - 11], outline=INK, width=3)

    # header
    y = center_text(d, W // 2, 26, "26 NOVEMBER 2026", font(SERIF_B, 62), INK)
    y = center_text(d, W // 2, y + 6, "The World in One Image",
                    font(SERIF_B, 34), RED)
    y = center_text(d, W // 2, y + 4, "Thursday's front page — six stories that matter",
                    font(SANS, 21), INK)
    d.line([(30, y + 14), (W - 30, y + 14)], fill=INK, width=3)
    d.line([(30, y + 20), (W - 30, y + 20)], fill=INK, width=1)

    top = y + 34
    margin = 30
    gap = 16
    cols, rows = 2, 3
    pw = (W - 2 * margin - (cols - 1) * gap) // cols
    footer_h = 64
    ph = (H - top - footer_h - margin - (rows - 1) * gap) // rows

    kicker_f = font(SANS_B, 17)
    head_f = font(SANS_B, 29)
    sub_f = font(SANS, 20)

    for i, (kicker, head, sub, icon, accent) in enumerate(PANELS):
        col, row = i % cols, i // cols
        x0 = margin + col * (pw + gap)
        y0 = top + row * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        d.rectangle([x0, y0, x1, y1], outline=INK, width=2)
        d.rectangle([x0, y0, x1, y0 + 8], fill=accent)

        # icon zone (left)
        icon_s = 126
        icon(d, x0 + 12, y0 + (ph - icon_s) // 2 + 4, icon_s)

        tx = x0 + 156
        tw = x1 - tx - 12
        ty = y0 + 18
        d.text((tx, ty), kicker, font=kicker_f, fill=accent)
        ty += 26
        for line in wrap(d, head, head_f, tw)[:3]:
            d.text((tx, ty), line, font=head_f, fill=INK)
            ty += 34
        ty += 2
        for line in wrap(d, sub, sub_f, tw)[:2]:
            d.text((tx, ty), line, font=sub_f, fill=(70, 74, 90))
            ty += 25

    # footer ticker
    fy = H - margin - footer_h + 8
    d.line([(30, fy), (W - 30, fy)], fill=INK, width=2)
    ticker = "ALSO TODAY: Spain snap vote Sunday · Liverpool 3-0 Brugge · US inflation 3.8%"
    center_text(d, W // 2, fy + 10, ticker, font(SANS_B, 17), INK)
    center_text(d, W // 2, fy + 36,
                "Drawn from scratch with Python + PIL — no photos, no logos",
                font(SANS, 15), (70, 74, 90))

    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({os.path.getsize(out)} bytes)")


if __name__ == "__main__":
    main()
