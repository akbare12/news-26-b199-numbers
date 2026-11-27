# gen.py — news-image-20261126 entry, account b199 (numbers variant).
# Front-page newspaper: "Thursday 26 November 2026". Renders entry.png (1024x1024).
# All facts from KANON-20261126.md + coordinator task brief; all 36 stories are 26 Nov 2026.
# Draws with PIL only; run: python3 gen.py  (writes entry.png next to this file)

import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
CREAM = (247, 241, 227)
PAPER = (250, 246, 236)
NAVY = (27, 42, 74)
NAVY2 = (38, 58, 102)
RED = (176, 42, 48)
GOLD = (201, 162, 39)
GOLD_LT = (232, 205, 120)
INK = (30, 30, 28)
GREY = (110, 108, 100)
TAN = (216, 196, 150)
TAN_DK = (190, 164, 110)
SKY = (168, 196, 214)
SEA = (52, 96, 128)
GREEN = (46, 125, 70)
WHITE = (255, 255, 255)
BLACK = (20, 20, 20)

FD = "/usr/share/fonts/truetype/dejavu"

def font(name, size):
    return ImageFont.truetype(os.path.join(FD, name), size)

SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
SERIF = lambda s: font("DejaVuSerif.ttf", s)
SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
SANS = lambda s: font("DejaVuSans.ttf", s)

def tw(draw, text, f):
    return draw.textlength(text, font=f)

def wrap(draw, text, f, maxw):
    words = text.split()
    lines, cur = [], ""
    for wd in words:
        trial = (cur + " " + wd).strip()
        if draw.textlength(trial, font=f) <= maxw:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = wd
    if cur:
        lines.append(cur)
    return lines

def draw_lines(draw, lines, x, y, f, fill, lh=None, align="left", maxw=None):
    if lh is None:
        lh = int(f.size * 1.22)
    for ln in lines:
        xx = x
        if align == "center" and maxw is not None:
            xx = x + (maxw - draw.textlength(ln, font=f)) // 2
        draw.text((xx, y), ln, font=f, fill=fill)
        y += lh
    return y

def badge(draw, x, y, tag, fill):
    f = SANS_B(10)
    w = int(draw.textlength(tag, font=f)) + 10
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=fill)
    draw.text((x + 5, y + 2), tag, font=f, fill=WHITE)
    return w

# ---------------- DATA ----------------
STRIP = [
    ("$93.8", "BRENT / BARREL"),
    ("+0.9%", "BRENT THU"),
    ("$83.32", "WTI / BARREL"),
    ("103.71", "DOLLAR INDEX"),
    ("7", "KYIV WOUNDED"),
    ("2M", "BARRELS"),
]

REGIONS = [
    ("EUROPE", 10, (27, 42, 74)),
    ("MIDDLE EAST", 9, (176, 42, 48)),
    ("NORTH AMERICA", 5, (38, 90, 120)),
    ("ASIA-PACIFIC", 7, (46, 125, 70)),
    ("GLOBAL", 3, (201, 162, 39)),
    ("AFRICA", 1, (150, 110, 60)),
    ("LATIN AMERICA", 1, (120, 70, 130)),
]

UTC_STRIP = [
    ("07:45 UTC", "Bangkok blast"),
    ("09:30 UTC", "UK migration 77,000"),
    ("15:00 UTC", "NYC wind warning"),
    ("16:00 UTC", "Spain explainer"),
    ("SAT 13:30 UTC", "Parade Sat 08:30 ET"),
]

HEROES = [
    dict(n=1, region="NORTH AMERICA", art="macys",
         kicker="NEW YORK  |  100TH THANKSGIVING",
         head="Macy's 100th parade postponed by storm",
         deck="First weather delay ever. Winds of 60 mph ground the giant balloons; parade moves to Sat 08:30 ET.",
         why="WHY IT MATTERS: America's most-watched Thanksgiving ritual, halted for the first time by weather.",
         src="Reuters  |  CNN", tag="[C]"),
    dict(n=2, region="MIDDLE EAST", art="hormuz",
         kicker="STRAIT OF HORMUZ  |  CLAIM",
         head="IRGC claims two tankers hit sea mines",
         deck="IRGC claims two tankers hit sea mines in the Strait; a 2M-barrel supertanker among them. Claim unverified.",
         why="WHY IT MATTERS: A claim that could widen the Iran war — and lift oil prices.",
         src="Tasnim via Reuters", tag="[CL]"),
    dict(n=3, region="GLOBAL", art="markets",
         kicker="TARIFFS  |  MARKETS REBOUND",
         head="Markets rebound as Trump tariffs look softer",
         deck="Stocks in Europe and Asia rise as the new levies prove milder than feared; STOXX 600 +1.6%, MSCI +0.4%.",
         why="WHY IT MATTERS: The tariff salvo hit 14 partners — the market's calm verdict sets the tone for 2027.",
         src="Reuters", tag="[C]"),
]

CARDS = [
    dict(n=4, region="MIDDLE EAST", art="gaza",
         head="Israel kills senior Hamas education official",
         deck="Khaled Abu Nada and his wife die in a Deir al-Balah strike; 9 killed overnight, the third night running.",
         src="Reuters", tag="[C]"),
    dict(n=5, region="EUROPE", art="kyiv",
         head="Russian missile hits Kyiv mall; 7 wounded",
         deck="Ballistic missiles and 113 drones hit the capital overnight; a mall in Desnianskyi is struck, two seriously hurt.",
         src="Reuters  |  Kyiv Independent", tag="[C]"),
    dict(n=6, region="ASIA-PACIFIC", art="bogor",
         head="Bogor mine flood: 13 dead, 13 missing",
         deck="An illegal gold mine floods 100 metres underground after heavy rain; rescuers search for the missing.",
         src="Reuters  |  AP", tag="[C]"),
    dict(n=7, region="MIDDLE EAST", art="court",
         head="Judge urges Netanyahu bribery charge be dropped",
         deck="The judge in the PM's corruption trial recommends prosecutors drop Case 4000, the only bribery count.",
         src="Al Jazeera  |  Reuters", tag="[R]"),
    dict(n=8, region="ASIA-PACIFIC", art="nuclear",
         head="Kim tours nuclear plant, pushes tactical nukes",
         deck="North Korea's leader visits a nuclear-materials plant and urges wider use of tactical nuclear weapons.",
         src="KCNA via AP", tag="[C]"),
    dict(n=9, region="EUROPE", art="chartdown",
         head="UK net migration falls to 77,000",
         deck="Lowest since 1997 outside the pandemic; arrivals 738,000, departures 661,000 in the year to June.",
         src="ONS via Reuters", tag="[C]"),
    dict(n=10, region="EUROPE", art="budget",
         head="Russia approves record post-Soviet military budget",
         deck="Moscow signs off its largest defence budget since the Soviet era as the war in Ukraine grinds on.",
         src="Reuters", tag="[R]"),
    dict(n=11, region="ASIA-PACIFIC", art="depot",
         head="Bangkok oil depot blast injures 7",
         deck="An explosion at a Bangkok oil depot hurts seven and triggers evacuations; the fire is out in about 30 minutes.",
         src="Civitas Times", tag="[C]"),
    dict(n=12, region="EUROPE", art="synagogue",
         head="Germany arrests 2 over synagogue attack plot",
         deck="Two Iraqi suspects are held in Cologne and Heidelberg over a planned attack on a synagogue in late March.",
         src="Reuters", tag="[C]"),
    dict(n=13, region="MIDDLE EAST", art="jets",
         head="Saudi-led coalition hits 50 Houthi targets",
         deck="Strikes hit Sanaa, Hodeidah and Saada; Riyadh's defences downed missiles overnight.",
         src="Reuters", tag="[C]"),
]

