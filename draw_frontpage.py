#!/usr/bin/env python3
"""Draw the 5 December 2026 world-news front page (1024x1024 PNG).

Fresh design authored 2026-12-05 for news-image-20261205.
Layout: masthead, hero illustration (F-16 down off Hormuz), main headline,
then seven illustrated story rows and a source footer.
"""
import math

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
PAPER = (248, 243, 232)
INK = (18, 18, 18)
RED = (178, 34, 34)
GREY = (84, 84, 84)
RULE = (40, 40, 40)
SKY_TOP = (146, 190, 224)
SKY_BOT = (214, 232, 242)
SEA = (38, 96, 140)
SEA_DARK = (24, 72, 110)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SERIF_REG = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

M = 36  # side margin


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap to pixel width."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def center(draw, y, text, fnt, fill=INK):
    draw.text((W // 2, y), text, font=fnt, fill=fill, anchor="ma")


def draw_jet(draw, cx, cy, s):
    """Simple F-16 silhouette, nose pointing right, slight climb."""
    jet = (52, 58, 66)
    body = [(cx - 150 * s, cy + 6 * s), (cx - 60 * s, cy - 4 * s),
            (cx + 90 * s, cy - 8 * s), (cx + 150 * s, cy),
            (cx + 90 * s, cy + 8 * s), (cx - 60 * s, cy + 12 * s)]
    draw.polygon(body, fill=jet)
    draw.polygon([(cx + 30 * s, cy - 8 * s), (cx + 62 * s, cy - 8 * s),
                  (cx + 78 * s, cy - 2 * s), (cx + 30 * s, cy - 2 * s)],
                 fill=(200, 220, 235))
    draw.polygon([(cx - 10 * s, cy + 2 * s), (cx - 55 * s, cy + 52 * s),
                  (cx - 25 * s, cy + 52 * s), (cx + 28 * s, cy + 6 * s)],
                 fill=(42, 48, 56))
    draw.polygon([(cx - 95 * s, cy - 4 * s), (cx - 118 * s, cy - 46 * s),
                  (cx - 92 * s, cy - 46 * s), (cx - 62 * s, cy - 4 * s)],
                 fill=(42, 48, 56))
    draw.polygon([(cx - 108 * s, cy + 8 * s), (cx - 132 * s, cy + 30 * s),
                  (cx - 108 * s, cy + 30 * s), (cx - 84 * s, cy + 10 * s)],
                 fill=(42, 48, 56))
    draw.polygon([(cx - 150 * s, cy + 2 * s), (cx - 178 * s, cy + 6 * s),
                  (cx - 150 * s, cy + 10 * s)], fill=(255, 176, 66))
    for i in range(5):
        x = cx - 190 * s - i * 26 * s
        r = 3 + i * 1
        draw.ellipse([x - r * 1.6, cy + 5 * s - r, x + r * 1.6, cy + 5 * s + r],
                     fill=(225, 228, 232))


def draw_boat(draw, bx, by, s):
    hull = (196, 58, 40)
    draw.polygon([(bx - 34 * s, by), (bx + 34 * s, by),
                  (bx + 24 * s, by + 12 * s), (bx - 24 * s, by + 12 * s)],
                 fill=hull)
    draw.rectangle([bx - 12 * s, by - 14 * s, bx + 8 * s, by], fill=(240, 240, 240))
    draw.rectangle([bx - 2 * s, by - 26 * s, bx + 2 * s, by - 14 * s], fill=INK)
    draw.polygon([(bx + 2 * s, by - 26 * s), (bx + 16 * s, by - 18 * s),
                  (bx + 2 * s, by - 14 * s)], fill=RED)
    for k in range(3):
        y = by + 18 * s + k * 6 * s
        draw.arc([bx - 46 * s, y - 4 * s, bx + 46 * s, y + 8 * s],
                 200, 340, fill=(255, 255, 255), width=2)


def icon_burst(draw, x, y, r, col):
    pts = []
    for i in range(16):
        ang = i * math.pi / 8
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + rr * math.cos(ang), y + rr * math.sin(ang)))
    draw.polygon(pts, fill=col)


def icon_mountain(draw, x, y, r, col):
    draw.polygon([(x - r, y + r * 0.7), (x - r * 0.2, y - r * 0.8),
                  (x + r * 0.3, y + r * 0.1), (x + r * 0.7, y - r * 0.4),
                  (x + r, y + r * 0.7)], fill=col)
    draw.polygon([(x - r * 0.2, y - r * 0.8), (x - r * 0.05, y - r * 0.45),
                  (x - r * 0.35, y - r * 0.45)], fill=(255, 255, 255))


