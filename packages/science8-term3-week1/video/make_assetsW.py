#!/usr/bin/env python3
"""Static still assets for the WEEKLY episode (Science 8 T3W1).
All 1280x720 PIL cards/diagrams. No animation — single stills only.
Content is copied from the checked package: ILAW session titles, Card A/B/C/D/E
data + teacher key, tracking table. Schematic grid maps are drawn from the
lat/lon data itself (PAR polygon per PAGASA; key only commits to the 135E
eastern and 5N southern boundaries, both drawn exactly)."""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
W = f"{BASE}/scenesW"; os.makedirs(W, exist_ok=True)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(sz, bold=True):
    return ImageFont.truetype(FB if bold else FR, sz)

def center(d, text, y, f, fill):
    w = d.textlength(text, font=f)
    d.text(((1280 - w) / 2, y), text, font=f, fill=fill)

def wrap(text, f, maxw, d):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if d.textlength(t, font=f) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

NAVY = (11, 57, 84); YELLOW = (255, 210, 63); WHITE = (255, 255, 255)
SKY = (94, 184, 235); SEA = (24, 116, 184); INK = (25, 35, 45)

# ---------------------------------------------------------------- contents card
im = Image.new("RGB", (1280, 720), NAVY); d = ImageDraw.Draw(im)
center(d, "THIS WEEK", 46, font(44), YELLOW)
center(d, "Where Typhoons Are Born", 104, font(58), WHITE)
sessions = [
    ("SESSION 1", "Model the Typhoon Recipe"),
    ("SESSION 2", "Investigate How a Storm Grows"),
    ("SESSION 3", "Compare Cases on the Map"),
    ("SESSION 4", "Test an Explanation: The PAR"),
    ("SESSION 5", "Apply and Assess: First Track"),
]
y = 218
for tag, title in sessions:
    d.rounded_rectangle([190, y, 1090, y + 78], radius=16, fill=(255, 255, 255))
    d.text((222, y + 22), tag, font=font(30), fill=NAVY)
    d.text((470, y + 22), title, font=font(30), fill=INK)
    y += 94
im.save(f"{W}/contents.png")

# ---------------------------------------------------------------- session cards
CARD_COLORS = [(14, 116, 172), (22, 138, 90), (194, 84, 22), (109, 62, 163), (178, 34, 52)]
for i, ((tag, title), bg) in enumerate(zip(sessions, CARD_COLORS), 1):
    im = Image.new("RGB", (1280, 720), bg); d = ImageDraw.Draw(im)
    center(d, tag, 208, font(54), (255, 255, 255))
    d.rounded_rectangle([70, 300, 1210, 452], radius=36, fill=WHITE)
    f = font(58)
    while d.textlength(title, font=f) > 1060 and f.size > 28: f = font(f.size - 4)
    center(d, title, 376 - f.size // 2, f, bg)
    center(d, "Science 8  -  Term 3  -  Week 1", 500, font(30), (255, 255, 255))
    im.save(f"{W}/session-{i}.png")

# ---------------------------------------------------------------- recap cards
RECAPS = [
    ["Warm ocean water (26.5 C or warmer) is the FUEL",
     "Five conditions: warm water, disturbance, moist air,",
     "Coriolis spin, weak wind shear - ALL must be present"],
    ["Stages: disturbance > depression > storm >",
     "severe tropical storm > typhoon > super typhoon",
     "Eye = calm center - Eyewall = MOST DANGEROUS part"],
    ["The warm Pacific warm pool lies beside the Philippines",
     "We sit in the 5-20 degrees N typhoon band",
     "Card B grew, Card C fizzled - the conditions decide"],
    ["PAR = PAGASA's watch zone over the ocean",
     "Entry into the PAR: local name + bulletins begin",
     "Judge points from the boundary itself (135 E, 5 N)"],
    ["Plot the points, connect them, mark the PAR entry",
     "Our practice system entered between Points 1 and 2",
     "Week chain: conditions > growth > proneness > PAR"],
]
for i, lines in enumerate(RECAPS, 1):
    im = Image.new("RGB", (1280, 720), (247, 250, 252)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1280, 110], fill=NAVY)
    center(d, f"SESSION {i} - TODAY WE LEARNED...", 30, font(46), WHITE)
    y = 168
    for ln in lines:
        d.ellipse([90, y + 14, 114, y + 38], fill=(232, 135, 30))
        d.text((140, y), ln, font=font(37), fill=INK)
        y += 78
    d.rounded_rectangle([290, 560, 990, 656], radius=24, fill=YELLOW)
    center(d, "Back to you, class!", 584, font(42), NAVY)
    im.save(f"{W}/recap-{i}.png")

