#!/usr/bin/env python3
"""Tanghal — DENSIFY lesson-ppt-weekly-v2.pptx (33 slides) into lesson-ppt-weekly-v3.pptx.

Teacher's verdict on v2: "Really only that?" plus his HARD FLOOR (2026-11-29):
minimum 75 slides per weekly deck, ~15 per session. v3 = 81 slides:
title + S1 16 + S2 16 + S3 16 + S4 16 + S5 15 + References.

Method (no padding, no invented content): finer one-idea splits of multi-idea
slides (conditions one per slide; PAGASA stages one per slide as a step-by-step
build; typhoon parts one per slide), diagram builds step-by-step (PAR worked
example split into latitude/longitude steps; Card D points one per slide with
reveals in notes; track plotting builds 1-2 / 1-3 / 1-4 / finished), segment
title cards (COMPARE, APPLY), per-activity setup + output slides, session
furniture from the ILAW (pre-lesson retrieve, vocabulary, generalization,
assignment from Ways Forward). All 33 v2 slides preserved unchanged.
All content from ilaw-plan.md (incl. appendix + teacher key) and the v2 deck.
Visual system: navy #0B2C4A, gold #F2B805, Calibri, titles 36 pt, body >= 24 pt
(WRITE THIS strips 20 pt, the deck's established strip exception).
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE as MSO_LINE

BASE = '/home/hatch/workspace/teacher-office-trial/science8-term3-week1'
SRC = BASE + '/lesson-ppt-weekly-v2.pptx'
OUT = BASE + '/lesson-ppt-weekly-v3.pptx'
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
                ly = y1 + 0.5
        tb(s, lx, ly, lw, 0.4,
           [[(f'{lon}°E', 24, False, DARK)]], align=al, space_after=None)
        lon += lon_step
    lat = lat_bot
    while lat <= lat_top:
        if lat != lat_bot and lat != lat_top:
            connector(s, x0, Y(lat), x1, Y(lat), color=XLBLUE, w=1.0)
        tb(s, x0 + 0.06, Y(lat) - 0.21, 0.95, 0.4,
           [[(f'{lat}°N', 24, False, DARK)]], align=PP_ALIGN.LEFT, space_after=None)
        lat += lat_step
    return X, Y


# ------------------------------------------------------------------ new helpers
def vocab_slide(title, rows, strip, note_text):
    s = new_slide(title)
    step = 1.02 if len(rows) > 4 else 1.18
    for i, (term, meaning) in enumerate(rows):
        yy = 1.5 + i * step
        tb(s, 0.6, yy, 3.95, 0.95, [[(term, 28, True, NAVY)]], space_after=None)
        tb(s, 4.75, yy + 0.03, 8.0, 0.95, [[(meaning, 24, False, DARK)]],
           space_after=None)
    write_this(s, strip)
    notes(s, note_text)
    return s


def instr_slide(title, steps, chips, strip, note_text):
    """Steps on the left; WHO/TIME/OUTPUT (or similar) chips on the right."""
    s = new_slide(title)
    lines = [[(f'{i + 1}.  ', 28, True, TEAL), (t, 28, False, DARK)]
             for i, t in enumerate(steps)]
    tb(s, 0.6, 1.6, 7.7, 4.6, lines, space_after=14)
    for i, (label, value) in enumerate(chips):
        yy = 1.6 + i * 1.55
        card = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 8.6, yy, 4.15, 1.35, fill=SAND)
        shape_text(card, '', 24)
        tb(s, 8.85, yy + 0.14, 3.7, 1.1, [
            [(label, 24, True, NAVY)],
            [(value, 24, False, DARK)],
        ], space_after=2)
    write_this(s, strip)
    notes(s, note_text)
    return s


def segment_card(word, sub, note_text):
    s = prs.slides.add_slide(BLANK)
    shape(s, MSO_SHAPE.RECTANGLE, 0, 0, 13.333, 7.5, fill=NAVY)
    shape(s, MSO_SHAPE.RECTANGLE, 5.42, 2.28, 2.5, 0.09, fill=GOLD)
    tb(s, 0.9, 2.55, 11.53, 1.5, [[(word, 60, True, GOLD)]],
       align=PP_ALIGN.CENTER, space_after=None)
    tb(s, 0.9, 4.15, 11.53, 0.9, [[(sub, 28, False, WHITE)]],
       align=PP_ALIGN.CENTER, space_after=None)
    notes(s, note_text)
    return s


def assignment_slide(session_no, task_lines, closing, note_text):
    s = new_slide(f'Assignment: Take it further (Session {session_no})')
    card = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 1.6, 11.93, 3.3, fill=SAND)
    shape_text(card, '', 24)
    tb(s, 1.1, 1.95, 11.1, 2.7,
       [[(t, 28, False, DARK)] for t in task_lines], space_after=12)
    tb(s, 0.7, 5.25, 11.93, 0.7, [[(closing, 28, True, NAVY)]], space_after=None)
    notes(s, note_text)
    return s


def prompt_slide(title, big_lines, sub_lines, strip, note_text):
    s = new_slide(title)
    card = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 1.55, 11.93, 2.9, fill=XLBLUE)
    shape_text(card, '', 24)
    tb(s, 1.1, 1.85, 11.1, 2.4,
       [[(t, 32, True, NAVY)] for t in big_lines], space_after=10)
    tb(s, 0.7, 4.8, 11.93, 1.5,
       [[(t, 26, False, DARK)] for t in sub_lines], space_after=8)
    if strip:
        write_this(s, strip)
    notes(s, note_text)
    return s


NEW = []  # new slide ids, in creation order N1..N48


def register(s):
    NEW.append(list(prs.slides._sldIdLst)[-1])
    return s


# ================================================================ S1 · N1 vocab
register(vocab_slide('Words we will use', [
    ('disturbance', 'Unsettled weather over the ocean — a typhoon’s starting point.'),
    ('moist air', 'Air carrying plenty of water vapor.'),
    ('Coriolis effect', 'Earth’s spin effect — far from the equator, it curves moving air so a storm can rotate.'),
    ('wind shear', 'Wind changing speed or direction with height. Weak shear lets a storm grow; strong shear tears it apart.'),
], 'Four words for the week: disturbance · moist air · Coriolis effect · wind shear.',
    'SAY: Four words we will use all week. A disturbance is unsettled weather — where every '
    'typhoon starts. Moist air is air full of water vapor. The Coriolis effect is Earth’s spin '
    'curving the air. Wind shear is wind changing with height.\n'
    'ASK: Which word names the storm’s starting point? (Answer: the disturbance.)\n'
    'POINT AT: Point at each word as you say it — learners will meet all four again today.'))

# ================================================================ S1 · N2-N5 ingredients
def ingredient_slide(num, name, icon, why, strip, note_text):
    s = new_slide(f'Ingredient {num}: {name}')
    if icon == 'cloud':
        shape(s, MSO_SHAPE.CLOUD, 0.8, 2.0, 3.3, 2.2, fill=XLBLUE, line=NAVY, line_w=2.0)
    elif icon == 'tear':
        shape(s, MSO_SHAPE.TEAR, 1.55, 1.8, 1.9, 2.7, fill=TEAL, line=NAVY, line_w=2.0)
    elif icon == 'spin':
        shape(s, MSO_SHAPE.CIRCULAR_ARROW, 1.05, 1.85, 2.8, 2.8, fill=TEAL,
              line=NAVY, line_w=2.0)
    elif icon == 'shear':
        shape(s, MSO_SHAPE.RIGHT_ARROW, 0.7, 2.1, 3.5, 0.85, fill=LBLUE, line=NAVY, line_w=1.5)
        shape(s, MSO_SHAPE.RIGHT_ARROW, 0.7, 3.35, 3.5, 0.85, fill=GOLD, line=NAVY, line_w=1.5)
        tb(s, 0.6, 4.45, 3.7, 0.5, [[('winds alike at all heights', 24, False, DARK)]],
           align=PP_ALIGN.CENTER, space_after=None)
    tb(s, 4.6, 1.7, 8.1, 0.7, [[('Why it matters', 28, True, NAVY)]], space_after=None)
    bullets(s, 4.6, 2.5, 8.1, 3.4, why, size=28, gap=14)
    write_this(s, strip)
    notes(s, note_text)
    return s


register(ingredient_slide(2, 'A disturbance to start from', 'cloud', [
    'Every typhoon begins as a disturbance — a patch of unsettled weather over the ocean.',
    'It is the starting point the other ingredients build on.',
    'No disturbance → nothing to grow.',
], 'Ingredient 2: a pre-existing disturbance — the starting point.',
    'SAY: Ingredient 2. Before anything can grow, there must be a disturbance — unsettled '
    'weather over the ocean. Think of it as the seed: the warm water and moist air feed it.\n'
    'ASK: Can a typhoon appear from a calm, clear sky? (Answer: no — it starts from a '
    'pre-existing disturbance.)\n'
    'POINT AT: Point at the cloud — the patch of unsettled weather.'))

register(ingredient_slide(3, 'Moist air', 'tear', [
    'Rising moist air builds the clouds that make the storm.',
    'The fuel from the warm ocean travels upward as water vapor.',
    'Dry air starves a growing storm.',
], 'Ingredient 3: moist air — air full of water vapor.',
    'SAY: Ingredient 3, moist air. The warm ocean loads the air with water vapor; as that '
    'moist air rises, it builds the storm’s clouds.\n'
    'ASK: What does the air carry up from the warm ocean? (Answer: water vapor — moisture.)\n'
    'POINT AT: Point at the droplet — one drop standing for all the vapor rising off the sea.'))

register(ingredient_slide(4, 'Spin — the Coriolis effect', 'spin', [
    'Far enough from the equator, Earth’s spin curves the rushing air into a spiral.',
    'Too near the equator, the spin is too weak — the storm cannot rotate.',
    'That is one reason Card C’s disturbance, at 2° N, fizzled (Session 3).',
], 'Ingredient 4: distance from the equator — for Coriolis spin.',
    'SAY: Ingredient 4, spin. Air rushes toward the center; because Earth rotates, the air '
    'curves into a spiral — but only far enough from the equator. Near the equator the '
    'Coriolis effect is too weak to spin a storm.\n'
    'ASK: Why can’t a storm form right on the equator? (Answer: the Coriolis spin there is '
    'too weak.)\n'
    'POINT AT: Trace the circular arrow — the air curving into a spiral.'))

register(ingredient_slide(5, 'Weak wind shear', 'shear', [
    'Wind shear is wind changing speed or direction with height.',
    'Weak shear: the winds are alike at all heights, so the storm stands tall and keeps growing.',
    'Strong shear tears the storm apart.',
], 'Ingredient 5: weak wind shear — so the storm can stand and grow.',
    'SAY: Ingredient 5, weak wind shear. When the winds blow alike at all heights, the young '
    'storm stands upright and keeps feeding. When upper winds differ strongly — strong '
    'shear — the storm is torn apart.\n'
    'ASK: The two arrows blow the same way. Is that weak or strong shear? (Answer: weak — '
    'the winds are alike.)\n'
    'POINT AT: Point at the two arrows — same direction, top and bottom.'))

# ================================================================ S1 · N6 Card A setup
register(instr_slide('Pair work: Card A — Match the recipe', [
    'Work in pairs. Take Card A, the conditions chart.',
    'Match each condition to why it matters.',
    'Use the ingredient slides if you get stuck.',
    'Be ready to explain one match aloud.',
], [('WHO', 'Pairs'), ('TIME', '15 minutes'), ('OUTPUT', 'A completed match — every condition paired with its reason')],
    'Card A: match each condition to why it matters.',
    'SAY: Pair work, fifteen minutes. Card A lists the conditions; your job is to match each '
    'one to why it matters. Finish all five matches, then be ready — I will ask pairs to '
    'explain one match aloud.\n'
    'ASK: What are the two parts of every match? (Answer: the condition, and the reason it '
    'matters.)\n'
    'POINT AT: Point at the OUTPUT chip — a completed match is the goal, not speed.'))

# ================================================================ S1 · N7 Card A output
s = new_slide('Card A: What a finished match shows')
rows = [
    ('Warm ocean water', 'the fuel — evaporation feeds the storm'),
    ('A disturbance', 'the starting point'),
    ('Moist air', 'builds the storm’s clouds'),
    ('Coriolis spin', 'curves the air into a spiral'),
    ('Weak wind shear', 'lets the storm stand and grow'),
]
for i, (a, b) in enumerate(rows):
    yy = 1.55 + i * 0.94
    tb(s, 0.6, yy, 4.6, 0.8, [[(a, 26, True, NAVY)]], space_after=None)
    tb(s, 5.3, yy, 0.6, 0.8, [[('→', 26, True, TEAL)]], space_after=None)
    tb(s, 5.95, yy, 6.8, 0.8, [[(b, 26, False, DARK)]], space_after=None)
write_this(s, 'A finished match: every condition, paired with its reason.')
notes(s, 'SAY: Check your matches against this board. Warm water is the fuel; the disturbance '
         'is the starting point; moist air builds the clouds; Coriolis gives the spin; weak '
         'shear lets the storm stand and grow.\n'
         'ASK: Which match did most pairs find hardest? (Take answers; reteach that condition '
         'before the Bislig discussion.)\n'
         'POINT AT: Run down the left column, then across each arrow to its reason.')
register(s)

# ================================================================ S1 · N8 Bislig discuss
register(prompt_slide('Discuss: The Bislig link', [
    'Which conditions does the Pacific east of Mindanao supply most of the year?',
], [
    'Is the water east of us warm enough, most months?',
    'Are we far enough from the equator for a storm to spin?',
    'Talk in pairs first — then we build one class answer.',
], 'Bislig faces the Pacific — the ocean that supplies the recipe.',
    'SAY: Now bring the recipe home. Bislig faces the Pacific, east of Mindanao. In pairs: '
    'which of the five conditions does that ocean supply most of the year?\n'
    'ASK: Which condition is easiest to answer for Bislig? (Expected: warm water — the '
    'Pacific beside us is warm; and at about 8° N we are far enough from the equator for '
    'spin.)\n'
    'POINT AT: Point at the question — every answer must name a condition from the recipe.'))

# ================================================================ S1 · N9 assignment
register(assignment_slide(1, [
    'Finish your recipe card at home.',
    'If you named fewer than three conditions on today’s exit check, open the conditions chart (Card A) and complete the card with it.',
], 'Bring your finished recipe card to Session 2.',
    'SAY: Assignment. Tonight, finish your recipe card. If your exit check today named fewer '
    'than three conditions, redo the card at home with the Card A chart open beside you.\n'
    'ASK: What do you bring tomorrow? (Answer: the finished recipe card.)\n'
    'POINT AT: Point at the card — five conditions, one reason each.'))

# ================================================================ S2 · N10-N14 stage builds
def stage_slide(idx, abbr, name, wind, blurb, progress):
    s = new_slide(f'Stage {idx + 1}: {name}')
    tb(s, 0.6, 1.35, 7.2, 0.95, [[(name, 44, True, NAVY)]], space_after=None)
    tb(s, 0.6, 2.35, 7.2, 1.15,
       [[('Winds:  ', 30, False, DARK), (wind, 54, True, RED)]], space_after=None)
    tb(s, 0.6, 3.75, 6.9, 1.1, [[(blurb, 28, False, DARK)]], space_after=None)
    tb(s, 0.6, 5.4, 6.9, 0.6, [[(progress, 24, False, GRAY)]], space_after=None)
    heights = [0.7, 1.3, 1.9, 2.6, 3.3]
    abbrs = ['TD', 'TS', 'STS', 'TY', 'STY']
    for i, h in enumerate(heights):
        xx = 8.0 + i * 1.02
        fill = GOLD if i == idx else (TEAL if i < idx else XLBLUE)
        line = NAVY if i == idx else None
        shape(s, MSO_SHAPE.RECTANGLE, xx, 6.35 - h, 0.88, h, fill=fill,
              line=line, line_w=2.5 if i == idx else 1.0)
        tb(s, xx - 0.06, 6.35 - h - 0.45, 1.0, 0.4,
           [[(abbrs[i], 24, True, NAVY)]], align=PP_ALIGN.CENTER, space_after=None)
    write_this(s, f'Stage {idx + 1}: {name} — winds {wind}.')
    notes(s, f'SAY: Stage {idx + 1} of the build: {name}. Read the wind range aloud with me — '
             f'{wind}. Watch the bars: each stage stands taller than the one before.\n'
             f'ASK: Is a {name} stronger or weaker than the stage before it? (Answer: stronger '
             f'— the winds rise at every stage.)\n'
             f'POINT AT: Point at the gold bar — this stage — then at the bars before it.')
    return s


register(stage_slide(0, 'TD', 'Tropical Depression', 'up to 61 km/h',
                     'The disturbance is organized enough to earn the first PAGASA category.',
                     'Stage 1 of 5 — the first PAGASA category.'))
register(stage_slide(1, 'TS', 'Tropical Storm', '62–88 km/h',
                     'Stronger than a depression — the system keeps feeding on warm water.',
                     'Stage 2 of 5 — stronger than a depression.'))
register(stage_slide(2, 'STS', 'Severe Tropical Storm', '89–117 km/h',
                     'Almost a typhoon — one step below the full category.',
                     'Stage 3 of 5 — almost a typhoon.'))
register(stage_slide(3, 'TY', 'Typhoon', '118–184 km/h',
                     'A full typhoon — the category in most PAGASA warnings for our region.',
                     'Stage 4 of 5 — a full typhoon.'))
register(stage_slide(4, 'STY', 'Super Typhoon', '185 km/h or more',
                     'The strongest PAGASA category — winds of 185 km/h and beyond.',
                     'Stage 5 of 5 — the strongest category.'))

# ================================================================ S2 · N15-N17 part builds
def part_slide(part, facts, strip, note_text):
    s = new_slide(f'Part by part: {part}')
    fills = {'rainbands': XLBLUE, 'eyewall': GOLD, 'eye': NAVY}
    order = ['rainbands', 'eyewall', 'eye']
    boxes = [(0.8, 1.35, 5.0), (1.7, 2.25, 3.2), (2.5, 3.05, 1.6)]
    hl = {'The rainbands': 'rainbands', 'The eyewall': 'eyewall', 'The eye': 'eye'}[part]
    for key, (xx, yy, d) in zip(order, boxes):
        line = RED if key == hl else WHITE
        shape(s, MSO_SHAPE.OVAL, xx, yy, d, d, fill=fills[key], line=line,
              line_w=3.5 if key == hl else 1.25)
    tb(s, 6.3, 1.6, 6.45, 0.9, [[(part.upper(), 40, True, NAVY)]], space_after=None)
    bullets(s, 6.3, 2.7, 6.45, 3.2, facts, size=28, gap=14)
    write_this(s, strip)
    notes(s, note_text)
    return s


register(part_slide('The eye', [
    'The calm center of the typhoon.',
    'Light winds — and a break in the rain.',
    'Calm does NOT mean safe: the eyewall is right behind it.',
], 'The eye = the calm center.',
    'SAY: Zoom in on one part: the eye. It is the calm center — light winds, a break in the '
    'rain. But calm here is a trap: the most dangerous ring surrounds it.\n'
    'ASK: The sky clears and the wind drops. Is the typhoon over? (Answer: not necessarily — '
    'you may be inside the eye, with the eyewall still to come.)\n'
    'POINT AT: Point at the dark center circle — the eye, outlined in red.'))

register(part_slide('The eyewall', [
    'The ring of storm clouds around the eye.',
    'The strongest winds of the whole typhoon.',
    'The heaviest rain — this is the most dangerous part.',
], 'The eyewall = strongest winds, heaviest rain.',
    'SAY: The eyewall — the gold ring around the eye. This ring carries the strongest winds '
    'and the heaviest rain of the whole typhoon. For coastal Bislig, the eyewall is the part '
    'to fear.\n'
    'ASK: Which is more dangerous, the eye or the eyewall? (Answer: the eyewall — the eye is '
    'calm; the ring around it is the danger.)\n'
    'POINT AT: Trace the gold ring — all the way around the eye.'))

register(part_slide('The rainbands', [
    'Bands of rain circling out from the eyewall.',
    'Inner rainbands: heavy rain.',
    'Outer rainbands: lighter rain — they reach far beyond the center.',
], 'Rainbands = bands of rain around the eyewall.',
    'SAY: The rainbands — bands of rain spiraling out from the eyewall. The inner bands bring '
    'heavy rain; the outer bands, lighter rain, but they stretch far — rain can start long '
    'before the center arrives.\n'
    'ASK: Rain starts in Bislig but the typhoon center is still far away. Which part is over '
    'us? (Answer: the outer rainbands.)\n'
    'POINT AT: Point at the wide outer circle — the rainbands, outlined in red.'))

# ================================================================ S2 · N18 investigate instructions
register(instr_slide('Investigate: Order the stages, label the parts', [
    'Take the jumbled stage cards.',
    'Put them in order: disturbance → depression → storm → typhoon.',
    'Then label the blank typhoon diagram: eye, eyewall, rainbands.',
    'Use the stage and part slides if you get stuck.',
], [('TIME', '15 minutes'), ('MATERIALS', 'Jumbled stage cards + blank typhoon diagram'),
    ('OUTPUT', 'Stages in order + a fully labeled diagram')],
    'Investigate: order the stages, then label eye, eyewall, rainbands.',
    'SAY: Investigate, fifteen minutes. First, order the jumbled stage cards — disturbance, '
    'depression, storm, typhoon. Then label the blank diagram: eye, eyewall, rainbands.\n'
    'ASK: How many stages go on the line? (Answer: four — disturbance, tropical depression, '
    'tropical storm, typhoon.)\n'
    'POINT AT: Point at the OUTPUT chip — order first, labels second.'))

# ================================================================ S2 · N19 assignment
register(assignment_slide(2, [
    'Write the storm’s growth as a sentence chain, using the sequence words: first, then, finally.',
    'If your part labels were swapped today (eye ↔ eyewall), redo the diagram labels at home using the sentence frame.',
], 'Bring your sentence chain to Session 3.',
    'SAY: Assignment. Write how a storm grows in a short sentence chain — first, then, '
    'finally. If your eye and eyewall labels were swapped today, redo the labels at home.\n'
    'ASK: Which three sequence words must appear? (Answer: first, then, finally.)\n'
    'POINT AT: Point at the three sequence words on the card.'))

# ================================================================ S3 · N20 retrieve
register(prompt_slide('Retrieve: Complete the chain', [
    'Warm water → evaporation → rising moist air → ___',
], [
    'Say the whole chain aloud with your partner.',
    'What comes after the moist air rises?',
], 'The chain so far: warm water → evaporation → rising moist air → …',
    'SAY: Retrieve from Session 2. Read the chain aloud and complete it: warm water, '
    'evaporation, rising moist air — then what?\n'
    'ASK: What completes the chain? (Answer: clouds form and heat is released; the air '
    'rushes in and starts to spin, and the eye forms — the storm is born.)\n'
    'POINT AT: Point at the blank at the end of the chain.'))

# ================================================================ S3 · N21 warm pool map
s = new_slide('On the map: The warm pool beside us')
bullets(s, 0.6, 1.7, 4.8, 4.4, [
    'East of the Philippines lies the Pacific warm pool — a wide pool of warm ocean water.',
    'It is Earth’s most active typhoon basin.',
    'Its warm water is typhoon fuel, ready before storms reach us.',
], size=26, gap=14)
s.shapes.add_picture(ASSETS + '/ph-blank-map.png', Inches(5.75), Inches(1.35),
                     height=Inches(4.95))
pool = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 9.35, 2.2, 3.55, 2.2, fill=XLBLUE,
             line=NAVY, line_w=1.5)
shape_text(pool, '', 24)
tb(s, 9.6, 2.45, 3.05, 1.8, [
    [('PACIFIC WARM POOL', 26, True, NAVY)],
    [('warm water — storm fuel', 24, False, DARK)],
], space_after=6)
connector(s, 9.35, 3.3, 8.95, 3.3, color=NAVY, w=2.0)
tb(s, 5.55, 6.32, 3.5, 0.4, [[('The Philippines', 24, False, DARK)]],
   align=PP_ALIGN.CENTER, space_after=None)
write_this(s, 'Beside us: the Pacific warm pool — warm water that feeds typhoons.')
notes(s, 'SAY: Model, on the map. East of the Philippines stretches the Pacific warm pool — '
         'a wide pool of warm water in Earth’s most active typhoon basin. Storms feed there '
         'before they ever reach us.\n'
         'ASK: What does the warm pool give a young storm? (Answer: fuel — warm water, '
         '26.5 °C or warmer, for evaporation.)\n'
         'POINT AT: Point at the warm pool panel, then at the Pacific side of the map.')
register(s)

# ================================================================ S3 · N22 latitude band map
s = new_slide('On the map: Our band — 5° to 20° north')
bullets(s, 0.6, 1.7, 5.6, 4.4, [
    'The Philippines lies between 5° and 20° north of the equator.',
    'That band is far enough from the equator for storms to spin.',
    'Card C’s disturbance sat at 2° N — too close. It could not spin, and it fizzled.',
], size=26, gap=14)
mx, my, mw, mh = 6.7, 1.5, 6.1, 4.55
def BX(lon):
    return mx + (lon - 110) / 30 * mw
def BY(lat):
    return my + (25 - lat) / 25 * mh
shape(s, MSO_SHAPE.RECTANGLE, mx, my, mw, mh, fill=WHITE, line=GRAY, line_w=1.0)
shape(s, MSO_SHAPE.RECTANGLE, mx, BY(20), mw, BY(5) - BY(20), fill=XLBLUE)
for lon in (120, 130):
    connector(s, BX(lon), my, BX(lon), my + mh, color=WHITE, w=1.0)
for lat in (10, 15):
    connector(s, mx, BY(lat), mx + mw, BY(lat), color=WHITE, w=1.0)
connector(s, mx, BY(0), mx + mw, BY(0), color=RED, w=2.5, dash=MSO_LINE.DASH)
star = shape(s, MSO_SHAPE.STAR_5_POINT, BX(122) - 0.26, BY(13) - 0.26, 0.52, 0.52,
             fill=GOLD, line=NAVY, line_w=1.5)
tb(s, BX(122) + 0.3, BY(13) - 0.22, 2.2, 0.45, [[('Philippines', 24, True, NAVY)]],
   space_after=None)
tb(s, mx + 0.08, BY(20) - 0.22, 1.2, 0.4, [[('20°N', 24, False, DARK)]], space_after=None)
tb(s, mx + 0.08, BY(5) - 0.22, 1.2, 0.4, [[('5°N', 24, False, DARK)]], space_after=None)
tb(s, mx + 0.08, BY(0) - 0.52, 1.9, 0.4, [[('0° equator', 24, True, RED)]], space_after=None)
tb(s, mx, my + mh + 0.08, mw, 0.4, [[('Schematic map — not to scale', 24, False, GRAY)]],
   space_after=None)
write_this(s, 'The Philippines: 5°–20° N — far enough from the equator for storms to spin.')
notes(s, 'SAY: Second map reason. The shaded band is 5° to 20° north — where the Philippines '
         'sits. In this band, storms are far enough from the equator for Coriolis spin. Below '
         '5°, like Card C at 2° N, the spin is too weak.\n'
         'ASK: A disturbance forms at 2° N over warm water. Why is it in trouble? (Answer: '
         'too close to the equator — it cannot spin.)\n'
         'POINT AT: Point at the shaded band, then at the red equator line below it.')
register(s)

# ================================================================ S3 · N23 vocab
register(vocab_slide('Word bank: Say it in plain words', [
    ('warm pool', 'The wide area of warm Pacific water east of the Philippines.'),
    ('latitude', 'How far north or south of the equator a place is, measured in degrees.'),
    ('Coriolis', 'Earth’s spin effect — it curves moving air so storms can rotate.'),
    ('ITCZ', 'A belt of rising air near the equator that helps storms form and feed.'),
    ('monsoon', 'Seasonal winds that feed storms and push them toward the Philippines.'),
], 'Word bank: warm pool · latitude · Coriolis · ITCZ · monsoon.',
    'SAY: The word bank for today’s map work, in plain words. Warm pool, latitude, Coriolis, '
    'ITCZ, monsoon — you will use these in the comparison matrix.\n'
    'ASK: Which word means “how far north of the equator”? (Answer: latitude.)\n'
    'POINT AT: Point at each term as the class reads it aloud.'))

# ================================================================ S3 · N24 segment card
register(segment_card('COMPARE',
                      'Two disturbances. Same ocean. Different outcomes.',
                      'SAY: New segment — compare. We take two real-style cases from the '
                      'cards: one disturbance grew into a typhoon, one fizzled. Your job is '
                      'to judge both with the same four checks.\n'
                      'ASK: What will decide the comparison? (Answer: evidence from the '
                      'cards — the formation conditions, present or missing.)\n'
                      'POINT AT: Point at the word COMPARE — this segment is about judging '
                      'cases side by side.'))

# ================================================================ S3 · N25 matrix setup
register(instr_slide('Analyze: Build the comparison matrix', [
    'Work in pairs. Read Card B and Card C again.',
    'For each condition, judge: present or missing — for B, and for C.',
    'Quote the card’s own words as your evidence.',
    'Finish with the outcome row: what happened to each disturbance?',
], [('WHO', 'Pairs'), ('TIME', '15 minutes'),
    ('OUTPUT', 'A filled matrix — every condition judged for both cards')],
    'Matrix: for every condition — present or missing, for B and for C.',
    'SAY: Analyze, fifteen minutes, in pairs. Build the matrix: four conditions, two '
    'cards. Every cell needs a judgment and the quoted words that prove it.\n'
    'ASK: What goes in a cell besides “present” or “missing”? (Answer: the evidence — the '
    'words on the card.)\n'
    'POINT AT: Point at the OUTPUT chip — judgments plus evidence, for both cards.'))

# ================================================================ S3 · N26 matrix output
s = new_slide('A finished matrix shows…')
bullets(s, 0.7, 1.65, 11.93, 4.3, [
    'Every condition judged for BOTH cards — no empty cells.',
    'Evidence quoted from the cards, not guessed.',
    'The outcome row explained by the conditions above it.',
    'If a card does not say, write: “Not stated — still to check.”',
], size=28, gap=16)
write_this(s, 'Finished matrix: judgments + quoted evidence + the outcome explained.')
notes(s, 'SAY: Before we discuss, check your matrix against this standard: every cell '
         'filled, evidence quoted, the outcome explained by the conditions. And where a '
         'card is silent — like moist air on Card C — write “not stated,” do not guess.\n'
         'ASK: Card C, moist air — what should the cell say? (Answer: “Not stated — still '
         'to check.” The card never mentions it.)\n'
         'POINT AT: Point at the last line — honesty about missing evidence is part of the '
         'science.')
register(s)

# ================================================================ S3 · N27 Card C follow-up
register(prompt_slide('Card C: What else would you check?', [
    'The card never mentions moist air.',
], [
    'Before judging the next disturbance, what else would you look for?',
    'Name the check — and say why it matters.',
], 'A good scientist names the evidence that is still missing.',
    'SAY: Card C leaves a gap: moist air is never mentioned. A good scientist names the '
    'missing evidence instead of guessing it.\n'
    'ASK: What else would you check on Card C’s disturbance? (Answer: whether the air was '
    'moist — one of the four checks; accept other condition-based checks with reasons.)\n'
    'POINT AT: Point at the line about moist air — the gap in the card.'))

# ================================================================ S3 · N28 discuss / generalization
s = new_slide('Discuss: Build our class explanation')
card = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 1.55, 11.93, 2.6, fill=SAND)
shape_text(card, '', 24)
tb(s, 1.1, 1.9, 11.1, 2.0, [
    [('“The Philippines is prone to typhoons because…”', 30, True, NAVY)],
    [('Reason 1 — the warm pool beside us.   Reason 2 — our 5°–20° N band.', 26, False, DARK)],
], space_after=12)
tb(s, 0.7, 4.5, 11.93, 1.2, [
    [('Build it from the map evidence — not from memory phrases.', 28, True, NAVY)],
], space_after=None)
write_this(s, 'Our explanation: warm pool beside us + our 5°–20° N band — with map evidence.')
notes(s, 'SAY: Discuss. Together we build one class explanation, starting “The Philippines '
         'is prone to typhoons because…” — and every reason must point at the map: the warm '
         'pool beside us, and our band between 5° and 20° north.\n'
         'ASK: Who can give reason 1 with its evidence? (Answer: the warm pool — the Pacific '
         'east of us is warm, 26.5 °C or more, so storms feed before arriving.)\n'
         'POINT AT: Point at the two reason slots — we fill them from the map, together.')
register(s)

# ================================================================ S3 · N29 assignment
register(assignment_slide(3, [
    'Add one column to your comparison matrix: “Evidence still missing.”',
    'Fill it for Card C — every condition the card does not state goes in that column.',
], 'Bring your updated matrix to Session 4.',
    'SAY: Assignment. Add a third column to your matrix — “Evidence still missing” — and '
    'fill it for Card C.\n'
    'ASK: Which condition definitely belongs in that column for Card C? (Answer: moist '
    'air — the card never states it.)\n'
    'POINT AT: Point at the words “Evidence still missing” — that is the new column.'))

# ================================================================ S4 · N30 retrieve
register(prompt_slide('Retrieve: Strengthen or weaken?', [
    'Tell your partner: why does a storm weaken over land, but strengthen over the Pacific?',
], [
    'Hint: think about where the storm’s fuel is — and where it is not.',
], 'Land cuts the fuel. Warm ocean feeds it.',
    'SAY: Retrieve. Tell your partner: why does a storm weaken over land but strengthen '
    'over the Pacific? Use the recipe from Session 1.\n'
    'ASK: What is the one-line answer? (Answer: over the warm Pacific the storm keeps its '
    'fuel — warm water; over land the fuel is cut off, so it weakens.)\n'
    'POINT AT: Point at the hint — fuel is the key word.'))

# ================================================================ S4 · N31 vocab
register(vocab_slide('Words we will use', [
    ('PAR', 'Philippine Area of Responsibility — the zone on the map that PAGASA watches.'),
    ('boundary', 'The edge line of the PAR. Cross it, and PAGASA’s warnings switch on.'),
    ('bulletin', 'PAGASA’s official storm report: location, strength, and movement.'),
    ('local name', 'The Philippine name PAGASA gives a cyclone when it enters the PAR.'),
], 'PAR · boundary · bulletin · local name.',
    'SAY: Four words for today. PAR is the zone PAGASA watches. Its edge is the boundary. '
    'Inside, PAGASA issues bulletins — official reports — and gives each cyclone a local '
    'name.\n'
    'ASK: What three things does a bulletin report? (Answer: location, strength, and '
    'movement.)\n'
    'POINT AT: Point at each word as the class reads it.'))

# ================================================================ S4 · N32 on entry
s = new_slide('On entry: A name, and the bulletins begin')
p1 = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 0.7, 1.6, 5.9, 3.1, fill=XLBLUE)
shape_text(p1, '', 24)
tb(s, 1.0, 1.9, 5.3, 2.6, [
    [('1 · A LOCAL NAME', 30, True, NAVY)],
    [('The moment a cyclone enters the PAR, PAGASA gives it a Philippine name.', 26, False, DARK)],
], space_after=8)
p2 = shape(s, MSO_SHAPE.ROUNDED_RECTANGLE, 6.75, 1.6, 5.9, 3.1, fill=SAND)
shape_text(p2, '', 24)
tb(s, 7.05, 1.9, 5.3, 2.6, [
    [('2 · OFFICIAL BULLETINS', 30, True, NAVY)],
    [('PAGASA starts issuing bulletins: location, strength, movement.', 26, False, DARK)],
], space_after=8)
tb(s, 0.7, 5.05, 11.93, 0.8, [
    [('That is why the boundary matters: crossing it switches on the warnings.', 28, True, NAVY)],
], space_after=None)
write_this(s, 'Entering the PAR → a local name + official PAGASA bulletins.')
notes(s, 'SAY: Two things switch on at the boundary. One: the cyclone gets a local, '
         'Philippine name. Two: PAGASA starts issuing official bulletins — location, '
         'strength, movement — the same bulletin line we read in Session 1.\n'
         'ASK: Where was the storm before all this started? (Answer: outside the PAR, '
         'watched but not yet named or bulletin-covered by PAGASA.)\n'
         'POINT AT: Point at panel 1, then panel 2 — name first, bulletins second.')
register(s)

# ================================================================ S4 · N33/N34 worked example steps
def par_step_slide(step_no, focus, lines, strip, note_text):
    s = new_slide(f'Worked example: Step {step_no} — {focus}')
    tb(s, 0.45, 1.4, 6.0, 4.9, lines, space_after=12)
    X, Y = grid_map(s, 7.6, 1.55, 115, 135, 25, 5, 0.27, 0.20)
    par_pts = [(115, 5), (135, 5), (135, 25), (120, 25), (115, 15), (115, 5)]
    for (a, b) in zip(par_pts, par_pts[1:]):
        connector(s, X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), color=RED, w=2.5,
                  dash=MSO_LINE.DASH)
    if step_no == 1:
        connector(s, X(115), Y(13), X(135), Y(13), color=GOLD, w=3.5)
    else:
        connector(s, X(128), Y(25), X(128), Y(5), color=GOLD, w=3.5)
    dot = shape(s, MSO_SHAPE.OVAL, X(128) - 0.17, Y(13) - 0.17, 0.34, 0.34, fill=GOLD,
                line=NAVY, line_w=1.5)
    tb(s, X(128) + 0.22, Y(13) - 0.22, 1.0, 0.45, [[('P1', 24, True, NAVY)]],
       space_after=None)
    tb(s, 7.6, 6.08, 5.4, 0.4, [[('Schematic map — not to scale', 24, False, GRAY)]],
       space_after=None)
    write_this(s, strip)
    notes(s, note_text)
    return s


register(par_step_slide(1, 'Check the latitude', [
    [('P1 — 13° N, 128° E', 30, True, NAVY)],
    [('Step 1 · LATITUDE', 28, True, TEAL)],
    [('P1’s latitude: 13° N.', 26, False, DARK)],
    [('The PAR’s southern boundary: 5° N.', 26, False, DARK)],
    [('13 is north of 5 → latitude check: PASSES.', 26, True, TEAL)],
], 'Step 1: check the latitude against the southern boundary, 5° N.',
    'SAY: The worked example, one step at a time. Step 1 is always latitude. P1 sits at '
    '13° N; the PAR’s southern boundary is 5° N. Thirteen is north of five — the latitude '
    'check passes. The gold line is P1’s latitude.\n'
    'ASK: Which boundary does the latitude check use? (Answer: the southern boundary, '
    '5° N.)\n'
    'POINT AT: Point at the gold horizontal line, then at the 5° N label.'))

register(par_step_slide(2, 'Check the longitude', [
    [('P1 — 13° N, 128° E', 30, True, NAVY)],
    [('Step 2 · LONGITUDE', 28, True, TEAL)],
    [('P1’s longitude: 128° E.', 26, False, DARK)],
    [('The PAR’s eastern boundary: 135° E.', 26, False, DARK)],
    [('128 is west of 135 → longitude check: PASSES.', 26, True, TEAL)],
    [('Both checks pass — the verdict is on the next slide.', 26, False, DARK)],
], 'Step 2: check the longitude against the eastern boundary, 135° E.',
    'SAY: Step 2, longitude. P1 is at 128° E; the eastern boundary is 135° E. One hundred '
    'twenty-eight is west of one hundred thirty-five — inside. The gold line is P1’s '
    'longitude. Both checks pass.\n'
    'ASK: So where must P1 be — inside or outside? (Answer: inside — it passed both '
    'checks. The next slide states the verdict.)\n'
    'POINT AT: Point at the gold vertical line, then at the 135° E label.'))

# ================================================================ S4 · N35-N37 single-point checks
def point_check_slide(label, lat, lon, answer_note):
    s = new_slide(f'Your turn: Judge {label}')
    tb(s, 0.6, 1.5, 6.2, 1.0, [[(label, 44, True, NAVY),
                                (f'   {lat}° N, {lon}° E', 36, True, RED)]],
       space_after=None)
    bullets(s, 0.6, 2.9, 6.2, 3.0, [
        'Inside or outside the PAR?',
        'Step 1: latitude against the southern boundary, 5° N.',
        'Step 2: longitude against the eastern boundary, 135° E.',
        'Justify from the boundary.',
    ], size=26, gap=12)
    mx, my, mw, mh = 7.5, 1.6, 5.3, 4.3
    def BX(lo):
        return mx + (lo - 110) / 35 * mw
    def BY(la):
        return my + (25 - la) / 25 * mh
    shape(s, MSO_SHAPE.RECTANGLE, mx, my, mw, mh, fill=WHITE, line=GRAY, line_w=1.0)
    connector(s, BX(135), my, BX(135), my + mh, color=RED, w=2.5, dash=MSO_LINE.DASH)
    connector(s, mx, BY(5), mx + mw, BY(5), color=RED, w=2.5, dash=MSO_LINE.DASH)
    dot = shape(s, MSO_SHAPE.OVAL, BX(lon) - 0.17, BY(lat) - 0.17, 0.34, 0.34, fill=GOLD,
                line=NAVY, line_w=1.5)
    tb(s, BX(135) - 0.55, my - 0.42, 1.4, 0.4, [[('135° E', 24, True, RED)]],
       align=PP_ALIGN.CENTER, space_after=None)
    tb(s, mx + 0.06, BY(5) - 0.42, 1.0, 0.4, [[('5° N', 24, True, RED)]], space_after=None)
    tb(s, mx, my + mh + 0.08, mw, 0.4,
       [[('Schematic — not to scale', 24, False, GRAY)]], space_after=None)
    write_this(s, f'{label}: judge it — latitude first, then longitude.')
    notes(s, answer_note)
    return s


register(point_check_slide('P2', 8, 140,
    'SAY: Judge P2 on your own first: 8° N, 140° E. Latitude, then longitude. Commit to an '
    'answer before I reveal it.\n'
    'ASK: Inside or outside — and which boundary decides it? (Answer: OUTSIDE. The '
    'latitude passes, but 140° E lies east of — beyond — the PAR’s eastern boundary at '
    '135° E.)\n'
    'POINT AT: Point at the gold dot — it sits on the far side of the red 135° E line.'))
register(point_check_slide('P3', 18, 122,
    'SAY: Judge P3: 18° N, 122° E. Both checks, in order.\n'
    'ASK: Inside or outside? (Answer: INSIDE. 18° N is well north of the 5° N southern '
    'boundary, and 122° E is well west of the 135° E eastern boundary — it passes both.)\n'
    'POINT AT: Point at the gold dot — inside both red boundary lines.'))
register(point_check_slide('P4', 3, 130,
    'SAY: Judge P4: 3° N, 130° E. Careful — this one fails on the first check.\n'
    'ASK: Inside or outside — which check fails? (Answer: OUTSIDE. The longitude is fine, '
    'but 3° N is south of the PAR’s southern boundary at 5° N.)\n'
    'POINT AT: Point at the gold dot — below the red 5° N line.'))

# ================================================================ S4 · N38 claim instructions
register(instr_slide('Write: Your claim, then peer-check', [
    'Write your three sentences using the claim frame (previous slide).',
    'Swap notebooks with a partner.',
    'Partner checks: does the evidence use the PAR boundary itself?',
    'Tick it — or send it back with one suggestion.',
], [('TIME', '12 minutes for writing'), ('THEN', 'Peer-check with a partner'),
    ('OUTPUT', 'Three sentences — claim, evidence, reasoning — peer-checked')],
    'Claim frame + boundary evidence + a partner’s check.',
    'SAY: Writing time, twelve minutes. Three sentences with the frame. Then swap: your '
    'partner checks one thing only — does the evidence use the PAR boundary itself?\n'
    'ASK: What is the partner checking for? (Answer: evidence that names the boundary — '
    'entry into the PAR — not just a fact about storms.)\n'
    'POINT AT: Point at the OUTPUT chip — three sentences, peer-checked.'))

# ================================================================ S4 · N39 assignment
register(assignment_slide(4, [
    'If your justification today did not use the PAR boundary, re-plot the boundary on a map with a partner before Session 5.',
    'Then fix your claim sentence so the evidence names the boundary.',
], 'Do this before Session 5 — plotting starts there.',
    'SAY: Assignment. If your justification today never mentioned the boundary, re-plot '
    'the PAR boundary with a partner before Session 5, and repair your claim sentence.\n'
    'ASK: What must the fixed sentence name? (Answer: the PAR boundary itself.)\n'
    'POINT AT: Point at the words “before Session 5” — tomorrow we plot tracks on this '
    'same boundary.'))

# ================================================================ S5 · N40 warm-up
register(prompt_slide('Warm-up: Rebuild the week chain', [
    'Conditions → development → why the Philippines → PAR',
], [
    'Say the whole chain to your partner, from memory, in one breath.',
    'Each arrow is one session of this week.',
], 'The week chain: conditions → development → why the Philippines → PAR.',
    'SAY: Warm-up. Rebuild the week chain from memory: conditions, development, why the '
    'Philippines, PAR. Say it to your partner in one breath.\n'
    'ASK: Which session does the last arrow belong to? (Answer: Session 4 — the PAR; '
    'today, Session 5, we use the whole chain to plot a track.)\n'
    'POINT AT: Point along the four links of the chain as the class says them.'))

# ================================================================ S5 · N41 review
register(prompt_slide('Review: Coordinates vs PAR status', [
    'Yesterday’s exit point: 20° N, 130° E — inside or outside?',
], [
    'Judge it the Session 4 way: latitude first, then longitude.',
    'Hold your answer — we reveal it together.',
], 'Review: a point’s coordinates decide its PAR status.',
    'SAY: Review, from yesterday’s responses. A point’s coordinates and its PAR status '
    'are two different things — the coordinates decide the status. Judge 20° N, 130° E.\n'
    'ASK: Inside or outside? (Answer: INSIDE — 130° E is west of the 135° E eastern '
    'boundary, and 20° N is well north of the 5° N southern boundary.)\n'
    'POINT AT: Point at the coordinates — latitude first, then longitude, as always.'))

# ================================================================ S5 · N42 segment card
register(segment_card('APPLY',
                      'Your first track — plot a typhoon’s path yourself.',
                      'SAY: Final segment of the week — apply. Everything so far — the '
                      'recipe, the stages, the map, the PAR — comes together in one task: '
                      'plotting a real-style typhoon track from data.\n'
                      'ASK: What data will you plot? (Answer: the tracking data of Card '
                      'E — five points with latitude, longitude, and category.)\n'
                      'POINT AT: Point at the word APPLY — today the class does the '
                      'plotting, not just watches it.'))

# ================================================================ S5 · N43 task setup
register(instr_slide('Performance task: Plot the track (Card E)', [
    'Take Card E, the tracking data table, map grid paper, and a ruler.',
    'Plot the five points — latitude first, then longitude.',
    'Connect the points in time order.',
    'Mark where the system entered the PAR.',
], [('WHO', 'On your own — independent work'), ('TIME', '20 minutes'),
    ('OUTPUT', 'A plotted track with the PAR entry marked')],
    'Plot: five points, connected in order, PAR entry marked.',
    'SAY: The performance task, twenty minutes, on your own. Plot Card E’s five points on '
    'grid paper — latitude first, then longitude — connect them in time order, and mark '
    'where the system entered the PAR. Watch the worked example first.\n'
    'ASK: What are the three moves? (Answer: plot the points, connect them in time '
    'order, mark the PAR entry.)\n'
    'POINT AT: Point at the TIME chip — twenty minutes, independent work.'))

# ================================================================ S5 · N44/N45 track builds
TRACK = [(138, 9), (134, 10), (131, 11), (128.5, 12), (126, 13)]


def track_build_slide(n_points, cap1, cap2, strip, note_text):
    s = new_slide(f'Worked example: The track builds ({n_points} points)')
    tb(s, 0.4, 1.24, 6.1, 0.95, [[('•  ', 24, False, TEAL), (cap1, 24, False, DARK)]],
       space_after=None)
    tb(s, 6.9, 1.24, 6.1, 0.95, [[('•  ', 24, False, TEAL), (cap2, 24, False, DARK)]],
       space_after=None)
    X, Y = grid_map(s, 0.55, 2.35, 115, 140, 20, 4, 0.496, 0.228)
    connector(s, X(135), Y(20), X(135), Y(5), color=RED, w=2.5, dash=MSO_LINE.DASH)
    connector(s, X(115), Y(5), X(135), Y(5), color=RED, w=2.5, dash=MSO_LINE.DASH)
    pts = TRACK[:n_points]
    for (a, b) in zip(pts, pts[1:]):
        connector(s, X(a[0]), Y(a[1]), X(b[0]), Y(b[1]), color=NAVY, w=2.5)
    for i, (lon, lat) in enumerate(pts, 1):
        d = shape(s, MSO_SHAPE.OVAL, X(lon) - 0.23, Y(lat) - 0.23, 0.46, 0.46, fill=NAVY)
        shape_text(d, str(i), 24, True, WHITE)
    star = shape(s, MSO_SHAPE.STAR_5_POINT, X(135) - 0.26, Y(9.75) - 0.26, 0.52, 0.52,
                 fill=GOLD, line=NAVY, line_w=1.5)
    tb(s, X(135) - 1.75, Y(9.75) + 0.35, 3.5, 0.45,
       [[('★ Entered the PAR', 24, True, RED)]], align=PP_ALIGN.CENTER, space_after=None)
    tb(s, 8.35, 2.46, 4.55, 0.4, [[('Schematic map — not to scale', 24, False, GRAY)]],
       align=PP_ALIGN.RIGHT, space_after=None)
    write_this(s, strip)
    notes(s, note_text)
    return s


register(track_build_slide(3,
    'Points 1–3 plotted, connected in time order.',
    'Inside the PAR by Point 2 — a Typhoon by Point 3.',
    'Build: points 1–3 — PAR entry crossed, now a Typhoon.',
    'SAY: The build continues. Point 3 — Day 2, 8:00 AM, 11° N, 131° E — joins the '
    'track. Notice two things: the system crossed into the PAR between Points 1 and 2, '
    'and by Point 3 the data calls it a Typhoon.\n'
    'ASK: What changed between Point 2 and Point 3? (Answer: the category — Tropical '
    'Storm to Typhoon — as it fed on warm water.)\n'
    'POINT AT: Point at dot 3, then back along the line to the gold star.'))

register(track_build_slide(4,
    'Points 1–4 plotted.',
    'Still a Typhoon — moving west, toward the Philippines.',
    'Build: points 1–4 — the track moves west toward us.',
    'SAY: Point 4 — Day 2, 8:00 PM, 12° N, 128.5° E. The track keeps moving west and '
    'slightly north, and the system is still a Typhoon.\n'
    'ASK: Is the system getting closer to or farther from the Philippines? (Answer: '
    'closer — its longitude keeps decreasing toward us.)\n'
    'POINT AT: Trace the four dots westward with your finger.'))

# ================================================================ S5 · N46 task output
s = new_slide('Your output: What to submit')
bullets(s, 0.7, 1.65, 11.93, 4.3, [
    'Your plotted track — five points, connected in time order.',
    'The PAR entry point, clearly marked.',
    'Your explanation: what did the warm Pacific water do to the system along the way?',
    'One thing you would still want to know before predicting its next move.',
], size=28, gap=16)
write_this(s, 'Submit: the track, the PAR entry, your explanation, one open question.')
notes(s, 'SAY: What you submit has four parts: the plotted track, the marked PAR entry, '
         'your explanation of what the warm Pacific water did to the system, and one '
         'thing you would still want to know.\n'
         'ASK: What did the warm water do, in one phrase? (Answer: it fed the system — '
         'Depression to Storm to Typhoon.)\n'
         'POINT AT: Point at the third line — the explanation is where the week’s science '
         'shows.')
register(s)

# ================================================================ S5 · N47 scoring guide
s = new_slide('Scoring guide: Five points')
score_rows = [
    ('1 pt', 'Accurate plotting — all five points in the right place.'),
    ('1 pt', 'The correct PAR-entry point — between Points 1 and 2.'),
    ('1 pt', 'A formation condition cited in your explanation.'),
    ('1 pt', 'The warm-water fuel explanation — why it strengthened.'),
    ('1 pt', 'One limit, or one more observation, named.'),
]
lines = [[(a, 26, True, NAVY), ('   ' + b, 26, False, DARK)] for a, b in score_rows]
tb(s, 0.7, 1.55, 11.93, 3.6, lines, space_after=12)
tb(s, 0.7, 5.35, 11.93, 0.9, [
    [('Feedback: after you submit, compare with this guide — correct one missing link in a different color.', 26, True, NAVY)],
], space_after=None)
write_this(s, 'Five points: plotting · PAR entry · condition · fuel · one limit.')
notes(s, 'SAY: The scoring guide — five points, one per part of the work. After you '
         'submit, we compare together against this guide, and you correct one missing '
         'link in a different color so the fix stays visible.\n'
         'ASK: Which point is about the science, not the drawing? (Answer: the '
         'warm-water fuel explanation — and the formation condition.)\n'
         'POINT AT: Run down the five rows — this is exactly how the task is scored.')
register(s)

# ================================================================ S5 · N48 assignment
register(assignment_slide(5, [
    'Extension: with a parent or guardian, follow one real active system on PAGASA’s website and log its position for two days.',
    'Next week (Week 2): the full map-tracing performance task — today was your first track.',
], 'This bridges to Week 2.',
    'SAY: Assignment, an extension for those who scored well today: with a parent or '
    'guardian, follow one real active system on PAGASA’s website and log its position '
    'for two days.\n'
    'ASK: Where do we follow real systems? (Answer: PAGASA’s website — the official '
    'source.)\n'
    'POINT AT: Point at the Week 2 line — today’s first track was practice for it.'))

# ================================================================ Reorder + save
sldIdLst = prs.slides._sldIdLst
all_ids = list(sldIdLst)
O = all_ids[:33]
N = NEW
assert len(O) == 33 and len(N) == 48, (len(O), len(N))
order = [O[0]]
order += O[1:6] + N[0:5] + [O[6]] + N[5:8] + [O[7]] + [N[8]]            # S1 = 16
order += O[8:10] + N[9:14] + [O[10]] + N[14:17] + [O[11]] + [N[17]] \
    + O[12:14] + [N[18]]                                                # S2 = 16
order += [O[14]] + [N[19]] + N[20:22] + [O[15]] + N[22:24] + O[16:18] \
    + [N[24]] + [O[18]] + N[25:28] + [O[19]] + [N[28]]                  # S3 = 16
order += [O[20]] + [N[29]] + [O[21]] + N[30:34] + [O[22]] + N[34:37] \
    + O[23:25] + [N[37]] + [O[25]] + [N[38]]                            # S4 = 16
order += [O[26]] + N[39:43] + [O[27]] + N[43:45] + [O[28]] + N[45:47] \
    + O[29:32] + [N[47]]                                                # S5 = 15
order += [O[32]]                                                        # References
assert len(order) == 81, len(order)
for el in all_ids:
    sldIdLst.remove(el)
for el in order:
    sldIdLst.append(el)

prs.save(OUT)
print('saved', OUT, 'slides:', len(order))