def icon_mic(draw, x, y, r, col):
    draw.rounded_rectangle([x - r * 0.35, y - r, x + r * 0.35, y + r * 0.1],
                           radius=r * 0.3, fill=col)
    draw.arc([x - r * 0.7, y - r * 0.5, x + r * 0.7, y + r * 0.9],
             0, 180, fill=col, width=3)
    draw.line([x, y + r * 0.7, x, y + r], fill=col, width=3)


def icon_globe(draw, x, y, r, col):
    draw.ellipse([x - r, y - r, x + r, y + r], outline=col, width=3)
    draw.ellipse([x - r * 0.45, y - r, x + r * 0.45, y + r], outline=col, width=2)
    draw.line([x - r, y, x + r, y], fill=col, width=2)
    draw.arc([x - r, y - r * 0.55, x + r, y + r * 0.55], 0, 360, fill=col, width=2)


def icon_flame(draw, x, y, r, col):
    draw.polygon([(x, y - r), (x + r * 0.55, y - r * 0.1),
                  (x + r * 0.75, y + r * 0.45), (x + r * 0.3, y + r * 0.8),
                  (x, y + r * 0.5), (x - r * 0.3, y + r * 0.8),
                  (x - r * 0.75, y + r * 0.45), (x - r * 0.55, y - r * 0.1)],
                 fill=col)
    draw.ellipse([x - r * 0.25, y - r * 0.1, x + r * 0.25, y + r * 0.55],
                 fill=(255, 196, 66))


def icon_waves(draw, x, y, r, col):
    for yy in (y - r * 0.4, y + r * 0.15, y + r * 0.65):
        draw.arc([x - r, yy - r * 0.35, x + r, yy + r * 0.35],
                 200, 340, fill=col, width=3)


def icon_scales(draw, x, y, r, col):
    draw.line([x, y - r, x, y + r * 0.7], fill=col, width=3)
    draw.line([x - r * 0.8, y - r * 0.7, x + r * 0.8, y - r * 0.7],
              fill=col, width=3)
    for sx in (-r * 0.8, r * 0.8):
        draw.line([x + sx, y - r * 0.7, x + sx, y - r * 0.1], fill=col, width=2)
        draw.polygon([(x + sx - r * 0.35, y - r * 0.1),
                      (x + sx + r * 0.35, y - r * 0.1),
                      (x + sx, y + r * 0.35)], fill=col)
    draw.line([x - r * 0.4, y + r * 0.7, x + r * 0.4, y + r * 0.7],
              fill=col, width=3)


ICONS = [icon_burst, icon_mountain, icon_mic, icon_globe,
         icon_flame, icon_waves, icon_scales]
ICON_COLS = [(178, 34, 34), (96, 74, 52), (38, 96, 140), (34, 120, 90),
             (214, 96, 20), (24, 90, 130), (90, 60, 120)]