# ---------------------------------------------------------------- recipe card (Card A)
im = Image.new("RGB", (1280, 720), (247, 250, 252)); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 1280, 96], fill=NAVY)
center(d, "CARD A - THE TYPHOON RECIPE", 24, font(44), WHITE)
rows = [
    ("1. Warm ocean water", "26.5 C or warmer - the FUEL"),
    ("2. A disturbance", "a starting swirl - the seed"),
    ("3. Moist air", "rising air keeps making clouds"),
    ("4. Distance from the equator", "Coriolis effect can spin it"),
    ("5. Weak wind shear", "the storm is not torn apart"),
]
y = 128
for cond, why in rows:
    d.rounded_rectangle([60, y, 1220, y + 100], radius=16, fill=(227, 240, 248))
    d.text((88, y + 30), cond, font=font(36), fill=NAVY)
    f = font(33)
    while d.textlength(why, font=f) > 560 and f.size > 20: f = font(f.size - 2)
    d.text((1220 - d.textlength(why, font=f) - 28, y + 32), why, font=f, fill=INK)
    y += 112
im.save(f"{W}/recipe-card.png")

# ---------------------------------------------------------------- case cards B & C
def case_card(fname, title, bg, lines):
    im = Image.new("RGB", (1280, 720), (247, 250, 252)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1280, 110], fill=bg)
    center(d, title, 30, font(44), WHITE)
    y = 160
    for ln in lines:
        for sub in wrap(ln, font(40), 1080, d):
            d.text((100, y), sub, font=font(40), fill=INK); y += 56
        y += 26
    im.save(f"{W}/{fname}")

case_card("case-b.png", "CASE B - A DISTURBANCE THAT GREW", (22, 138, 90), [
    "East of Mindanao - 12 degrees N",
    "Sea surface: 29 C (warm!)",
    "Moist air - Weak upper winds",
    "Over 3 days: low-pressure area grows",
    "stronger and stronger - into a TYPHOON",
])
case_card("case-c.png", "CASE C - A DISTURBANCE THAT FIZZLED", (178, 34, 52), [
    "Near the equator - 2 degrees N",
    "Sea surface: 25 C",
    "Strong upper winds",
    "Within a day: the disturbance weakens",
    "and disappears. What was missing?",
])

# ---------------------------------------------------------------- week chain card
im = Image.new("RGB", (1280, 720), NAVY); d = ImageDraw.Draw(im)
center(d, "THE WEEK CHAIN", 60, font(54), YELLOW)
chain = [("1", "CONDITIONS", "the recipe"), ("2", "GROWTH", "stages + parts"),
         ("3", "WHY THE PH?", "map reasons"), ("4", "THE PAR", "the watch zone")]
x = 46
for num, big, small in chain:
    d.rounded_rectangle([x, 250, x + 272, 470], radius=22, fill=WHITE)
    center_in = x + 136
    t = num; w_ = d.textlength(t, font=font(44)); d.text((center_in - w_ / 2, 272), t, font=font(44), fill=(232, 135, 30))
    t = big; w_ = d.textlength(t, font=font(33)); d.text((center_in - w_ / 2, 336), t, font=font(33), fill=NAVY)
    t = small; w_ = d.textlength(t, font=font(26, bold=False)); d.text((center_in - w_ / 2, 392), t, font=font(26, bold=False), fill=INK)
    if num != "4":
        d.polygon([(x + 282, 338), (x + 282, 382), (x + 306, 360)], fill=YELLOW)
    x += 298
