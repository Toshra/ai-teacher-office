#!/usr/bin/env python3
"""Tanghal — EXPAND lesson-ppt-weekly.pptx (19 slides) into lesson-ppt-weekly-v2.pptx.

Teacher's verdict on v1: "Too few for one week." v2 builds each session out to
6-8 slides following the ILAW Flow, adds the missing Session 3/4 activity
support slides and the Session 5 track-plotting worked example, fixes the
final slide's "Next session" wording, and appends a References slide.

All 19 v1 slides are preserved (content, notes, WRITE THIS strips); the only
edit to an existing slide is the flagged wording fix on the final slide.
All science content comes from ilaw-plan.md (incl. its appendix + teacher key).
Visual system matches build_ppt_visual.py: navy #0B2C4A, gold #F2B805, Calibri,
titles 36 pt, body >= 24 pt (References slide 20 pt, noted exception).
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE as MSO_LINE

BASE = '/home/hatch/workspace/teacher-office-trial/science8-term3-week1'
SRC = BASE + '/lesson-ppt-weekly.pptx'
OUT = BASE + '/lesson-ppt-weekly-v2.pptx'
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

prs = Presentation(SRC)
BLANK = next(l for l in prs.slide_layouts if l.name == 'Blank')


def _style_run(r, size, bold=False, color=DARK, italic=False):
    r.font.name = FONT
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.italic = italic
    r.font.color.rgb = color


def tb(s, x, y, w, h, lines, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, space_after=6):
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


def shape(s, kind, x, y, w, h, fill=None, line=None, line_w=1.0):
    sp = s.shapes.add_shape(kind, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        sp.fill.background()
    else:
        sp.fill.solid()
        sp.fill.fore_color.rgb = fill
    if line is None:
        sp.line.fill.background()
    else:
        sp.line.color.rgb = line
        sp.line.width = Pt(line_w)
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
    r = p.add_run()
    r.text = text
    _style_run(r, size, bold, color)
    return sp


def header(s, title):
    shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 13.333, 1.05, fill=NAVY)
    tb(s, 0.45, 0.10, 12.45, 0.85, [[(title, 36, True, WHITE)]],
       anchor=MSO_ANCHOR.MIDDLE, space_after=None)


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


def connector(s, x1, y1, x2, y2, color=NAVY, w=1.75, dash=None):
    cn = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                Inches(x2), Inches(y2))
    cn.line.color.rgb = color
    cn.line.width = Pt(w)
    if dash is not None:
        cn.line.dash_style = dash
    cn.shadow.inherit = False
    return cn


def new_slide(title):
    s = prs.slides.add_slide(BLANK)
    header(s, title)
    return s


def grid_map(s, x0, y_top, lon_min, lon_max, lat_top, lat_bot, in_per_deg_lon,
             in_per_deg_lat, lon_step=5, lat_step=5):
    """Light grid + axis labels. Returns (X, Y) coordinate converters."""
    def X(lon):
        return x0 + (lon - lon_min) * in_per_deg_lon

    def Y(lat):
        return y_top + (lat_top - lat) * in_per_deg_lat
    x1 = X(lon_max)
    y1 = Y(lat_bot)
    shape(s, MSO_SHAPE.RECTANGLE, x0, y_top, x1 - x0, y1 - y_top, fill=WHITE,
          line=GRAY, line_w=1.0)
    lon = lon_min
    while lon <= lon_max:
        if lon != lon_min and lon != lon_max:
            connector(s, X(lon), y_top, X(lon), y1, color=XLBLUE, w=1.0)
        lx, lw, al, ly = X(lon) - 0.5, 1.0, PP_ALIGN.CENTER, y1 + 0.06
        if lx + lw > 13.28:
            lx, lw, al = 12.15, 1.15, PP_ALIGN.RIGHT
            if in_per_deg_lon * lon_step < 1.6:
                ly = y1 + 0.5  # tight label spacing: stagger the last label down
        tb(s, lx, ly, lw, 0.4,
           [[(f'{lon}°E', 24, False, DARK)]], align=al, space_after=None)
        lon += lon_step
    lat = lat_bot
    while lat <= lat_top:
        if lat != lat_bot and lat != lat_top:
            connector(s, x0, Y(lat), x1, Y(lat), color=XLBLUE, w=1.0)
        # latitude labels sit INSIDE the grid (as on the deck's PAR slide),
        # so they never collide with the longitude labels or side text
        tb(s, x0 + 0.06, Y(lat) - 0.21, 0.95, 0.4,
           [[(f'{lat}°N', 24, False, DARK)]], align=PP_ALIGN.LEFT, space_after=None)
        lat += lat_step
    return X, Y


# ================================================================ N1 · S1 exit
s = new_slide('Exit check: The recipe card')
card = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 1.5, 7.6, 4.55, fill=SAND)
shape_text(card, '', 24)
tb(s, 1.05, 1.75, 6.9, 0.6, [[('RECIPE CARD — from memory', 28, True, NAVY)]],
   space_after=None)
for i in range(5):
    yy = 2.62 + i * 0.66
    tb(s, 1.05, yy, 0.55, 0.5, [[(f'{i + 1}.', 26, True, TEAL)]], space_after=None)
    connector(s, 1.6, yy + 0.42, 7.9, yy + 0.42, color=GRAY, w=1.25)
tb(s, 8.7, 1.75, 4.2, 4.2, [
    [('Write:', 26, True, NAVY)],
    [('•  Every formation condition', 26, False, DARK)],
    [('•  One reason each matters', 26, False, DARK)],
    [('Scoring: 1 pt — at least four conditions named', 26, False, DARK)],
    [('1 pt — why warm water is the fuel', 26, False, DARK)],
], space_after=10)
write_this(s, 'Exit check: list the conditions from memory — one reason each.')
notes(s, 'SAY: Last task for Session 1. Close your notebooks. On your recipe card, list the '
         'formation conditions of a typhoon from memory, and beside each one, one reason it matters.\n'
         'ASK: Which condition was hardest to remember? (Take two or three answers; reteach the '
         'most-missed condition before Session 2.)\n'
         'POINT AT: Point at the five blank lines on the recipe card — one line per condition.')

# ================================================================ N2 · S2 check
s = new_slide('Check: Which part is most dangerous?')
p1 = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 1.55, 5.75, 3.3, fill=XLBLUE)
shape_text(p1, '', 24)
tb(s, 1.0, 1.8, 5.15, 2.9, [
    [('THE EYE', 32, True, NAVY)],
    [('The calm center', 26, False, DARK)],
    [('Light winds · a break in the rain', 26, False, DARK)],
], space_after=8)
p2 = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 6.9, 1.55, 5.75, 3.3, fill=SAND)
shape_text(p2, '', 24)
tb(s, 7.2, 1.8, 5.15, 2.9, [
    [('THE EYEWALL', 32, True, RED)],
    [('The ring around the eye', 26, False, DARK)],
    [('Strongest winds · heaviest rain', 26, False, DARK)],
], space_after=8)
tb(s, 0.7, 5.15, 11.93, 0.9, [
    [('Think–pair–share: Which part is most dangerous for coastal Bislig — and why is it NOT the eye?', 28, True, NAVY)],
], space_after=None)
write_this(s, 'Write your answer: which part is most dangerous, and why?')
notes(s, 'SAY: Two candidates. The eye is calm — light winds, a break in the rain. The eyewall '
         'around it carries the strongest winds and the heaviest rain. Think, pair, share.\n'
         'ASK: Which part is most dangerous, and why not the eye? (Answer: the eyewall — the eye '
         'itself is calm; the danger is the ring of strongest winds and heaviest rain around it.)\n'
         'POINT AT: Point at the EYE panel, then at the EYEWALL panel — the ring around the center.')

# ================================================================ N3 · S2 exit
s = new_slide('Exit check: Sequence and label')
tb(s, 0.7, 1.45, 11.93, 0.7,
   [[('1 · SEQUENCE — write the four stages in order:', 28, True, NAVY)]], space_after=None)
for i in range(4):
    xx = 0.7 + i * 3.13
    box = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, xx, 2.3, 2.7, 1.15, fill=XLBLUE)
    shape_text(box, '?', 36, True, NAVY)
    if i < 3:
        tb(s, xx + 2.68, 2.62, 0.5, 0.55, [[('›', 36, True, TEAL)]],
           align=PP_ALIGN.CENTER, space_after=None)
tb(s, 0.7, 3.95, 11.93, 1.6, [
    [('2 · LABEL — name ONE part of a typhoon and describe it.', 28, True, NAVY)],
    [('Scoring: 1 pt — correct stage order · 1 pt — the eyewall named as the most dangerous part', 26, False, DARK)],
], space_after=10)
write_this(s, 'Exit check: the four stages in order + one labeled part.')
notes(s, 'SAY: Exit check. First, write the four stages in order — disturbance, tropical '
         'depression, tropical storm, typhoon. Second, name one part of a typhoon and describe it.\n'
         'ASK: Who can say the four stages without looking? (Answer: disturbance → tropical '
         'depression → tropical storm → typhoon.)\n'
         'POINT AT: Point at the four empty boxes — the order matters, first to last.')

# ================================================================ N4 · S3 cards
s = new_slide('Two disturbances: one grew, one fizzled')
c1 = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 1.5, 5.9, 4.6, fill=WHITE, line=TEAL, line_w=2.0)
shape_text(c1, '', 24)
tb(s, 1.0, 1.7, 5.3, 4.2, [
    [('CARD B — IT GREW', 30, True, TEAL)],
    [('East of Mindanao · 12° N', 26, False, DARK)],
    [('Sea surface: 29 °C', 26, False, DARK)],
    [('Moist air · weak upper winds', 26, False, DARK)],
    [('Over three days: disturbance → typhoon', 26, True, NAVY)],
], space_after=10)
c2 = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 6.75, 1.5, 5.9, 4.6, fill=WHITE, line=RED, line_w=2.0)
shape_text(c2, '', 24)
tb(s, 7.05, 1.7, 5.3, 4.2, [
    [('CARD C — IT FIZZLED', 30, True, RED)],
    [('Near the equator · 2° N', 26, False, DARK)],
    [('Sea surface: 25 °C', 26, False, DARK)],
    [('Strong upper winds', 26, False, DARK)],
    [('Weakened within a day', 26, True, NAVY)],
], space_after=10)
write_this(s, 'Same ocean, different outcomes — the matrix will show why.')
notes(s, 'SAY: Meet two disturbances. Card B, east of Mindanao: warm 29 °C water, moist air, weak '
         'upper winds — it grew into a typhoon in three days. Card C, near the equator: cooler '
         '25 °C water and strong upper winds — it fizzled within a day.\n'
         'ASK: What differences can you spot between the two cards? (Answer: water temperature, '
         'distance from the equator, and the upper winds.)\n'
         'POINT AT: Point at the sea-surface line on each card — 29 °C against 25 °C.')

# ================================================================ N5 · S3 guide
s = new_slide('What to look for: Judge a disturbance')
bullets(s, 0.7, 1.6, 7.6, 3.4, [
    'Sea temperature — 26.5 °C or warmer?',
    'Distance from the equator — far enough for Coriolis spin?',
    'The air — moist, or dry?',
    'Upper winds — weak shear, or strong?',
], size=28, gap=16)
wb = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 8.6, 1.6, 4.05, 3.3, fill=SAND)
shape_text(wb, '', 24)
tb(s, 8.9, 1.85, 3.5, 2.9, [
    [('WORD BANK', 28, True, NAVY)],
    [('warm pool', 26, False, DARK)],
    [('latitude', 26, False, DARK)],
    [('Coriolis', 26, False, DARK)],
    [('ITCZ', 26, False, DARK)],
    [('monsoon', 26, False, DARK)],
], space_after=6)
tb(s, 0.7, 5.25, 11.93, 0.7,
   [[('Four checks, every time — temperature, latitude, moist air, upper winds.', 28, True, NAVY)]],
   space_after=None)
write_this(s, 'To judge a disturbance, check: temperature, latitude, moist air, upper winds.')
notes(s, 'SAY: Before the matrix, here is how to judge any disturbance — four checks. Is the sea '
         'warm enough? Is it far enough from the equator to spin? Is the air moist? Are the upper '
         'winds weak? Use the word bank when you write.\n'
         'ASK: A disturbance sits at 2° N over 29 °C water. Which check fails? (Answer: latitude — '
         'too close to the equator for Coriolis spin.)\n'
         'POINT AT: Point at each of the four checks in turn, then at the word bank.')

# ================================================================ N6 · S3 matrix
s = new_slide('Comparison matrix: Card B vs Card C')
gt = s.shapes.add_table(6, 3, Inches(0.45), Inches(1.45), Inches(12.43), Inches(4.35))
table = gt.table
table.columns[0].width = Inches(5.03)
table.columns[1].width = Inches(3.7)
table.columns[2].width = Inches(3.7)
rows_data = [
    ('Condition', 'Card B — grew', 'Card C — fizzled'),
    ('Warm water — 26.5 °C +', 'present or missing?', 'present or missing?'),
    ('Far from the equator (Coriolis)', 'present or missing?', 'present or missing?'),
    ('Moist air', 'present or missing?', 'present or missing?'),
    ('Weak wind shear', 'present or missing?', 'present or missing?'),
    ('Outcome', 'what happened?', 'what happened?'),
]
for r, row in enumerate(rows_data):
    table.rows[r].height = Inches(0.72 if r == 0 else 0.72)
    for c, val in enumerate(row):
        cell = table.cell(r, c)
        cell.margin_left = Inches(0.12)
        cell.margin_right = Inches(0.08)
        cell.margin_top = Inches(0.03)
        cell.margin_bottom = Inches(0.03)
        cell.vertical_anchor = MSO_ANCHOR.MIDDLE
        if r == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = NAVY
        elif c == 0:
            cell.fill.solid(); cell.fill.fore_color.rgb = XLBLUE
        else:
            cell.fill.solid(); cell.fill.fore_color.rgb = WHITE
        tf = cell.text_frame
        tf.word_wrap = True
        p = tf.paragraphs[0]
        run = p.add_run(); run.text = val
        if r == 0:
            _style_run(run, 24, True, WHITE)
        elif c == 0:
            _style_run(run, 24, True, DARK)
        else:
            _style_run(run, 24, False, GRAY, italic=True)
tb(s, 0.45, 5.95, 12.43, 0.5,
   [[('Evidence: for every cell, quote the card — which words tell you?', 24, True, NAVY)]],
   space_after=None)
write_this(s, 'Copy the matrix. Fill every cell from Cards B and C.')
notes(s, 'SAY: Now the matrix. For each condition, decide from the cards: present or missing? '
         'Then the outcome row. Every judgment needs evidence — quote the words on the card.\n'
         'ASK: Card C, warm water — present or missing? (Answer: missing — 25 °C is below the '
         '26.5 °C a typhoon needs. Full key: Card B has all key conditions present; Card C has '
         'water too cool, sits too close to the equator for Coriolis spin, and strong shear tears '
         'it apart. The cards do not state moist air for Card C — accept "not stated; still to '
         'check" and add an evidence-still-missing column if learners ask.)\n'
         'POINT AT: Point at the warm-water row, then at the two card columns — B grew, C fizzled.')

# ================================================================ N7 · S3 exit
s = new_slide('Exit check: Argue from the map')
bullets(s, 0.7, 1.65, 8.6, 4.3, [
    'Write 2–3 sentences: Why is the Philippines prone to typhoons?',
    'Cite the map — use at least TWO reasons: the warm pool beside us, our 5°–20° N latitude band, the ITCZ and monsoon path.',
    'Scoring: 1 point for each map-based reason that cites evidence.',
], size=28, gap=14)
s.shapes.add_picture(ASSETS + '/ph-blank-map.png', Inches(9.85), Inches(1.45),
                     height=Inches(4.55))
tb(s, 9.55, 6.02, 3.6, 0.45, [[('The Philippines', 24, False, DARK)]],
   align=PP_ALIGN.CENTER, space_after=None)
write_this(s, 'Exit check: 2–3 sentences, two map reasons, cite the evidence.')
notes(s, 'SAY: Exit check. In two to three sentences, explain why the Philippines is prone to '
         'typhoons — and argue from the map, not from memory phrases. Use at least two reasons '
         'and cite the evidence for each.\n'
         'ASK: What are the two strongest map reasons? (Answer: the warm Pacific warm pool east '
         'of us, and our position in the 5°–20° N band where storms can spin — the ITCZ and '
         'monsoon path also feed storms toward us.)\n'
         'POINT AT: Point at the map — the Pacific side first, then the latitude band.')

# ================================================================ N8 · S4 worked ex.
s = new_slide('Worked example: Is P1 inside the PAR?')
tb(s, 0.45, 1.4, 6.0, 4.9, [
    [('P1 — 13° N, 128° E', 30, True, NAVY)],
    [('Step 1 · Latitude: 13° N — north of the 5° N southern boundary.', 26, False, DARK)],
    [('Step 2 · Longitude: 128° E — west of the 135° E eastern boundary.', 26, False, DARK)],
    [('Step 3 · Inside both boundaries → P1 is INSIDE the PAR.', 26, True, TEAL)],
], space_after=12)
X, Y = grid_map(s, 7.6, 1.55, 115, 135, 25, 5, 0.27, 0.20)
par_pts = [(115, 5), (135, 5), (135, 25), (120, 25), (115, 15), (115, 5)]
for (a, b) in zip(par_pts, par_pts[1:]):
    connector(s, X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), color=RED, w=2.5, dash=MSO_LINE.DASH)
dot = shape(s, MSO_SHAPE.OVAL, X(128) - 0.17, Y(13) - 0.17, 0.34, 0.34, fill=GOLD,
            line=NAVY, line_w=1.5)
tb(s, X(128) + 0.22, Y(13) - 0.22, 1.0, 0.45, [[('P1', 24, True, NAVY)]], space_after=None)
tb(s, 7.6, 6.08, 5.4, 0.4, [[('Schematic map — not to scale', 24, False, GRAY)]],
   space_after=None)
write_this(s, 'Judge a point: check latitude, then longitude, against the PAR boundary.')
notes(s, 'SAY: Watch me judge one point. P1 is at 13° N, 128° E. Step 1, latitude: 13° N is '
         'north of the PAR southern boundary at 5° N. Step 2, longitude: 128° E is west of the '
         'eastern boundary at 135° E. Step 3: inside both boundaries — P1 is inside the PAR.\n'
         'ASK: Which boundary did we check with the longitude? (Answer: the eastern boundary, '
         '135° E.)\n'
         'POINT AT: Point at the gold dot — P1 — then trace the red dashed PAR boundary around it.')

# ================================================================ N9 · S4 judgment
s = new_slide('Your turn: Inside or outside the PAR?')
pts = [('P1', '13° N · 128° E'), ('P2', '8° N · 140° E'),
       ('P3', '18° N · 122° E'), ('P4', '3° N · 130° E')]
for i, (label, coord) in enumerate(pts):
    xx = 0.7 + (i % 2) * 6.25
    yy = 1.5 + (i // 2) * 2.05
    card = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, xx, yy, 5.9, 1.8, fill=XLBLUE)
    shape_text(card, '', 24)
    tb(s, xx + 0.3, yy + 0.25, 5.3, 1.35, [
        [(label, 32, True, NAVY), ('   ' + coord, 28, False, DARK)],
        [('Inside? Outside? Justify from the boundary.', 24, False, DARK)],
    ], space_after=4)
tb(s, 0.7, 5.85, 11.93, 0.6,
   [[('Use the worked example: latitude first, then longitude, then the boundary.', 26, True, NAVY)]],
   space_after=None)
write_this(s, 'For each point: inside or outside — and the boundary that proves it.')
notes(s, 'SAY: Your turn — Card D. Judge all four points: inside or outside the PAR? For every '
         'judgment, name the boundary that proves it, like the worked example.\n'
         'ASK: Who has P2? (Answer key: P1 inside; P2 outside — 140° E is beyond the PAR eastern '
         'boundary at 135° E; P3 inside; P4 outside — 3° N is south of the southern boundary at '
         '5° N.)\n'
         'POINT AT: Point at each card in turn — P2 sits beyond the map edge on purpose: outside '
         'the boundary means outside the PAR.')

# ================================================================ N10 · S4 claim
s = new_slide('Write your claim: The claim frame')
card = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 1.55, 11.93, 3.15, fill=SAND)
shape_text(card, '', 24)
tb(s, 1.1, 1.9, 11.1, 2.6, [
    [('PAGASA starts issuing bulletins when ______________.', 30, True, NAVY)],
    [('The evidence is ______________.', 30, True, NAVY)],
    [('It supports my claim because ______________.', 30, True, NAVY)],
], space_after=14)
tb(s, 0.7, 5.0, 11.93, 1.1, [
    [('Write your three sentences. Then peer-check: does the evidence use the PAR boundary itself?', 28, False, DARK)],
], space_after=None)
write_this(s, 'Claim frame: PAGASA starts… · The evidence is… · It supports my claim because…')
notes(s, 'SAY: Now write your claim with the frame. When does PAGASA start issuing bulletins? '
         'Sentence one is your claim, sentence two is your evidence, sentence three connects '
         'them. Then swap with a partner and peer-check.\n'
         'ASK: What evidence must sentence two use? (Answer: the PAR boundary itself — PAGASA '
         'issues bulletins when a cyclone enters the PAR, so the evidence is the entry into the '
         'area inside the boundary.)\n'
         'POINT AT: Point at each frame line as you name it — claim, evidence, reasoning.')

# ================================================================ N11 · S4 exit
s = new_slide('Exit check: One new point')
tb(s, 0.7, 1.6, 11.93, 0.85,
   [[('New point:  ', 32, True, NAVY), ('20° N, 130° E', 32, True, RED)]],
   space_after=None)
bullets(s, 0.7, 2.7, 11.93, 2.9, [
    'Inside or outside the PAR?',
    'Justify in ONE sentence — name the boundary you used.',
    'Scoring: 1 pt — correct judgment · 1 pt — a justification that uses the boundary itself.',
], size=28, gap=14)
write_this(s, 'Exit check: judge 20° N, 130° E in one sentence.')
notes(s, 'SAY: Exit check. One new point: 20° N, 130° E. Inside or outside the PAR? Justify in '
         'one sentence, and name the boundary you used.\n'
         'ASK: Who judged it inside — and which boundary proves it? (Answer: inside — 130° E is '
         'west of the 135° E eastern boundary and 20° N is well north of the 5° N southern '
         'boundary.)\n'
         'POINT AT: Point at the coordinates — latitude first, then longitude, as always.')

# ================================================================ N12 · S5 example 1
s = new_slide('Worked example: Plotting a track (1 of 2)')
data_lines = [
    [('CARD E — TRACKING DATA', 24, True, NAVY),
     ('  (fictional practice data)', 24, False, GRAY)],
]
for num, when, lat, lon, cat in [
        ('1', 'Day 1 · 8:00 AM', '9.0° N', '138.0° E', 'Tropical Depression'),
        ('2', 'Day 1 · 8:00 PM', '10.0° N', '134.0° E', 'Tropical Storm'),
        ('3', 'Day 2 · 8:00 AM', '11.0° N', '131.0° E', 'Typhoon'),
        ('4', 'Day 2 · 8:00 PM', '12.0° N', '128.5° E', 'Typhoon'),
        ('5', 'Day 3 · 8:00 AM', '13.0° N', '126.0° E', 'Typhoon')]:
    data_lines.append([(f'Point {num} · ', 24, True, NAVY),
                       (f'{when} — {lat}, {lon} — {cat}', 24, False, DARK)])
tb(s, 0.4, 1.42, 6.95, 4.9, data_lines, space_after=5)
X, Y = grid_map(s, 7.6, 1.55, 115, 140, 20, 4, 0.224, 0.25)
connector(s, X(135), Y(20), X(135), Y(5), color=RED, w=2.5, dash=MSO_LINE.DASH)
tb(s, 9.3, 1.13, 3.9, 0.4, [[('PAR boundary · 135° E', 24, True, RED)]],
   align=PP_ALIGN.RIGHT, space_after=None)
connector(s, X(138), Y(9), X(134), Y(10), color=NAVY, w=2.5)
for (lon, lat, num) in [(138, 9, '1'), (134, 10, '2')]:
    d = shape(s, MSO_SHAPE.OVAL, X(lon) - 0.23, Y(lat) - 0.23, 0.46, 0.46, fill=NAVY)
    shape_text(d, num, 24, True, WHITE)
write_this(s, 'Plotting: latitude first, then longitude — one point per row.')
notes(s, 'SAY: This is Card E — a fictional system, with realistic values, for plotting '
         'practice. Step 1: read each point in the data list, latitude first, then longitude. '
         'Step 2: plot the points. Watch Point 1 — 9° N, 138° E — and Point 2 — 10° N, 134° E.\n'
         'ASK: Point 1 sits at 138° E. Is that inside or outside the PAR? (Answer: outside — it '
         'is east of the 135° E boundary. Point 2, at 134° E, is inside.)\n'
         'POINT AT: Point at Point 1 in the data list, then at dot 1 on the map; then Point 2 '
         'and dot 2, across the red boundary line.')

# ================================================================ N13 · S5 example 2
s = new_slide('Worked example: The finished track (2 of 2)')
for i, txt in enumerate([
        'All five points, connected in time order.',
        'Entered the PAR between Points 1 and 2.']):
    tb(s, (0.4, 6.9)[i], 1.24, 6.1, 0.95,
       [[('•  ', 24, False, TEAL), (txt, 24, False, DARK)]], space_after=None)
X, Y = grid_map(s, 0.55, 2.35, 115, 140, 20, 4, 0.496, 0.228)
connector(s, X(135), Y(20), X(135), Y(5), color=RED, w=2.5, dash=MSO_LINE.DASH)
connector(s, X(115), Y(5), X(135), Y(5), color=RED, w=2.5, dash=MSO_LINE.DASH)
track_pts = [(138, 9), (134, 10), (131, 11), (128.5, 12), (126, 13)]
for (a, b) in zip(track_pts, track_pts[1:]):
    connector(s, X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), color=NAVY, w=2.5)
for i, (lon, lat) in enumerate(track_pts, 1):
    d = shape(s, MSO_SHAPE.OVAL, X(lon) - 0.23, Y(lat) - 0.23, 0.46, 0.46, fill=NAVY)
    shape_text(d, str(i), 24, True, WHITE)
star = shape(s, MSO_SHAPE.STAR_5_POINT, X(135) - 0.26, Y(9.75) - 0.26, 0.52, 0.52,
             fill=GOLD, line=NAVY, line_w=1.5)
tb(s, X(135) - 1.75, Y(9.75) + 0.35, 3.5, 0.45,
   [[('★ Entered the PAR', 24, True, RED)]], align=PP_ALIGN.CENTER, space_after=None)
tb(s, 8.35, 2.46, 4.55, 0.4, [[('Schematic map — not to scale', 24, False, GRAY)]],
   align=PP_ALIGN.RIGHT, space_after=None)
tb(s, 0.75, 2.66, 5.6, 0.95, [
    [('Over warm water, it strengthened:', 24, False, DARK)],
    [('Depression → Storm → Typhoon.', 24, True, NAVY)],
], space_after=2)
write_this(s, 'The track entered the PAR between Points 1 and 2, and strengthened over warm water.')
notes(s, 'SAY: The finished track. Five points, connected in time order. Follow it westward: '
         'the system crosses the red 135° E line between Point 1 and Point 2 — that crossing is '
         'where it entered the PAR. Over the warm Pacific it strengthened — Depression, then '
         'Storm, then Typhoon.\n'
         'ASK: Where exactly did it enter the PAR? (Answer: between Point 1 at 138° E, outside, '
         'and Point 2 at 134° E, inside.)\n'
         'POINT AT: Trace the track from dot 1 to dot 5; stop at the gold star — the PAR entry.')

# ================================================================ N14 · References
s = new_slide('References')
refs = [
    ('DepEd Science 8 Self-Learning Module', ' — “Understanding Typhoons” (Module 4, First Edition 2020).'),
    ('DepEd MATATAG Lesson Exemplars', ' — Science 8, Quarter 3: Typhoon Formation and Impact of Landmasses and Bodies of Water.'),
    ('Campo, Pia C., et al.', ' — Science: Grade 8 Learner’s Module. Vibal Publishing House, Inc.'),
    ('Exploring Life Through Science 8', ', 3rd edition — Phoenix Publishing House, Inc.'),
    ('DOST-PAGASA', ' — “About Tropical Cyclones” and “Tropical Cyclone Wind Signals.” pagasa.dost.gov.ph'),
]
lines = [[('•  ', 20, False, TEAL), (a, 20, True, DARK), (b, 20, False, DARK)] for a, b in refs]
lines.append([('Full list with links: references-ph-latest.md, in this week’s package folder.', 20, False, GRAY, True)])
tb(s, 0.7, 1.6, 11.93, 4.6, lines, space_after=16)
notes(s, 'SAY: These are the Philippine references behind this week’s lesson — the DepEd module '
         'and MATATAG exemplars, our Grade 8 textbooks, and PAGASA, the official source for '
         'cyclone categories and wind signals.\n'
         'ASK: If a website disagrees with PAGASA about a storm, which do we trust? (Answer: '
         'PAGASA — it is the official Philippine authority.)\n'
         'POINT AT: Point at the PAGASA line — the primary source for categories and signals.')

# ================================================================ Fix final slide
final = prs.slides[18]  # v1 slide 19 — exit ticket + wrap-up
for sh in final.shapes:
    if sh.has_text_frame and 'Next session:' in sh.text_frame.text:
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if 'Next session:' in r.text:
                    r.text = ('Week wrap-up: you traced a typhoon from its birth over warm '
                              'water to its entry into the PAR.')
final.notes_slide.notes_text_frame.text = (
    'SAY: Last task. Write the exit ticket from memory: list what a typhoon needs to form, '
    'then one sentence — why is the Philippines prone to typhoons?\n'
    'ASK: Who can say the week chain in one line — conditions, growth, Philippines, PAR?\n'
    'POINT AT: Point at the ticket, then at the wrap-up line — next week (Week 2) we trace '
    'full typhoon tracks on the PAR map.')

# ================================================================ Reorder
sldIdLst = prs.slides._sldIdLst
all_ids = list(sldIdLst)
orig = all_ids[:19]        # v1 order: title, S1(2-7), S2(8-11), S3(12-13), S4(14-15), S5(16-19)
new = all_ids[19:]         # N1..N14 in creation order
assert len(orig) == 19 and len(new) == 14, (len(orig), len(new))
order = [
    orig[0],                                        # week title
    *orig[1:7], new[0],                             # Session 1 + exit check
    *orig[7:11], new[1], new[2],                    # Session 2 + check + exit
    *orig[11:13], new[3], new[4], new[5], new[6],   # Session 3 + cards/guide/matrix/exit
    *orig[13:15], new[7], new[8], new[9], new[10],  # Session 4 + example/judgment/claim/exit
    orig[15], new[11], new[12], *orig[16:19],       # Session 5: divider, examples, check, watch, exit
    new[13],                                        # References
]
assert len(order) == 33, len(order)
for el in all_ids:
    sldIdLst.remove(el)
for el in order:
    sldIdLst.append(el)

prs.save(OUT)
print('saved', OUT, 'slides:', len(order))
