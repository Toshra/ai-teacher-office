#!/usr/bin/env python3
"""Rebuild lesson-ppt.pptx: visuals + speaker notes (SAY/ASK/POINT AT) + WRITE THIS strips.
Same 13 slides / content / objectives as the DepEd-aligned deck; clarity + visuals pass only."""
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
import copy

BASE = '/home/hatch/workspace/teacher-office-trial/science8-term3-week1'
ASSETS = BASE + '/assets'

NAVY = RGBColor(0x0B, 0x2C, 0x4A)
TEAL = RGBColor(0x0E, 0x7A, 0x7B)
GOLD = RGBColor(0xF2, 0xB8, 0x05)
DARK = RGBColor(0x1A, 0x1A, 0x1A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
LBLUE = RGBColor(0x9E, 0xC8, 0xE8)
XLBLUE = RGBColor(0xCD, 0xE9, 0xF6)
SAND = RGBColor(0xF5, 0xE9, 0xC9)
STRIP = RGBColor(0xFF, 0xEF, 0x9E)
RED = RGBColor(0xC0, 0x00, 0x00)
GRAY = RGBColor(0x8A, 0x94, 0x9C)
FONT = 'Calibri'

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

def slide():
    return prs.slides.add_slide(BLANK)

def _style_run(r, size, bold=False, color=DARK, italic=False):
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color

def tb(s, x, y, w, h, lines, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space_after=6):
    """lines: list of paragraphs; each paragraph = list of (text, size, bold, color[, italic]) tuples."""
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
    for i, para in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        if space_after is not None:
            p.space_after = Pt(space_after)
        for tup in para:
            text, size, bold, color = tup[:4]
            italic = tup[4] if len(tup) > 4 else False
            _style_run(p.add_run(), size, bold, color, italic)
            p.runs[-1].text = text
    return box

def shape(s, kind, x, y, w, h, fill=None, line=None, line_w=1.0, shadow_off=True):
    sp = s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid(); sp.fill.fore_color.rgb = fill
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line; sp.line.width = Pt(line_w)
    if shadow_off:
        sp.shadow.inherit = False
    sp.text_frame.margin_left = sp.text_frame.margin_right = Inches(0.05)
    sp.text_frame.margin_top = sp.text_frame.margin_bottom = Inches(0.02)
    sp.text_frame.word_wrap = True
    return sp

def shape_text(sp, text, size, bold=True, color=WHITE, align=PP_ALIGN.CENTER):
    tf = sp.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run(); r.text = text
    _style_run(r, size, bold, color)
    return sp

def header(s, title):
    shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 13.333, 1.05, fill=NAVY)
    tb(s, 0.45, 0.10, 12.45, 0.85, [[(title, 36, True, WHITE)]], anchor=MSO_ANCHOR.MIDDLE, space_after=None)

def write_this(s, text):
    strip = shape(s, MSO_SHAPE.RECTANGLE, 0.35, 6.58, 12.63, 0.72, fill=STRIP)
    strip.name = 'WRITE_THIS'
    tf = strip.text_frame
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = Inches(0.18)
    p = tf.paragraphs[0]
    r1 = p.add_run(); r1.text = '✎ WRITE THIS   '
    _style_run(r1, 20, True, NAVY)
    r2 = p.add_run(); r2.text = text
    _style_run(r2, 20, False, DARK)
    return strip

def notes(s, text):
    s.notes_slide.notes_text_frame.text = text

def bullets(s, x, y, w, h, items, size=26, gap=10):
    lines = [[('•  ', size, False, TEAL), (t, size, False, DARK)] for t in items]
    return tb(s, x, y, w, h, lines, space_after=gap)

def connector(s, x1, y1, x2, y2, color=NAVY, w=1.75):
    cn = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    cn.line.color.rgb = color; cn.line.width = Pt(w)
    cn.shadow.inherit = False
    return cn

