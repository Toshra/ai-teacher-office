#!/usr/bin/env python3
"""Static still assets for Lente v4: title/chapter/outro cards + flat diagram stills.
All 1280x720. No animation anywhere — these are single stills."""
import os, math, shutil, glob
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
A4 = f"{BASE}/scenes4"
os.makedirs(A4, exist_ok=True)
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(sz, bold=True):
    return ImageFont.truetype(FB if bold else FR, sz)

def center(d, text, y, f, fill, stroke=0, stroke_fill=(0, 0, 0)):
    w = d.textlength(text, font=f)
    d.text(((1280 - w) / 2, y), text, font=f, fill=fill, stroke_width=stroke, stroke_fill=stroke_fill)

# rename generated host poses to stable names
for pat, name in [("*reyn-thinking-classroom*.png", "thinking.png"),
                  ("*reyn-surprised-typhoon*.png", "surprised.png"),
                  ("*reyn-waving-goodbye*.png", "waving.png")]:
    hits = glob.glob(f"{A4}/{pat}")
    if hits and not os.path.exists(f"{A4}/{name}"):
        shutil.copy(hits[0], f"{A4}/{name}")

NAVY = (11, 57, 84); YELLOW = (255, 210, 63); SKY = (94, 184, 235); SEA = (24, 116, 184)

# ---------- title card ----------
im = Image.new("RGB", (1280, 720), NAVY); d = ImageDraw.Draw(im)
# simple spiral motif
cx, cy = 640, 235
for r in range(150, 18, -16):
    d.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62], outline=(255, 255, 255), width=9)
d.ellipse([cx - 20, cy - 13, cx + 20, cy + 13], fill=YELLOW)
center(d, "TYPHOONS!", 400, font(120), YELLOW, stroke=3, stroke_fill=(0, 0, 0))
center(d, "Where They Are Born", 535, font(52), (255, 255, 255))
center(d, "Science 8  -  Term 3  -  Week 1", 615, font(30), (170, 220, 245))
im.save(f"{A4}/title.png")

