#!/usr/bin/env python3
"""Render Saturday 5 December 2026 world front page (1024x1024), revision 3.

34 dated stories, 6 continents. Deterministic: fixed strings/layout, no clock.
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
def ctr(d, cx, y, s, f, fill=INK): d.text((cx - tw(d, s, f) / 2, y), s, font=f, fill=fill)
def wrap(d, s, f, mw):
    words, lines, cur = s.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if tw(d, t, f) <= mw or not cur: cur = t
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines
def block(d, x, y, s, f, mw, fill=BODY, lead=3, maxlines=99):
    for line in wrap(d, s, f, mw)[:maxlines]:
        d.text((x, y), line, font=f, fill=fill); y += f.size + lead
    return y

# n, dateline+tag, headline, detail, continent
STORIES = [
 (1,"FORT HOOD, USA · SAT 5","FIRING SQUAD SET TODAY 1 PM CT","Hasan killed 13 in 2009. First US military execution since 1961; Supreme Court cleared it Fri.","N.America"),
 (2,"HORMUZ · FRI 4","F-16 down, pilot rescued","Drone boat saves pilot. Cause unclear; Iran suspected.","Asia"),
 (3,"BANJUL, GAMBIA · SAT 5","Gambia votes today","Barrow seeks 3rd term. 1,146,474 voters today.","Africa"),
 (4,"RIYADH · SAT 5 EARLY","Ballistic missile downed","Coalition: Houthi missile to Riyadh stopped.","Asia"),
 (5,"REKO DIQ, PAKISTAN · SAT 5","Hostages at copper-gold camp","Foreigners held; rescue ongoing Sat.","Asia"),
 (6,"MARKETS · SAT 5 04:34 UTC","Bitcoin $44,738; low $41,666","-13.9% day; $3.6B liquidated. Quantum scare.","Global"),
 (7,"PAPUA/KENDARI · FRI 4","Unrest toll rises to 64","62 Papua, 2 Kendari; 11,111 displaced.","Asia"),
 (8,"WASHINGTON · FRI 4","US loses 6,000 jobs","Expected +90k. Jobless 4.0%. Revisions -78k.","N.America"),
 (9,"WALL STREET · FRI 4","Nasdaq -2.4%; Nvidia -8%","S&P -1.5%. OpenAI miss hits AI stocks.","N.America"),
 (10,"GREENBELT, MD · FRI 4","Bolton gets 6 months","$2.25M fine. Surrenders 8 Feb 2027.","N.America"),
 (11,"KYIV · WED 2-FRI 4","Kyiv mourns; embassy hit","10 dead Kyiv, 24 Ukraine. Berlin summons envoy.","Europe"),
 (12,"SAROV, RUSSIA · THU 3","Blast kills 5 at nuclear centre","Gunpowder blast Thu. No radiation: officials.","Europe"),
 (13,"ITALY · FRI 4","General strike stops Italy","Rail, air, ports halt 24h. ~70k flyers hit.","Europe"),
 (14,"MOSCOW · FRI 4","'Fake call' row erupts","UK-France: transcript fake. Envoys summoned.","Europe"),
 (15,"GENEVA · SAT 5 REST DAY","Sindarov leads 5.5-3.5","Fri Game 9 draw (41). Game 10 Sun.","Europe"),
 (16,"HORMUZ · FRI 4 CLAIM","Iran claims 3 more mine hits","CLAIM unverified. Glasgow hit Wed verified.","Asia"),
 (17,"RIYADH · THU 3 01:59","Debris wounds 4 on tower","Debris hits Olaya tower; crews 01:59.","Asia"),
 (18,"MUMBAI · FRI 4","RBI hikes to 6.00%","+50bp. Inflation 6.09%. Sensex +0.52%.","Asia"),
 (19,"SEOUL/TOKYO · FRI 4","KOSPI -5.01%; Nikkei -2.70%","Asia sinks Fri as AI selloff spreads.","Asia"),
 (20,"HONG KONG · FRI 4","Abby Choi killers get life","Ex-husband, father, brother convicted.","Asia"),
 (21,"GAZA · WED 2-SAT 5","Floods swamp 20,000+ tents","Boy, 5, drowned Wed. 67 sites hit.","Asia"),
 (22,"BEIRUT · THU 3 NIGHT","Grenade wounds 3 soldiers","Airport-road patrol hit. Army confirms Fri.","Asia"),
 (23,"S. SYRIA · FRI 4","Israel kills 6 gunmen","IDF: group fired at drone Fri.","Asia"),
 (24,"SUPHANBURI, THAILAND · THU 3","Mall shooting kills woman","Pregnant woman, 26, dead; boy hurt Thu.","Asia"),
 (25,"MAHDIA, TUNISIA · FRI 4","23 migrants die off Tunisia","Incl. 4 children. 15 rescued Fri.","Africa"),
 (26,"CARACAS · THU 3-SAT 5","Gonzalez home after exile","Home Thu. Guanare pilgrimage Sat.","S.America"),
 (27,"SYDNEY · FRI 4-SAT 5","Sydney 41.1C; change Sat","41.1C Fri; Sat coast 27-28C.","Oceania"),
 (28,"AUSTRALIA · FRI 4","Woolworths hack: 14M records","No cards/passwords taken, firm says.","Oceania"),
 (29,"AUSTRALIA · FRI 4","Court: Woolies faked discounts","Court: 'Prices Dropped' misled shoppers.","Oceania"),
 (30,"BEIJING · FRI 4","Kim ends China state visit","First NK state visit in 44 years.","Asia"),
 (31,"GLOBAL · THU 3","WMO: record El Nino to 2027","Strongest since 1950; heat, flood risk.","Global"),
 (32,"KUNO, INDIA · FRI 4","Cheetah births 4 cubs","Botswana cheetah delivers at Kuno.","Asia"),
 (33,"TAYBEH, WEST BANK · THU 3","Village lights tree after arson","Tree lit Thu; church torched Tue.","Asia"),
 (34,"HAVANA · FRI 4","Cuba protests leaflet flight","Canadian pilot; US denies role.","S.America"),
]

def card(d, x0, y0, x1, y1, s, col):
    n, dl, hl, det, cont = s
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=CARD, outline=INK, width=2)
    d.ellipse([x0+10, y0+8, x0+34, y0+32], fill=col)
    ctr(d, x0+22, y0+11, str(n), F(SANS_B, 14), fill=(255,255,255))
    d.text((x0+42, y0+11), dl, font=F(SANS_B, 11), fill=col)
    block(d, x0+12, y0+38, hl, F(SERIF_B, 22), x1-x0-24, fill=INK, lead=1, maxlines=2)
    block(d, x0+12, y0+92, det, F(SANS, 13), x1-x0-24, lead=3, maxlines=2)
    d.line([x0+12, y1-28, x1-12, y1-28], fill=GOLD, width=3)
    d.text((x0+12, y1-22), cont.upper() + "  ·  STORY " + str(n) + " OF 34", font=F(SANS_B, 11), fill=MUTED)

def draw_map(d, x0, y0, x1, y1):
    d.rounded_rectangle([x0, y0, x1, y1], radius=8, fill=(232,238,244), outline=INK, width=2)
    d.text((x0+10, y0+6), "WORLD MAP — DATELINES", font=F(SANS_B, 11), fill=NAVY)
    # crude continent blobs (x,y in map coords 0-100)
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
    pins = [(18,30,"1"),(51,29,"11"),(44,54,"3"),(63,38,"4"),(71,42,"5"),(84,50,"7"),(85,62,"27"),(27,60,"26"),(49,45,"25")]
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
    ctr(d, W//2, 56, "Saturday 5 December 2026  ·  34 dated stories  ·  6 continents", F(SANS_B, 19), fill=RED)
    d.line([28, 84, W-28, 84], fill=INK, width=3)
    # Lead + map
    d.rounded_rectangle([28, 92, 648, 242], radius=10, fill=NAVY, outline=INK, width=2)
    d.text((44, 100), "1 · FORT HOOD, USA — TODAY, SAT 5 DEC", font=F(SANS_B, 13), fill=GOLD)
    block(d, 44, 120, "FIRING SQUAD SET TODAY 1 PM CT", F(SERIF_B, 32), 590, fill=(255,255,255), lead=1, maxlines=2)
    block(d, 44, 190, "Hasan killed 13 in 2009. First US military execution since 1961; first firing squad since WWII. Supreme Court cleared it Fri. 70+ families travelling in.", F(SANS, 13), 590, fill=CREAM, lead=2, maxlines=3)
    draw_map(d, 656, 92, 996, 242)
    # UTC timeline
    d.rounded_rectangle([28, 248, 996, 282], radius=8, fill=CARD, outline=INK, width=2)
    d.text((38, 252), "UTC TIMELINE", font=F(SANS_B, 11), fill=RED)
    block(d, 150, 254, "FRI 13:30 jobs → FRI 23:09 BTC low → SAT 04:34 BTC $44,738 → SAT 08:00 Gambia opens → SAT 19:00 Fort Hood", F(SANS_B, 11), 830, fill=INK, lead=1, maxlines=1)
    # 4 cards stories 2-5
    cols = [RED, TEAL, AMBER, NAVY]
    for i, s in enumerate(STORIES[1:5]):
        x0 = 28 + i*244
        card(d, x0, 288, x0+236, 448, s, cols[i])
    # Grid stories 6-34 in 3 columns
    grid = STORIES[5:]
    colx = [28, 356, 684]; colw = 312
    per = [grid[0:10], grid[10:20], grid[20:29]]
    for ci, lst in enumerate(per):
        x0 = colx[ci]
        for ri, s in enumerate(lst):
            y0 = 454 + ri*44
            n, dl, hl, det, _c = s
            if ri % 2 == 0: d.rectangle([x0, y0, x0+colw, y0+42], fill=(255,253,247))
            d.ellipse([x0+2, y0+3, x0+22, y0+23], fill=RED if n in (6,7) else NAVY)
            ctr(d, x0+12, y0+6, str(n), F(SANS_B, 10), fill=(255,255,255))
            d.text((x0+26, y0+2), dl, font=F(SANS_B, 9), fill=MUTED)
            block(d, x0+26, y0+13, hl, F(SERIF_B, 16), colw-28, fill=INK, lead=0, maxlines=1)
            block(d, x0+26, y0+30, det, F(SANS, 10), colw-28, lead=0, maxlines=1)
            d.line([x0, y0+42, x0+colw, y0+42], fill=(210,205,190), width=1)
    # Day in numbers
    d.rounded_rectangle([28, 898, 996, 934], radius=8, fill=NAVY, outline=INK, width=2)
    ctr(d, W//2, 902, "DAY IN NUMBERS", F(SANS_B, 12), fill=GOLD)
    ctr(d, W//2, 916, "64 unrest dead  ·  23 migrants  ·  BTC $44,738  ·  1,146,474 Gambia voters  ·  41.1C Sydney  ·  Chess 5.5-3.5  ·  KOSPI -5.01%", F(SANS_B, 13), fill=(255,255,255))
    # Date-check + footer
    d.rounded_rectangle([28, 940, 996, 986], radius=8, fill=(255,248,220), outline=AMBER, width=2)
    block(d, 38, 944, "DATE-CHECK: SAT 5 = today/scheduled (Fort Hood 19:00 UTC, Gambia). FRI 4/THU 3/WED 2 happened then — never claimed for Sat. CLAIM = unverified (Hormuz).", F(SANS_B, 11), 940, fill=INK, lead=2, maxlines=2)
    block(d, 38, 968, "Sources: Reuters · AP · AFP · WSJ · USA Today · CNN · Al Jazeera · SPA · Chess.com · Finnhub. Every story dated 2-5 Dec 2026.", F(SANS, 11), 940, fill=BODY, lead=1, maxlines=1)
    ctr(d, W//2, 992, "SATURDAY 5 DECEMBER 2026 · THE WORLD IN ONE DAY · 34 STORIES", F(SANS_B, 13), fill=MUTED)
    img.save(OUT, format="PNG", optimize=True)
    print(f"wrote {OUT} {OUT.stat().st_size} bytes stories={len(STORIES)}")

if __name__ == "__main__":
    main()