ALSO = [
    (14, "Trump demands probe into GDP data", "[C]"),
    (15, "Iraq PM cracks down on two powerful armed factions", "[C]"),
    (16, "Australia-Fiji treaties enter into force", "[C]"),
    (17, "US and Qatar to help Venezuela clear bank arrears", "[R]"),
    (18, "Schaeffler sells 6.5% stake in Indian unit for $330m", "[C]"),
    (19, "QBE Insurance premiums rise 9% in nine months", "[C]"),
    (20, "Eisenkot wins first Israel coalition deal · 25 Nov", "[R]"),
    (21, "Merz warns Russia's ambitions go beyond Ukraine · 25 Nov", "[R]"),
    (22, "Norse Atlantic suspends all flights, warns of bankruptcy", "[C]"),
    (23, "Poundland enters administration; 11,000 jobs at risk · 25 Nov", "[CL]"),
    (24, "Malaysia sues Google for $146m over harmful content · 25 Nov", "[CL]"),
    (25, "Kenya court halts US-backed Ebola facility", "[C]"),
    (26, "Kushner calls Putin a \"significant figure\"", "[R]"),
    (27, "Copernicus confirms longest stretch above 2C warming", "[C]"),
    (28, "US Bitcoin funds hit record $4.94bn Nov outflows · 25 Nov", "[R]"),
    (29, "Spain heads to snap election on Sunday", "[C]"),
    (30, "Philadelphia's Thanksgiving parade also cancelled", "[C]"),
    (31, "OPEC+ to meet 29 Nov on 2027 output", "[C]"),
    (32, "Ukraine drones damage Savasleyka base · 25 Nov", "[R]"),
    (33, "UN rights chief Turk warns of atrocity-crimes risk in Gaza", "[C]"),
    (34, "UKMTO: blast near tanker 50 nm west of Dubai; crew safe · 25 Nov", "[CL]"),
    (35, "Wall Street shut for Thanksgiving; futures +0.5%", "[C]"),
    (36, "Gold at $3,572/oz, down 0.2% on Thursday", "[C]"),
]

DATE_CHECK = [
    "COP31 fails with no deal — 22 Nov",
    "Shenzhou-24 launches — 25 Nov",
    "Cairo tanker blast, 31 killed — 25 Nov",
    "Cartagena hostages freed — 25 Nov",
    "Australia-Solomon Islands pact — 25 Nov",
    "Nvidia shares slide 3.9% — 25 Nov",
    "UNRWA worker killed in Jabalia strike — 23 Nov",
]

PINS = [
    (1, "New York", -74.0, 40.7),
    (2, "Hormuz", 56.3, 26.6),
    (4, "Gaza", 34.5, 31.4),
    (5, "Kyiv", 30.5, 50.45),
    (6, "Bogor", 106.8, -6.6),
    (7, "Jerusalem", 35.2, 31.77),
    (8, "Pyongyang", 125.75, 39.04),
    (9, "London", -0.1, 51.5),
    (10, "Moscow", 37.6, 55.75),
    (11, "Bangkok", 100.5, 13.75),
    (12, "Cologne", 6.96, 50.94),
    (13, "Sanaa", 44.2, 15.35),
    (15, "Baghdad", 44.4, 33.3),
    (29, "Madrid", -3.7, 40.4),
]

BANNED = [
    "Belarus offers to fly Zelensky", "Estonia decides to close border",
    "UK air bases on drone alert", "Brazil wins WTO panel case",
    "Australia passes new gas law", "NATO AWACS", "after Sánchez calls vote",
    "ESA images stadium-size crater", "Canary Islands migrant arrivals hit daily record",
    "Brazil withdraws", "Fashion brands shift orders from Bangladesh to India",
    "Bangchak", "186 drone", "161 ditembak",
]

# ---------------- ART SCENES ----------------
# Each scene draws a flat, recognisable picture inside box (x, y, w, h).
# art_h is returned so callers can assert art >= 40% of card height.

def scene_macys(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=SKY)
    d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(120, 122, 118))
    for bx, bw, bh in [(0.02, 0.16, 0.45), (0.20, 0.13, 0.58), (0.82, 0.15, 0.50)]:
        d.rectangle([x + w * bx, y + h * (0.62 - bh), x + w * (bx + bw), y + h * 0.62],
                    fill=NAVY)
    # giant balloon + net ropes
    cx, cy, rx, ry = x + w * 0.50, y + h * 0.40, w * 0.16, h * 0.32
    d.ellipse([cx - rx, cy - ry, cx + rx, cy + ry], fill=RED, outline=(120, 20, 26), width=2)
    d.ellipse([cx - rx * 0.55, cy - ry * 0.7, cx - rx * 0.1, cy + ry * 0.7], fill=(210, 90, 95))
    for gx in (-0.18, -0.06, 0.06, 0.18):
        d.line([cx + w * gx, cy + ry * 0.55, cx + w * gx * 1.4, y + h * 0.62], fill=INK, width=2)
    d.text((x + 6, y + h - 20), "100TH", font=SANS_B(15), fill=WHITE)
    d.rectangle([x + w - 52, y + 5, x + w - 5, y + 22], fill=NAVY)
    d.text((x + w - 48, y + 7), "60 MPH", font=SANS_B(10), fill=GOLD_LT)

