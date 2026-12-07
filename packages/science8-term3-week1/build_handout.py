#!/usr/bin/env python3
"""Build student-notes-diagram.png + student-notes.docx (guided notes handout)."""
import math
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

BASE = '/home/hatch/workspace/teacher-office-trial/science8-term3-week1'
BOLD = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
REG = '/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'

# ---------------------------------------------------------------- diagram PNG
W, H = 1320, 880
img = Image.new('RGB', (W, H), 'white')
d = ImageDraw.Draw(img)
cx, cy = 400, 440
def disc(r, fill, outline=None, wdt=3):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=outline, width=wdt)
disc(350, (205, 233, 246), (14, 122, 123), 4)   # outer rainbands zone
disc(245, (158, 200, 232))                       # inner rainbands zone
disc(130, (242, 184, 5))                         # eyewall
disc(58, (255, 255, 255), (11, 44, 74), 4)       # eye
# spin arrows (arc + arrowhead)
for a0 in (200, 20):
    d.arc([cx - 385, cy - 385, cx + 385, cy + 385], start=a0, end=a0 + 55, fill=(14, 122, 123), width=9)
    ae = math.radians(a0 + 55)
    px, py = cx + 385 * math.cos(ae), cy + 385 * math.sin(ae)
    d.polygon([(px, py), (px - 26, py - 4), (px - 2, py + 24)], fill=(14, 122, 123))
f_num = ImageFont.truetype(BOLD, 40)
def badge(x, y, n):
    d.ellipse([x - 30, y - 30, x + 30, y + 30], fill='white', outline=(11, 44, 74), width=4)
    d.text((x, y), str(n), font=f_num, fill=(11, 44, 74), anchor='mm')
badge(cx, cy, 1)                                        # eye
badge(cx + 92, cy - 92, 2)                              # eyewall
badge(cx + 168, cy + 168, 3)                            # inner rainbands
badge(cx - 262, cy - 228, 4)                            # outer rainbands
f_line = ImageFont.truetype(REG, 36)
for i, yy in enumerate((290, 400, 510, 620), 1):
    d.text((850, yy - 22), f'{i}.', font=f_line, fill=(26, 26, 26))
    d.line([920, yy + 16, 1290, yy + 16], fill=(26, 26, 26), width=3)
img.save(BASE + '/student-notes-diagram.png')
print('diagram saved')

# ---------------------------------------------------------------- docx
doc = Document()
st = doc.styles['Normal']
st.font.name = 'Calibri'
st.font.size = Pt(12)
for sec in doc.sections:
    sec.top_margin = Inches(0.5); sec.bottom_margin = Inches(0.5)
    sec.left_margin = Inches(0.7); sec.right_margin = Inches(0.7)

def h(text, size=14, space_before=5):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space_before)
    p.paragraph_format.space_after = Pt(4)
    r = p.add_run(text); r.bold = True; r.font.size = Pt(size)
    return p

def para(text, size=12, italic=False, space_after=4):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(space_after)
    r = p.add_run(text); r.font.size = Pt(size); r.italic = italic
    return p

def blank_lines(n=1):
    for _ in range(n):
        para('________________________________________________________________________', 11, space_after=0)

t = doc.add_paragraph(); t.alignment = WD_ALIGN_PARAGRAPH.CENTER
r = t.add_run('GUIDED NOTES — How Typhoons Develop'); r.bold = True; r.font.size = Pt(16)
para('Science 8 · Term 3 · Week 1      Name: ___________________________      Section: ____________      Date: __________', 11)
para('Follow the slides. Fill in the blanks with the missing words. Write only what your teacher asks you to write.', 11, italic=True)

h('1 · Ingredient 1: Warm ocean fuel')
para('A typhoon needs ocean water that is __________ °C or warmer.')
para('Warm water ____________________ and rises as __________ air. This moist air is the typhoon’s ______________.')
para('No warm water → no ______________.')

h('2 · The other conditions')
para('Aside from warm water, a typhoon also needs:')
para('•  a starting ____________________ (a disturbance in the weather)')
para('•  ______________ air in the atmosphere')
para('•  spin from the ____________________ effect')
para('•  weak wind ______________, so the storm is not torn apart')