# ---------------------------------------------------------------- S1 TITLE
s = slide()
s.shapes.add_picture(ASSETS + '/haiyan.png', 0, 0, prs.slide_width, prs.slide_height)
shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 6.55, 7.5, fill=NAVY)
tb(s, 0.5, 1.55, 5.8, 1.9, [[('Where Typhoons Are Born', 48, True, WHITE)]], space_after=None)
tb(s, 0.5, 3.30, 5.8, 0.75, [[('How Typhoons Develop', 32, False, GOLD)]], space_after=None)
tb(s, 0.5, 4.55, 5.8, 0.6, [[('Science 8 · Term 3 · Week 1', 28, False, WHITE)]], space_after=None)
tb(s, 0.5, 5.25, 5.8, 0.55, [[('Bislig City, Surigao del Sur', 24, False, WHITE)]], space_after=None)
tb(s, 0.5, 6.55, 5.8, 0.5, [[('Photo: Typhoon Haiyan from space (NASA)', 24, False, LBLUE)]], space_after=None)
notes(s, "SAY: Look at this photo from space. This is a real typhoon — Haiyan, in 2013. This week we learn how a storm like this is born and how it grows.\n"
         "ASK: What shape do you see? What is the small hole at the center?\n"
         "POINT AT: Point at the eye — the small clear hole at the center of the spiral, on the right side of the slide.\n"
         "IMAGE: Satellite photo of Typhoon Haiyan, 6 Nov 2013 — NASA Earth Observatory (public domain), via Wikimedia Commons, File: Haiyan 2013-11-06 0225Z.png.")

# ---------------------------------------------------------------- S2 OBJECTIVES
s = slide()
header(s, 'At the end of the lesson, you can…')
bullets(s, 0.45, 1.55, 7.55, 4.6, [
    'Name what a typhoon needs to form',
    'Tell how a typhoon grows, step by step',
    'Explain why the Philippines gets many typhoons',
    'Find the PAR on a map and plot a storm’s path',
], size=26, gap=14)
s.shapes.add_picture(ASSETS + '/haiyan-inset.png', Inches(8.35), Inches(1.50), Inches(4.55), Inches(3.42))
tb(s, 8.35, 5.02, 4.55, 0.55, [[('A typhoon seen from space', 24, False, NAVY)]], space_after=None)
write_this(s, 'This week: how typhoons are born, grow, and reach the Philippines.')
notes(s, "SAY: By the end of the week, you can do these four things. Let us read them together.\n"
         "ASK: Which one sounds hardest to you?\n"
         "POINT AT: Point at the photo — a typhoon from space. Everything this week explains this picture.\n"
         "IMAGE: Satellite photo of Typhoon Haiyan, 6 Nov 2013 — NASA Earth Observatory (public domain), via Wikimedia Commons, File: Haiyan 2013-11-06 0225Z.png (cropped).")

# ---------------------------------------------------------------- S3 HOOK
s = slide()
header(s, 'Hook: Read the bulletin')
card = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 1.50, 8.2, 2.55, fill=WHITE, line=NAVY, line_w=2.0)
shape(s, MSO_SHAPE.RECTANGLE, 0.7, 1.50, 8.2, 0.62, fill=RED)
tb(s, 0.95, 1.56, 7.8, 0.5, [[('PAGASA BULLETIN', 24, True, WHITE)]], anchor=MSO_ANCHOR.MIDDLE, space_after=None)
tb(s, 0.95, 2.35, 7.7, 1.55, [[('“Tropical Cyclone Wind Signal No. 1 is raised over Surigao del Sur.”', 28, True, TEAL)]], space_after=None)
tri = shape(s, MSO_SHAPE.ISOSCELES_TRIANGLE, 9.75, 1.65, 1.9, 1.7, fill=GOLD, line=NAVY, line_w=1.5)
tb(s, 9.75, 2.28, 1.9, 0.9, [[('!', 44, True, NAVY)]], align=PP_ALIGN.CENTER, space_after=None)
bullets(s, 0.7, 4.45, 11.9, 1.9, [
    'Where was this storm before PAGASA announced it?',
    'Was it already a typhoon, far out in the Pacific?',
], size=26, gap=10)
write_this(s, 'A typhoon starts over the ocean — long before it reaches land.')
notes(s, "SAY: We hear this in Bislig when a storm is near: Signal No. 1 over Surigao del Sur. But the typhoon did not start here — it was born far away, over the ocean.\n"
         "ASK: Where was this typhoon before PAGASA announced it?\n"
         "POINT AT: Point at the bulletin card — the words 'Signal No. 1' and 'Surigao del Sur'.")