# ---------- chapter cards ----------
CHAPTERS = [
    ("chapter-what.png",   "WHAT IS A TYPHOON?",      (14, 116, 172)),
    ("chapter-how.png",    "HOW A TYPHOON IS BORN",   (22, 138, 90)),
    ("chapter-stages.png", "GROWING UP: THE STAGES",  (194, 84, 22)),
    ("chapter-parts.png",  "PARTS OF A TYPHOON",      (109, 62, 163)),
    ("chapter-why.png",    "WHY THE PHILIPPINES?",    (178, 34, 52)),
    ("chapter-trivia.png", "TRIVIA TIME",             (232, 135, 30)),
    ("chapter-quiz.png",   "QUIZ TIME",               (178, 34, 52)),
]
for name, text, bg in CHAPTERS:
    im = Image.new("RGB", (1280, 720), bg); d = ImageDraw.Draw(im)
    d.rounded_rectangle([90, 250, 1190, 470], radius=36, fill=(255, 255, 255))
    f = font(64)
    while d.textlength(text, font=f) > 1040 and f.size > 30:
        f = font(f.size - 4)
    center(d, text, 360 - f.size // 2, f, bg)
    im.save(f"{A4}/{name}")

# ---------- condition diagram stills ----------
def sky_sea(d):
    d.rectangle([0, 0, 1280, 470], fill=SKY)
    d.rectangle([0, 470, 1280, 720], fill=SEA)
    d.ellipse([1060, 40, 1210, 190], fill=(255, 205, 40), outline=(255, 170, 0), width=6)

def banner(d, big, small):
    d.rounded_rectangle([140, 545, 1140, 690], radius=28, fill=(255, 255, 255))
    center(d, big, 568, font(56), NAVY)
    center(d, small, 640, font(30, bold=False), (60, 60, 60))

def cloud(d, x, y, s, fill=(255, 255, 255)):
    for dx, dy, r in [(-70, 20, 52), (0, -18, 70), (75, 18, 55), (0, 28, 62)]:
        d.ellipse([x + dx * s - r * s, y + dy * s - r * s, x + dx * s + r * s, y + dy * s + r * s], fill=fill)

# disturbance: cluster of grey thunderclouds starting to swirl
im = Image.new("RGB", (1280, 720), SKY); d = ImageDraw.Draw(im); sky_sea(d)
for (x, y, s) in [(330, 210, 1.1), (560, 160, 1.3), (790, 215, 1.05), (610, 300, 1.15)]:
    cloud(d, x, y, s, fill=(205, 214, 224))
d.polygon([(585, 330), (545, 430), (600, 430), (555, 520), (650, 405), (600, 405), (640, 330)], fill=(255, 205, 40))
d.arc([430, 120, 820, 420], start=20, end=300, fill=(255, 255, 255), width=10)
banner(d, "2  -  DISTURBANCE", "a cluster of thunderstorms starts the swirl")
im.save(f"{A4}/cond-disturbance.png")

# moist air: droplets + rising arrows over warm sea
im = Image.new("RGB", (1280, 720), SKY); d = ImageDraw.Draw(im); sky_sea(d)
for x in [300, 500, 700, 900]:
    d.line([x, 430, x, 240], fill=(255, 255, 255), width=12)
    d.polygon([(x - 22, 250), (x + 22, 250), (x, 205)], fill=(255, 255, 255))
for (x, y) in [(390, 330), (610, 290), (820, 350), (520, 180), (760, 170)]:
    d.ellipse([x - 13, y - 20, x + 13, y + 20], fill=(190, 230, 255), outline=(255, 255, 255), width=3)
cloud(d, 640, 130, 1.5)
banner(d, "3  -  MOIST AIR", "rising air keeps making clouds")
im.save(f"{A4}/cond-moist.png")

# coriolis: big circular arrows around a cloud spiral
im = Image.new("RGB", (1280, 720), SKY); d = ImageDraw.Draw(im); sky_sea(d)
for r, a0 in [(210, 300), (150, 120)]:
    d.arc([640 - r, 265 - r * 0.66, 640 + r, 265 + r * 0.66], start=a0, end=a0 + 250, fill=(255, 255, 255), width=13)
    ex = 640 + r * math.cos(math.radians(a0 + 250)); ey = 265 + r * 0.66 * math.sin(math.radians(a0 + 250))
    d.ellipse([ex - 16, ey - 16, ex + 16, ey + 16], fill=YELLOW)
cloud(d, 640, 265, 1.25)
banner(d, "4  -  CORIOLIS SPIN", "Earth's rotation turns the rising air")
im.save(f"{A4}/cond-coriolis.png")

# weak shear: even, parallel wind arrows
im = Image.new("RGB", (1280, 720), SKY); d = ImageDraw.Draw(im); sky_sea(d)
for y in [150, 250, 350]:
    d.line([250, y, 980, y], fill=(255, 255, 255), width=13)
    d.polygon([(980, y - 24), (980, y + 24), (1040, y)], fill=(255, 255, 255))
cloud(d, 620, 250, 1.0)
banner(d, "5  -  WEAK WIND SHEAR", "gentle winds let the storm stand tall")
im.save(f"{A4}/cond-shear.png")

# ---------- stage ladder ----------
im = Image.new("RGB", (1280, 720), (247, 250, 252)); d = ImageDraw.Draw(im)
d.rectangle([0, 0, 1280, 92], fill=NAVY)
center(d, "GROWING UP: THE STAGES", 22, font(44), (255, 255, 255))
STAGES = [
    ("DISTURBANCE", "weak winds", (120, 144, 156), 70),
    ("TROPICAL\nDEPRESSION", "<= 61 km/h", (38, 166, 154), 130),
    ("TROPICAL\nSTORM", "62-88 km/h", (66, 165, 245), 200),
    ("SEVERE TROPICAL\nSTORM", "89-117 km/h", (255, 167, 38), 280),
    ("TYPHOON", "118-184 km/h", (239, 83, 80), 370),
    ("SUPER\nTYPHOON", "185+ km/h", (142, 36, 170), 470),
]
x = 28
for name, rng, col, h in STAGES:
    d.rounded_rectangle([x, 640 - h, x + 192, 640], radius=14, fill=col)
    lines = name.split("\n")
    ty = 640 - h + 14
    for ln in lines:
        f = font(25)
        while d.textlength(ln, font=f) > 182 and f.size > 14:
            f = font(f.size - 2)
        w = d.textlength(ln, font=f); d.text((x + (192 - w) / 2, ty), ln, font=f, fill=(255, 255, 255)); ty += 32
    f = font(24)
    while d.textlength(rng, font=f) > 182 and f.size > 13:
        f = font(f.size - 2)
    w = d.textlength(rng, font=f); d.text((x + (192 - w) / 2, ty + 4), rng, font=f, fill=(255, 255, 230))
    x += 204
im.save(f"{A4}/stages.png")

# ---------- outro card (waving still + overlay) ----------
src = Image.open(f"{A4}/waving.png").convert("RGB").resize((1280, 720))
d = ImageDraw.Draw(src, "RGBA")
d.rectangle([0, 0, 1280, 118], fill=(11, 57, 84, 235))
center(d, "SCIENCE EXPLORERS", 30, font(52), YELLOW)
d.rounded_rectangle([90, 520, 1190, 680], radius=30, fill=(11, 57, 84, 235))
center(d, "TUNE IN NEXT TIME", 545, font(40), YELLOW)
center(d, "How We Track Typhoons!", 600, font(48), (255, 255, 255))
src.convert("RGB").save(f"{A4}/outro.png")
print("assets done:", sorted(os.listdir(A4)))
