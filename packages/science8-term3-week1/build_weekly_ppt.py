#!/usr/bin/env python3
"""Tanghal — restructure lesson-ppt.pptx into the weekly packaging standard.

Adds 1 week title slide + 5 session divider slides (in the deck's own visual
system) and reorders so each ILAW session's slides sit behind its divider.
No original slide content, notes, or media is modified.
"""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

SRC = "lesson-ppt.pptx"
OUT = "lesson-ppt-weekly.pptx"

NAVY = RGBColor(0x0B, 0x2C, 0x4A)
GOLD = RGBColor(0xF2, 0xB8, 0x05)
LBLUE = RGBColor(0x9E, 0xC8, 0xE8)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
FONT = "Calibri"

prs = Presentation(SRC)
W = prs.slide_width
H = prs.slide_height
blank = next(l for l in prs.slide_layouts if l.name == "Blank")


def add_rect(slide, x, y, w, h, color):
    sh = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def add_text(slide, x, y, w, h, paras):
    """paras: list of paragraphs; each is a list of runs
    (text, size_pt, bold, color). Optional paragraph dict keys via tuple tail."""
    tb = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, para in enumerate(paras):
        runs, opts = para
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = opts.get("align", PP_ALIGN.LEFT)
        if "space_after" in opts:
            p.space_after = Pt(opts["space_after"])
        if "line" in opts:
            p.line_spacing = opts["line"]
        for text, size, bold, color in runs:
            r = p.add_run()
            r.text = text
            r.font.name = FONT
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.color.rgb = color
    return tb


def set_notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


SESSIONS = [
    ("Model the typhoon recipe",
     "Name the formation conditions a typhoon needs, and explain why warm ocean water (about 26.5 °C or warmer) is its fuel.",
     "SAY: Session 1 — Model the typhoon recipe. Today we name what a typhoon needs to form.\n"
     "ASK (Pre-Lesson): I read a PAGASA line: “Tropical Cyclone Wind Signal No. 1 is raised over Surigao del Sur.” Where was this storm before PAGASA announced it?\n"
     "POINT AT: Point at the objective — warm ocean water is the fuel."),
    ("Investigate how a storm grows",
     "Sequence the stages — disturbance → tropical depression → tropical storm → typhoon — and label the eye, eyewall, and rainbands on a diagram.",
     "SAY: Session 2 — Investigate how a storm grows. Today we sequence the stages and label the parts.\n"
     "ASK (Pre-Lesson recall): List the formation conditions from memory — then compare with a partner.\n"
     "POINT AT: Point at the objective — the stage order and the three parts."),
    ("Compare cases on the map",
     "Explain two map-based reasons the Philippines is prone to typhoons, and compare a disturbance that developed with one that did not.",
     "SAY: Session 3 — Compare cases on the map. Today we use the map to explain why the Philippines is prone to typhoons.\n"
     "ASK (Pre-Lesson retrieval): Complete the chain aloud: warm water → evaporation → rising moist air → ___.\n"
     "POINT AT: Point at the objective — two map-based reasons, proven from the map."),
    ("Test an explanation: the PAR",
     "Locate the PAR boundary on a map, judge given points inside or outside it, and support a claim about when PAGASA begins issuing bulletins.",
     "SAY: Session 4 — Test an explanation: the PAR. Today we judge points inside or outside the PAR and defend a claim.\n"
     "ASK (Pre-Lesson retrieval): Tell a partner — why does a storm weaken over land but strengthen over the Pacific?\n"
     "POINT AT: Point at the objective — every judgment must cite the PAR boundary."),
    ("Apply and assess: first track",
     "Plot a short typhoon track from coordinate data, state when the system entered the PAR, and explain the track using the formation-to-PAR sequence.",
     "SAY: Session 5 — Apply and assess: first track. Today you plot a typhoon track and mark where it entered the PAR.\n"
     "ASK (Warm-up): Rebuild the week chain from memory: conditions → development → why the Philippines → PAR.\n"
     "POINT AT: Point at the objective — plotting first, then explaining the track."),
]

# ---------- Week title slide ----------
s = prs.slides.add_slide(blank)
add_rect(s, 0, 0, 13.333, 7.5, NAVY)
add_text(s, 0.9, 0.95, 11.53, 1.8,
         [([("Science 8 · Term 3 Week 1 — Typhoons", 44, True, WHITE)], {})])
add_rect(s, 0.95, 2.8, 3.2, 0.06, GOLD)
add_text(s, 0.9, 3.05, 11.53, 0.55,
         [([("This week:", 24, True, LBLUE)], {})])
contents = []
for i, (title, _obj, _notes) in enumerate(SESSIONS, 1):
    contents.append(([(f"Session {i} — ", 26, True, GOLD), (title, 26, False, WHITE)],
                     {"space_after": 6, "line": 1.15}))
add_text(s, 0.9, 3.65, 11.53, 3.0, contents)
add_text(s, 0.9, 6.85, 11.53, 0.45,
         [([("Bislig City, Surigao del Sur", 20, False, LBLUE)], {})])
set_notes(s, "SAY: This week we study typhoons — how they are born, how they grow, why the Philippines gets so many, and the PAR, the zone where PAGASA watches them.\n"
             "ASK: Which of the five sessions sounds most interesting to you?\n"
             "POINT AT: Point at the session list — this is our map for the week.")
week_title_id_holder = s

# ---------- Session divider slides ----------
divider_slides = []
for i, (title, obj, notes) in enumerate(SESSIONS, 1):
    s = prs.slides.add_slide(blank)
    add_rect(s, 0, 0, 13.333, 7.5, NAVY)
    add_text(s, 0.9, 1.45, 11.53, 0.75,
             [([("SESSION %d" % i, 30, True, GOLD)], {})])
    add_text(s, 0.9, 2.25, 11.53, 1.6,
             [([(title, 44, True, WHITE)], {})])
    add_rect(s, 0.95, 3.95, 3.2, 0.06, GOLD)
    add_text(s, 0.9, 4.3, 11.53, 1.9,
             [([("Objective:  ", 24, True, LBLUE), (obj, 24, False, WHITE)], {"line": 1.2})])
    add_text(s, 0.9, 6.85, 11.53, 0.45,
             [([("Science 8 · Term 3 · Week 1 — Typhoons", 18, False, LBLUE)], {})])
    set_notes(s, notes)
    divider_slides.append(s)

# ---------- Reorder ----------
sldIdLst = prs.slides._sldIdLst
all_ids = list(sldIdLst)
orig_ids = all_ids[:13]
new_ids = all_ids[13:]  # [week title, div1, div2, div3, div4, div5]
order = [
    new_ids[0],                      # week title
    new_ids[1], *orig_ids[0:5],      # Session 1: old 1-5
    new_ids[2], *orig_ids[5:8],      # Session 2: old 6-8
    new_ids[3], orig_ids[8],         # Session 3: old 9
    new_ids[4], orig_ids[9],         # Session 4: old 10
    new_ids[5], *orig_ids[10:13],    # Session 5: old 11-13
]
assert len(order) == 19, len(order)
for el in all_ids:
    sldIdLst.remove(el)
for el in order:
    sldIdLst.append(el)

prs.save(OUT)
print("saved", OUT)
