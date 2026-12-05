#!/usr/bin/env python3
"""Render the 5 December 2026 world-news front page to entry.png (1024x1024).

Build-time generator (Pillow). The shipped entrypoint main.py copies the
resulting entry.png, so grading needs only the standard library.
Output is deterministic: fixed layout, fixed strings, no clock, no random.
"""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

PAPER = (247, 243, 232)
INK = (20, 26, 46)
MUTED = (92, 98, 116)
RED = (178, 34, 34)
AMBER = (200, 130, 30)
TEAL = (18, 110, 110)
CARD = (255, 253, 247)
LINE = (20, 26, 46)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def text_w(draw, s, f):
    box = draw.textbbox((0, 0), s, font=f)
    return box[2] - box[0]


def centered(draw, cx, y, s, f, fill=INK):
    draw.text((cx - text_w(draw, s, f) / 2, y), s, font=f, fill=fill)


def wrap(draw, s, f, max_w):
    words, lines, cur = s.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if text_w(draw, trial, f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def block(draw, x, y, s, f, max_w, fill=INK, leading=6):
    for line in wrap(draw, s, f, max_w):
        draw.text((x, y), line, font=f, fill=fill)
        y += f.size + leading
    return y


def card(draw, x0, y0, x1, y1, kicker, kicker_color, headline, body):
    draw.rounded_rectangle([x0, y0, x1, y1], radius=10, fill=CARD, outline=LINE, width=2)
    pad = 16
    fk = font(SANS_B, 18)
    fh = font(SERIF_B, 30)
    fb = font(SANS, 20)
    y = y0 + 10
    draw.text((x0 + pad, y), kicker, font=fk, fill=kicker_color)
    y += 27
    y = block(draw, x0 + pad, y, headline, fh, x1 - x0 - 2 * pad, leading=1)
    y += 3
    block(draw, x0 + pad, y, body, fb, x1 - x0 - 2 * pad, fill=(40, 44, 58), leading=4)
    return y


def draw_clock(draw, cx, cy, r):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=INK, width=5, fill=(255, 255, 255))
    draw.line([cx, cy, cx, cy - r + 14], fill=INK, width=6)
    draw.line([cx, cy, cx + r - 22, cy + 10], fill=RED, width=6)
    draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=INK)


def draw_chart(draw, x0, y0, x1, y1):
    draw.rectangle([x0, y0, x1, y1], outline=MUTED, width=2)
    pts = [(x0 + 8, y0 + 14), (x0 + 55, y0 + 22), (x0 + 95, y0 + 48),
           (x0 + 135, y0 + 44), (x0 + 175, y0 + 70), (x1 - 14, y1 - 12)]
    draw.line(pts, fill=RED, width=5)
    ex, ey = pts[-1]
    draw.polygon([(ex, ey), (ex - 18, ey - 2), (ex - 6, ey - 14)], fill=RED)


def draw_ship(draw, cx, cy):
    # tanker hull, superstructure, mine, waves
    draw.polygon([(cx - 70, cy), (cx + 70, cy), (cx + 52, cy + 22), (cx - 52, cy + 22)],
                 outline=INK, width=4, fill=(220, 232, 240))
    draw.rectangle([cx + 34, cy - 26, cx + 58, cy], outline=INK, width=3, fill=(255, 255, 255))
    draw.line([cx - 60, cy - 8, cx + 30, cy - 8], fill=INK, width=3)
    mx, my = cx - 92, cy + 30
    draw.ellipse([mx - 11, my - 11, mx + 11, my + 11], fill=INK)
    for dx, dy in [(-14, 0), (14, 0), (0, -14), (0, 14)]:
        draw.line([mx, my, mx + dx, my + dy], fill=INK, width=4)
    for wx in (cx - 40, cx + 6, cx + 52):
        draw.arc([wx - 16, cy + 30, wx + 16, cy + 46], 0, 180, fill=TEAL, width=4)


def draw_mountain(draw, cx, cy):
    draw.polygon([(cx - 72, cy + 26), (cx - 22, cy - 30), (cx + 8, cy + 2),
                  (cx + 30, cy - 18), (cx + 72, cy + 26)], outline=INK, width=4, fill=(238, 226, 200))
    draw.line([cx - 72, cy + 26, cx + 72, cy + 26], fill=INK, width=4)
    draw.ellipse([cx + 38, cy - 34, cx + 58, cy - 14], outline=AMBER, width=4)


def draw_burst(draw, cx, cy):
    import math
    for i in range(8):
        a = i * math.pi / 4
        r1, r2 = 12, 30 if i % 2 == 0 else 22
        draw.line([cx + r1 * math.cos(a), cy + r1 * math.sin(a),
                   cx + r2 * math.cos(a), cy + r2 * math.sin(a)], fill=RED, width=5)
    draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=AMBER, outline=INK, width=3)


