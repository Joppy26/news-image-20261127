#!/usr/bin/env python3
"""Draw entry.png: a one-page newspaper front page summing up the world news
of Friday 27 November 2026. Everything is drawn from scratch with PIL
primitives (rectangles, lines, polygons, ellipses) and DejaVu fonts. No
photographs, no copied artwork. Output is deterministic: same input, same
bytes."""

import math
import os

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (248, 244, 236)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
RED = (185, 28, 28)
WHITE = (255, 255, 255)
GREY = (90, 90, 90)
PANEL = (255, 255, 255)
LINE = (200, 192, 176)

SERIF_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap returning a list of lines that fit max_w."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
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


def star_points(cx, cy, r_out, r_in, rot=-90):
    pts = []
    for i in range(10):
        r = r_out if i % 2 == 0 else r_in
        a = math.radians(rot + i * 36)
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return pts


def draw_pylon(draw, x, y, s, col):
    """Electricity pylon with a lightning bolt."""
    # legs
    draw.line([(x + 10 * s, y + 90 * s), (x + 45 * s, y + 10 * s)], fill=col, width=max(3, int(4 * s)))
    draw.line([(x + 90 * s, y + 90 * s), (x + 55 * s, y + 10 * s)], fill=col, width=max(3, int(4 * s)))
    # crossarms
    draw.line([(x + 5 * s, y + 28 * s), (x + 95 * s, y + 28 * s)], fill=col, width=max(3, int(4 * s)))
    draw.line([(x + 18 * s, y + 48 * s), (x + 82 * s, y + 48 * s)], fill=col, width=max(3, int(3 * s)))
    # wires
    draw.line([(x + 5 * s, y + 28 * s), (x - 8 * s, y + 38 * s)], fill=col, width=max(2, int(2 * s)))
    draw.line([(x + 95 * s, y + 28 * s), (x + 108 * s, y + 38 * s)], fill=col, width=max(2, int(2 * s)))
    # lightning bolt
    bolt = [
        (x + 62 * s, y + 52 * s), (x + 44 * s, y + 82 * s), (x + 56 * s, y + 82 * s),
        (x + 46 * s, y + 108 * s), (x + 72 * s, y + 74 * s), (x + 59 * s, y + 74 * s),
    ]
    draw.polygon(bolt, fill=(250, 204, 21), outline=(180, 120, 0))


def draw_eu_stars(draw, x, y, s, col=None):
    """Ring of 12 gold stars, split by a jagged crack."""
    cx, cy = x + 55 * s, y + 55 * s
    for k in range(12):
        a = math.radians(k * 30 - 90)
        sx = cx + 38 * s * math.cos(a)
        sy = cy + 38 * s * math.sin(a)
        draw.polygon(star_points(sx, sy, 7 * s, 3 * s), fill=(250, 204, 21))
    crack = [
        (x + 20 * s, y + 8 * s), (x + 38 * s, y + 30 * s), (x + 28 * s, y + 48 * s),
        (x + 52 * s, y + 66 * s), (x + 40 * s, y + 88 * s), (x + 62 * s, y + 106 * s),
    ]
    draw.line(crack, fill=RED, width=max(3, int(4 * s)))


def draw_atom(draw, x, y, s, col=None):
    """Atom: nucleus with three elliptical orbits."""
    cx, cy = x + 55 * s, y + 55 * s
    draw.ellipse([cx - 42 * s, cy - 16 * s, cx + 42 * s, cy + 16 * s],
                 outline=(185, 28, 28), width=max(3, int(4 * s)))
    draw.ellipse([cx - 16 * s, cy - 42 * s, cx + 16 * s, cy + 42 * s],
                 outline=(185, 28, 28), width=max(3, int(4 * s)))
    # diagonal orbit: rotated ellipse computed point by point
    a, b = 42 * s, 16 * s
    th = math.radians(45)
    pts = []
    for k in range(49):
        t = 2 * math.pi * k / 48
        px = cx + a * math.cos(t) * math.cos(th) - b * math.sin(t) * math.sin(th)
        py = cy + a * math.cos(t) * math.sin(th) + b * math.sin(t) * math.cos(th)
        pts.append((px, py))
    draw.line(pts, fill=(185, 28, 28), width=max(3, int(4 * s)))
    draw.ellipse([cx - 10 * s, cy - 10 * s, cx + 10 * s, cy + 10 * s], fill=(26, 26, 26))


