#!/usr/bin/env python3
"""Grade 7 MAPEH Term 3 Week 1 PPT: visual-first, SAY/ASK/POINT AT notes, WRITE THIS strips."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = '/home/hatch/workspace/teacher-office-trial/mapeh7-term3-week1-music-arts'
NAVY = RGBColor(0x0B, 0x2C, 0x4A); TEAL = RGBColor(0x0E, 0x7A, 0x7B); GOLD = RGBColor(0xF2, 0xB8, 0x05)
DARK = RGBColor(0x1A, 0x1A, 0x1A); WHITE = RGBColor(0xFF, 0xFF, 0xFF); LBLUE = RGBColor(0x9E, 0xC8, 0xE8)
XLBLUE = RGBColor(0xCD, 0xE9, 0xF6); SAND = RGBColor(0xF5, 0xE9, 0xC9); STRIP = RGBColor(0xFF, 0xEF, 0x9E)
RED = RGBColor(0xC0, 0x00, 0x00); GREEN = RGBColor(0x2E, 0x7D, 0x32); PURPLE = RGBColor(0x5E, 0x35, 0xB1)
FONT = 'Calibri'

prs = Presentation(); prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def slide(bg=NAVY):
    s = prs.slides.add_slide(BLANK)
    r = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    r.fill.solid(); r.fill.fore_color.rgb = bg; r.line.fill.background(); r.shadow.inherit = False
    return s


def box(s, x, y, w, h, fill=None, line=None, shape=MSO_SHAPE.RECTANGLE):
    r = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None: r.fill.background()
    else: r.fill.solid(); r.fill.fore_color.rgb = fill
    if line is None: r.line.fill.background()
    else: r.line.color.rgb = line; r.line.width = Pt(2)
    r.shadow.inherit = False
    return r


def text(s, x, y, w, h, txt, size=24, bold=False, color=DARK, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True; tf.vertical_anchor = anchor
    lines = txt.split('\n')
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln; r.font.size = Pt(size); r.font.bold = bold
        r.font.color.rgb = color; r.font.name = FONT
    return tb


def title(s, txt, color=WHITE):
    text(s, 0.6, 0.3, 12.1, 1.0, txt, 36, True, color)


def strip(s, txt):
    box(s, 0, 6.85, 13.333, 0.65, STRIP)
    text(s, 0.4, 6.93, 12.6, 0.5, "✎ WRITE THIS:  " + txt, 20, True, DARK)


def notes(s, say, ask, point, extra=""):
    n = s.notes_slide.notes_text_frame
    n.text = f"SAY: {say}\nASK: {ask}\nPOINT AT: {point}" + (f"\n{extra}" if extra else "")


CREDIT = "Visual: original diagram built with presentation shapes for this lesson (no photo used)."

# S1 Title
s = slide()
text(s, 0.8, 1.2, 11.7, 1.6, "Traditions in Today's Arts", 48, True, GOLD, PP_ALIGN.CENTER)
text(s, 0.8, 2.6, 11.7, 1.0, "Integrative Arts of Southeast Asia", 32, True, WHITE, PP_ALIGN.CENTER)
text(s, 0.8, 4.2, 11.7, 1.4, "Grade 7 MAPEH · Music and Arts · Term 3, Week 1\nHow customs and beliefs live inside the arts — and inside today's arts too", 24, False, LBLUE, PP_ALIGN.CENTER)
for i, lbl in enumerate(["WAYANG\nIndonesia", "KHON\nThailand", "WATER PUPPETS\nVietnam", "SINGKIL · OKIR\nPhilippines"]):
    b = box(s, 0.9 + i * 3.1, 5.6, 2.7, 1.1, TEAL)
    text(s, 1.0 + i * 3.1, 5.75, 2.5, 0.9, lbl, 24, True, WHITE, PP_ALIGN.CENTER)
notes(s, "This week we travel around Southeast Asia through its arts — and we end by planning your own creative work.",
      "Which of these four have you heard of before?", "Point at each of the four tiles as you name them.")

# S2 Objectives
s = slide(WHITE)
title(s, "What we will learn this week", NAVY)
objs = ["1 · EXPLORE — Name 4 SEA art forms and the tradition inside each one.",
        "2 · CONNECT — Show how old traditions appear in today's arts.",
        "3 · PLAN — Choose a subject, theme, and medium for your own creative work."]
for i, o in enumerate(objs):
    box(s, 0.8, 1.6 + i * 1.25, 11.9, 1.0, XLBLUE)
    text(s, 1.1, 1.8 + i * 1.25, 11.4, 0.8, o, 26, True, NAVY)
text(s, 0.8, 5.6, 11.9, 0.7, "By Friday, your plan is ready. Making the work comes next week.", 24, False, TEAL)
strip(s, "This week: explore → connect traditions → plan my own work.")
notes(s, "Three jobs this week: explore, connect, plan. The making happens next week — this week we prepare well.",
      "Which job sounds hardest? Why?", "Point at the three objective boxes in order.")

# S3 What is integrative art
s = slide(WHITE)
title(s, "Integrative art = many arts in ONE work", NAVY)
tiles = [("MUSIC", "gamelan, songs"), ("DANCE", "steps, gestures"), ("STORY", "epics, legends"), ("VISUAL ART", "masks, puppets")]
for i, (a, b) in enumerate(tiles):
    box(s, 0.7 + i * 2.6, 1.7, 2.3, 1.9, SAND, GOLD)
    text(s, 0.8 + i * 2.6, 2.0, 2.1, 1.5, a + "\n" + b, 24, True, NAVY, PP_ALIGN.CENTER)
    if i < 3:
        text(s, 3.0 + i * 2.6, 2.25, 0.5, 0.7, "+", 36, True, RED, PP_ALIGN.CENTER)
box(s, 10.9, 1.7, 1.9, 1.9, TEAL)
text(s, 11.0, 2.25, 1.7, 1.0, "ONE\nWORK", 24, True, WHITE, PP_ALIGN.CENTER)
text(s, 0.8, 4.1, 11.9, 1.6, "Example: wayang kulit has puppets (visual), gamelan (music),\na dalang telling an epic (story), and puppet movement (dance-like).", 26, False, DARK)
text(s, 0.8, 5.6, 11.9, 0.7, "Customs, beliefs, and traditions are the stories and values inside the work.", 24, True, PURPLE)
strip(s, "Integrative art combines music, dance, story, and visual art in one work.")
notes(s, "Integrative means combined. One work can sing, move, tell a story, and show designs all at once.",
      "In wayang kulit, where is the music? Where is the story?", "Point at each tile, then at the ONE WORK box.", CREDIT)

# S4 SEA map schematic
s = slide(WHITE)
title(s, "Our map: four stops in Southeast Asia", NAVY)
box(s, 0.7, 1.5, 12.0, 4.6, XLBLUE)
def country(x, y, w, h, name, form, c):
    box(s, x, y, w, h, c)
    text(s, x + 0.1, y + 0.12, w - 0.2, h - 0.2, name + "\n" + form, 24, True, WHITE, PP_ALIGN.CENTER)
country(1.2, 1.9, 2.6, 1.3, "THAILAND", "Khon", TEAL)
country(4.6, 1.7, 2.6, 1.3, "VIETNAM", "Water Puppetry", GREEN)
country(8.6, 1.9, 3.2, 1.3, "PHILIPPINES", "Singkil · Okir", RED)
country(3.4, 4.2, 3.0, 1.3, "INDONESIA", "Wayang Kulit", PURPLE)
text(s, 8.4, 3.6, 3.8, 1.2, "Mindanao ★\nMaranao homeland", 24, True, RED, PP_ALIGN.CENTER)
text(s, 0.8, 6.25, 11.9, 0.5, "Schematic map — positions are approximate, not to scale.", 20, False, DARK)
strip(s, "Wayang–Indonesia · Khon–Thailand · Puppets–Vietnam · Singkil–PH.")
notes(s, "Four stops: Thailand, Vietnam, the Philippines, Indonesia. Our own stop, Maranao art, is right here in Mindanao.",
      "Which stop is closest to Bislig?", "Trace the four country boxes; end on the Mindanao star.", CREDIT)

# S5 Wayang Kulit
s = slide(WHITE)
title(s, "Wayang Kulit — shadow stories (Indonesia)", NAVY)
box(s, 0.8, 1.6, 6.4, 4.4, RGBColor(0xFF, 0xF3, 0xC4), GOLD)  # screen
box(s, 3.3, 2.2, 0.5, 1.6, DARK, shape=MSO_SHAPE.OVAL)  # puppet head shadow
box(s, 3.0, 3.7, 1.1, 1.6, DARK, shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
text(s, 1.0, 5.35, 6.0, 0.5, "light → puppet → SHADOW on screen", 20, True, NAVY, PP_ALIGN.CENTER)
text(s, 7.6, 1.7, 5.1, 4.2, "• Flat puppets made of leather\n• A dalang tells the story\n• Gamelan orchestra plays\n• Stories: Ramayana &\n  Mahabharata epics\n• The stories teach moral\n  lessons — good vs. evil", 24, False, DARK)
strip(s, "Wayang kulit = leather shadow puppets + gamelan; epics teach morals.")
notes(s, "The audience watches shadows, not the puppets. One puppeteer voices every character while the gamelan plays.",
      "Why tell these same epics for hundreds of years? (They teach values.)", "Point at the screen, then the puppet shadow, then the bullet list.", CREDIT)

# S6 Khon
s = slide(WHITE)
title(s, "Khon — the masked dance (Thailand)", NAVY)
box(s, 1.2, 1.7, 3.4, 3.4, GOLD, shape=MSO_SHAPE.OVAL)
box(s, 2.3, 1.15, 1.2, 0.9, RED, shape=MSO_SHAPE.ISOSCELES_TRIANGLE)
text(s, 1.2, 5.2, 3.4, 0.6, "mask + tall crown", 20, True, NAVY, PP_ALIGN.CENTER)
text(s, 5.2, 1.7, 7.5, 4.2, "• Dancers wear ornate masks\n• They perform the Ramakien\n• Ramakien = Thailand's\n  version of the Ramayana\n• Slow, graceful movements\n• A classical orchestra plays\n• Almost no speaking —\n  narrators tell the story", 24, False, DARK)
strip(s, "Khon: masked dancers perform the Ramakien, Thailand's Ramayana.")
notes(s, "In khon, the mask tells you the character. The dancers do not speak; narrators and singers carry the story.",
      "How is khon different from wayang kulit? (Real dancers, not shadows.)", "Point at the mask and crown, then the Ramakien line.", CREDIT)

# S7 Water puppetry
s = slide(WHITE)
title(s, "Water Puppetry — puppets on water (Vietnam)", NAVY)
box(s, 0.8, 3.6, 11.9, 2.2, LBLUE)
for i in range(6):
    box(s, 0.9 + i * 2.0, 4.6, 1.7, 0.5, TEAL, shape=MSO_SHAPE.WAVE)
box(s, 5.6, 2.0, 0.6, 1.7, RED, shape=MSO_SHAPE.OVAL)
box(s, 5.25, 3.3, 1.3, 0.5, RED)
text(s, 4.4, 1.5, 3.6, 0.5, "wooden puppet", 20, True, NAVY, PP_ALIGN.CENTER)
text(s, 0.8, 1.55, 3.6, 1.8, "Puppeteers stand\nIN the water,\nhidden by a screen.", 24, True, PURPLE)
text(s, 9.2, 1.55, 3.6, 1.8, "Scenes: farming,\nfishing, festivals,\nold legends.", 24, True, PURPLE)
text(s, 0.8, 6.0, 11.9, 0.6, "Born in the rice-farming villages of the Red River Delta — with live folk music and singing.", 24, False, DARK, PP_ALIGN.CENTER)
strip(s, "Water puppetry: puppets dance on water; village life and legends.")
notes(s, "The puppeteers are waist-deep in water behind the screen. The stage is a pond — perfect for stories about rice farming and fishing.",
      "Why is water the right stage for farming stories?", "Point at the puppet, then the water and waves.", CREDIT)

# S8 Singkil + Okir
s = slide(WHITE)
title(s, "Singkil and Okir — Maranao art (Philippines, Mindanao)", NAVY)
for i in range(3):
    box(s, 1.0 + i * 0.9, 2.0, 0.35, 3.6, GOLD)
    box(s, 1.35 + i * 0.9, 2.0, 0.35, 3.6, TEAL)
text(s, 0.8, 5.8, 3.6, 0.5, "bamboo poles of Singkil", 20, True, NAVY, PP_ALIGN.CENTER)
for i in range(3):
    box(s, 5.2 + i * 1.05, 2.4, 1.0, 1.0, None, TEAL, shape=MSO_SHAPE.ARC)
text(s, 5.0, 3.7, 3.4, 1.6, "OKIR — flowing curved\ndesigns, like plants\nand waves", 24, True, TEAL, PP_ALIGN.CENTER)
text(s, 8.9, 1.7, 3.9, 4.2, "• Singkil: princess dances\n  between bamboo poles\n• Story: the Darangen epic\n• Sarimanok: legendary bird,\n  famous okir motif\n• Our heritage — Mindanao!", 24, False, DARK)
strip(s, "Singkil is from the Darangen epic. Okir = Maranao curved design.")
notes(s, "This stop is home. Singkil retells a scene from the Darangen, and okir curves carry the sarimanok — a symbol of good fortune.",
      "Where have you seen a sarimanok or okir curves near Bislig?", "Point at the poles, the okir arcs, then the sarimanok line.", CREDIT)

# S9 Tradition -> Today
s = slide(WHITE)
title(s, "Tradition → Today: what stayed, what changed", NAVY)
box(s, 0.7, 1.6, 5.6, 2.0, SAND, GOLD)
text(s, 0.9, 1.75, 5.2, 1.8, "THEN: Wayang kulit tells\nthe Ramayana (Indonesia)", 24, True, NAVY, PP_ALIGN.CENTER)
text(s, 6.35, 2.15, 0.7, 0.8, "→", 36, True, RED, PP_ALIGN.CENTER)
box(s, 7.1, 1.6, 5.6, 2.0, XLBLUE, TEAL)
text(s, 7.3, 1.75, 5.2, 1.8, "NOW: Wayang kulit tells\nStar Wars (Malaysia)", 24, True, NAVY, PP_ALIGN.CENTER)
box(s, 0.7, 4.0, 5.6, 2.0, SAND, GOLD)
text(s, 0.9, 4.15, 5.2, 1.8, "THEN: Okir carved on\nwood and boats (Maranao)", 24, True, NAVY, PP_ALIGN.CENTER)
text(s, 6.35, 4.55, 0.7, 0.8, "→", 36, True, RED, PP_ALIGN.CENTER)
box(s, 7.1, 4.0, 5.6, 2.0, XLBLUE, TEAL)
text(s, 7.3, 4.15, 5.2, 1.8, "NOW: Sarimanok in logos,\nmurals, festival costumes", 24, True, NAVY, PP_ALIGN.CENTER)
text(s, 0.8, 6.2, 11.9, 0.55, "STAYED: form and motif.  CHANGED: story, materials, uses.", 24, True, PURPLE, PP_ALIGN.CENTER)
strip(s, "Traditions live on: the form stays, the story and materials can change.")
notes(s, "Malaysian puppeteers perform wayang with Star Wars figures — same puppets, screen, and music, new heroes. Okir moved from boats to logos.",
      "In the wayang pair, name one thing that stayed and one that changed.", "Point at THEN, the arrow, then NOW — for both rows.", CREDIT)

# S10 Check questions
s = slide(WHITE)
title(s, "Quick check — shout it, then write it", NAVY)
qs = ["1 · Which country is wayang kulit from?",
      "2 · The Ramakien is Thailand's version of which epic?",
      "3 · Name one tradition inside Singkil.",
      "4 · A new mural uses okir curves. What stayed — and what changed?"]
for i, q in enumerate(qs):
    box(s, 0.8, 1.6 + i * 1.15, 11.9, 0.9, XLBLUE)
    text(s, 1.1, 1.8 + i * 1.15, 11.4, 0.7, q, 26, True, NAVY)
strip(s, "Answers: 1 Indonesia · 2 Ramayana · 3 Darangen · 4 Motif stayed.")
notes(s, "Take answers aloud first, fast. Then everyone writes — the strip has the answers, so self-checking is instant.",
      "Use the four questions in order; cold-call gently.", "Point at each question card as you ask it.")

# S11 Watch & Learn
s = slide(NAVY)
title(s, "Watch & Learn — for reference", GOLD)
vids = [("1 · Grade 7 Music & Arts: Contemporary Southeast Asian Art (Term 1, Week 3)", "DepEd-aligned MAPEH 7 lesson · youtube.com/watch?v=8jEiuL9E8js"),
        ("2 · Grade 7 MAPEH Music & Arts Term 2 Week 3 | Binanog & Wayang Kulit | MATATAG", "youtube.com/watch?v=Tv0mByjJI_E"),
        ("3 · SEA POP ep.8 (Thailand, Malaysia, Vietnam, Philippines, Indonesia)", "Cited in DepEd's own Music and Arts 7 exemplar · youtube.com/watch?v=45FI9k_Osh4")]
for i, (a, b) in enumerate(vids):
    box(s, 0.8, 1.5 + i * 1.6, 11.9, 1.45, WHITE)
    text(s, 1.1, 1.6 + i * 1.6, 11.4, 0.75, a, 24, True, NAVY)
    text(s, 1.1, 2.42 + i * 1.6, 11.4, 0.45, b, 20, False, TEAL)
strip(s, "Videos are enrichment — our class examples follow these lessons.")
notes(s, "These are the DepEd/MATATAG lessons this deck follows. Video 1 covers contemporary SEA art; video 2 teaches wayang kulit in depth; video 3 is the SEA POP episode DepEd's exemplar uses.",
      "Which video would help you most before the quiz?", "Point at each video row as you name it.")

# S12 Exit / wrap
s = slide(NAVY)
box(s, 1.4, 1.3, 10.5, 4.6, WHITE, GOLD)
text(s, 1.8, 1.6, 9.7, 0.8, "EXIT TICKET", 32, True, RED, PP_ALIGN.CENTER)
text(s, 1.8, 2.5, 9.7, 3.2, "On a strip of paper, write:\n1 · One art form + its country + its tradition\n2 · One tradition you still see today\n3 · Your plan line: \"My work will show __ using __.\"", 26, False, DARK)
text(s, 0.8, 6.15, 11.9, 0.6, "Next week: we MAKE the integrative creative works you planned.", 24, True, GOLD, PP_ALIGN.CENTER)
strip(s, "Exit: form + country + tradition · one tradition today · my plan line.")
notes(s, "Collect the strips at the door — they are the Session 3 formative check (score out of 5 per the plan).",
      "Read your plan line to your seatmate before you pass it in.", "Point at the three exit items in order.")

prs.save(BASE + '/lesson-ppt.pptx')
print("slides:", len(prs.slides.__iter__.__self__._sldIdLst))