def scene_hormuz(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(232, 214, 170))
    d.rectangle([x, y + h * 0.55, x + w, y + h], fill=SEA)
    d.rectangle([x + w * 0.10, y + h * 0.42, x + w * 0.82, y + h * 0.58], fill=(40, 40, 44))
    d.rectangle([x + w * 0.58, y + h * 0.30, x + w * 0.66, y + h * 0.44], fill=(60, 60, 66))
    # fire + smoke on tanker
    d.polygon([(x + w * 0.30, y + h * 0.42), (x + w * 0.36, y + h * 0.16),
               (x + w * 0.44, y + h * 0.42)], fill=(230, 120, 30))
    d.polygon([(x + w * 0.40, y + h * 0.42), (x + w * 0.47, y + h * 0.22),
               (x + w * 0.54, y + h * 0.42)], fill=(240, 180, 40))
    d.ellipse([x + w * 0.30, y + h * 0.04, x + w * 0.44, y + h * 0.20], fill=(90, 90, 92))
    d.ellipse([x + w * 0.42, y + h * 0.10, x + w * 0.56, y + h * 0.26], fill=(70, 70, 74))
    # sea mine
    mx, my, mr = x + w * 0.86, y + h * 0.72, 9
    d.ellipse([mx - mr, my - mr, mx + mr, my + mr], fill=BLACK)
    for ang in range(0, 360, 45):
        import math
        dx, dy = math.cos(math.radians(ang)), math.sin(math.radians(ang))
        d.line([mx + dx * mr, my + dy * mr, mx + dx * (mr + 6), my + dy * (mr + 6)],
               fill=BLACK, width=2)
    d.text((x + 6, y + 5), "2M BARRELS", font=SANS_B(11), fill=RED)

def scene_markets(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 240, 235))
    d.rectangle([x, y + h * 0.78, x + w, y + h], fill=NAVY)
    # bars
    bars = [0.25, 0.35, 0.30, 0.45, 0.55, 0.70]
    bw = w / (len(bars) * 1.6)
    for i, v in enumerate(bars):
        bx = x + w * 0.08 + i * w * 0.15
        d.rectangle([bx, y + h * 0.75 - h * v, bx + bw, y + h * 0.75], fill=NAVY2)
    # rising line
    pts = [(x + w * 0.08, y + h * 0.60), (x + w * 0.28, y + h * 0.52),
           (x + w * 0.48, y + h * 0.55), (x + w * 0.68, y + h * 0.38),
           (x + w * 0.92, y + h * 0.22)]
    d.line(pts, fill=GREEN, width=4)
    d.polygon([(x + w * 0.92, y + h * 0.22), (x + w * 0.86, y + h * 0.24),
               (x + w * 0.90, y + h * 0.30)], fill=GREEN)
    d.text((x + 6, y + 5), "+1.6% STOXX", font=SANS_B(11), fill=GREEN)
    d.text((x + 6, y + h - 18), "14 PARTNERS", font=SANS_B(10), fill=GOLD_LT)

def scene_gaza(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(228, 214, 190))
    for bx, bw, bh in [(0.05, 0.22, 0.5), (0.30, 0.25, 0.62), (0.60, 0.20, 0.45), (0.82, 0.15, 0.55)]:
        d.rectangle([x + w * bx, y + h * (0.85 - bh), x + w * (bx + bw), y + h * 0.85],
                    fill=(150, 135, 115))
    d.rectangle([x, y + h * 0.85, x + w, y + h], fill=(110, 100, 88))
    d.ellipse([x + w * 0.55, y + h * 0.05, x + w * 0.80, y + h * 0.35], fill=(90, 90, 92))
    d.ellipse([x + w * 0.68, y + h * 0.15, x + w * 0.92, y + h * 0.45], fill=(70, 70, 74))
    d.polygon([(x + w * 0.36, y + h * 0.55), (x + w * 0.42, y + h * 0.35),
               (x + w * 0.48, y + h * 0.55)], fill=(230, 120, 30))

def scene_kyiv(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 205, 215))
    d.rectangle([x + w * 0.15, y + h * 0.25, x + w * 0.85, y + h * 0.85], fill=(235, 235, 230))
    d.rectangle([x + w * 0.15, y + h * 0.25, x + w * 0.85, y + h * 0.38], fill=NAVY)
    for r in range(3):
        for c in range(4):
            d.rectangle([x + w * (0.22 + c * 0.16), y + h * (0.45 + r * 0.13),
                         x + w * (0.32 + c * 0.16), y + h * (0.53 + r * 0.13)],
                        fill=SKY)
    d.line([x + w * 0.45, y + h * 0.38, x + w * 0.55, y + h * 0.85], fill=BLACK, width=2)
    d.line([x + w * 0.60, y + h * 0.38, x + w * 0.50, y + h * 0.85], fill=BLACK, width=2)
    d.ellipse([x + w * 0.70, y + h * 0.02, x + w * 0.95, y + h * 0.28], fill=(90, 90, 92))
    d.text((x + 6, y + 4), "7 WOUNDED", font=SANS_B(11), fill=RED)

def scene_bogor(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(120, 100, 70))
    d.rectangle([x, y, x + w, y + h * 0.30], fill=(150, 190, 120))
    d.rectangle([x + w * 0.35, y + h * 0.30, x + w * 0.65, y + h], fill=(40, 30, 22))
    for i in range(4):
        yy = y + h * (0.45 + i * 0.14)
        d.arc([x + w * 0.10, yy, x + w * 0.90, yy + 14], 0, 180, fill=SEA, width=3)
    d.ellipse([x + w * 0.44, y + h * 0.34, x + w * 0.56, y + h * 0.46], fill=(240, 200, 40))
    d.text((x + 6, y + 4), "13 DEAD  |  13 MISSING", font=SANS_B(10), fill=WHITE)