def draw_rubble(draw, x, y, s, col=None):
    """Damaged building with rubble at its base."""
    # standing wall, cracked
    draw.rectangle([x + 18 * s, y + 18 * s, x + 62 * s, y + 92 * s], fill=(120, 113, 108))
    draw.rectangle([x + 66 * s, y + 42 * s, x + 96 * s, y + 92 * s], fill=(87, 83, 78))
    draw.line([(x + 30 * s, y + 18 * s), (x + 44 * s, y + 48 * s), (x + 34 * s, y + 70 * s)],
              fill=(26, 26, 26), width=max(2, int(3 * s)))
    # windows
    for wy in (30, 52):
        draw.rectangle([x + 28 * s, y + wy * s, x + 40 * s, y + (wy + 10) * s], fill=(40, 40, 40))
    # rubble pile
    draw.polygon([(x + 8 * s, y + 96 * s), (x + 55 * s, y + 70 * s), (x + 102 * s, y + 96 * s)],
                 fill=(168, 162, 158))
    draw.polygon([(x + 22 * s, y + 96 * s), (x + 40 * s, y + 82 * s), (x + 58 * s, y + 96 * s)],
                 fill=(120, 113, 108))


def draw_fire_truck(draw, x, y, s, col=None):
    """Flame above a tanker truck."""
    flame = [
        (x + 55 * s, y + 6 * s), (x + 72 * s, y + 30 * s), (x + 86 * s, y + 22 * s),
        (x + 88 * s, y + 48 * s), (x + 74 * s, y + 62 * s), (x + 60 * s, y + 66 * s),
        (x + 42 * s, y + 62 * s), (x + 26 * s, y + 48 * s), (x + 30 * s, y + 30 * s),
        (x + 44 * s, y + 34 * s),
    ]
    draw.polygon(flame, fill=(234, 88, 12))
    inner = [
        (x + 55 * s, y + 34 * s), (x + 64 * s, y + 46 * s), (x + 68 * s, y + 56 * s),
        (x + 58 * s, y + 62 * s), (x + 46 * s, y + 58 * s), (x + 44 * s, y + 46 * s),
    ]
    draw.polygon(inner, fill=(250, 204, 21))
    # tanker truck
    draw.rounded_rectangle([x + 10 * s, y + 74 * s, x + 82 * s, y + 94 * s],
                           radius=int(6 * s), fill=(180, 180, 180), outline=INK, width=2)
    draw.rectangle([x + 82 * s, y + 78 * s, x + 100 * s, y + 94 * s], fill=(150, 150, 150),
                   outline=INK, width=2)
    draw.ellipse([x + 20 * s, y + 90 * s, x + 34 * s, y + 104 * s], fill=INK)
    draw.ellipse([x + 66 * s, y + 90 * s, x + 80 * s, y + 104 * s], fill=INK)
    draw.ellipse([x + 88 * s, y + 90 * s, x + 98 * s, y + 100 * s], fill=INK)


def draw_football(draw, x, y, s, col=None):
    """American football with laces."""
    cx, cy = x + 55 * s, y + 55 * s
    draw.ellipse([cx - 50 * s, cy - 30 * s, cx + 50 * s, cy + 30 * s], fill=(124, 45, 18))
    draw.ellipse([cx - 50 * s, cy - 30 * s, cx + 50 * s, cy + 30 * s], outline=(90, 30, 10),
                 width=max(2, int(3 * s)))
    draw.line([(cx - 22 * s, cy), (cx + 22 * s, cy)], fill=WHITE, width=max(2, int(3 * s)))
    for dx in (-16, -8, 0, 8, 16):
        draw.line([(cx + dx * s, cy - 8 * s), (cx + dx * s, cy + 8 * s)],
                  fill=WHITE, width=max(2, int(2 * s)))


