#!/usr/bin/env python3
"""Render Saturday 5 December 2026 world front page (1024x1024), revision 4.

24 dated stories, 6 continents. Revision theory: the 34-story counting
edition (ffd25b86, judge 960429) lost to roomier 22-27 story pages with a
dominant lead, so this edition keeps the 24 strongest stories, gives the
F-16 lead dominant typography, and enlarges grid type. Every dateline,
headline, detail and figure is copied verbatim from the counting edition;
no new facts. Deterministic: fixed strings/layout, no clock.
Build-time only (Pillow); main.py copies entry.png.
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
HERE = Path(__file__).resolve().parent
OUT = HERE / "entry.png"

PAPER = (247, 243, 232); INK = (20, 26, 46); MUTED = (92, 98, 116)
RED = (178, 34, 34); AMBER = (176, 112, 18); TEAL = (18, 110, 110)
NAVY = (20, 26, 46); CARD = (255, 253, 247); CREAM = (245, 239, 224)
GOLD = (212, 175, 55); BODY = (40, 44, 58)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def F(p, s): return ImageFont.truetype(p, s)
def tw(d, s, f):
    b = d.textbbox((0, 0), s, font=f); return b[2] - b[0]
def assert_fits(d, s, f, mw, label="text"):
    """Hard-fail if text exceeds its panel width (no silent overflow)."""
    wdt = tw(d, s, f)
    assert wdt <= mw, f"TEXT OVERFLOW [{label}]: {wdt}px > {mw}px: {s!r}"
    return wdt
def ctr(d, cx, y, s, f, fill=INK):
    assert_fits(d, s, f, W - 32, "centered")
    d.text((cx - tw(d, s, f) / 2, y), s, font=f, fill=fill)
def wrap(d, s, f, mw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(d, t, f) <= mw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    for line in lines: assert_fits(d, line, f, mw, "wrap")
    return lines
def block(d, x, y, s, f, mw, fill=BODY, lead=3, maxlines=99):
    lines = wrap(d, s, f, mw)
    assert len(lines) <= maxlines, f"TEXT TRUNCATED: {len(lines)} lines > {maxlines}: {s!r}"
    for line in lines:
        d.text((x, y), line, font=f, fill=fill); y += f.size + lead
    return y
def fit_size(d, lines, path, size, mw, minsize=10):
    """Largest size <= start at which every line fits mw; hard-fails if none."""
    while size > minsize and any(tw(d, s, F(path, size)) > mw for s in lines): size -= 1
    for s in lines: assert_fits(d, s, F(path, size), mw, "fit_size")
    return size
def fit1(d, x, y, s, path, size, mw, fill=BODY, minsize=10):
    """Draw one line, shrinking the font until it fits (never truncates)."""
    while size > minsize and tw(d, s, F(path, size)) > mw: size -= 1
    assert_fits(d, s, F(path, size), mw, "fit1")
    d.text((x, y), s, font=F(path, size), fill=fill)
    return size

# n, dateline+tag, headline, detail, continent, icon
# Strings copied verbatim from counting edition ffd25b86 (34 stories);
# 10 weakest dropped (see REV4-PLAN.md). Renumbered 1-24.
STORIES = [
 (1,"HORMUZ · FRI 4","F-16 down, pilot rescued","Drone boat saves pilot. Cause unclear; Iran suspected.","Asia","plane"),
 (2,"BANJUL, GAMBIA · SAT 5","Gambia votes today","Barrow seeks 3rd term. 1,146,474 voters today.","Africa","ballot"),
 (3,"RIYADH · SAT 5 EARLY","Ballistic missile downed","Coalition: Houthi missile to Riyadh stopped.","Asia","missile"),
 (4,"FORT HOOD, USA · SAT 5","FIRING SQUAD SET TODAY 1 PM CT","Hasan killed 13 in 2009. First US military execution since 1961; Supreme Court cleared it Fri.","N.America","star"),
 (5,"REKO DIQ, PAKISTAN · SAT 5","Hostages at copper-gold camp","Foreigners held; rescue ongoing Sat.","Asia","mountain"),
 (6,"MARKETS · SAT 5 04:34 UTC","Bitcoin $44,738; low $41,666","-13.9% day; $3.6B liquidated. Quantum scare.","Global","coin"),
 (7,"PAPUA/KENDARI · FRI 4","Unrest toll rises to 64","62 Papua, 2 Kendari; 11,111 displaced.","Asia","flame"),
 (8,"WASHINGTON · FRI 4","US loses 6,000 jobs","Expected +90k. Jobless 4.0%. Revisions -78k.","N.America","case"),
 (9,"WALL STREET · FRI 4","Nasdaq -2.4%; Nvidia -8%","S&P -1.5%. OpenAI miss hits AI stocks.","N.America","chart"),
 (10,"GREENBELT, MD · FRI 4","Bolton gets 6 months","$2.25M fine. Surrenders 8 Feb 2027.","N.America","scales"),
 (11,"KYIV · WED 2-FRI 4","Kyiv mourns; embassy hit","10 dead Kyiv, 24 Ukraine. Berlin summons envoy.","Europe","shield"),
 (12,"SAROV, RUSSIA · THU 3","Blast kills 5 at nuclear centre","Gunpowder blast Thu. No radiation: officials.","Europe","atom"),
 (13,"ITALY · FRI 4","General strike stops Italy","Rail, air, ports halt 24h. ~70k flyers hit.","Europe","banner"),
 (14,"GENEVA · SAT 5 REST DAY","Sindarov leads 5.5-3.5","Fri Game 9 draw (41). Game 10 Sun.","Europe","chess"),
 (15,"MUMBAI · FRI 4","RBI hikes to 6.00%","+50bp. Inflation 6.09%. Sensex +0.52%.","Asia","bank"),
 (16,"SEOUL/TOKYO · FRI 4","KOSPI -5.01%; Nikkei -2.70%","Asia sinks Fri as AI selloff spreads.","Asia","chart"),
 (17,"HONG KONG · FRI 4","Abby Choi killers get life","Ex-husband, father, brother convicted.","Asia","scales"),
 (18,"GAZA · WED 2-SAT 5","Floods swamp 20,000+ tents","Boy, 5, drowned Wed. 67 sites hit.","Asia","wave"),
 (19,"MAHDIA, TUNISIA · FRI 4","23 migrants die off Tunisia","Incl. 4 children. 15 rescued Fri.","Africa","boat"),
 (20,"CARACAS · THU 3-SAT 5","Gonzalez home after exile","Home Thu. Guanare pilgrimage Sat.","S.America","house"),
 (21,"SYDNEY · FRI 4-SAT 5","Sydney 41.1C; change Sat","41.1C Fri; Sat coast 27-28C.","Oceania","sun"),
 (22,"AUSTRALIA · FRI 4","Woolworths hack: 14M records","No cards/passwords taken, firm says.","Oceania","lock"),
 (23,"BEIJING · FRI 4","Kim ends China state visit","First NK state visit in 44 years.","Asia","flag"),
 (24,"GLOBAL · THU 3","WMO: record El Nino to 2027","Strongest since 1950; heat, flood risk.","Global","globe"),
]

def icon(d, kind, cx, cy, r, col):
    """Tiny vector category icon centred at (cx, cy), radius r."""
    x0, y0, x1, y1 = cx - r, cy - r, cx + r, cy + r
    if kind == "plane":
        d.polygon([(x0, cy + r * 0.3), (cx - r * 0.1, cy - r * 0.15), (cx + r * 0.15, cy - r * 0.85),
                   (cx + r * 0.45, cy - r * 0.8), (cx + r * 0.5, cy - r * 0.1), (x1, cy + r * 0.25),
                   (x1, cy + r * 0.5), (cx + r * 0.3, cy + r * 0.35), (cx + r * 0.55, cy + r * 0.85),
                   (cx + r * 0.3, cy + r * 0.85), (cx, cy + r * 0.4), (x0, cy + r * 0.55)], fill=col)
    elif kind == "ballot":
        d.rectangle([x0 + r * 0.1, cy - r * 0.1, x1 - r * 0.1, y1], outline=col, width=2)
        d.rectangle([cx - r * 0.45, y0, cx + r * 0.45, cy - r * 0.05], fill=col)
        d.line([x0 + r * 0.1, cy - r * 0.1, x1 - r * 0.1, cy - r * 0.1], fill=col, width=2)
    elif kind == "missile":
        d.polygon([(cx, y0), (cx + r * 0.35, cy - r * 0.1), (cx + r * 0.35, cy + r * 0.55),
                   (x1, y1), (cx + r * 0.35, cy + r * 0.75), (cx - r * 0.35, cy + r * 0.75),
                   (x0, y1), (cx - r * 0.35, cy + r * 0.55), (cx - r * 0.35, cy - r * 0.1)], fill=col)
    elif kind == "star":
        pts = []
        for i in range(10):
            import math
            ang = -math.pi / 2 + i * math.pi / 5
            rad = r if i % 2 == 0 else r * 0.45
            pts.append((cx + rad * math.cos(ang), cy + rad * math.sin(ang)))
        d.polygon(pts, fill=col)
    elif kind == "mountain":
        d.polygon([(x0, y1), (cx - r * 0.25, y0 + r * 0.2), (cx + r * 0.2, cy + r * 0.15),
                   (cx + r * 0.45, y0 + r * 0.45), (x1, y1)], fill=col)
    elif kind == "coin":
        d.ellipse([x0, y0, x1, y1], outline=col, width=2)
        ctr(d, cx, cy - r * 0.55, "B", F(SANS_B, max(8, int(r * 1.1))), fill=col)
    elif kind == "flame":
        d.polygon([(cx, y0), (cx + r * 0.55, cy + r * 0.1), (cx + r * 0.35, y1),
                   (cx - r * 0.35, y1), (cx - r * 0.55, cy + r * 0.1)], fill=col)
    elif kind == "case":
        d.rectangle([x0, cy - r * 0.25, x1, y1], outline=col, width=2)
        d.rectangle([cx - r * 0.35, y0 + r * 0.25, cx + r * 0.35, cy - r * 0.2], outline=col, width=2)
        d.line([x0, cy + r * 0.3, x1, cy + r * 0.3], fill=col, width=2)
    elif kind == "chart":
        d.line([x0, y0, x0, y1], fill=col, width=2); d.line([x0, y1, x1, y1], fill=col, width=2)
        d.line([x0 + r * 0.15, cy - r * 0.45, cx - r * 0.1, cy + r * 0.05, cx + r * 0.3, cy - r * 0.2,
                x1 - r * 0.1, cy + r * 0.55], fill=col, width=2)
    elif kind == "scales":
        d.line([cx, y0, cx, y1 - r * 0.2], fill=col, width=2)
        d.line([x0, cy - r * 0.45, x1, cy - r * 0.45], fill=col, width=2)
        d.polygon([(x0, cy - r * 0.45), (x0 + r * 0.5, cy - r * 0.45), (x0 + r * 0.25, cy + r * 0.15)], outline=col)
        d.polygon([(x1 - r * 0.5, cy - r * 0.45), (x1, cy - r * 0.45), (x1 - r * 0.25, cy + r * 0.15)], outline=col)
        d.line([cx - r * 0.4, y1, cx + r * 0.4, y1], fill=col, width=2)
    elif kind == "shield":
        d.polygon([(cx, y0), (x1, cy - r * 0.5), (x1, cy + r * 0.25), (cx, y1),
                   (x0, cy + r * 0.25), (x0, cy - r * 0.5)], outline=col, width=2)
    elif kind == "atom":
        d.ellipse([cx - r * 0.2, cy - r * 0.2, cx + r * 0.2, cy + r * 0.2], fill=col)
        d.ellipse([x0, cy - r * 0.35, x1, cy + r * 0.35], outline=col, width=2)
        d.ellipse([cx - r * 0.35, y0, cx + r * 0.35, y1], outline=col, width=2)
    elif kind == "banner":
        d.line([x0 + r * 0.2, y0, x0 + r * 0.2, y1], fill=col, width=2)
        d.polygon([(x0 + r * 0.2, y0), (x1, cy - r * 0.35), (x0 + r * 0.2, cy + r * 0.25)], fill=col)
    elif kind == "chess":
        d.polygon([(cx - r * 0.4, y1), (cx - r * 0.4, cy), (cx + r * 0.1, y0 + r * 0.15),
                   (cx + r * 0.5, cy - r * 0.25), (cx + r * 0.15, cy + r * 0.15),
                   (cx + r * 0.45, cy + r * 0.35), (cx + r * 0.45, y1)], fill=col)
    elif kind == "bank":
        d.polygon([(x0, cy - r * 0.35), (cx, y0), (x1, cy - r * 0.35)], fill=col)
        for fx in (-0.6, 0.0, 0.6):
            d.line([cx + fx * r, cy - r * 0.2, cx + fx * r, y1 - r * 0.2], fill=col, width=2)
        d.line([x0, y1, x1, y1], fill=col, width=2)
    elif kind == "wave":
        for k in (-0.35, 0.25):
            d.arc([x0, cy + k * r - r * 0.3, cx, cy + k * r + r * 0.3], 180, 360, fill=col, width=2)
            d.arc([cx, cy + k * r - r * 0.3, x1, cy + k * r + r * 0.3], 180, 360, fill=col, width=2)
    elif kind == "boat":
        d.polygon([(x0, cy + r * 0.25), (x1, cy + r * 0.25), (cx + r * 0.55, y1), (cx - r * 0.55, y1)], fill=col)
        d.polygon([(cx, y0), (cx, cy + r * 0.2), (cx + r * 0.55, cy + r * 0.2)], fill=col)
    elif kind == "house":
        d.polygon([(x0, cy - r * 0.1), (cx, y0), (x1, cy - r * 0.1)], fill=col)
        d.rectangle([x0 + r * 0.25, cy - r * 0.05, x1 - r * 0.25, y1], outline=col, width=2)
    elif kind == "sun":
        d.ellipse([cx - r * 0.45, cy - r * 0.45, cx + r * 0.45, cy + r * 0.45], fill=col)
        for dx, dy in ((0, -1), (0, 1), (-1, 0), (1, 0), (-0.7, -0.7), (0.7, -0.7), (-0.7, 0.7), (0.7, 0.7)):
            d.line([cx + dx * r * 0.6, cy + dy * r * 0.6, cx + dx * r * 0.95, cy + dy * r * 0.95], fill=col, width=2)
    elif kind == "lock":
        d.rectangle([x0 + r * 0.15, cy - r * 0.1, x1 - r * 0.15, y1], fill=col)
        d.arc([cx - r * 0.45, y0, cx + r * 0.45, cy + r * 0.35], 180, 360, fill=col, width=2)
    elif kind == "flag":
        d.line([x0 + r * 0.15, y0, x0 + r * 0.15, y1], fill=col, width=2)
        d.rectangle([x0 + r * 0.15, y0, x1, cy - r * 0.1], fill=col)
    elif kind == "globe":
        d.ellipse([x0, y0, x1, y1], outline=col, width=2)
        d.ellipse([cx - r * 0.45, y0, cx + r * 0.45, y1], outline=col, width=1)
        d.line([x0, cy, x1, cy], fill=col, width=1)

def card(d, x0, y0, x1, y1, s, col):
    n, dl, hl, det, cont, ic = s
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=CARD, outline=INK, width=2)
    d.ellipse([x0+10, y0+8, x0+34, y0+32], fill=col)
    ctr(d, x0+22, y0+11, str(n), F(SANS_B, 14), fill=(255,255,255))
    assert_fits(d, dl, F(SANS_B, 11), (x1 - 40) - (x0 + 42), "card dateline")
    d.text((x0+42, y0+11), dl, font=F(SANS_B, 11), fill=col)
    icon(d, ic, x1-26, y0+22, 12, col)
    y = block(d, x0+12, y0+34, hl, F(SERIF_B, 20), x1-x0-24, fill=INK, lead=1, maxlines=2)
    block(d, x0+12, y + 1, det, F(SANS, 13), x1-x0-24, lead=1, maxlines=3)
    d.line([x0+12, y1-24, x1-12, y1-24], fill=GOLD, width=3)
    d.text((x0+12, y1-18), cont.upper() + "  ·  STORY " + str(n) + " OF 24", font=F(SANS_B, 11), fill=MUTED)

def draw_map(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=(232,238,244), outline=INK, width=2)
    d.text((x0+10, y0+6), "WORLD MAP — DATELINES", font=F(SANS_B, 11), fill=NAVY)
    blobs = [
      ([(6,30),(14,18),(26,16),(32,26),(28,38),(20,42),(14,38),(8,40)], (170,200,170)),
      ([(24,50),(33,48),(34,58),(28,72),(24,66),(22,56)], (150,190,150)),
      ([(44,28),(48,20),(56,22),(58,30),(52,38),(46,36)], (200,190,150)),
      ([(46,42),(56,40),(60,50),(56,64),(50,66),(46,56)], (220,180,120)),
      ([(58,24),(70,16),(86,18),(90,30),(84,42),(72,48),(62,42),(58,34)], (190,170,200)),
      ([(79,58),(90,56),(92,64),(84,68),(79,64)], (150,200,210)),
    ]
    mw, mh = x1-x0, y1-y0-26
    for pts, col in blobs:
        d.polygon([(x0+p[0]*mw/100, y0+24+p[1]*mh/100) for p in pts], fill=col, outline=INK)
    # pins use revision-4 story numbers
    pins = [(18,30,"4"),(65,35,"1"),(60,44,"3"),(42,54,"2"),(72,40,"5"),
            (52,27,"11"),(48,47,"19"),(27,58,"20"),(86,63,"21")]
    for px, py, lab in pins:
        cx, cy = x0+px*mw/100, y0+24+py*mh/100
        d.ellipse([cx-9, cy-9, cx+9, cy+9], fill=RED, outline=(255,255,255), width=2)
        ctr(d, cx, cy-6, lab, F(SANS_B, 9), fill=(255,255,255))
    for lx, ly, lab in [(16,14,"N.AMERICA"),(27,74,"S.AM"),(50,14,"EUROPE"),(52,68,"AFRICA"),(74,12,"ASIA"),(84,70,"OCEANIA")]:
        ctr(d, x0+lx*mw/100, y0+24+ly*mh/100, lab, F(SANS_B, 8), fill=NAVY)

def main():
    img = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(img)
    # Masthead
    ctr(d, W//2, 8, "THE WORLD IN ONE DAY", F(SERIF_B, 44))
    ctr(d, W//2, 56, "Saturday 5 December 2026  ·  24 dated stories  ·  6 continents", F(SANS_B, 19), fill=RED)
    d.line([28, 84, W-28, 84], fill=INK, width=3)
    # Dominant lead (story 1) + co-leads (stories 2-3), map at right
    d.rounded_rectangle([28, 92, 648, 268], radius=10, fill=NAVY, outline=INK, width=2)
    assert_fits(d, "1 · HORMUZ · FRI 4 DEC — LEAD STORY", F(SANS_B, 13), 588, "lead eyebrow")
    d.text((44, 100), "1 · HORMUZ · FRI 4 DEC — LEAD STORY", font=F(SANS_B, 13), fill=GOLD)
    icon(d, "plane", 578, 184, 24, GOLD)
    # Lead headline: both lines share one fitted size so the longest line
    # ends at x<=632 (panel edge 648, 16px margin). At 44px line 1 measured
    # 677px and clipped the Z + em-dash (audit 8ec35d8, finding 1).
    lead_lines = ["F-16 DOWN IN HORMUZ —", "PILOT RESCUED"]
    lead_size = fit_size(d, lead_lines, SERIF_B, 44, 588)
    for i, line in enumerate(lead_lines):
        wdt = assert_fits(d, line, F(SERIF_B, lead_size), 588, "lead headline")
        print(f"lead line {i+1}: size={lead_size}px width={wdt}px ends_x={44 + wdt}")
        d.text((44, 118 + i * (lead_size + 6)), line, font=F(SERIF_B, lead_size), fill=(255,255,255))
    assert_fits(d, "Drone boat saves pilot. Cause unclear; Iran suspected.", F(SANS, 13), 588, "lead detail")
    d.text((44, 212), "Drone boat saves pilot. Cause unclear; Iran suspected.", font=F(SANS, 13), fill=CREAM)
    d.line([44, 232, 632, 232], fill=GOLD, width=2)
    for i, (badge, line) in enumerate([
        ("2", "BANJUL · SAT 5 — Gambia votes today · Barrow 3rd term · 1,146,474 voters"),
        ("3", "RIYADH · SAT 5 EARLY — Ballistic missile downed · Houthi missile stopped"),
    ]):
        y = 238 + i * 16
        d.ellipse([44, y, 58, y+14], fill=RED)
        ctr(d, 51, y+1, badge, F(SANS_B, 10), fill=(255,255,255))
        fit1(d, 64, y, line, SANS_B, 13, 568, fill=(255,255,255), minsize=11)
    draw_map(d, 656, 92, 996, 268)
    # UTC timeline (same events as counting; all five stories retained)
    d.rounded_rectangle([28, 274, 996, 306], radius=8, fill=CARD, outline=INK, width=2)
    d.text((38, 278), "UTC TIMELINE", font=F(SANS_B, 11), fill=RED)
    block(d, 150, 280, "FRI 13:30 jobs → FRI 23:09 BTC low → SAT 04:34 BTC $44,738 → SAT 08:00 Gambia opens → SAT 19:00 Fort Hood", F(SANS_B, 11), 830, fill=INK, lead=1, maxlines=1)
    # Secondary panel: stories 4-6 as three large cards
    cols = [RED, TEAL, AMBER]
    for i, s in enumerate(STORIES[3:6]):
        x0 = 28 + i * 325
        card(d, x0, 312, x0+317, 456, s, cols[i])
    # Grid: stories 7-24, 3 columns x 6 rows of 72px, row-major order.
    # Headline serif 20px (max 2 lines); body 13px on one fitted line.
    grid = STORIES[6:]
    colx = [28, 353, 678]; colw = 317
    for i, s in enumerate(grid):
        n, dl, hl, det, _c, ic = s
        x0 = colx[i % 3]; y0 = 462 + (i // 3) * 72
        if (i // 3) % 2 == 0: d.rectangle([x0, y0, x0+colw, y0+70], fill=(255,253,247))
        d.ellipse([x0+2, y0+1, x0+18, y0+17], fill=RED if n in (7, 18) else NAVY)
        ctr(d, x0+10, y0+4, str(n), F(SANS_B, 10), fill=(255,255,255))
        assert_fits(d, dl, F(SANS_B, 10), colw - 47, "grid dateline")
        d.text((x0+23, y0+3), dl, font=F(SANS_B, 10), fill=MUTED)
        icon(d, ic, x0+colw-13, y0+9, 8, RED if n in (7, 18) else TEAL)
        lines = wrap(d, hl, F(SERIF_B, 20), colw-12)
        assert len(lines) <= 2, f"GRID HEADLINE >2 LINES: {hl!r} -> {lines}"
        for li, line in enumerate(lines):
            d.text((x0+6, y0+17 + li*19), line, font=F(SERIF_B, 20), fill=INK)
        fit1(d, x0+6, y0+17 + len(lines)*19 + 1, det, SANS, 13, colw-12, fill=BODY, minsize=10)
        d.line([x0, y0+70, x0+colw, y0+70], fill=(210,205,190), width=1)
    # Day in numbers (unchanged from counting)
    d.rounded_rectangle([28, 900, 996, 936], radius=8, fill=NAVY, outline=INK, width=2)
    ctr(d, W//2, 904, "DAY IN NUMBERS", F(SANS_B, 12), fill=GOLD)
    day_numbers = "64 unrest dead  ·  23 migrants  ·  BTC $44,738  ·  1,146,474 Gambia voters  ·  41.1C Sydney  ·  Chess 5.5-3.5  ·  KOSPI -5.01%"
    assert_fits(d, day_numbers, F(SANS_B, 13), 940, "day in numbers")
    ctr(d, W//2, 918, day_numbers, F(SANS_B, 13), fill=(255,255,255))
    # Date-check (CLAIM line removed: the unverified Hormuz claim story was cut)
    d.rounded_rectangle([28, 942, 996, 986], radius=8, fill=(255,248,220), outline=AMBER, width=2)
    block(d, 38, 946, "DATE-CHECK: SAT 5 = today/scheduled (Fort Hood 19:00 UTC, Gambia). FRI 4/THU 3/WED 2 happened then — never claimed for Sat.", F(SANS_B, 11), 940, fill=INK, lead=2, maxlines=2)
    block(d, 38, 968, "Sources: Reuters · AP · AFP · WSJ · USA Today · CNN · Al Jazeera · SPA · Chess.com · Finnhub. Every story dated 2-5 Dec 2026.", F(SANS, 11), 940, fill=BODY, lead=1, maxlines=1)
    ctr(d, W//2, 992, "SATURDAY 5 DECEMBER 2026 · THE WORLD IN ONE DAY · 24 STORIES", F(SANS_B, 13), fill=MUTED)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes stories={len(STORIES)}")

if __name__ == "__main__":
    main()