# ---------------------------------------------------------------- S4 WARM OCEAN
s = slide()
header(s, 'Ingredient 1: Warm ocean fuel')
bullets(s, 0.45, 1.55, 7.5, 4.6, [
    'Ocean water must be warm: 26.5 °C or more',
    'Warm water evaporates — it rises as moist air',
    'This moist air is the typhoon’s fuel',
    'No warm water → no typhoon',
], size=26, gap=14)
badge = shape(s, MSO_SHAPE.OVAL, 8.15, 1.45, 2.70, 1.2, fill=GOLD, line=NAVY, line_w=1.5)
shape_text(badge, '26.5 °C +', 28, True, NAVY)
shape(s, MSO_SHAPE.SUN, 11.15, 1.40, 1.25, 1.25, fill=GOLD, line=RGBColor(0xD9, 0x9A, 0x00), line_w=1.0)
for ax in (8.65, 9.95, 11.25):
    shape(s, MSO_SHAPE.UP_ARROW, ax, 3.05, 0.62, 1.45, fill=LBLUE, line=TEAL, line_w=1.0)
shape(s, MSO_SHAPE.WAVE, 8.05, 4.75, 4.95, 1.05, fill=TEAL)
tb(s, 8.05, 5.90, 4.95, 0.5, [[('warm ocean water', 24, True, TEAL)]], align=PP_ALIGN.CENTER, space_after=None)
write_this(s, 'A typhoon’s fuel is warm ocean water — 26.5 °C or warmer.')
notes(s, "SAY: A typhoon is like an engine. Its fuel is warm ocean water — the sea must be 26.5 degrees or warmer. Warm water evaporates and rises as moist air, and that feeds the storm.\n"
         "ASK: What happens to the storm if the water is cold?\n"
         "POINT AT: Point at the gold badge — 26.5 °C. Then follow the arrows up: moist air rising from the sea.\n"
         "SOURCE: Formation conditions follow the DepEd lessons used for this deck (Sir Wowie Studios; The Learning Bees).")

# ---------------------------------------------------------------- S5 OTHER CONDITIONS
s = slide()
header(s, 'The other conditions')
tiles = [
    (MSO_SHAPE.CLOUD, GRAY, 'A disturbance to start from'),
    (MSO_SHAPE.TEAR, LBLUE, 'Moist air in the atmosphere'),
    (MSO_SHAPE.CIRCULAR_ARROW, TEAL, 'Spin — the Coriolis effect'),
    (None, GOLD, 'Weak wind shear'),
]
tx = 0.45
for kind, colr, caption in tiles:
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, tx, 1.45, 3.0, 2.95, fill=XLBLUE, line=TEAL, line_w=1.25)
    if kind is None:
        a1 = shape(s, MSO_SHAPE.RIGHT_ARROW, tx + 0.55, 1.85, 1.9, 0.5, fill=GOLD, line=NAVY, line_w=0.75)
        a2 = shape(s, MSO_SHAPE.RIGHT_ARROW, tx + 0.55, 2.50, 1.9, 0.5, fill=GOLD, line=NAVY, line_w=0.75)
    else:
        ic = shape(s, kind, tx + 0.95, 1.70, 1.1, 1.1, fill=colr, line=NAVY, line_w=1.0)
        if kind == MSO_SHAPE.TEAR:
            ic.rotation = 135
    tb(s, tx + 0.15, 3.05, 2.7, 1.25, [[(caption, 24, True, NAVY)]], align=PP_ALIGN.CENTER, space_after=None)
    tx += 3.22