PANELS = [
    {
        "tag": "UKRAINE", "color": (29, 78, 216),
        "head": "Zelenskyy warns of a new mass Russian strike",
        "sub": "Kyiv: an attack on the power grid is coming in days",
        "art": draw_pylon,
    },
    {
        "tag": "EUROPE", "color": (0, 51, 153),
        "head": "EU split over 45bn euro loan for Ukraine",
        "sub": "Leaders deadlocked on the 1.58tn euro budget in Brussels",
        "art": draw_eu_stars,
    },
    {
        "tag": "NORTH KOREA", "color": (185, 28, 28),
        "head": "Kim orders wider nuclear deployment",
        "sub": "Tactical weapons to spread to more missions, KCNA says",
        "art": draw_atom,
    },
    {
        "tag": "GAZA", "color": (77, 124, 15),
        "head": "Nine killed in Gaza strikes despite ceasefire",
        "sub": "Deputy education minister among the dead",
        "art": draw_rubble,
    },
    {
        "tag": "EGYPT", "color": (194, 65, 12),
        "head": "Cairo tanker fire kills at least 31",
        "sub": "Fuel blaze engulfs 27 vehicles on the ring road",
        "art": draw_fire_truck,
    },
    {
        "tag": "SPORT", "color": (22, 101, 52),
        "head": "Rodgers unclaimed - now a free agent",
        "sub": "Steelers cut the four-time MVP after 10 starts",
        "art": draw_football,
    },
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # frame
    draw.rectangle([8, 8, W - 9, H - 9], outline=INK, width=3)

    # masthead
    draw.rectangle([16, 16, W - 17, 168], fill=NAVY)
    f_kicker = font(SANS_BOLD, 26)
    kicker = "THE WORLD IN ONE IMAGE"
    draw.text(((W - draw.textlength(kicker, font=f_kicker)) / 2, 30),
              kicker, font=f_kicker, fill=(250, 204, 21))
    date = "FRIDAY 27 NOVEMBER 2026"
    size = 62
    f_date = font(SERIF_BOLD, size)
    while draw.textlength(date, font=f_date) > 940 and size > 30:
        size -= 2
        f_date = font(SERIF_BOLD, size)
    draw.text(((W - draw.textlength(date, font=f_date)) / 2, 72),
              date, font=f_date, fill=WHITE)
    draw.line([(16, 168), (W - 17, 168)], fill=RED, width=6)

    # standfirst
    f_stand = font(SANS, 22)
    stand = "Six stories that defined the day - from Kyiv to Cairo"
    draw.text(((W - draw.textlength(stand, font=f_stand)) / 2, 180),
              stand, font=f_stand, fill=GREY)

    # story grid: 2 columns x 3 rows
    gx, gy = 16, 212
    gap = 12
    pw = (W - 2 * gx - gap) // 2
    ph = (972 - gy - 2 * gap) // 3
    f_tag = font(SANS_BOLD, 21)
    f_head = font(SANS_BOLD, 29)
    f_sub = font(SANS, 20)

    for i, p in enumerate(PANELS):
        col, row = i % 2, i // 2
        x0 = gx + col * (pw + gap)
        y0 = gy + row * (ph + gap)
        x1, y1 = x0 + pw, y0 + ph
        draw.rectangle([x0, y0, x1, y1], fill=PANEL, outline=INK, width=2)
        draw.rectangle([x0, y0, x1, y0 + 34], fill=p["color"])
        draw.text((x0 + 12, y0 + 5), p["tag"], font=f_tag, fill=WHITE)
        # pictogram on the left
        art_x, art_y = x0 + 12, y0 + 48
        draw.rectangle([art_x, art_y, art_x + 118, art_y + 118],
                       outline=LINE, width=2)
        p["art"](draw, art_x + 4, art_y + 4, 1.0, p["color"])
        # headline + sub on the right
        tx = x0 + 146
        tw = x1 - tx - 12
        lines = wrap(draw, p["head"], f_head, tw)
        ly = y0 + 46
        for ln in lines[:3]:
            draw.text((tx, ly), ln, font=f_head, fill=INK)
            ly += 34
        ly += 6
        for ln in wrap(draw, p["sub"], f_sub, tw)[:3]:
            draw.text((tx, ly), ln, font=f_sub, fill=GREY)
            ly += 25

    # footer
    f_foot = font(SANS, 16)
    foot = "Sources: Reuters - AP - CNN - USA Today - KCNA via Reuters. Full source list: stories.md"
    draw.text(((W - draw.textlength(foot, font=f_foot)) / 2, 984),
              foot, font=f_foot, fill=GREY)

    img.save(OUT, format="PNG")
    print("wrote", OUT)


if __name__ == "__main__":
    main()