STORIES = [
    ("KYIV HIT AGAIN OVERNIGHT",
     "Russian ballistic missiles strike Kyiv for a fourth straight night; "
     "two killed on Friday evening, five more hurt overnight."),
    ("HOSTAGES SEIZED AT PAKISTAN MINE",
     "Militants storm Barrick's Reko Diq mine camp in Balochistan; "
     "several killed, 20+ workers seized."),
    ("TRUMP NAMES WALTZ PRESS SECRETARY",
     "U.N. ambassador Mike Waltz will take the White House podium from "
     "1 January, the president announces on Friday."),
    ("LAGARDE TO LEAD WORLD ECONOMIC FORUM",
     "ECB chief Christine Lagarde is elected chair of the WEF board, "
     "the forum announces on Friday."),
    ("PAPUA UNREST KILLS AT LEAST 62",
     "Days of violence in Indonesia's Papua region leave 62 dead, police "
     "say; thousands are displaced."),
    ("23 MIGRANTS DIE OFF TUNISIA",
     "A boat carrying sub-Saharan migrants sinks off the Tunisian coast; "
     "four children are among the dead."),
    ("FORT HOOD EXECUTION CLEARED",
     "The U.S. Supreme Court clears the Army's first execution in 65 years "
     "- Nidal Hasan, by firing squad, on Saturday."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead ----
    center(d, 18, "THE WORLD TODAY", font(SERIF, 62))
    center(d, 92, "SATURDAY, 5 DECEMBER 2026  -  ONE DAY IN WORLD NEWS",
           font(SANS_B, 19), fill=RED)
    d.line([(M, 128), (W - M, 128)], fill=RULE, width=4)
    d.line([(M, 136), (W - M, 136)], fill=RED, width=2)

    # ---- hero illustration ----
    hx0, hy0, hx1, hy1 = M, 148, W - M, 396
    bands = 14
    for i in range(bands):
        t = i / (bands - 1)
        col = tuple(int(SKY_TOP[c] + (SKY_BOT[c] - SKY_TOP[c]) * t)
                    for c in range(3))
        y0 = hy0 + (hy1 - hy0 - 74) * i // bands
        y1 = hy0 + (hy1 - hy0 - 74) * (i + 1) // bands
        d.rectangle([hx0, y0, hx1, y1], fill=col)
    d.ellipse([hx1 - 150, hy0 + 18, hx1 - 78, hy0 + 90], fill=(255, 214, 120))
    for cx, cy, s in [(150, 190, 1.0), (330, 172, 0.7), (700, 200, 0.85)]:
        for ox, oy, r in [(-34, 0, 20), (0, -10, 26), (34, 0, 20)]:
            d.ellipse([cx + ox * s - r * s, cy + oy * s - r * s,
                       cx + ox * s + r * s, cy + oy * s + r * s],
                      fill=(245, 248, 250))
    d.rectangle([hx0, hy1 - 74, hx1, hy1], fill=SEA)
    d.rectangle([hx0, hy1 - 74, hx1, hy1 - 66], fill=SEA_DARK)
    for k in range(6):
        x = hx0 + 60 + k * 150
        d.arc([x, hy1 - 52, x + 90, hy1 - 30], 200, 340,
              fill=(255, 255, 255), width=2)
    d.rectangle([hx0 + 640, hy1 - 96, hx0 + 800, hy1 - 74], fill=(70, 70, 78))
    d.rectangle([hx0 + 700, hy1 - 112, hx0 + 730, hy1 - 96], fill=(70, 70, 78))
    draw_boat(d, hx0 + 700, hy1 - 46, 1.0)
    draw_jet(d, 480, 250, 1.0)
    d.rectangle([hx0, hy0, hx1, hy1], outline=INK, width=2)
    cap = ("A U.S. F-16 went down near the Strait of Hormuz on Friday; "
           "a drone boat pulled the pilot from the sea.")
    center(d, hy1 + 8, cap, font(SERIF_REG, 17), fill=GREY)

    # ---- main headline (single line) ----
    y = 436
    center(d, y, "F-16 DOWN OFF HORMUZ - PILOT RESCUED", font(SERIF, 36))
    sub = ("The jet is lost near Iran as U.S. forces destroy a second suspected "
           "mine-laying sea drone in a week; Trump says the pilot is \"in great shape\".")
    lines = wrap(d, sub, font(SANS, 19), W - 2 * M - 60)
    yy = y + 56
    for ln in lines:
        center(d, yy, ln, font(SANS, 19), fill=GREY)
        yy += 24
    d.line([(M, 556), (W - M, 556)], fill=RULE, width=2)

    # ---- seven story rows ----
    row_y = 568
    row_h = 55
    for i, (head, deck) in enumerate(STORIES):
        tx, ty = M, row_y + 2
        d.rounded_rectangle([tx, ty, tx + 50, ty + 50], radius=8,
                            fill=ICON_COLS[i])
        ICONS[i](d, tx + 25, ty + 25, 15, (255, 255, 255))
        hx = M + 64
        d.text((hx, row_y), head, font=font(SANS_B, 20), fill=INK)
        deck_lines = wrap(d, deck, font(SANS, 15), W - M - hx)
        assert len(deck_lines) == 1, deck_lines
        d.text((hx, row_y + 26), deck_lines[0], font=font(SANS, 15), fill=GREY)
        row_y += row_h
        if i < len(STORIES) - 1:
            d.line([(M, row_y - 4), (W - M, row_y - 4)],
                   fill=(200, 192, 176), width=1)

    # ---- footer ----
    d.line([(M, 968), (W - M, 968)], fill=RULE, width=2)
    center(d, 974, "All stories reported on 5 December 2026  -  "
           "Sources: Reuters, AP, AFP, Xinhua, WION, Ukrinform",
           font(SANS, 13), fill=GREY)

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