tb(s, 0.45, 4.75, 12.45, 0.65, [[('All must be present. One missing → the storm weakens, or never forms.', 26, False, DARK)]], align=PP_ALIGN.CENTER, space_after=None)
write_this(s, 'Also needed: a disturbance, moist air, Coriolis spin, and weak wind shear.')
notes(s, "SAY: Warm water is not enough. Four more things must be present: a disturbance to start from, moist air, spin from the Coriolis effect, and weak wind shear, so the storm is not torn apart.\n"
         "ASK: If one condition is missing, what happens to the storm?\n"
         "POINT AT: Point at each tile as you name it. End on the last tile — both arrows blow the same way; the winds do not fight.")

# ---------------------------------------------------------------- S6 BIRTH
s = slide()
header(s, 'The birth of a typhoon')
steps = [
    (MSO_SHAPE.SUN, GOLD, '1. Warm water evaporates', TEAL, WHITE),
    (MSO_SHAPE.UP_ARROW, LBLUE, '2. Moist air rises and cools', TEAL, WHITE),
    (MSO_SHAPE.CLOUD, GRAY, '3. Clouds form, heat is released', TEAL, WHITE),
    (MSO_SHAPE.CIRCULAR_ARROW, TEAL, '4. Air rushes in, starts to spin', TEAL, WHITE),
    (MSO_SHAPE.OVAL, WHITE, '5. Eye forms at the center', GOLD, NAVY),
]
bx = 0.35
for icon, icol, text, bfill, tcol in steps:
    ic = shape(s, icon, bx + 0.72, 1.45, 0.95, 0.95, fill=icol, line=NAVY, line_w=1.0)
    box = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, bx, 2.60, 2.38, 1.55, fill=bfill)
    shape_text(box, text, 24, True, tcol)
    if bx < 11:
        tb(s, bx + 2.36, 3.05, 0.30, 0.6, [[('›', 40, True, NAVY)]], align=PP_ALIGN.CENTER, space_after=None)
    bx += 2.63
tb(s, 0.45, 4.60, 12.45, 0.65, [[('The cycle repeats — the storm keeps feeding on warm ocean heat.', 26, False, DARK)]], align=PP_ALIGN.CENTER, space_after=None)
write_this(s, 'Birth of a typhoon: evaporation → moist air rises → clouds → spin → eye.')
notes(s, "SAY: Watch a typhoon being born. Warm water evaporates. The moist air rises and cools. Clouds form and give out heat. Air rushes in and starts to spin. At the center, the eye forms.\n"
         "ASK: What is the very first step?\n"
         "POINT AT: Move your hand from box to box, left to right. At box 5, point at the word 'eye'.\n"
         "SOURCE: Sequence follows the 'Birth of a Typhoon' in the DepEd lessons used for this deck (Sir Wowie Studios; The Learning Bees).")

# ---------------------------------------------------------------- S7 STAGES
s = slide()
header(s, 'How a typhoon develops')
stages = [
    ('1. Disturbance', 'weak winds', TEAL, WHITE, 0.55),
    ('2. Tropical Depression', '≤ 61 km/h', TEAL, WHITE, 1.05),
    ('3. Tropical Storm', '62–88 km/h', TEAL, WHITE, 1.55),
    ('4. Typhoon', '118–184 km/h', GOLD, NAVY, 2.05),
]
bx = 0.45
for name, wind, bfill, tcol, barh in stages:
    box = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, bx, 1.55, 2.95, 1.5, fill=bfill)
    tf = box.text_frame; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p1 = tf.paragraphs[0]; p1.alignment = PP_ALIGN.CENTER
    r = p1.add_run(); r.text = name; _style_run(r, 24, True, tcol)
    p2 = tf.add_paragraph(); p2.alignment = PP_ALIGN.CENTER
    r = p2.add_run(); r.text = wind; _style_run(r, 24, False, tcol)
    shape(s, MSO_SHAPE.RECTANGLE, bx + 0.35, 5.28 - barh, 2.25, barh, fill=LBLUE, line=TEAL, line_w=1.0)
    if bx < 10:
        tb(s, bx + 2.93, 2.0, 0.30, 0.6, [[('›', 40, True, NAVY)]], align=PP_ALIGN.CENTER, space_after=None)
    bx += 3.22