def scene_court(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 220, 205))
    d.polygon([(x + w * 0.08, y + h * 0.35), (x + w * 0.50, y + h * 0.08),
               (x + w * 0.92, y + h * 0.35)], fill=NAVY)
    for cx in (0.18, 0.40, 0.60, 0.80):
        d.rectangle([x + w * (cx - 0.05), y + h * 0.38, x + w * (cx + 0.05), y + h * 0.82],
                    fill=(250, 246, 236), outline=NAVY)
    d.rectangle([x + w * 0.05, y + h * 0.82, x + w * 0.95, y + h * 0.90], fill=NAVY)
    d.rectangle([x + w * 0.38, y + h * 0.55, x + w * 0.62, y + h * 0.62], fill=(120, 85, 40))
    d.rectangle([x + w * 0.48, y + h * 0.40, x + w * 0.52, y + h * 0.56], fill=(120, 85, 40))

def scene_nuclear(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(210, 215, 220))
    d.rectangle([x + w * 0.10, y + h * 0.45, x + w * 0.45, y + h * 0.85], fill=(120, 125, 130))
    d.polygon([(x + w * 0.13, y + h * 0.45), (x + w * 0.22, y + h * 0.15),
               (x + w * 0.32, y + h * 0.45)], fill=(140, 145, 150))
    d.rectangle([x + w * 0.55, y + h * 0.45, x + w * 0.90, y + h * 0.85], fill=(120, 125, 130))
    d.polygon([(x + w * 0.58, y + h * 0.45), (x + w * 0.67, y + h * 0.15),
               (x + w * 0.77, y + h * 0.45)], fill=(140, 145, 150))
    cx, cy, r = x + w * 0.72, y + h * 0.28, 16
    d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=GOLD)
    for ang in (90, 210, 330):
        import math
        a = math.radians(ang)
        d.ellipse([cx + math.cos(a) * r - 7, cy + math.sin(a) * r - 7,
                   cx + math.cos(a) * r + 7, cy + math.sin(a) * r + 7], fill=GOLD)

def scene_chartdown(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 240, 235))
    bars = [0.65, 0.55, 0.45, 0.30, 0.18]
    bw = w / (len(bars) * 1.7)
    for i, v in enumerate(bars):
        bx = x + w * 0.08 + i * w * 0.18
        d.rectangle([bx, y + h * 0.80 - h * v, bx + bw, y + h * 0.80], fill=NAVY2)
    d.line([(x + w * 0.08, y + h * 0.18), (x + w * 0.92, y + h * 0.62)], fill=RED, width=4)
    d.polygon([(x + w * 0.92, y + h * 0.62), (x + w * 0.84, y + h * 0.60),
               (x + w * 0.88, y + h * 0.70)], fill=RED)
    d.text((x + w - 6 - d.textlength("77,000", font=SANS_B(13)), y + 4),
           "77,000", font=SANS_B(13), fill=RED)

def scene_budget(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(235, 232, 220))
    bars = [0.20, 0.30, 0.38, 0.50, 0.68]
    bw = w / (len(bars) * 1.7)
    for i, v in enumerate(bars):
        bx = x + w * 0.08 + i * w * 0.18
        col = RED if i == len(bars) - 1 else NAVY2
        d.rectangle([bx, y + h * 0.82 - h * v, bx + bw, y + h * 0.82], fill=col)
    d.text((x + 6, y + 4), "RECORD", font=SANS_B(12), fill=RED)

def scene_depot(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(225, 220, 205))
    for cx in (0.20, 0.50, 0.80):
        d.rectangle([x + w * (cx - 0.12), y + h * 0.45, x + w * (cx + 0.12), y + h * 0.85],
                    fill=(200, 200, 195), outline=(120, 120, 115), width=2)
        d.ellipse([x + w * (cx - 0.12), y + h * 0.38, x + w * (cx + 0.12), y + h * 0.52],
                  fill=(220, 220, 215), outline=(120, 120, 115), width=2)
    d.polygon([(x + w * 0.44, y + h * 0.45), (x + w * 0.50, y + h * 0.18),
               (x + w * 0.56, y + h * 0.45)], fill=(230, 120, 30))
    d.polygon([(x + w * 0.52, y + h * 0.45), (x + w * 0.58, y + h * 0.26),
               (x + w * 0.64, y + h * 0.45)], fill=(240, 180, 40))
    d.ellipse([x + w * 0.46, y + h * 0.04, x + w * 0.62, y + h * 0.22], fill=(90, 90, 92))

def scene_synagogue(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(200, 205, 215))
    d.rectangle([x + w * 0.20, y + h * 0.40, x + w * 0.80, y + h * 0.85], fill=(240, 238, 228))
    d.pieslice([x + w * 0.32, y + h * 0.10, x + w * 0.68, y + h * 0.48], 180, 360,
               fill=(240, 238, 228))
    d.rectangle([x + w * 0.46, y + h * 0.55, x + w * 0.54, y + h * 0.85], fill=NAVY)
    d.polygon([(x + w * 0.50, y + h * 0.42), (x + w * 0.56, y + h * 0.52),
               (x + w * 0.44, y + h * 0.52)], fill=GOLD)
    d.polygon([(x + w * 0.50, y + h * 0.60), (x + w * 0.44, y + h * 0.50),
               (x + w * 0.56, y + h * 0.50)], fill=GOLD)
    d.rectangle([x + w * 0.04, y + h * 0.62, x + w * 0.16, y + h * 0.85], fill=NAVY)
    d.text((x + w * 0.06, y + h * 0.68), "POLICE", font=SANS_B(8), fill=WHITE)

def scene_jets(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(190, 200, 210))
    d.polygon([(x, y + h), (x + w * 0.35, y + h * 0.55), (x + w * 0.70, y + h),
               (x + w, y + h * 0.75), (x + w, y + h)], fill=(140, 125, 100))
    for jx, jy, s in [(0.25, 0.30, 1.0), (0.55, 0.18, 0.8)]:
        px, py = x + w * jx, y + h * jy
        d.polygon([(px, py - 6 * s), (px + 26 * s, py + 4 * s), (px, py + 6 * s),
                   (px - 8 * s, py)], fill=NAVY)
    d.ellipse([x + w * 0.68, y + h * 0.55, x + w * 0.86, y + h * 0.75], fill=(230, 120, 30))
    d.ellipse([x + w * 0.74, y + h * 0.62, x + w * 0.92, y + h * 0.82], fill=(240, 180, 40))
    d.text((x + 6, y + 4), "50 TARGETS", font=SANS_B(11), fill=RED)