center(d, "Today we use ALL FOUR links at once", 540, font(38), WHITE)
im.save(f"{W}/chain-card.png")

# ---------------------------------------------------------------- schematic PAR grid
LON0, LON1, LAT0, LAT1 = 108, 148, 0, 28
PX0, PX1, PY0, PY1 = 150, 1180, 92, 636   # plot box: x lon, y lat (PY0 top = LAT1)
def xy(lon, lat):
    return (PX0 + (lon - LON0) / (LON1 - LON0) * (PX1 - PX0),
            PY0 + (LAT1 - lat) / (LAT1 - LAT0) * (PY1 - PY0))

PAR = [(120, 25), (135, 25), (135, 5), (115, 5), (115, 15), (120, 21)]

def grid_base(title):
    im = Image.new("RGB", (1280, 720), (247, 250, 252)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1280, 74], fill=NAVY)
    center(d, title, 16, font(38), WHITE)
    for lon in range(110, 146, 5):
        x, _ = xy(lon, 0)
        d.line([x, PY0, x, PY1], fill=(205, 216, 224), width=2)
        t = f"{lon} E"; w_ = d.textlength(t, font=font(22))
        d.text((x - w_ / 2, PY1 + 10), t, font=font(22), fill=INK)
    for lat in range(0, 29, 5):
        _, y = xy(0, lat)
        d.line([PX0, y, PX1, y], fill=(205, 216, 224), width=2)
        t = f"{lat} N"; w_ = d.textlength(t, font=font(22))
        d.text((PX0 - w_ - 10, y - 12), t, font=font(22), fill=INK)
    pts = [xy(lon, lat) for lon, lat in PAR] + [xy(*PAR[0])]
    for a, b in zip(pts, pts[1:]):
        # dashed red boundary
        import math
        dist = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(2, int(dist // 16))
        for i in range(n):
            t0, t1 = i / n, (i + 0.55) / n
            d.line([a[0] + (b[0] - a[0]) * t0, a[1] + (b[1] - a[1]) * t0,
                    a[0] + (b[0] - a[0]) * t1, a[1] + (b[1] - a[1]) * t1],
                   fill=(200, 30, 45), width=5)
    bx, by = xy(126.3, 8.2)
    d.polygon([(bx, by - 15), (bx + 5, by - 5), (bx + 16, by - 5), (bx + 7, by + 2),
               (bx + 10, by + 14), (bx, by + 7), (bx - 10, by + 14), (bx - 7, by + 2),
               (bx - 16, by - 5), (bx - 5, by - 5)], fill=(255, 170, 0), outline=INK)
    d.text((bx + 20, by - 12), "Bislig", font=font(24), fill=INK)
    t = "PAR boundary"; d.text((xy(135, 25)[0] - d.textlength(t, font=font(24)) - 12, xy(135, 25)[1] - 34), t, font=font(24), fill=(200, 30, 45))
    t = "Warm Pacific"; d.text((xy(146, 12)[0] - d.textlength(t, font=font(23)) - 4, xy(146, 12)[1]), t, font=font(23), fill=SEA)
    return im, d

im, d = grid_base("THE PAR - OUR WATCH ZONE (map grid)")
im.save(f"{W}/par-grid.png")

# Card D points on the grid
im, d = grid_base("CARD D - INSIDE OR OUTSIDE THE PAR?")
CARD_D = [("P1", 13, 128), ("P2", 8, 140), ("P3", 18, 122), ("P4", 3, 130)]
for name, lat, lon in CARD_D:
    x, y = xy(lon, lat)
    d.ellipse([x - 13, y - 13, x + 13, y + 13], fill=(14, 116, 172), outline=WHITE, width=3)
    d.text((x + 18, y - 14), f"{name}  {lat} N, {lon} E", font=font(25), fill=INK)
im.save(f"{W}/par-points.png")

# ---------------------------------------------------------------- track plots
TRACK = [(9.0, 138.0, "TD"), (10.0, 134.0, "TS"), (11.0, 131.0, "TY"),
         (12.0, 128.5, "TY"), (13.0, 126.0, "TY")]
for k in range(1, 6):
    im, d = grid_base(f"PLOTTING THE TRACK - POINT {k} OF 5")
    pts = [xy(lon, lat) for lat, lon, _ in TRACK[:k]]
    for a, b in zip(pts, pts[1:]):
        d.line([a, b], fill=(14, 116, 172), width=5)
    for i, ((lat, lon, cat), (x, y)) in enumerate(zip(TRACK[:k], pts), 1):
        d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(232, 135, 30), outline=WHITE, width=3)
        d.text((x - 8, y - 44), str(i), font=font(26), fill=INK)
        d.text((x + 16, y + 2), cat, font=font(22), fill=INK)
    im.save(f"{W}/track-{k}.png")

im, d = grid_base("THE FULL TRACK - WHERE DID IT ENTER THE PAR?")
pts = [xy(lon, lat) for lat, lon, _ in TRACK]
for a, b in zip(pts, pts[1:]):
    d.line([a, b], fill=(14, 116, 172), width=5)
for i, ((x, y),) in enumerate([(p,) for p in pts], 1):
    d.ellipse([x - 12, y - 12, x + 12, y + 12], fill=(232, 135, 30), outline=WHITE, width=3)
    d.text((x - 8, y - 44), str(i), font=font(26), fill=INK)
ex, ey = xy(135, 9.75)
d.ellipse([ex - 20, ey - 20, ex + 20, ey + 20], outline=(200, 30, 45), width=6)
d.text((ex - 66, ey + 30), "ENTERS PAR", font=font(25), fill=(200, 30, 45))
im.save(f"{W}/track-final.png")

# ---------------------------------------------------------------- track data table card
im = Image.new("RGB", (1280, 720), (247, 250, 252)); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 1280, 96], fill=NAVY)
center(d, "CARD E - TRACKING DATA (practice system)", 24, font(40), WHITE)
rows = [("Point", "Date / Time", "Latitude", "Longitude", "Category"),
        ("1", "Day 1 - 8:00 AM", "9.0 N", "138.0 E", "Tropical Depression"),
        ("2", "Day 1 - 8:00 PM", "10.0 N", "134.0 E", "Tropical Storm"),
        ("3", "Day 2 - 8:00 AM", "11.0 N", "131.0 E", "Typhoon"),
        ("4", "Day 2 - 8:00 PM", "12.0 N", "128.5 E", "Typhoon"),
        ("5", "Day 3 - 8:00 AM", "13.0 N", "126.0 E", "Typhoon")]