def draw_building(draw, cx, cy):
    draw.rectangle([cx - 34, cy - 18, cx + 34, cy + 28], outline=INK, width=4, fill=(255, 255, 255))
    draw.polygon([(cx - 42, cy - 18), (cx, cy - 38), (cx + 42, cy - 18)], outline=INK, width=4)
    draw.line([cx, cy - 38, cx, cy - 54], fill=INK, width=3)
    draw.polygon([(cx, cy - 54), (cx + 22, cy - 48), (cx, cy - 42)], fill=RED)
    for wx in (cx - 20, cx - 4, cx + 12):
        draw.rectangle([wx, cy - 4, wx + 9, cy + 8], fill=TEAL)


def draw_flags(draw, cx, cy):
    for dx, col in [(-38, RED), (0, TEAL), (38, AMBER)]:
        draw.line([cx + dx, cy + 28, cx + dx, cy - 24], fill=INK, width=4)
        draw.polygon([(cx + dx, cy - 24), (cx + dx + 24, cy - 17), (cx + dx, cy - 10)], fill=col)


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # Masthead
    centered(d, W // 2, 14, "THE WORLD TODAY", font(SERIF_B, 60), fill=INK)
    centered(d, W // 2, 86, "Saturday 5 December 2026", font(SANS_B, 32), fill=RED)
    d.line([36, 130, W - 36, 130], fill=LINE, width=4)
    centered(d, W // 2, 138, "ONE DAY  •  ONE PAGE  •  WORLD NEWS", font(SANS_B, 18), fill=MUTED)

    # Lead story
    d.rounded_rectangle([36, 168, W - 36, 424], radius=12, fill=CARD, outline=LINE, width=3)
    d.text((60, 182), "UNITED STATES — TODAY, 1 PM CT", font=font(SANS_B, 20), fill=RED)
    d.text((60, 208), "FIRING SQUAD SET", font=font(SERIF_B, 54), fill=INK)
    d.text((60, 266), "AT FORT HOOD", font=font(SERIF_B, 54), fill=INK)
    block(d, 60, 332,
          "Supreme Court clears way for first U.S. military execution in 65 years. "
          "Hasan killed 13 in 2009; first firing squad since WWII.",
          font(SANS, 22), 650, fill=(40, 44, 58), leading=5)
    draw_clock(d, 856, 282, 78)
    centered(d, 856, 368, "1 PM CT", font(SANS_B, 23), fill=RED)

    # Middle row
    y0, y1 = 438, 694
    card(d, 36, y0, 348, y1, "MARKETS", RED, "Bitcoin under $45,000",
         "$44,829 at 00:07 UTC, down 15%. Two-year low.")
    draw_chart(d, 56, 596, 328, 678)
    card(d, 364, y0, 660, y1, "STRAIT OF HORMUZ", TEAL, "Tankers 'hit mines'",
         "Iran says 3 struck mines, 2 turned back. No ships named; unverified. Brent ~$96.")
    draw_ship(d, 512, 640)
    card(d, 676, y0, 988, y1, "PAKISTAN", AMBER, "Hostages at Reko Diq",
         "Militants seize copper-gold mine camp. Foreigners held; rescue under way.")
    draw_mountain(d, 832, 642)

    # Lower row
    y0, y1 = 706, 888
    card(d, 36, y0, 348, y1, "RUSSIA", INK, "Blast kills 5 at Sarov",
         "Gunpowder blast at nuclear centre. No radiation, officials say.")
    card(d, 364, y0, 660, y1, "UKRAINE", INK, "Kyiv strikes hit embassy",
         "Drones damage German mission, opera house. 10 killed, 59 hurt.")
    card(d, 676, y0, 988, y1, "LEBANON", INK, "Grenade wounds 3 soldiers",
         "Airport-road attack amid Hezbollah protests.")

    # Briefs strip
    d.line([36, 900, W - 36, 900], fill=LINE, width=3)
    briefs = [
        "INDIA  RBI lifts repo rate to 6.00% (+50 bp)",
        "CHESS  Gukesh draws Game 9; Sindarov still leads",
        "GAZA  Winter rains flood displacement camps",
    ]
    y = 908
    for b in briefs:
        d.text((48, y), "•  " + b, font=font(SANS_B, 19), fill=INK)
        y += 26
    centered(d, W // 2, 990, "5 DECEMBER 2026  •  Reuters • AP • WSJ • USA Today • Al Jazeera",
             font(SANS, 15), fill=MUTED)

    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes")


if __name__ == "__main__":
    main()