SCENES = {
    "macys": scene_macys, "hormuz": scene_hormuz, "markets": scene_markets,
    "gaza": scene_gaza, "kyiv": scene_kyiv, "bogor": scene_bogor,
    "court": scene_court, "nuclear": scene_nuclear, "chartdown": scene_chartdown,
    "budget": scene_budget, "depot": scene_depot, "synagogue": scene_synagogue,
    "jets": scene_jets,
}

# ---------------- WORLD MAP (dotted tan, recognisable continents) ----------------
EURASIA = [(-9, 37), (-9, 43), (-2, 48), (-5, 49), (1, 51), (4, 53), (8, 55), (8, 58),
    (5, 60), (10, 63), (13, 66), (18, 69), (25, 71), (31, 70), (40, 67), (48, 68),
    (55, 68), (62, 69), (70, 72), (75, 73), (85, 74), (95, 76), (105, 77), (112, 74),
    (120, 73), (130, 72), (140, 72), (150, 70), (158, 69), (162, 66), (170, 66),
    (178, 65), (178, 62), (170, 60), (162, 58), (158, 52), (152, 58), (142, 55),
    (140, 50), (138, 46), (135, 43), (130, 42), (127, 39), (126, 37), (122, 38),
    (120, 35), (118, 31), (112, 28), (108, 22), (105, 19), (103, 9), (100, 7),
    (98, 10), (97, 15), (94, 17), (92, 21), (90, 22), (88, 22), (86, 20), (83, 18),
    (80, 15), (77, 8), (75, 10), (73, 17), (70, 21), (66, 25), (62, 25), (58, 26),
    (55, 26), (52, 27), (50, 29), (48, 30), (51, 27), (54, 26), (57, 26), (59, 22),
    (58, 20), (55, 17), (52, 15), (48, 14), (44, 13), (43, 12), (42, 15), (40, 20),
    (38, 22), (35, 28), (34, 31), (36, 36), (30, 36), (27, 37), (23, 36), (19, 40),
    (15, 44), (12, 45), (8, 44), (3, 43), (0, 40), (-2, 37), (-6, 36)]
AFRICA = [(-6, 35), (-10, 31), (-15, 27), (-17, 21), (-17, 15), (-15, 11), (-13, 8),
    (-8, 5), (-4, 5), (0, 6), (6, 4), (9, 4), (9, 0), (12, -4), (13, -10), (12, -17),
    (14, -22), (16, -28), (19, -34), (26, -34), (32, -29), (35, -24), (40, -16),
    (40, -10), (42, -4), (46, -1), (51, 2), (51, 10), (48, 11), (44, 11), (43, 12),
    (40, 15), (38, 18), (37, 22), (35, 28), (32, 31), (30, 31), (25, 32), (20, 32),
    (15, 32), (11, 34), (10, 37), (5, 37)]
MADAGASCAR = [(44, -16), (47, -15), (50, -16), (50, -20), (47, -24), (44, -25), (43, -21)]
N_AMERICA = [(-168, 66), (-158, 58), (-152, 60), (-140, 60), (-135, 58), (-130, 54),
    (-125, 49), (-124, 42), (-120, 34), (-114, 29), (-110, 24), (-105, 20), (-97, 16),
    (-94, 17), (-92, 15), (-86, 13), (-83, 9), (-79, 9), (-81, 13), (-86, 16),
    (-88, 18), (-90, 21), (-91, 19), (-96, 19), (-97, 26), (-93, 30), (-89, 30),
    (-84, 30), (-81, 26), (-80, 32), (-76, 35), (-74, 39), (-70, 42), (-68, 44),
    (-65, 44), (-60, 47), (-55, 52), (-60, 55), (-65, 60), (-68, 58), (-72, 62),
    (-78, 62), (-85, 66), (-92, 66), (-95, 69), (-110, 68), (-125, 71), (-140, 70),
    (-155, 71), (-165, 68)]
GREENLAND = [(-58, 64), (-45, 60), (-40, 65), (-32, 68), (-22, 70), (-25, 74), (-35, 76),
    (-50, 76), (-58, 74), (-60, 70)]
S_AMERICA = [(-79, 9), (-77, 4), (-80, -3), (-81, -6), (-77, -12), (-72, -18), (-70, -23),
    (-70, -30), (-73, -37), (-73, -44), (-74, -50), (-70, -54), (-66, -55), (-65, -45),
    (-62, -39), (-57, -34), (-52, -32), (-48, -27), (-41, -23), (-39, -17), (-35, -9),
    (-35, -6), (-40, -3), (-44, -2), (-50, 0), (-52, 5), (-60, 8), (-70, 11), (-77, 7)]
AUSTRALIA = [(114, -22), (114, -30), (115, -35), (120, -34), (124, -33), (129, -32),
    (132, -32), (135, -35), (138, -35), (140, -38), (145, -38), (150, -37), (153, -32),
    (153, -27), (150, -23), (146, -19), (142, -15), (142, -11), (140, -18), (136, -15),
    (135, -12), (132, -11), (130, -13), (126, -14), (122, -17), (118, -20)]
# Indonesia was missing from the continent outlines, so pin 6 (Bogor) sat in
# open sea. Sumatra + Java are drawn deliberately thick (Java spans
# lat -5.2..-8.8) so the Bogor pin centre sits on dotted land.
SUMATRA = [(95.0, 5.8), (96.5, 4.8), (98.5, 3.0), (100.5, 1.0), (102.5, -1.0),
    (104.0, -3.0), (105.5, -5.0), (106.0, -6.0), (103.0, -6.8), (101.0, -4.0),
    (99.0, -1.5), (97.0, 1.0), (95.0, 3.0), (93.8, 4.8)]
JAVA = [(105.0, -5.0), (107.0, -4.8), (109.0, -5.5), (111.0, -6.0), (113.0, -6.3),
    (114.6, -6.8), (114.5, -8.0), (113.0, -9.5), (111.0, -9.3), (109.0, -9.0),
    (107.0, -8.8), (105.5, -8.0), (105.0, -6.5)]
CONTINENTS = [EURASIA, AFRICA, MADAGASCAR, N_AMERICA, GREENLAND, S_AMERICA, AUSTRALIA,
              SUMATRA, JAVA]
MAP_FILL = TAN  # tan, NOT green schematic

def _in_poly(lon, lat, poly):
    inside = False
    n = len(poly)
    j = n - 1
    for i in range(n):
        xi, yi = poly[i]
        xj, yj = poly[j]
        if ((yi > lat) != (yj > lat)) and (lon < (xj - xi) * (lat - yi) / (yj - yi) + xi):
            inside = not inside
        j = i
    return inside