tb(s, 0.45, 5.48, 12.45, 0.6, [[('Also: Severe Tropical Storm 89–117 km/h · Super Typhoon 185+ km/h', 24, False, DARK)]], align=PP_ALIGN.CENTER, space_after=None)
write_this(s, 'Stages: Disturbance → Depression → Storm → Typhoon — stronger each stage.')
notes(s, "SAY: As the storm feeds on warm water, it climbs the stages: disturbance, tropical depression, tropical storm, then typhoon. The winds get stronger at every stage — PAGASA measures them in kilometers per hour.\n"
         "ASK: A storm has winds of 100 km/h. What is it? (Answer: a severe tropical storm.)\n"
         "POINT AT: Point at the rising bars — higher bar, stronger winds.\n"
         "SOURCE: PAGASA wind-speed guide as presented in the DepEd lessons used for this deck (Sir Wowie Studios).")

# ---------------------------------------------------------------- S8 PARTS
s = slide()
header(s, 'Parts of a typhoon')
cx, cy = 4.60, 3.92
def oval(d, fill, line=None, lw=1.0):
    return shape(s, MSO_SHAPE.OVAL, cx - d / 2, cy - d / 2, d, d, fill=fill, line=line, line_w=lw)
oval(4.90, XLBLUE, TEAL, 1.25)
oval(3.90, LBLUE)
oval(2.15, GOLD)
oval(1.05, WHITE, NAVY, 1.5)
ca1 = shape(s, MSO_SHAPE.CIRCULAR_ARROW, 2.35, 1.62, 0.55, 0.55, fill=TEAL); ca1.rotation = 30
ca2 = shape(s, MSO_SHAPE.CIRCULAR_ARROW, 6.30, 5.62, 0.55, 0.55, fill=TEAL); ca2.rotation = 210
tb(s, 0.25, 1.45, 2.45, 1.3, [[('EYE', 24, True, NAVY)], [('calm center', 24, False, DARK)]], space_after=2)
connector(s, 2.55, 2.05, 4.15, 3.55)
tb(s, 8.95, 1.45, 4.15, 1.9, [[('EYEWALL', 24, True, NAVY)], [('strongest winds, heaviest rain', 24, False, DARK)]], space_after=2)
connector(s, 8.90, 2.10, 5.65, 3.30)
tb(s, 0.25, 5.15, 2.45, 1.3, [[('INNER RAINBANDS', 24, True, NAVY)], [('heavy rain', 24, False, DARK)]], space_after=2)
connector(s, 2.55, 5.60, 3.15, 5.45)
tb(s, 8.95, 5.15, 4.15, 1.3, [[('OUTER RAINBANDS', 24, True, NAVY)], [('lighter rain', 24, False, DARK)]], space_after=2)
connector(s, 8.90, 5.60, 6.95, 5.70)
write_this(s, 'Eye = calm center. Eyewall = strongest winds. Rainbands = bands of rain.')
notes(s, "SAY: A typhoon has three main parts. The eye at the center is calm. Around it is the eyewall — the most dangerous part, with the strongest winds and heaviest rain. Around that are the rainbands, the bands of rain.\n"
         "ASK: Which part is most dangerous — the eye or the eyewall? Why?\n"
         "POINT AT: Point at the white circle (the eye), then the gold ring (the eyewall), then the blue bands (the rainbands).\n"
         "SOURCE: The inner/outer rainband split follows the DepEd lessons used for this deck (Sir Wowie Studios). Diagram built with shapes; compare with the real satellite photo on Slide 1.")