cols = [70, 240, 620, 800, 960]
y = 130
for r, row in enumerate(rows):
    if r == 0:
        d.rectangle([50, y, 1230, y + 62], fill=NAVY)
        for cx, cell in zip(cols, row):
            d.text((cx, y + 14), cell, font=font(27), fill=WHITE)
    else:
        d.rectangle([50, y, 1230, y + 62], fill=(227, 240, 248) if r % 2 else (255, 255, 255))
        for cx, cell in zip(cols, row):
            d.text((cx, y + 14), cell, font=font(27), fill=INK)
    y += 74
im.save(f"{W}/track-table.png")

# ---------------------------------------------------------------- outro card
im = Image.new("RGB", (1280, 720), NAVY); d = ImageDraw.Draw(im)
cx, cy = 640, 200
for r in range(130, 18, -16):
    d.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], outline=WHITE, width=8)
d.ellipse([cx - 18, cy - 12, cx + 18, cy + 12], fill=YELLOW)
center(d, "TUNE IN NEXT WEEK", 380, font(64), YELLOW)
center(d, "Tracing Typhoon Tracks", 470, font(56), WHITE)
center(d, "Science 8 - Term 3 - Week 2", 560, font(32), (170, 220, 245))
im.save(f"{W}/outro-week.png")

print("weekly assets done:", sorted(os.listdir(W)))