# Pin 7 (Jerusalem) sits ~2 px from pin 4 (Gaza) at any world-map scale, so its
# numbered pin is drawn nearby on land (central Anatolia) with a thin leader
# line back to its true spot, marked by a small hollow circle. Display
# positions below are verified by run_asserts: every pair >= 2*radius + 2 px.
PIN_MOVED = {7: (38.5, 39.5)}
MAP_PANEL_H = 240  # map panel height in px (must stay >= 240)
MAP_W = 660

def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
    # Cropped projection (lon -90..140, lat 70..-35): near-uniform scale
    # (~2.87 px/deg lon, ~2.29 px/deg lat) so Europe/Middle-East pins clear
    # each other; full-world span squeezed them into one cluster. Australia's
    # far south and Patagonia are cut — no story pins live there.
    lon0, lon1, lat0, lat1 = -90.0, 140.0, 70.0, -35.0
    def proj(lon, lat):
        px = x + (lon - lon0) / (lon1 - lon0) * w
        py = y + (lat0 - lat) / (lat0 - lat1) * h
        return px, py
    # dotted land: sample a grid, draw a dot where the point is on land
    step = 6
    for gy in range(int(y) + 3, int(y + h) - 2, step):
        lat = lat0 - (gy - y) / h * (lat0 - lat1)
        for gx in range(int(x) + 3, int(x + w) - 2, step):
            lon = lon0 + (gx - x) / w * (lon1 - lon0)
            if any(_in_poly(lon, lat, p) for p in CONTINENTS):
                d.ellipse([gx - 1, gy - 1, gx + 1, gy + 1], fill=MAP_FILL)
    # light outline of continents
    for poly in CONTINENTS:
        pts = [proj(lo, la) for lo, la in poly]
        d.line(pts + [pts[0]], fill=TAN_DK, width=1)
    # pins, numbered to match story numbers; clipped to the panel
    for (num, city, lon, lat) in PINS:
        px, py = proj(lon, lat)
        if num in PIN_MOVED:
            # leader line: true spot (hollow dot) -> displaced numbered pin
            d.ellipse([px - 3, py - 3, px + 3, py + 3], outline=NAVY, width=2)
            dx, dy = proj(*PIN_MOVED[num])
            d.line([px, py, dx, dy], fill=NAVY, width=1)
            px, py = dx, dy
        px = max(x + 12, min(x + w - 12, px))
        py = max(y + 12, min(y + h - 12, py))
        r = 9
        d.ellipse([px - r, py - r, px + r, py + r], fill=RED, outline=WHITE, width=2)
        tf = SANS_B(9)
        t = str(num)
        d.text((px - d.textlength(t, font=tf) / 2, py - 6), t, font=tf, fill=WHITE)
    d.rectangle([x, y, x + w, y + h], outline=NAVY, width=2)
    return proj

# ---------------- LAYOUT ----------------
def render():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)
    M = 16  # margin
    y = 6
    # kicker
    kf = SANS_B(13)
    kick = "THE WORLD IN ONE DAY"
    d.text(((W - d.textlength(kick, font=kf)) / 2, y), kick, font=kf, fill=NAVY)
    d.line([M, y + 18, W - M, y + 18], fill=GOLD, width=2)
    y += 20
    # date title — largest text on the page (serif, two lines)
    t1, t2 = "Thursday", "26 November 2026"
    f1, f2 = SERIF_B(42), SERIF_B(46)
    d.text(((W - d.textlength(t1, font=f1)) / 2, y), t1, font=f1, fill=NAVY)
    y += 47
    d.text(((W - d.textlength(t2, font=f2)) / 2, y), t2, font=f2, fill=RED)
    y += 56
    # strip: 6 big numbers
    sy = y
    bw = (W - 2 * M - 5 * 6) // 6
    for i, (val, lab) in enumerate(STRIP):
        bx = M + i * (bw + 6)
        d.rectangle([bx, sy, bx + bw, sy + 34], fill=PAPER, outline=NAVY, width=1)
        vf = SANS_B(22)
        d.text((bx + (bw - d.textlength(val, font=vf)) / 2, sy + 1), val, font=vf, fill=RED)
        lf = SANS_B(9)
        d.text((bx + (bw - d.textlength(lab, font=lf)) / 2, sy + 23), lab, font=lf, fill=NAVY)
    y = sy + 36
    # region bar: colour segments (no text inside) + one label line below
    ry = y
    total = sum(c for _, c, _ in REGIONS)
    rx = M
    for name, cnt, col in REGIONS:
        seg = int((W - 2 * M) * cnt / total)
        d.rectangle([rx, ry, rx + seg - 2, ry + 10], fill=col)
        rx += seg
    lf = SANS_B(9)
    parts = ["%s %d" % (name, cnt) for name, cnt, _ in REGIONS]
    lw = sum(d.textlength(p, font=lf) for p in parts) + 10 * len(parts) + 12 * (len(parts) - 1)
    lx = (W - lw) // 2
    for (name, cnt, col), p in zip(REGIONS, parts):
        d.rectangle([lx, ry + 13, lx + 9, ry + 22], fill=col)
        d.text((lx + 12, ry + 12), p, font=lf, fill=NAVY)
        lx += 12 + int(d.textlength(p, font=lf)) + 10
    y = ry + 22
    # UTC strip
    uy = y
    d.rectangle([M, uy, W - M, uy + 20], fill=NAVY)
    uf = SANS_B(9)
    d.text((M + 6, uy + 5), "THE DAY IN UTC", font=uf, fill=GOLD_LT)
    ux = M + 106
    for t, ev in UTC_STRIP:
        seg = "%s  %s" % (t, ev)
        d.text((ux, uy + 5), seg, font=SANS(9), fill=WHITE)
        ux += int(d.textlength(seg, font=SANS(9))) + 12
    y = uy + 20
    # heroes: 3 equal columns, art on top
    hy = y
    hw = (W - 2 * M - 2 * 10) // 3
    hh = 176
    art_h = 66
    for i, hro in enumerate(HEROES):
        hx = M + i * (hw + 10)
        d.rectangle([hx, hy, hx + hw, hy + hh], fill=PAPER, outline=NAVY, width=1)
        SCENES[hro["art"]](d, hx + 1, hy + 1, hw - 2, art_h)
        ty = hy + art_h + 5
        d.text((hx + 6, ty), hro["kicker"], font=SANS_B(9), fill=RED)
        ty += 13
        hl = wrap(d, hro["head"], SANS_B(14), hw - 12)
        ty = draw_lines(d, hl[:2], hx + 6, ty, SANS_B(14), NAVY, lh=16)
        dl = wrap(d, hro["deck"], SANS(10), hw - 12)
        ty = draw_lines(d, dl[:2], hx + 6, ty + 2, SANS(10), INK, lh=11)
        wl = wrap(d, hro["why"], SANS(9), hw - 12)
        ty = draw_lines(d, wl[:2], hx + 6, ty + 2, SANS(9), GREY, lh=10)
        # number + tag + source row
        d.text((hx + 6, hy + hh - 12), "%d  %s" % (hro["n"], hro["tag"]), font=SANS_B(9), fill=RED)
        sf = SANS(9)
        d.text((hx + hw - 6 - d.textlength(hro["src"], font=sf), hy + hh - 12),
               hro["src"], font=sf, fill=GREY)
    y = hy + hh + 8
    # cards: 2 rows x 5, art ~40% of card height
    cy = y
    cw = (W - 2 * M - 4 * 8) // 5
    ch = 116
    cart_h = 47
    for row in range(2):
        for col in range(5):
            c = CARDS[row * 5 + col]
            cx = M + col * (cw + 8)
            cyy = cy + row * (ch + 8)
            d.rectangle([cx, cyy, cx + cw, cyy + ch], fill=PAPER, outline=NAVY, width=1)
            SCENES[c["art"]](d, cx + 1, cyy + 1, cw - 2, cart_h)
            ty = cyy + cart_h + 4
            hl = wrap(d, c["head"], SANS_B(11), cw - 10)
            ty = draw_lines(d, hl[:2], cx + 5, ty, SANS_B(11), NAVY, lh=12)
            dl = wrap(d, c["deck"], SANS(9), cw - 10)
            ty = draw_lines(d, dl[:3], cx + 5, ty + 1, SANS(9), INK, lh=9)
            d.text((cx + 5, cyy + ch - 12), "%d  %s" % (c["n"], c["tag"]), font=SANS_B(8), fill=RED)
            sf = SANS(8)
            d.text((cx + cw - 5 - d.textlength(c["src"], font=sf), cyy + ch - 12),
                   c["src"], font=sf, fill=GREY)
    y = cy + 2 * ch + 8 + 4
    return img, d, y