# ---------------------------------------------------------------- S9 WHY PHILIPPINES
s = slide()
header(s, 'Why the Philippines?')
bullets(s, 0.45, 1.55, 8.55, 4.6, [
    'East of us: the warm Pacific — Earth’s most active typhoon basin',
    'We lie 5°–20° north of the equator, where storms can spin',
    'ITCZ and monsoons feed storms and push them our way',
    'Typhoon alley: about 20 cyclones a year; 8–9 reach land',
], size=26, gap=14)
s.shapes.add_picture(ASSETS + '/ph-blank-map.png', Inches(9.80), Inches(1.35), height=Inches(4.55))
tb(s, 9.30, 5.98, 3.85, 0.5, [[('The Philippines', 24, True, NAVY)]], align=PP_ALIGN.CENTER, space_after=None)
write_this(s, 'The Philippines sits beside the warm Pacific, in the path of many typhoons.')
notes(s, "SAY: Why do so many typhoons come to us? Look at the map. East of us is the warm Pacific — the most active typhoon basin on Earth. We also lie in the band where storms can spin, and the ITCZ and monsoons push storms our way. About twenty cyclones enter our area each year; eight or nine reach land.\n"
         "ASK: From which side does a typhoon usually reach us? (Answer: the east — the Pacific side, Bislig's side.)\n"
         "POINT AT: Point at the map — first the Pacific side (the right of the map), then Mindanao, where Bislig is.\n"
         "IMAGE: Blank map of the Philippines (public domain), via Wikimedia Commons, File: BlankMap-Philippines-noborders.PNG.\n"
         "SOURCE: Basin and 'typhoon alley' figures follow the DepEd lessons used for this deck (The Learning Bees; Sir Wowie Studios).")

# ---------------------------------------------------------------- S10 PAR
s = slide()
header(s, 'The PAR: our watch zone')
bullets(s, 0.45, 1.55, 6.25, 4.9, [
    'PAR = Philippine Area of Responsibility',
    'Inside it, PAGASA watches every cyclone',
    'Entering → a local name + official bulletins',
    'Bulletins say: location, strength, movement',
    'Bislig faces the Pacific — near the front door',
], size=26, gap=10)
# schematic map: lon 112-140, lat 2-27
OX, OY, OW, OH = 7.00, 1.32, 6.00, 4.55
LON0, LON1, LAT0, LAT1 = 112.0, 140.0, 2.0, 27.0
def X(lon): return OX + (lon - LON0) * OW / (LON1 - LON0)
def Y(lat): return OY + (LAT1 - lat) * OH / (LAT1 - LAT0)
shape(s, MSO_SHAPE.RECTANGLE, OX, OY, OW, OH, fill=XLBLUE, line=NAVY, line_w=1.5)
for lon in (115, 120, 125, 130, 135):
    connector(s, X(lon), OY, X(lon), OY + OH, color=WHITE, w=1.0)
for lat in (5, 10, 15, 20, 25):
    connector(s, OX, Y(lat), OX + OW, Y(lat), color=WHITE, w=1.0)
for lon in (115, 120, 125, 130, 135):
    tb(s, X(lon) - 0.52, OY + OH - 0.42, 1.05, 0.4, [[(f'{lon}°E', 24, True, NAVY)]], align=PP_ALIGN.CENTER, space_after=None)
for lat in (5, 10, 15, 20, 25):
    tb(s, OX + 0.06, Y(lat) - 0.19, 0.85, 0.4, [[(f'{lat}°N', 24, True, NAVY)]], space_after=None)
def freeform(pts, fill=SAND):
    fb = s.shapes.build_freeform(Inches(X(pts[0][0])), Inches(Y(pts[0][1])), scale=1)
    fb.add_line_segments([(Inches(X(lon)), Inches(Y(lat))) for lon, lat in pts[1:]], close=True)
    sp = fb.convert_to_shape()
    sp.fill.solid(); sp.fill.fore_color.rgb = fill
    sp.line.color.rgb = TEAL; sp.line.width = Pt(1.0)
    sp.shadow.inherit = False
    return sp