h('3 · The birth of a typhoon')
para('Complete the chain:')
para('Warm water ________________ → moist air __________ and cools → ______________ form, heat is released → air rushes in and starts to ______________ → the ______________ forms at the center.')

h('4 · How a typhoon develops — the stages')
tbl = doc.add_table(rows=5, cols=3)
tbl.style = 'Table Grid'
tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
rows = [
    ('Stage', 'Name', 'Wind speed'),
    ('1', 'Disturbance', 'weak winds'),
    ('2', 'Tropical ____________________', '≤ 61 km/h'),
    ('3', 'Tropical ____________________', '62–88 km/h'),
    ('4', '____________________', '118–184 km/h'),
]
for i, row in enumerate(rows):
    for j, txt in enumerate(row):
        cell = tbl.rows[i].cells[j]
        cell.text = ''
        p = cell.paragraphs[0]
        r = p.add_run(txt); r.font.size = Pt(12); r.bold = (i == 0)
para('Winds get ____________________ at every stage.', 12, space_after=2)
para('Also: Severe Tropical Storm = 89–117 km/h · Super Typhoon = 185+ km/h', 11, italic=True)

h('5 · Parts of a typhoon — label the diagram')
para('Word bank:  EYE · EYEWALL · INNER RAINBANDS · OUTER RAINBANDS')
pic_p = doc.add_paragraph(); pic_p.alignment = WD_ALIGN_PARAGRAPH.CENTER
pic_p.paragraph_format.space_after = Pt(2)
pic_p.add_run().add_picture(BASE + '/student-notes-diagram.png', width=Inches(4.8))
para('Which part is the most dangerous? ____________________   Why? ________________________________________', 12)

h('6 · Why the Philippines?')
para('East of the Philippines is the warm ____________________ Ocean — the most active typhoon basin on Earth.')
para('We lie __________° to __________° north of the equator, where storms can spin.')
para('About __________ cyclones enter our area each year, and about __________ to __________ of them reach land.')

h('7 · The PAR: our watch zone')
para('PAR means ________________________________________________________.')
para('Inside the PAR, ______________ watches every cyclone. When a cyclone enters, it gets a local ______________ and official ______________.')
para('Bulletins report three things: ______________, ______________, and ______________.')

h('EXIT QUESTIONS — answer in full sentences')
para('1. List what a typhoon needs to form (from memory).')
blank_lines(2)
para('2. In one sentence: why is the Philippines prone to typhoons?')
blank_lines(2)
para('3. Which part of a typhoon is most dangerous — the eye or the eyewall? Why?')
blank_lines(2)

key_h = h('TEACHER KEY — remove this page before printing for students', 12)
key_h.paragraph_format.page_break_before = True
key = [
    '1 · 26.5 °C · evaporates · moist · fuel · typhoon',
    '2 · disturbance · moist · Coriolis · shear',
    '3 · evaporates · rises · clouds · spin · eye',
    '4 · 2 Tropical Depression · 3 Tropical Storm · 4 Typhoon · stronger',
    '5 · 1 = eye · 2 = eyewall · 3 = inner rainbands · 4 = outer rainbands · Most dangerous: the eyewall — strongest winds and heaviest rain (the eye is calm).',
    '6 · Pacific · 5° to 20° · about 20 · 8 to 9',
    '7 · Philippine Area of Responsibility · PAGASA · name · bulletins · location, strength, movement',
    'Exit 1 · warm ocean water (26.5 °C or warmer), a starting disturbance, moist air, Coriolis spin, weak wind shear.',
    'Exit 2 · Sample: The Philippines is prone to typhoons because it sits beside the warm Pacific Ocean, in the band where storms can spin and in the path of the ITCZ and monsoons.',
    'Exit 3 · The eyewall — it has the strongest winds and heaviest rain; the eye is calm.',
]
for k in key:
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(k); r.font.size = Pt(9)

doc.save(BASE + '/student-notes.docx')
print('docx saved')