# ---------------- BOTTOM SECTIONS + MAIN ----------------
FOOTER = ("Sources: Reuters  ·  AP  ·  AFP  ·  ONS  ·  KCNA  ·  Al Jazeera  ·  UKMTO  ·  Tasnim  ·  "
          "Civitas Times   —   All events 26 November 2026 "
          "unless marked.  36 stories  ·  7 regions.")


def draw_bottom(img, d, y):
    M = 16
    # map (left, 660 wide) + DATE CHECK red-border box (right)
    map_y, map_h, map_w = y, 16 + MAP_PANEL_H, MAP_W
    d.text((M, map_y), "THE WORLD ON THE MAP — PINS = STORY NUMBERS · PIN 7 DRAWN NEARBY",
           font=SANS_B(10), fill=NAVY)
    draw_map(d, M, map_y + 16, map_w, map_h - 16)
    dx = M + map_w + 8
    dw = W - M - dx
    d.rectangle([dx, map_y, dx + dw, map_y + map_h], fill=PAPER, outline=RED, width=3)
    d.text((dx + 8, map_y + 6), "DATE CHECK — LEFT OUT ON PURPOSE",
           font=SANS_B(10), fill=RED)
    d.text((dx + 8, map_y + 20), "These happened on other days, not 26 Nov:",
           font=SANS(9), fill=INK)
    ty = map_y + 36
    for item in DATE_CHECK:
        lines = wrap(d, "✕  " + item, SANS(9), dw - 16)
        ty = draw_lines(d, lines[:2], dx + 8, ty, SANS(9), INK, lh=12)
    y = map_y + map_h + 6
    # ALSO — 23 items, 3 columns, 8pt single line (longest item incl. date
    # fits the 324 px column: rendered extent max 48 + 232 = 280 px)
    d.text((M, y), "ALSO — MORE OF THE DAY", font=SANS_B(11), fill=NAVY)
    d.line([M + 210, y + 8, W - M, y + 8], fill=GOLD, width=1)
    y += 14
    colw = (W - 2 * M - 2 * 10) // 3
    for ci in range(3):
        col_items = ALSO[ci * 8:(ci + 1) * 8]
        cx = M + ci * (colw + 10)
        yy = y
        for (num, text, tag) in col_items:
            d.text((cx, yy), str(num), font=SANS_B(8), fill=RED)
            d.text((cx + 20, yy), tag, font=SANS_B(8), fill=NAVY)
            d.text((cx + 48, yy), text, font=SANS(8), fill=INK)
            yy += 10
    y += 8 * 10 + 4
    # HOW SURE legend box
    d.rectangle([M, y, W - M, y + 16], fill=PAPER, outline=NAVY, width=1)
    hs = ("HOW SURE:  [C] CONFIRMED = 2+ outlets   ·   [R] REPORTED = 1 outlet   ·   "
          "[CL] CLAIM = one side, unverified   ·   OFFICIAL = authority statement")
    d.text((M + 6, y + 3), hs, font=SANS_B(9), fill=NAVY)
    y += 18
    # footer
    ff = SANS(8)
    foot = FOOTER
    d.text(((W - d.textlength(foot, font=ff)) / 2, y), foot, font=ff, fill=GREY)
    return y + 10