luzon = [(119.9,18.4),(120.8,18.6),(121.6,18.2),(122.2,17.4),(121.8,16.0),(122.1,14.8),(121.5,13.9),(120.9,13.5),(120.2,13.8),(119.9,14.6),(120.4,15.6),(119.8,16.4)]
mindanao = [(122.1,7.0),(122.3,7.9),(123.2,8.7),(124.2,9.0),(125.6,9.2),(126.4,8.8),(126.35,7.8),(125.9,6.9),(125.3,5.9),(124.2,5.9),(123.2,6.4),(122.4,6.5)]
freeform(luzon); freeform(mindanao)
for (clon, clat, w, h) in [(122.6,11.0,0.55,0.50),(123.9,10.4,0.26,0.75),(125.0,11.9,0.60,0.55),(124.9,10.9,0.30,0.70),(123.2,9.9,0.35,0.70),(121.1,13.2,0.50,0.45)]:
    shape(s, MSO_SHAPE.OVAL, X(clon) - w/2, Y(clat) - h/2, w, h, fill=SAND, line=TEAL, line_w=1.0)
freeform([(119.9,12.1),(119.0,11.3),(116.9,8.4),(117.8,9.0)])  # Palawan sliver
# PAR polygon
par = [(120,25),(135,25),(135,5),(115,5),(115,15),(118,21),(120,25)]
for (a, b) in zip(par[:-1], par[1:]):
    cn = connector(s, X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), color=RED, w=2.75)
    ln = cn.line._get_or_add_ln()
    d = ln.makeelement(qn('a:prstDash'), {'val': 'dash'}); ln.append(d)
tb(s, X(131.5) - 0.6, Y(24.2) - 0.3, 1.3, 0.6, [[('PAR', 32, True, RED)]], align=PP_ALIGN.CENTER, space_after=None)
tb(s, X(120.9) - 0.80, Y(16.3) - 0.2, 1.60, 0.4, [[('LUZON', 24, True, NAVY)]], align=PP_ALIGN.CENTER, space_after=None)
tb(s, X(124.3) - 1.15, Y(7.4) - 0.2, 2.30, 0.4, [[('MINDANAO', 24, True, NAVY)]], align=PP_ALIGN.CENTER, space_after=None)
tb(s, OX, OY + OH + 0.10, OW, 0.45, [[('Schematic map — not to scale', 24, False, NAVY, True)]], align=PP_ALIGN.CENTER, space_after=None)
tb(s, X(136.8) - 0.95, Y(17.5) - 0.45, 1.9, 0.9, [[('Pacific', 24, False, NAVY, True)], [('Ocean', 24, False, NAVY, True)]], align=PP_ALIGN.CENTER, space_after=0)
star = shape(s, MSO_SHAPE.STAR_5_POINT, X(126.3) - 0.17, Y(8.2) - 0.17, 0.34, 0.34, fill=GOLD, line=NAVY, line_w=1.25)
tb(s, X(126.3) + 0.18, Y(8.2) - 0.42, 1.15, 0.4, [[('Bislig', 24, True, NAVY)]], space_after=None)
write_this(s, 'PAR = Philippine Area of Responsibility. PAGASA watches storms inside it.')
notes(s, "SAY: This red dashed line is the PAR — the Philippine Area of Responsibility. When a cyclone crosses this line, PAGASA watches it closely, gives it a local name, and sends out bulletins. Bislig is the gold star, near the eastern edge — storms reach us early.\n"
         "ASK: A storm is still outside the line. Does PAGASA give it a local name yet? (Answer: not yet — naming starts when it enters the PAR.)\n"
         "POINT AT: Trace the red PAR line with your finger. Then point at the gold star — Bislig.\n"
         "SOURCE: PAR boundary and bulletin contents follow the DepEd Matatag lesson used for this deck (King Juan Learnings). Diagram is a schematic built with shapes — not to scale.")

# ---------------------------------------------------------------- S11 CHECK
s = slide()
header(s, 'Check: Can you answer these?')
qs = [
    'What does a typhoon need to form?',
    'Which is more dangerous — eye or eyewall? Why?',
    'Why does a typhoon weaken after landfall?',
]
qy = 1.50
for i, q in enumerate(qs, 1):
    shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, qy, 11.93, 1.30, fill=XLBLUE, line=TEAL, line_w=1.25)
    c = shape(s, MSO_SHAPE.OVAL, 0.95, qy + 0.25, 0.8, 0.8, fill=TEAL)
    shape_text(c, str(i), 28, True, WHITE)
    tb(s, 2.05, qy, 10.3, 1.30, [[(q, 26, False, DARK)]], anchor=MSO_ANCHOR.MIDDLE, space_after=None)
    qy += 1.58
