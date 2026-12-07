#!/usr/bin/env python3
"""Tanghal deck builder for Weeks 6/7 — one weekly deck, >=75 slides, notes on
every slide (SAY/ASK/POINT AT), body >=24pt, WRITE THIS strips, visuals drawn
with shapes. Usage: build_pptx.py <content_module> <outdir>"""
import sys, os, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml.ns import qn

mod = importlib.import_module(sys.argv[1])
OUTDIR = sys.argv[2]
W, H = 13.333, 7.5
NAVY = RGBColor(0x14, 0x2B, 0x4D); TEAL = RGBColor(0x0E, 0x7C, 0x86)
GOLD = RGBColor(0xF2, 0xB8, 0x05); LIGHT = RGBColor(0xED, 0xF2, 0xF7)
WHITE = RGBColor(0xFF, 0xFF, 0xFF); DARK = RGBColor(0x1A, 0x20, 0x2C)
RED = RGBColor(0xC0, 0x39, 0x2B); GREEN = RGBColor(0x1E, 0x8A, 0x49)

prs = Presentation()
prs.slide_width = Inches(W); prs.slide_height = Inches(H)
BLANK = prs.slide_layouts[6]

def slide():
    return prs.slides.add_slide(BLANK)

def rect(s, x, y, w, h, color, shape=MSO_SHAPE.RECTANGLE):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    sh.fill.solid(); sh.fill.fore_color.rgb = color; sh.line.fill.background()
    sh.shadow.inherit = False
    return sh

def txt(s, x, y, w, h, text, size=24, bold=False, color=DARK, align=PP_ALIGN.LEFT):
    tb = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = tb.text_frame; tf.word_wrap = True
    lines = text.split("\n")
    for i, ln in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.alignment = align
        r = p.add_run(); r.text = ln
        r.font.size = Pt(size); r.font.bold = bold; r.font.name = "Calibri"
        r.font.color.rgb = color
    return tb

def notes(s, say, ask, point):
    s.notes_slide.notes_text_frame.text = f"SAY: {say}\nASK: {ask}\nPOINT AT: {point}"