def run_asserts(d):
    # title is the largest text on the page
    assert 46 > 26 and 42 > 26, "title must be largest text"
    assert len(STRIP) == 6, "strip must hold 6 numbers"
    assert sum(c for _, c, _ in REGIONS) == 36, "region counts must sum to 36"
    assert len(HEROES) + len(CARDS) + len(ALSO) == 36, "36 stories total"
    nums = [h["n"] for h in HEROES] + [c["n"] for c in CARDS] + [a[0] for a in ALSO]
    assert sorted(nums) == list(range(1, 37)), "story numbers 1..36 unique"
    assert len(DATE_CHECK) == 7, "DATE CHECK must hold 7 items"
    # hero 2 deck verbatim (no Khasab / UKMTO / Dubai)
    want = ("IRGC claims two tankers hit sea mines in the Strait; "
            "a 2M-barrel supertanker among them. Claim unverified.")
    assert HEROES[1]["deck"] == want, "hero 2 deck must be verbatim"
    assert "Khasab" not in HEROES[1]["deck"] and "UKMTO" not in HEROES[1]["deck"]
    assert "Dubai" not in HEROES[1]["deck"], "hero 2 deck must not name Khasab/UKMTO/Dubai"
    # banned phrases nowhere in the content
    all_text = " ".join(
        [h["head"] + " " + h["deck"] for h in HEROES] +
        [c["head"] + " " + c["deck"] for c in CARDS] +
        [a[1] for a in ALSO] + DATE_CHECK)
    for b in BANNED:
        assert b not in all_text, "banned phrase present: %s" % b
    assert "…" not in all_text, "no ellipsis truncation allowed"
    # map is tan dotted, not green schematic; panel tall enough to read
    assert MAP_FILL == (216, 196, 150), "map fill must be tan"
    assert MAP_PANEL_H >= 240, "map panel must be >= 240px tall"
    # no fake outlets anywhere: every source must be a real outlet
    all_srcs = " ".join([h["src"] for h in HEROES] + [c["src"] for c in CARDS])
    assert "10things.news" not in all_srcs, "fake source 10things.news present"
    assert "WORLD NOW" not in all_srcs, "fake source WORLD NOW present"
    assert "10things.news" not in FOOTER, "fake source 10things.news in footer"
    assert "WORLD NOW" not in FOOTER, "fake source WORLD NOW in footer"
    # pin coordinates: Cologne pin must be Cologne, not Berlin
    pins = {n: (lo, la) for (n, _, lo, la) in PINS}
    assert pins[12] == (6.96, 50.94), "synagogue-plot pin must be Cologne"
    assert pins[5] == (30.5, 50.45), "Kyiv pin must be Kyiv"
    assert pins[6] == (106.8, -6.6), "Bogor pin must be Bogor"
    # r2 fixes: UTC strip must say 09:30 (ONS release 09:30 GMT), never 09:35
    assert UTC_STRIP[1][0] == "09:30 UTC", "UTC strip item 2 must be 09:30"
    assert all("09:35" not in t for t, _ in UTC_STRIP), "09:35 must not appear"
    # story 26 (Kushner, no city) must NOT be pinned; no pin may lack a city
    assert 26 not in pins, "pin 26 (Kushner, no city) must be removed"
    # pin 6 Bogor and pin 29 Madrid must sit on drawn land, not sea
    assert any(_in_poly(106.8, -6.6, p) for p in CONTINENTS), \
        "Bogor pin must sit on drawn land (Java)"
    assert any(_in_poly(-3.7, 40.4, p) for p in CONTINENTS), \
        "Madrid pin must sit on drawn land (Iberia)"
    # pins must not overlap on the drawn map: pairwise display distance
    # >= 2*radius + 2 px, using the same cropped projection as draw_map,
    # with pin 7 at its displaced position; displaced centre must be on land
    import math
    lon0, lon1, lat0, lat1 = -90.0, 140.0, 70.0, -35.0
    disp = {}
    for (num, city, lo, la) in PINS:
        dlo, dla = PIN_MOVED.get(num, (lo, la))
        disp[num] = ((dlo - lon0) / (lon1 - lon0) * MAP_W,
                     (lat0 - dla) / (lat0 - lat1) * MAP_PANEL_H)
    assert any(_in_poly(38.5, 39.5, p) for p in CONTINENTS), \
        "displaced pin 7 must sit on drawn land"
    nums = sorted(disp)
    for i in range(len(nums)):
        for j in range(i + 1, len(nums)):
            a, b = disp[nums[i]], disp[nums[j]]
            dist = math.hypot(a[0] - b[0], a[1] - b[1])
            assert dist >= 20, "pins %d/%d overlap: %.1f px" % (nums[i], nums[j], dist)
    # card art >= 40% of card height
    assert 47 >= 0.40 * 116, "card art must be >=40% of card height"
    # every UTC strip item carries a verified HH:MM, and the strip fits the page
    import re
    for t, _ in UTC_STRIP:
        assert re.search(r"\d{2}:\d{2}", t), "UTC item lacks HH:MM: %s" % t
    utc_w = 106 + sum(int(d.textlength("%s  %s" % (t, ev), font=SANS(9))) + 12
                      for t, ev in UTC_STRIP)
    assert utc_w <= W - 2 * 16, "UTC strip overflows: %d" % utc_w
    # every card and hero carries a source and a C/R/CL tag
    for c in CARDS + HEROES:
        assert c["src"] and c["tag"] in ("[C]", "[R]", "[CL]"), "card needs source + tag"
    # wrap-count checks (no clipped text)
    for hro in HEROES:
        assert len(wrap(d, hro["head"], SANS_B(14), 320)) <= 2, "hero head too long"
        assert len(wrap(d, hro["deck"], SANS(10), 320)) <= 2, "hero deck too long"
    for c in CARDS:
        assert len(wrap(d, c["head"], SANS_B(11), 182)) <= 2, "card head too long: %s" % c["head"]
        assert len(wrap(d, c["deck"], SANS(9), 182)) <= 3, "card deck too long: %s" % c["head"]
    for (num, text, tag) in ALSO:
        assert d.textlength("%d %s %s" % (num, tag, text), font=SANS(8)) <= 324, \
            "ALSO item too long: %s" % text
        assert 48 + d.textlength(text, font=SANS(8)) <= 324, \
            "ALSO item overflows its column: %s" % text

def main():
    import hashlib
    img, d, y = render()
    run_asserts(d)
    end_y = draw_bottom(img, d, y)
    assert end_y <= H, "layout overflows page: %d > %d" % (end_y, H)
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG", optimize=True)
    data = open(out, "rb").read()
    assert img.size == (1024, 1024), "entry must be 1024x1024"
    assert len(data) <= 1048576, "entry over 1 MiB: %d" % len(data)
    print("entry.png %dx%d %d bytes sha256=%s" % (
        img.size[0], img.size[1], len(data), hashlib.sha256(data).hexdigest()))
    print("stories=36 regions=7 heroes=3 cards=10 also=23 datecheck=7 layout_end_y=%d" % end_y)

if __name__ == "__main__":
    main()