write_this(s, 'Write your answers in your notebook. Use full sentences.')
notes(s, "SAY: Let us check what stuck. Answer in your head first, then tell your seatmate.\n"
         "ASK: Question 2 is the trap — which part is most dangerous, and why?\n"
         "POINT AT: Point at each card as the class answers it.")

# ---------------------------------------------------------------- S12 WATCH & LEARN
s = slide()
header(s, 'Watch & Learn — for reference')
tb(s, 0.45, 1.22, 12.45, 0.5, [[('Enrichment: DepEd / MELC lessons on YouTube', 24, True, TEAL)]], space_after=None)
vids = [
    ('Quarter 3: Science 8 Week 5 | Factors Affecting Typhoon Formation — Sir Wowie Studios',
     'https://www.youtube.com/watch?v=3kCVMc-8fEo'),
    ('Typhoon | Grade 8 Science DepEd MELC Quarter 2 Module 3 — The Learning Bees',
     'https://www.youtube.com/watch?v=qU1_CemifV0'),
    ('PART 2 Grade 8 Understanding Typhoons in the Philippines / DepEd Matatag — King Juan Learnings',
     'https://www.youtube.com/watch?v=KDlvhY2EQr4'),
]
vy = 1.72
for title, url in vids:
    shape(s, MSO_SHAPE.OVAL, 0.55, vy + 0.15, 0.95, 0.95, fill=TEAL)
    tri = shape(s, MSO_SHAPE.ISOSCELES_TRIANGLE, 0.83, vy + 0.40, 0.45, 0.45, fill=WHITE)
    tri.rotation = 90
    tb(s, 1.85, vy, 11.1, 0.95, [[(title, 24, True, DARK)]], space_after=None)
    tb(s, 1.85, vy + 0.92, 11.1, 0.5, [[(url, 24, False, TEAL)]], space_after=None)
    vy += 1.58
write_this(s, 'Nothing to copy on this slide — just watch and listen.')
notes(s, "SAY: These are the DepEd lessons this deck follows. You may watch them at home for review — nothing to copy from this slide.\n"
         "ASK: Which video would help you most before the quiz?\n"
         "POINT AT: Point at the first video — it matches this week's lesson most closely.\n"
         "SOURCE: All three videos verified on their YouTube watch pages; full details in package-index.md (Tanghal update, 2026-11-28).")

# ---------------------------------------------------------------- S13 EXIT
s = slide()
header(s, 'Exit ticket + wrap-up')
ticket = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 1.50, 11.93, 2.95, fill=STRIP, line=NAVY, line_w=2.0)
try:
    from pptx.enum.line import MSO_LINE
    ticket.line.dash_style = MSO_LINE.DASH
except Exception:
    pass
tb(s, 1.05, 1.75, 11.2, 0.6, [[('EXIT TICKET', 28, True, NAVY)]], space_after=None)
bullets(s, 1.05, 2.50, 11.2, 1.8, [
    'List what a typhoon needs to form — from memory',
    'One sentence: Why is the Philippines prone to typhoons?',
], size=26, gap=10)
tb(s, 0.7, 4.85, 11.93, 0.6, [[('Next session: plotting a typhoon track on the PAR map.', 26, False, DARK)]], space_after=None)
write_this(s, 'Exit ticket: 1) List the typhoon recipe. 2) One sentence — why the Philippines?')
notes(s, "SAY: Last task. Write the exit ticket from memory: list what a typhoon needs to form, then one sentence — why is the Philippines prone to typhoons?\n"
         "ASK: Who can say the week chain in one line — conditions, growth, Philippines, PAR?\n"
         "POINT AT: Point at the ticket, then at the 'next session' line — next time we plot a real track on the PAR map.")

prs.save(BASE + '/lesson-ppt.pptx')
print('saved', BASE + '/lesson-ppt.pptx', 'slides:', len(prs.slides._sldIdLst))
