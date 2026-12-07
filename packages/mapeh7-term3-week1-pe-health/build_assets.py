#!/usr/bin/env python3
"""Flat diagram-style visuals for the MAPEH 7 First Aid deck (no photos, no graphic injury)."""
from PIL import Image, ImageDraw, ImageFont
import os, math

OUT = os.path.expanduser("~/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health/assets")
os.makedirs(OUT, exist_ok=True)
S = 900
RED = (192, 57, 43); TEAL = (20, 143, 119); NAVY = (27, 42, 74); SKIN = (241, 196, 154)
SKIN2 = (198, 142, 96); BLUE = (52, 120, 198); YEL = (244, 196, 48); GRN = (39, 174, 96)
LGRAY = (236, 240, 241); WHITE = (255, 255, 255); DARK = (44, 62, 80)

def font(sz, bold=True):
    p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
    return ImageFont.truetype(p, sz)

def canvas(bg=(253, 254, 254)):
    im = Image.new("RGB", (S, S), bg); return im, ImageDraw.Draw(im)

def save(im, name): im.save(f"{OUT}/{name}.png")

def cross(d, cx, cy, w, col=WHITE):
    d.rectangle([cx - w//6, cy - w//2, cx + w//6, cy + w//2], fill=col)
    d.rectangle([cx - w//2, cy - w//6, cx + w//2, cy + w//6], fill=col)

def person(d, cx, cy, scale=1.0, shirt=BLUE, skin=SKIN):
    r = int(52*scale)
    d.ellipse([cx-r, cy-190*scale, cx+r, cy-190*scale+2*r], fill=skin)  # head
    d.rounded_rectangle([cx-70*scale, cy-130*scale, cx+70*scale, cy+60*scale], 30*scale, fill=shirt)
    d.rectangle([cx-70*scale, cy+50*scale, cx-18*scale, cy+200*scale], fill=NAVY)
    d.rectangle([cx+18*scale, cy+50*scale, cx+70*scale, cy+200*scale], fill=NAVY)

def check(d, cx, cy, sz, col=GRN):
    d.line([cx-sz, cy, cx-sz//3, cy+sz*0.7, cx+sz, cy-sz*0.7], fill=col, width=int(sz*0.45))

def xmark(d, cx, cy, sz, col=RED):
    d.line([cx-sz, cy-sz, cx+sz, cy+sz], fill=col, width=int(sz*0.4))
    d.line([cx-sz, cy+sz, cx+sz, cy-sz], fill=col, width=int(sz*0.4))

def arrow_up(d, cx, cy, sz, col=TEAL):
    d.polygon([(cx, cy-sz), (cx-sz*0.6, cy-sz*0.1), (cx-sz*0.25, cy-sz*0.1), (cx-sz*0.25, cy+sz), (cx+sz*0.25, cy+sz), (cx+sz*0.25, cy-sz*0.1), (cx+sz*0.6, cy-sz*0.1)], fill=col)

# kit
im, d = canvas(); d.rounded_rectangle([180, 300, 720, 640], 40, fill=RED)
d.rounded_rectangle([330, 230, 570, 310], 30, outline=RED, width=26); cross(d, 450, 470, 190)
save(im, "kit")
# bridge
im, d = canvas(); d.rectangle([0, 560, 900, 900], fill=(174, 214, 241))
d.arc([80, 180, 820, 900], 180, 360, fill=NAVY, width=34)
for x in (180, 330, 480, 630): d.line([x, 420 - abs(x-405)*0.28, x, 560], fill=NAVY, width=16)
d.rectangle([60, 540, 840, 575], fill=NAVY); person(d, 450, 330, 0.8, TEAL)
save(im, "bridge")
# heart (preserve life)
im, d = canvas(); d.polygon([(450, 760), (170, 470), (170, 300), (300, 200), (450, 320), (600, 200), (730, 300), (730, 470)], fill=RED)
save(im, "heart")
# shield (prevent worsening)
im, d = canvas(); d.polygon([(450, 130), (720, 230), (720, 480), (450, 790), (180, 480), (180, 230)], fill=TEAL); cross(d, 450, 430, 200)
save(im, "shield")
# promote recovery (sprout)
im, d = canvas(); d.rectangle([150, 700, 750, 760], fill=(121, 85, 72))
d.line([450, 700, 450, 430], fill=GRN, width=26)
d.ellipse([450, 300, 640, 430], fill=GRN); d.ellipse([260, 300, 450, 430], fill=(46, 204, 113))
save(im, "sprout")
# three fingers cue
im, d = canvas(); d.rounded_rectangle([330, 380, 570, 800], 60, fill=SKIN)
for x in (360, 450, 540):
    d.rounded_rectangle([x-32, 140, x+32, 420], 32, fill=SKIN)
d.rounded_rectangle([560, 420, 660, 620], 40, fill=SKIN)
for i, t in enumerate(("1", "2", "3")):
    d.text((360 + i*90, 200), t, font=font(64), fill=NAVY, anchor="mm")
save(im, "fingers")
# calm face
im, d = canvas(); d.ellipse([230, 180, 670, 620], fill=YEL)
d.ellipse([350, 330, 390, 380], fill=DARK); d.ellipse([510, 330, 550, 380], fill=DARK)
d.arc([340, 400, 560, 560], 15, 165, fill=DARK, width=14)
save(im, "calm")
# safety sign
im, d = canvas(); d.polygon([(450, 140), (760, 700), (140, 700)], fill=YEL, outline=NAVY)
d.text((450, 520), "!", font=font(240), fill=NAVY, anchor="mm")
save(im, "safe")
# phone / call for help
im, d = canvas(); d.rounded_rectangle([330, 120, 570, 780], 50, fill=NAVY)
d.rectangle([360, 200, 540, 560], fill=(174, 214, 241)); cross(d, 450, 380, 130, RED)
d.ellipse([435, 640, 465, 670], fill=WHITE)
save(im, "phone")
# stop hand (do no further harm)
im, d = canvas(); d.rounded_rectangle([320, 360, 580, 800], 60, fill=SKIN2)
for i, x in enumerate((345, 425, 505, 565)):
    h = 300 if i < 3 else 230
    d.rounded_rectangle([x-30, 380-h, x+30, 400], 30, fill=SKIN2)
d.rounded_rectangle([230, 480, 330, 660], 40, fill=SKIN2)
save(im, "stop")
# reassure (speech + heart)
im, d = canvas(); d.rounded_rectangle([150, 200, 750, 560], 60, fill=(214, 234, 248))
d.polygon([(300, 560), (300, 700), (480, 560)], fill=(214, 234, 248))
d.polygon([(450, 480), (330, 360), (330, 280), (390, 240), (450, 300), (510, 240), (570, 280), (570, 360)], fill=RED)
save(im, "reassure")
# book (act within what you know)
im, d = canvas(); d.polygon([(450, 250), (200, 180), (200, 680), (450, 750)], fill=TEAL)
d.polygon([(450, 250), (700, 180), (700, 680), (450, 750)], fill=(17, 122, 101))
d.line([450, 250, 450, 750], fill=WHITE, width=10); cross(d, 325, 450, 90, WHITE)
save(im, "book")
# pressure on wound (cloth on arm)
im, d = canvas(); d.rounded_rectangle([120, 400, 700, 540], 60, fill=SKIN)
d.rounded_rectangle([300, 300, 520, 470], 25, fill=WHITE, outline=NAVY)
d.rounded_rectangle([350, 170, 470, 320], 40, fill=SKIN2)
d.polygon([(560, 430), (640, 380), (640, 480)], fill=RED)
save(im, "pressure")
# elevate arm/leg
im, d = canvas(); d.rounded_rectangle([140, 560, 640, 680], 55, fill=SKIN)
d.rounded_rectangle([560, 380, 680, 640], 50, fill=SKIN); arrow_up(d, 240, 330, 120)
save(im, "elevate")
# layers of cloth
im, d = canvas()
for i, c in enumerate((WHITE, (253, 235, 238), WHITE)):
    d.rounded_rectangle([220, 260 + i*130, 680, 380 + i*130], 25, fill=c, outline=NAVY)
d.text((450, 180), "+ ADD ON TOP", font=font(58), fill=NAVY, anchor="mm")
save(im, "layers")
# help flag
im, d = canvas(); d.rectangle([300, 120, 330, 800], fill=NAVY)
d.rectangle([330, 140, 720, 380], fill=RED); cross(d, 520, 260, 150)
save(im, "helpflag")
# cool running water
im, d = canvas(); d.rectangle([380, 90, 640, 160], fill=DARK); d.rectangle([600, 160, 640, 260], fill=DARK)
for x in (430, 490, 550):
    d.line([x, 280, x-20, 520], fill=BLUE, width=16)
d.rounded_rectangle([220, 520, 700, 640], 55, fill=SKIN)
save(im, "water")
# jewelry removal
im, d = canvas(); d.ellipse([280, 220, 620, 560], outline=YEL, width=34)
d.text((450, 380), "ring", font=font(56), fill=NAVY, anchor="mm")
arrow_up(d, 450, 700, 60, NAVY)
save(im, "ring")
# cover loosely (bandage roll)
im, d = canvas(); d.ellipse([250, 250, 650, 650], fill=WHITE, outline=NAVY)
d.ellipse([380, 380, 520, 520], fill=LGRAY, outline=NAVY)
d.rectangle([560, 430, 800, 520], fill=WHITE, outline=NAVY)
save(im, "cover")
# donts toothpaste + ice
im, d = canvas(); d.rounded_rectangle([200, 300, 520, 430], 30, fill=(93, 173, 226))
d.rectangle([520, 330, 620, 400], fill=DARK); d.text((360, 250), "PASTE", font=font(54), fill=NAVY, anchor="mm")
d.polygon([(660, 560), (740, 500), (820, 560), (800, 680), (680, 680)], fill=(174, 214, 241), outline=BLUE)
xmark(d, 450, 640, 110)
save(im, "donts")
# fainting: person lying flat
im, d = canvas(); d.rectangle([80, 620, 820, 670], fill=NAVY)
d.ellipse([130, 520, 250, 640], fill=SKIN)
d.rounded_rectangle([250, 560, 560, 630], 25, fill=BLUE)
d.rectangle([560, 575, 800, 615], fill=NAVY); d.rectangle([560, 620, 800, 655], fill=NAVY)
save(im, "lying")
# legs elevated on pillow
im, d = canvas(); d.rectangle([80, 640, 820, 690], fill=NAVY)
d.rounded_rectangle([120, 560, 480, 630], 25, fill=TEAL)
d.rectangle([480, 520, 760, 575], fill=NAVY); d.rectangle([640, 470, 790, 540], fill=(253, 235, 238), outline=NAVY)
arrow_up(d, 240, 330, 100)
save(im, "legsup")
# loosen clothing (collar)
im, d = canvas(); person(d, 450, 420, 1.1, TEAL)
d.polygon([(390, 300), (450, 380), (510, 300), (510, 260), (390, 260)], fill=WHITE, outline=NAVY)
d.line([300, 240, 380, 300], fill=RED, width=14); d.line([600, 240, 520, 300], fill=RED, width=14)
save(im, "collar")
# nosebleed lean forward (head profile + arrow)
im, d = canvas(); d.ellipse([300, 200, 620, 560], fill=SKIN)
d.polygon([(620, 420), (720, 470), (615, 500)], fill=SKIN)
d.ellipse([430, 330, 465, 370], fill=DARK)
d.polygon([(700, 560), (740, 640), (690, 640)], fill=RED)
d.line([240, 300, 140, 420], fill=TEAL, width=22); d.polygon([(140, 420), (120, 350), (200, 380)], fill=TEAL)
d.text((450, 720), "LEAN FORWARD", font=font(64), fill=TEAL, anchor="mm")
save(im, "forward")
# pinch nose
im, d = canvas(); d.ellipse([300, 180, 620, 540], fill=SKIN)
d.polygon([(620, 400), (730, 460), (615, 490)], fill=SKIN)
d.rounded_rectangle([560, 380, 800, 500], 40, fill=SKIN2)
d.text((450, 680), "PINCH SOFT PART", font=font(58), fill=NAVY, anchor="mm")
save(im, "pinch")
# sprain ankle
im, d = canvas(); d.rectangle([300, 120, 420, 520], fill=NAVY)
d.rounded_rectangle([300, 500, 640, 610], 40, fill=SKIN)
d.ellipse([430, 460, 560, 570], fill=(241, 148, 156))
save(im, "ankle")
# cold pack
im, d = canvas(); d.rounded_rectangle([230, 280, 670, 620], 50, fill=(174, 214, 241), outline=BLUE)
for (x, y) in ((350, 380), (520, 470), (430, 540)):
    d.line([x-28, y, x+28, y], fill=BLUE, width=10); d.line([x, y-28, x, y+28], fill=BLUE, width=10)
save(im, "coldpack")
# rest / stop activity
im, d = canvas(); d.rectangle([200, 480, 700, 540], fill=NAVY)
d.rectangle([240, 540, 280, 720], fill=NAVY); d.rectangle([620, 540, 660, 720], fill=NAVY)
person(d, 450, 330, 0.85, GRN)
save(im, "rest")
# word bank / cards
im, d = canvas()
for i, t in enumerate(("FIRST AID", "FIRST AIDER", "CASUALTY", "EMERGENCY")):
    y = 140 + i*170
    d.rounded_rectangle([170, y, 730, y+120], 25, fill=(214, 234, 248), outline=NAVY)
    d.text((450, y+60), t, font=font(56), fill=NAVY, anchor="mm")
save(im, "wordbank")
# checklist
im, d = canvas(); d.rounded_rectangle([220, 120, 680, 800], 30, fill=WHITE, outline=NAVY)
for i in range(4):
    y = 220 + i*140
    d.rectangle([270, y, 340, y+70], outline=TEAL, width=8); check(d, 305, y+30, 26)
    d.line([390, y+35, 620, y+35], fill=LGRAY, width=16)
save(im, "checklist")
# scenario corridor (hook) — simple: running figure + scrape marker
im, d = canvas(); person(d, 360, 430, 1.0, RED)
d.polygon([(520, 640), (700, 700), (520, 720)], fill=YEL, outline=NAVY)
d.text((450, 150), "RECESS TIME", font=font(70), fill=NAVY, anchor="mm")
save(im, "hook")
# kit props for practice
im, d = canvas(); d.rounded_rectangle([150, 330, 560, 620], 35, fill=RED); cross(d, 355, 475, 150)
d.rounded_rectangle([600, 380, 800, 570], 40, fill=(174, 214, 241), outline=BLUE)
d.rounded_rectangle([590, 620, 810, 700], 25, fill=WHITE, outline=NAVY)
save(im, "props")
# question mark check slide visual
im, d = canvas(); d.text((450, 430), "?", font=font(420), fill=TEAL, anchor="mm")
save(im, "question")
# exit ticket
im, d = canvas(); d.rounded_rectangle([230, 150, 670, 750], 25, fill=(254, 249, 231), outline=NAVY)
d.text((450, 230), "EXIT CHECK", font=font(54), fill=NAVY, anchor="mm")
for i in range(3):
    d.line([300, 360 + i*130, 600, 360 + i*130], fill=DARK, width=8)
save(im, "exit")
# coastal teaser (week 2 bridge)
im, d = canvas(); d.rectangle([0, 550, 900, 900], fill=(93, 173, 226))
d.polygon([(0, 550), (300, 430), (600, 550), (900, 460), (900, 550)], fill=(133, 193, 233))
d.ellipse([680, 120, 820, 260], fill=YEL)
d.rectangle([0, 780, 900, 900], fill=(249, 231, 159))
save(im, "coast")
print("assets:", len(os.listdir(OUT)))
