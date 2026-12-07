#!/usr/bin/env python3
"""Tanghal deck builder — MAPEH 7 PE & Health Term 3 (parameterized).
Usage: build_ppt.py <slides_module> <outdir>
Slides module defines WEEK (int) and SLIDES: list of tuples
(sess, title, bullets, vis_label, write_this, bridge[, extra_note]).
All text runs >=24pt. Notes on EVERY slide: SAY / ASK / POINT AT +
WRITE THIS + NON-READER ROUTE (+ BISAYA BRIDGE / extra where flagged)."""
import sys, os, math, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[1])) if os.path.dirname(sys.argv[1]) else ".")
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

mod = importlib.import_module(os.path.basename(sys.argv[1]).replace(".py", ""))
OUTDIR = sys.argv[2]
WEEK = mod.WEEK
S = []
for t in mod.SLIDES:
    t = list(t) + [None] * (7 - len(t))
    S.append(tuple(t[:7]))

NAVY = RGBColor(0x14, 0x2B, 0x4D); BG = RGBColor(0x10, 0x20, 0x36)
TEAL = RGBColor(0x0E, 0x7C, 0x86); GOLD = RGBColor(0xF2, 0xB8, 0x05)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); LIGHT = RGBColor(0xDC, 0xE6, 0xF0)

prs = Presentation()
prs.slide_width = Inches(13.333); prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]

def textbox(sl, x, y, w, h, text, size, color=WHITE, bold=False, align=PP_ALIGN.LEFT):
    tb = sl.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = text; p.alignment = align
    for r in p.runs:
        r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color; r.font.name = "Calibri"
    return tb

def notes_for(sess, title, bullets, wt, bridge, extra):
    say = f"SAY: Teach the slide in simple words, slowly. Key line: {bullets[0]}"
    ask = "ASK: Ask one pair to answer aloud; accept Bisaya or Taglish answers, then bridge to the English term."
    point = f"POINT AT: Point at the visual panel ({title}) while you say the key line."
    n = (f"{say}\n{ask}\n{point}\nWRITE THIS: {wt}\n"
         "NON-READER ROUTE: Teacher reads all instructions and choices aloud; learners may answer orally "
         "or through their standing pair partner (partner reads/scribes). No step on this slide requires silent reading.")
    if extra: n += "\n" + extra
    if bridge: n += ("\nBISAYA BRIDGE: Pause here. Explain the hard idea in Bisaya in one or two short "
                      "sentences, give a local example, then return to the English term on the slide.")
    return n

for i, (sess, title, bullets, vis, wt, bridge, extra) in enumerate(S):
    sl = prs.slides.add_slide(BLANK)
    bg = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
    bg.fill.solid(); bg.fill.fore_color.rgb = BG; bg.line.fill.background(); bg.shadow.inherit = False
    textbox(sl, 0.5, 0.25, 9.5, 0.5, f"{sess} · MAPEH 7 · PE & HEALTH · WEEK {WEEK}", 24, GOLD, True)
    textbox(sl, 11.0, 0.25, 1.8, 0.5, f"{i+1} / {len(S)}", 24, LIGHT, False, PP_ALIGN.RIGHT)
    textbox(sl, 0.5, 0.85, 12.3, 1.1, title, 40, WHITE, True)
    full = (title == "Our Standards")
    y = 2.05
    for b in bullets:
        wch = 118 if full else 54
        lines = max(1, math.ceil(len(b) / wch))
        textbox(sl, 0.7, y, 12.3 if full else 8.6, lines * 0.44 + 0.1, "• " + b, 24, LIGHT)
        y += lines * 0.44 + 0.24
    if full:
        panel = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(6.1), Inches(12.33), Inches(0.14))
    else:
        panel = sl.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(9.6), Inches(2.0), Inches(3.2), Inches(3.4))
    panel.fill.solid(); panel.fill.fore_color.rgb = TEAL; panel.line.fill.background(); panel.shadow.inherit = False
    tf = panel.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = vis; p.alignment = PP_ALIGN.CENTER
    for r in p.runs:
        r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = WHITE; r.font.name = "Calibri"
    strip = sl.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(6.55), Inches(12.33), Inches(0.62))
    strip.fill.solid(); strip.fill.fore_color.rgb = GOLD; strip.line.fill.background(); strip.shadow.inherit = False
    tf = strip.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = "WRITE THIS: " + wt; p.alignment = PP_ALIGN.LEFT
    for r in p.runs:
        r.font.size = Pt(24); r.font.bold = True; r.font.color.rgb = NAVY; r.font.name = "Calibri"
    sl.notes_slide.notes_text_frame.text = notes_for(sess, title, bullets, wt, bridge, extra)

out = os.path.join(OUTDIR, "lesson-ppt.pptx")
prs.save(out)
print("slides:", len(S), "->", out)