def visual(s, kind, x=8.6, y=1.7, w=4.2, h=4.6):
    """Draw a simple accurate diagram in the right panel."""
    rect(s, x, y, w, h, LIGHT)
    cx = x + w/2
    if kind == "bowling":
        for i in range(3):
            rect(s, x+0.5+i*0.55, y+0.7, 0.42, 1.0, WHITE)
        rect(s, x+0.5, y+3.3, 1.15, 1.15, RED, MSO_SHAPE.OVAL)
        txt(s, x+1.9, y+3.5, 2.1, 0.7, "fast ball →", 24, True, RED)
    elif kind == "bars":
        rect(s, x+0.5, y+3.2, 0.8, 1.0, TEAL); rect(s, x+1.7, y+1.4, 0.8, 2.8, GOLD)
        rect(s, x+2.9, y+2.3, 0.8, 1.9, NAVY)
        txt(s, x+0.3, y+0.25, 3.7, 0.6, "compare the bars", 24, True, NAVY)
    elif kind == "tank":
        rect(s, x+1.2, y+0.5, 1.8, 1.1, TEAL)
        rect(s, x+1.95, y+1.6, 0.3, 2.2, NAVY)
        rect(s, x+0.4, y+3.8, 3.4, 0.35, NAVY)
        txt(s, x+0.3, y+0.05, 3.7, 0.5, "stored up high", 24, True, NAVY)
    elif kind == "spring":
        for i in range(5):
            rect(s, x+0.4+i*0.68, y+1.8, 0.34, 1.1, GOLD if i % 2 == 0 else TEAL)
        txt(s, x+0.3, y+0.6, 3.7, 0.6, "squeezed = stored", 24, True, NAVY)
    elif kind == "balloon":
        rect(s, cx-0.85, y+0.7, 1.7, 2.1, RED, MSO_SHAPE.OVAL)
        rect(s, x+0.9, y+3.3, 2.4, 0.55, NAVY)
        for wx in (x+1.15, x+2.6):
            rect(s, wx, y+3.85, 0.5, 0.5, DARK, MSO_SHAPE.OVAL)
    elif kind == "particles":
        import random; random.seed(7)
        for (bx, col, n, sp) in ((x+0.3, TEAL, 6, 0.5), (x+2.2, RED, 6, 0.9)):
            rect(s, bx, y+1.2, 1.7, 2.4, WHITE)
            for i in range(n):
                px = bx + 0.25 + (i % 3) * 0.55; py = y + 1.55 + (i // 3) * 0.9
                rect(s, px, py, 0.3, 0.3, col, MSO_SHAPE.OVAL)
        txt(s, x+0.25, y+0.25, 3.8, 0.6, "slow = cold · fast = hot", 24, True, NAVY)
    elif kind == "track":
        # U-basin with grid lines and A..G labels
        for i in range(4):
            ln = rect(s, x+0.3, y+0.6+i*0.95, 3.6, 0.03, RGBColor(0xB0,0xBE,0xC5))
        pts = {"A": (0.35, 0.55), "B": (0.75, 1.9), "C": (1.05, 2.7), "D": (1.8, 3.55),
               "E": (2.35, 3.15), "F": (2.75, 2.35), "G": (3.25, 0.85)}
        for lab, (dx, dy) in pts.items():
            rect(s, x+dx, y+dy, 0.42, 0.42, GOLD, MSO_SHAPE.OVAL)
            txt(s, x+dx-0.05, y+dy-0.52, 0.6, 0.5, lab, 24, True, NAVY)
    elif kind == "ramp":
        sh = rect(s, x+0.4, y+3.4, 3.4, 0.28, NAVY)
        rect(s, x+0.4, y+1.1, 0.28, 2.55, NAVY)
        rect(s, x+0.55, y+0.75, 0.55, 0.55, RED, MSO_SHAPE.OVAL)
        rect(s, x+3.15, y+2.95, 0.6, 0.45, GOLD)
        txt(s, x+0.3, y+0.15, 3.7, 0.55, "high start → fast finish", 24, True, NAVY)
    elif kind == "waterfall":
        rect(s, x+0.3, y+0.5, 1.5, 0.5, NAVY)
        rect(s, x+1.45, y+1.0, 0.4, 2.3, TEAL)
        rect(s, x+0.5, y+3.3, 3.2, 0.5, TEAL)
        txt(s, x+0.3, y+3.9, 3.7, 0.55, "PE → KE as it falls", 24, True, NAVY)
    elif kind == "ballup":
        rect(s, cx-0.3, y+0.55, 0.6, 0.6, RED, MSO_SHAPE.OVAL)
        txt(s, cx-1.6, y+0.05, 3.2, 0.5, "top: KE = 0, PE max", 24, True, NAVY, PP_ALIGN.CENTER)
        for i, yy in enumerate((1.5, 2.3, 3.1)):
            rect(s, cx-0.22, y+yy, 0.44, 0.44, GOLD, MSO_SHAPE.OVAL)
        rect(s, x+0.4, y+3.9, 3.4, 0.25, NAVY)
    elif kind == "pendulum":
        rect(s, x+0.4, y+0.4, 3.4, 0.25, NAVY)
        ln = rect(s, cx-0.03, y+0.65, 0.06, 2.6, DARK)
        ln.rotation = 18
        rect(s, cx+0.42, y+3.05, 0.62, 0.62, RED, MSO_SHAPE.OVAL)
        txt(s, x+0.25, y+3.85, 3.8, 0.55, "release high → fast bottom", 24, True, NAVY)
    elif kind == "ballbounce":
        heights = (0.6, 1.5, 2.2, 2.7)
        for i, yy in enumerate(heights):
            rect(s, x+0.5+i*0.9, y+yy, 0.5, 0.5, RED if i == 0 else GOLD, MSO_SHAPE.OVAL)
        rect(s, x+0.3, y+3.6, 3.6, 0.25, NAVY)
        txt(s, x+0.25, y+0.1, 3.8, 0.5, "each bounce lower", 24, True, NAVY)
    elif kind == "law":
        rect(s, x+0.3, y+3.9, 3.6, 0.14, NAVY)
        rect(s, x+2.02, y+0.7, 0.07, 3.2, RED)
        ln = rect(s, x+0.35, y+1.15, 1.75, 0.09, GOLD); ln.rotation = 28
        ln2 = rect(s, x+2.05, y+1.15, 1.75, 0.09, TEAL); ln2.rotation = -28
        txt(s, x+0.3, y+0.2, 3.7, 0.55, "θi = θr (from normal)", 24, True, NAVY)
    elif kind == "plane":
        rect(s, x+2.0, y+0.6, 0.16, 3.6, NAVY)
        rect(s, x+0.75, y+1.5, 0.5, 1.7, RED)
        rect(s, x+2.95, y+1.5, 0.5, 1.7, TEAL)
        txt(s, x+0.25, y+0.15, 3.8, 0.5, "object = image size", 24, True, NAVY)
    elif kind in ("concave","convexl"):
        sh = rect(s, x+0.5, y+0.8, 1.1, 3.2, TEAL, MSO_SHAPE.OVAL)
        rect(s, x+1.15, y+0.8, 0.5, 3.2, LIGHT)
        for i,yy in enumerate((1.1, 2.3, 3.5)):
            ln = rect(s, x+1.7, y+yy, 1.9, 0.07, GOLD)
        rect(s, x+3.55, y+2.25, 0.14, 0.14, RED, MSO_SHAPE.OVAL)
        txt(s, x+0.3, y+4.15, 3.7, 0.5, "converges → F", 24, True, NAVY)
    elif kind in ("convexm","concavel"):
        sh = rect(s, x+2.6, y+0.8, 1.1, 3.2, GOLD, MSO_SHAPE.OVAL)
        rect(s, x+2.6, y+0.8, 0.5, 3.2, LIGHT)
        for i,yy in enumerate((1.1, 2.3, 3.5)):
            ln = rect(s, x+0.5, y+yy, 1.9, 0.07, TEAL)
        txt(s, x+0.3, y+4.15, 3.7, 0.5, "diverges — wide view", 24, True, NAVY)
    elif kind == "block":
        rect(s, x+1.5, y+0.7, 1.3, 3.3, TEAL)
        ln = rect(s, x+0.3, y+1.0, 1.5, 0.09, GOLD); ln.rotation = 24
        ln2 = rect(s, x+1.55, y+1.75, 1.15, 0.09, GOLD); ln2.rotation = 10
        ln3 = rect(s, x+2.65, y+2.15, 1.4, 0.09, GOLD); ln3.rotation = 24
        txt(s, x+0.25, y+4.15, 3.8, 0.5, "bends in · exits parallel", 24, True, NAVY)
    elif kind == "prism":
        tri = rect(s, x+1.35, y+0.9, 1.5, 2.6, WHITE, MSO_SHAPE.ISOSCELES_TRIANGLE)
        ln = rect(s, x+0.3, y+2.0, 1.2, 0.1, DARK)
        for i,col in enumerate((RED, GOLD, TEAL)):
            ln = rect(s, x+2.7, y+1.5+i*0.55, 1.3, 0.09, col); ln.rotation = -12+i*12
        txt(s, x+0.25, y+4.15, 3.8, 0.5, "white in → spectrum out", 24, True, NAVY)
    elif kind == "rainbow":
        for i,col in enumerate((RED, GOLD, TEAL, NAVY)):
            arc = rect(s, x+0.5+i*0.28, y+0.7+i*0.28, 3.2-2*i*0.28, 3.2-2*i*0.28, col, MSO_SHAPE.OVAL)
            arc.fill.background()
        txt(s, x+0.25, y+4.15, 3.8, 0.5, "red 42° · violet 40°", 24, True, NAVY)
    elif kind == "table":
        for i in range(4):
            rect(s, x+0.3, y+0.7+i*0.85, 3.6, 0.6, WHITE if i%2==0 else LIGHT)
        txt(s, x+0.3, y+0.15, 3.7, 0.5, "corrected table", 24, True, NAVY)
    else:  # generic
        rect(s, cx-0.75, y+1.3, 1.5, 1.5, TEAL, MSO_SHAPE.OVAL)
        txt(s, cx-0.75, y+1.72, 1.5, 0.7, "E", 32, True, WHITE, PP_ALIGN.CENTER)

def content_slide(d, idx, total_sess_start):
    s = slide()
    rect(s, 0, 0, W, 1.25, NAVY)
    txt(s, 0.5, 0.18, 12.3, 0.95, d["title"], 30, True, WHITE)
    has_vis = d["visual"] not in (None, "table")
    bw = 7.7 if has_vis else 12.3
    body = "\n".join("•  " + b for b in d["bullets"])
    t = txt(s, 0.5, 1.55, bw, 4.6, body, 24, False, DARK)
    for p in t.text_frame.paragraphs:
        p.space_after = Pt(10)
    if has_vis:
        visual(s, d["visual"])
    if d.get("write"):
        strip = rect(s, 0.5, 6.35, 12.3, 0.95, GOLD)
        txt(s, 0.7, 6.48, 12.0, 0.75, "✎ " + d["write"], 24, True, DARK)
    say = f"Teach this slide: {d['title']}. " + (d["bullets"][0] if d["bullets"] else "")
    ask = d.get("ask") or "What is the key idea on this slide, in your own words?"
    point = "Point at the title first, then at each bullet as you discuss it" + ("; point at the diagram on the right and trace it with your hand." if has_vis else ".")
    notes(s, say, ask, point)
    return s

# ---- title slide
s = slide(); rect(s, 0, 0, W, H, NAVY)
txt(s, 0.8, 1.6, 11.7, 2.2, mod.TITLE, 40, True, WHITE)
txt(s, 0.8, 4.1, 11.7, 0.8, mod.SUBTITLE, 28, False, GOLD)
txt(s, 0.8, 5.2, 11.7, 0.8, "One deck for the whole week · 5 sessions · 50 minutes each", 24, False, WHITE)
notes(s, f"Open the week: {mod.TITLE}.", "What do you already know about energy?", "Point at the title and the week line.")

# ---- standards slide
s = slide(); rect(s, 0, 0, W, 1.25, NAVY)
txt(s, 0.5, 0.18, 12.3, 0.95, "Standards and Competency — Verbatim", 30, True, WHITE)
txt(s, 0.5, 1.55, 12.3, 4.9, mod.COMPETENCY + "\n\nPerformance standard (Q4): learners demonstrate understanding of energy — its forms, transformations, and applications in everyday life.", 24, False, DARK)
notes(s, "Read the competency aloud. This is the week's contract.", "Which words in the competency tell us what we must DO?", "Point at the competency text, phrase by phrase.")

# ---- session slides
from collections import OrderedDict
sessions = OrderedDict()
for d in mod.SLIDES: sessions.setdefault(d["sess"], []).append(d)
for sess, ds in sessions.items():
    for d in ds: content_slide(d, sess, None)

# ---- references (exempt slide, 20pt allowed)
s = slide(); rect(s, 0, 0, W, 1.25, NAVY)
txt(s, 0.5, 0.18, 12.3, 0.95, "References", 30, True, WHITE)
refs = mod.REFS
txt(s, 0.5, 1.5, 12.3, 5.6, refs, 20, False, DARK)
notes(s, "Close the week by naming the sources.", "Which source would you open first to check a fact?", "Point at each reference as you name it.")

out = os.path.join(OUTDIR, "lesson-ppt-weekly.pptx")
prs.save(out)
n = len(prs.slides.__iter__.__self__._sldIdLst)
print(f"saved {out} with {n} slides")

# ---- audit: notes on all slides, font floor outside references
from pptx import Presentation as P2
p = P2(out); slides = list(p.slides)
bad = 0; nonotes = 0
for i, sl in enumerate(slides):
    if not (sl.has_notes_slide and sl.notes_slide.notes_text_frame.text.strip()): nonotes += 1
    if i == len(slides) - 1: continue
    for sh in sl.shapes:
        if not sh.has_text_frame: continue
        for pa in sh.text_frame.paragraphs:
            for r in pa.runs:
                if r.font.size is not None and r.font.size < Pt(24): bad += 1
print(f"AUDIT slides={len(slides)} runs<24pt_outside_refs={bad} slides_without_notes={nonotes}")
assert len(slides) >= 75 and bad == 0 and nonotes == 0
