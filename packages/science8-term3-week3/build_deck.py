#!/usr/bin/env python3
"""Tanghal — Science 8 Term 3 Week 3 (Tides) weekly deck.
ONE deck, 78 slides: title + competency + 5 sessions x 15 + References.
Body text >=24pt everywhere outside References (audited at the end).
Notes on EVERY slide in SAY / ASK / POINT AT form. Run with the teacher-office venv python."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from deck_content import SESSIONS, SESSION_TITLES
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

BASE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(BASE, "assets")
OUT = os.path.join(BASE, "lesson-ppt-weekly.pptx")
NAVY = RGBColor(0x0B, 0x2C, 0x4A); TEAL = RGBColor(0x0E, 0x7A, 0x7B)
LIGHT = RGBColor(0xE8, 0xF2, 0xF8); AMBER = RGBColor(0xB4, 0x53, 0x09)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); DARK = RGBColor(0x1A, 0x1A, 0x1A)

prs = Presentation()
prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

def add_slide():
    return prs.slides.add_slide(BLANK)

def box(slide, l, t, w, h, fill=None, shape=MSO_SHAPE.RECTANGLE):
    sh = slide.shapes.add_shape(shape, Inches(l), Inches(t), Inches(w), Inches(h))
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid(); sh.fill.fore_color.rgb = fill
    sh.line.fill.background()
    return sh

def text(slide, l, t, w, h, txt, size=28, bold=False, color=DARK, align=PP_ALIGN.LEFT):
    tb = slide.shapes.add_textbox(Inches(l), Inches(t), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    lines = txt.split("\n")
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln
        r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color
        r.font.name = "DejaVu Sans"
    return tb

def notes(slide, say, ask, point):
    slide.notes_slide.notes_text_frame.text = f"SAY: {say}\nASK: {ask}\nPOINT AT: {point}"

def header(slide, title, tag):
    box(slide, 0, 0, 13.333, 1.05, NAVY)
    text(slide, 0.4, 0.18, 10.6, 0.75, title, 30, True, WHITE)
    text(slide, 11.1, 0.3, 1.9, 0.5, tag, 24, True, RGBColor(0x9F, 0xD0, 0xF0), PP_ALIGN.RIGHT)

def bullets(slide, items, top=1.35, left=0.5, width=7.4, size=27):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(4.9))
    tf = tb.text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(10)
        r = p.add_run(); r.text = "•  " + it
        r.font.size = Pt(size); r.font.color.rgb = DARK; r.font.name = "DejaVu Sans"

def visual(slide, img, title):
    if img:
        slide.shapes.add_picture(os.path.join(ASSETS, img), Inches(8.25), Inches(1.5), width=Inches(4.6))
    else:
        box(slide, 8.25, 1.6, 4.6, 3.4, TEAL, MSO_SHAPE.ROUNDED_RECTANGLE)
        text(slide, 8.5, 2.6, 4.1, 1.4, "SCIENCE 8 · TIDES", 28, True, WHITE, PP_ALIGN.CENTER)

def write_strip(slide, txt):
    box(slide, 0.4, 6.42, 12.53, 0.95, RGBColor(0xFF, 0xF3, 0xC4))
    text(slide, 0.6, 6.55, 12.1, 0.75, "✎ WRITE THIS: " + txt, 24, True, AMBER)

def build_slide(kind, title, items, img, wt, tag, sidx):
    s = add_slide()
    if kind == "divider":
        box(s, 0, 0, 13.333, 7.5, NAVY)
        text(s, 0.7, 2.2, 11.9, 1.6, title, 40, True, WHITE)
        bullets_txt = "\n".join(items)
        text(s, 0.7, 4.1, 11.9, 1.6, bullets_txt, 28, False, RGBColor(0xCF, 0xE6, 0xF5))
        notes(s, f"We start Session {sidx}. Read the session title aloud and set the scene in one sentence.",
              "What do you remember from the last session that connects to this title?",
              "the session title, then the big question line under it.")
        return s
    header(s, title, tag)
    if kind == "check":
        box(s, 0.5, 1.5, 12.33, 3.6, LIGHT, MSO_SHAPE.ROUNDED_RECTANGLE)
        text(s, 0.8, 1.8, 11.7, 3.0, "\n".join(items), 30, True, NAVY)
        text(s, 0.5, 5.4, 12.33, 0.8, "Think first. No shouting out — hands up when ready.", 26, False, DARK)
        notes(s, "Read the check question slowly, twice. Give the class 20 seconds of silent thinking time.",
              "Who can answer — and can you say WHY, not just the letter?",
              "each option in turn as you read it.")
    elif kind == "exit":
        box(s, 0.5, 1.5, 12.33, 3.6, RGBColor(0xE6, 0xF4, 0xEA), MSO_SHAPE.ROUNDED_RECTANGLE)
        text(s, 0.8, 1.8, 11.7, 3.0, "\n".join(items), 28, True, NAVY)
        text(s, 0.5, 5.4, 12.33, 0.8, "Exit check — this tells me what to reteach tomorrow.", 26, False, DARK)
        notes(s, "Read the exit check aloud. Learners answer on paper, from memory, no notes open.",
              "What was the hardest part of today's exit check?",
              "the exit-check text; collect papers as learners leave.")
    else:
        bullets(s, items)
        visual(s, img, title)
        if wt:
            write_strip(s, wt)
        notes(s, f"Teach the slide title idea first: {title}. Read each bullet, then explain it in your own words with the Bislig example where one exists.",
              "Ask one learner to restate the last bullet in their own words before moving on.",
              "the diagram or visual on the right while you explain; point at each label as you name it.")
    return s

# ---- title slide
s = add_slide()
box(s, 0, 0, 13.333, 7.5, NAVY)
text(s, 0.7, 1.6, 11.9, 1.8, "Moon and Tides", 54, True, WHITE)
text(s, 0.7, 3.3, 11.9, 1.2, "Science 8 · Term 3 · Week 3 — How the Moon and Sun move the ocean, and how tides can make electricity", 30, False, RGBColor(0xCF, 0xE6, 0xF5))
text(s, 0.7, 5.2, 11.9, 0.9, "BOW Q3 targets 34–40 · Five sessions · In all diagrams, sunlight comes from the LEFT", 26, False, RGBColor(0x9F, 0xD0, 0xF0))
notes(s, "Welcome the class to Week 3. Last week was typhoons; this week we follow the Moon instead of the wind.",
      "Who has seen the sea in Bislig Bay look very different in the morning and the afternoon?",
      "the subtitle, then the 'sunlight from the LEFT' rule at the bottom — it governs every diagram this week.")

# ---- competency slide
s = add_slide()
header(s, "Standards and competencies (verbatim)", "WEEK 3")
bullets(s, [
 "Content standard: The interaction between the Sun, Earth, and Moon causes tides.",
 "Performance standard: learners identify that predictable interactions of the Sun–Earth–Moon system result in tidal effects.",
 "Competency 1: Relate the relative movements of the Earth, Moon, and Sun with the occurrence of tides.",
 "Competency 2: Draw on information from secondary sources to identify situations where tidal difference could be exploited to generate renewable energy.",
 "Unpacked targets 34–40: Moon's gravity (34) · Sun's gravity (35) · spring vs neap (36) · alignment diagrams (37) · energy places (38) · barrages/turbines (39) · advantages & limitations (40).",
], width=12.3, size=26)
notes(s, "Read the two competencies aloud exactly as written in the Budget of Work. Everything this week serves these two sentences.",
      "Which competency sounds harder — explaining tides, or judging energy sites? Why?",
      "Competency 1 first, then Competency 2, then the target list.")

# ---- sessions
for si, sess in enumerate(SESSIONS, 1):
    for (kind, title, items, img, wt) in sess:
        build_slide(kind, title, items, img, wt, f"S{si} · WK3", si)

# ---- references
s = add_slide()
header(s, "References", "WEEK 3")
refs = [
 "DepEd Grade 8 Science Three-Term Budget of Work (Q3), targets 34–40, Term 3 Week 3.",
 "DepEd MATATAG Lesson Exemplar, Science Q3 Lesson 7 'Moon and Tides' + LAS (SY 2025–2026) — used WITH office corrections: Q5 key = high tides; Moon's orbit ≈27.3 days; neap = partly cancels; storm surge, not rainfall.",
 "LAS alignment animation (checked at build): phystv, 'Sun, earth, moon animation', youtube.com/watch?v=_QcgDiF1a14 — the clip the LAS itself assigns.",
 "DepEd-aligned YouTube lesson (checked at build): Sir Wowie Studios, 'Quarter 3: Science 8 Week 7 | Moons and Tides | MATATAG Curriculum', youtube.com/watch?v=VqB_riEzn4I.",
 "NAMRIA, Philippine Tide and Current Tables (tide authority); Bislig Bay predictions via PAGASA–Mindanao PRSD daily tide post (NAMRIA-credited). Local data slide uses Tandag MODEL data (Open-Meteo via weatherph.com, 30 Nov–1 Dec 2026), labeled as model data.",
 "San Bernardino Strait tidal-stream project: SABELLA / H&B (planned, not operating); hydrodynamic site modelling via PNNL/Tethys.",
]
tb = s.shapes.add_textbox(Inches(0.5), Inches(1.35), Inches(12.33), Inches(5.8))
tf = tb.text_frame; tf.word_wrap = True
for i, r_ in enumerate(refs):
    p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
    p.space_after = Pt(10)
    run = p.add_run(); run.text = "•  " + r_
    run.font.size = Pt(20); run.font.color.rgb = DARK; run.font.name = "DejaVu Sans"
notes(s, "These are the sources for the whole week. Note the corrections line — we do not copy the exemplar where the roadmap proved it wrong.",
      "Why do we check even DepEd materials before teaching from them?",
      "the corrections entry first, then the NAMRIA entry.")

prs.save(OUT)
print("saved", OUT, "slides:", len(prs.slides.__iter__.__self__._sldIdLst))

# ---- font audit: 0 runs <24pt outside References (last slide)
from pptx import Presentation as P2
chk = P2(OUT)
bad = 0; notes_missing = 0
for i, sl in enumerate(chk.slides):
    if not sl.has_notes_slide or not sl.notes_slide.notes_text_frame.text.strip():
        notes_missing += 1
    if i == len(chk.slides._sldIdLst) - 1:
        continue
    for sh in sl.shapes:
        if not sh.has_text_frame: continue
        for p in sh.text_frame.paragraphs:
            for r in p.runs:
                if r.font.size is not None and r.font.size < Pt(24):
                    bad += 1; print("SMALL RUN slide", i+1, r.text[:40], r.font.size.pt)
print(f"font audit: runs <24pt outside References = {bad}; slides missing notes = {notes_missing}; total slides = {len(chk.slides._sldIdLst)}")
