#!/usr/bin/env python3
"""Shared builders for Science 8 Term 3 Weeks 4-5 packages (office standard)."""
import os, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

NAVY = "#0B2C4A"; GOLD = "#F2B805"; TEAL = "#1B7A6E"; RED = "#C0392B"

# ---------------------------------------------------------------- graphs
def _style(ax, xlabel, ylabel, title):
    ax.set_xlabel(xlabel, fontsize=13); ax.set_ylabel(ylabel, fontsize=13)
    ax.set_title(title, fontsize=14, fontweight="bold")
    ax.grid(True, alpha=0.35); ax.tick_params(labelsize=11)
    for s in ("top", "right"): ax.spines[s].set_visible(False)

def graph_dt_points(t, d, title, fname, outdir, curve=False, note=None):
    fig, ax = plt.subplots(figsize=(6.4, 4.6), dpi=150)
    if curve:
        tt = np.linspace(min(t), max(t), 100)
        # fit quadratic through origin if possible
        A = np.vstack([tt**2, tt]).T
        coef, *_ = np.linalg.lstsq(np.vstack([np.array(t)**2, np.array(t)]).T, np.array(d), rcond=None)
        ax.plot(tt, coef[0]*tt**2 + coef[1]*tt, color=TEAL, lw=3)
    ax.plot(t, d, "o-", color=NAVY, lw=2.5, ms=8)
    _style(ax, "time t (s)", "position d (m)", title)
    if note: ax.annotate(note, xy=(0.03, 0.92), xycoords="axes fraction", fontsize=11, color=RED)
    fig.tight_layout(); p = os.path.join(outdir, fname); fig.savefig(p); plt.close(fig); return p

def graph_dt_lines(series, title, fname, outdir, xlabel="time t (s)", ylabel="position d (m)"):
    fig, ax = plt.subplots(figsize=(6.4, 4.6), dpi=150)
    for xs, ys, lab, col in series:
        ax.plot(xs, ys, color=col, lw=3, label=lab)
    _style(ax, xlabel, ylabel, title); ax.legend(fontsize=11)
    fig.tight_layout(); p = os.path.join(outdir, fname); fig.savefig(p); plt.close(fig); return p

def graph_vt_segments(points, title, fname, outdir, ylabel="velocity v (m/s)", shade_area=False):
    fig, ax = plt.subplots(figsize=(6.4, 4.6), dpi=150)
    xs = [p[0] for p in points]; ys = [p[1] for p in points]
    ax.plot(xs, ys, color=NAVY, lw=3); ax.plot(xs, ys, "o", color=TEAL, ms=7)
    if shade_area: ax.fill_between(xs, ys, color=GOLD, alpha=0.45)
    ax.axhline(0, color="black", lw=1)
    _style(ax, "time t (s)", ylabel, title)
    fig.tight_layout(); p = os.path.join(outdir, fname); fig.savefig(p); plt.close(fig); return p

def graph_circle(fname, outdir, title="Uniform circular motion"):
    fig, ax = plt.subplots(figsize=(5.6, 5.6), dpi=150)
    th = np.linspace(0, 2*np.pi, 200)
    ax.plot(3*np.cos(th), 3*np.sin(th), color=NAVY, lw=2.5)
    ax.plot([0], [0], "ko", ms=6); ax.annotate("center", (0.1, 0.1), fontsize=11)
    a = 0.7; px, py = 3*np.cos(a), 3*np.sin(a)
    ax.plot([px], [py], "o", color=RED, ms=11)
    ax.annotate("", xy=(px - 0.95*np.cos(a), py - 0.95*np.sin(a)), xytext=(px, py),
                arrowprops=dict(arrowstyle="->", color=RED, lw=2.5))
    ax.annotate("a_c, F_c\n(toward center)", (px-1.9, py+0.35), fontsize=11, color=RED)
    tx, ty = -np.sin(a), np.cos(a)
    ax.annotate("", xy=(px + 1.5*tx, py + 1.5*ty), xytext=(px, py),
                arrowprops=dict(arrowstyle="->", color=TEAL, lw=2.5))
    ax.annotate("v (tangent)", (px + 1.55*tx, py + 1.55*ty), fontsize=11, color=TEAL)
    ax.plot([0, px], [0, py], "--", color="gray"); ax.annotate("r", (px/2, py/2+0.25), fontsize=13)
    ax.set_aspect("equal"); ax.axis("off"); ax.set_title(title, fontsize=14, fontweight="bold")
    fig.tight_layout(); p = os.path.join(outdir, fname); fig.savefig(p); plt.close(fig); return p

# ---------------------------------------------------------------- deck
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

def _rgb(h): return RGBColor.from_string(h.lstrip("#"))

def build_deck(slides, out_path, week_label):
    """slides: list of dicts: session(int 0=title/ref), kind, title, body[list],
    img(path|None), notes(str), write(str|None), footer(str)"""
    prs = Presentation(); prs.slide_width = Inches(13.33); prs.slide_height = Inches(7.5)
    blank = prs.slide_layouts[6]
    for sl in slides:
        s = prs.slides.add_slide(blank)
        # background band
        band = s.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, Inches(1.15))
        band.fill.solid(); band.fill.fore_color.rgb = _rgb(NAVY); band.line.fill.background()
        band.shadow.inherit = False
        tf = band.text_frame; tf.word_wrap = True
        p = tf.paragraphs[0]; r = p.add_run(); r.text = sl["title"]
        r.font.size = Pt(32); r.font.bold = True; r.font.color.rgb = _rgb("FFFFFF"); r.font.name = "Calibri"
        tf.vertical_anchor = MSO_ANCHOR.MIDDLE
        tag = s.shapes.add_textbox(Inches(10.6), Inches(0.28), Inches(2.5), Inches(0.6))
        tp = tag.text_frame.paragraphs[0]; tr = tp.add_run(); tr.text = sl.get("tag", week_label)
        tr.font.size = Pt(24); tr.font.bold = True; tr.font.color.rgb = _rgb(GOLD); tr.font.name = "Calibri"
        tp.alignment = PP_ALIGN.RIGHT
        body_w = 7.6 if sl.get("img") else 12.3
        tb = s.shapes.add_textbox(Inches(0.5), Inches(1.45), Inches(body_w), Inches(4.8))
        btf = tb.text_frame; btf.word_wrap = True
        for i, line in enumerate(sl["body"]):
            par = btf.paragraphs[0] if i == 0 else btf.add_paragraph()
            par.space_after = Pt(10)
            run = par.add_run(); run.text = ("•  " if not line.startswith(("=", "—", "✓")) else "") + line
            run.font.size = Pt(26); run.font.name = "Calibri"; run.font.color.rgb = _rgb("1A1A1A")
            if line.startswith("="): run.font.bold = True; run.font.color.rgb = _rgb(TEAL)
        if sl.get("img"):
            s.shapes.add_picture(sl["img"], Inches(8.35), Inches(1.45), width=Inches(4.55))
        if sl.get("write"):
            strip = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.5), Inches(6.42), Inches(12.33), Inches(0.92))
            strip.fill.solid(); strip.fill.fore_color.rgb = _rgb(GOLD); strip.line.fill.background()
            strip.shadow.inherit = False
            stf = strip.text_frame; stf.word_wrap = True; stf.vertical_anchor = MSO_ANCHOR.MIDDLE
            sp = stf.paragraphs[0]; sr = sp.add_run(); sr.text = "✎ WRITE THIS: " + sl["write"]
            sr.font.size = Pt(24); sr.font.bold = True; sr.font.name = "Calibri"; sr.font.color.rgb = _rgb("1A1A1A")
        notes = sl.get("notes", "")
        s.notes_slide.notes_text_frame.text = notes
    prs.save(out_path)
    return len(slides)

def audit_deck(path):
    prs = Presentation(path); small = []; nonotes = 0; n = 0
    slides = list(prs.slides)
    for i, s in enumerate(slides):
        n += 1
        if not (s.has_notes_slide and s.notes_slide.notes_text_frame.text.strip()): nonotes += 1
        if i == len(slides) - 1: continue  # References exempt
        def walk(shapes):
            for sh in shapes:
                if sh.has_text_frame:
                    for par in sh.text_frame.paragraphs:
                        for r in par.runs:
                            if r.font.size is not None and r.font.size < Pt(24):
                                small.append((i + 1, r.text[:30], r.font.size.pt))
                if hasattr(sh, "shapes"): walk(sh.shapes)
        walk(s.shapes)
    return {"slides": n, "small_runs_outside_refs": small, "slides_without_notes": nonotes}

# ---------------------------------------------------------------- docx
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.shared import Pt as DPt, Inches as DIn
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

def _shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr(); shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear'); shd.set(qn('w:fill'), hexcolor); tcPr.append(shd)

def _set(cell, text, bold=False, size=9, italic=False):
    cell.text = ""; p = cell.paragraphs[0]; run = p.add_run(text)
    run.bold = bold; run.italic = italic; run.font.size = DPt(size); return cell

def build_ilaw_docx(out, header, sessions, rows, appendix_title, cards, tables, teacher_key):
    doc = Document(); sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = DIn(11.69), DIn(8.27)
    for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'): setattr(sec, m, DIn(0.4))
    h = doc.add_paragraph(); r = h.add_run("ILAW Lesson Plan"); r.bold = True; r.font.size = DPt(16)
    ht = doc.add_table(rows=len(header), cols=2); ht.style = 'Table Grid'
    for i, (label, value) in enumerate(header):
        _set(ht.cell(i, 0), label, bold=True, size=10); _set(ht.cell(i, 1), value, size=10)
    doc.add_paragraph()
    ft = doc.add_table(rows=1 + len(rows), cols=6); ft.style = 'Table Grid'
    hdr = ft.rows[0]; _set(hdr.cells[0], "FRAMEWORK COMPONENTS", bold=True, size=9)
    for j, sname in enumerate(sessions): _set(hdr.cells[j + 1], sname, bold=True, size=9)
    for c in hdr.cells: _shade(c, "D9D9D9")
    for i, row in enumerate(rows, start=1):
        kind = row[0]; cells = ft.rows[i].cells
        if kind == "section":
            _, title, intro = row; merged = cells[0]
            for c in cells[1:]: merged = merged.merge(c)
            merged.text = ""; p = merged.paragraphs[0]
            run = p.add_run(title); run.bold = True; run.font.size = DPt(10)
            p2 = merged.add_paragraph(); r2 = p2.add_run(intro); r2.italic = True; r2.font.size = DPt(9)
            _shade(merged, "F2F2F2")
        elif kind == "merged":
            _, label, text = row; _set(cells[0], label, bold=True, size=9)
            merged = cells[1]
            for c in cells[2:]: merged = merged.merge(c)
            _set(merged, text, size=9)
        else:
            _, label, vals = row; _set(cells[0], label, bold=True, size=9)
            for j, v in enumerate(vals): _set(cells[j + 1], v, size=9)
    widths = [DIn(1.5)] + [DIn(1.86)] * 5
    for row in ft.rows:
        for j, w in enumerate(widths): row.cells[j].width = w
    doc.add_paragraph()
    ap = doc.add_paragraph(); r = ap.add_run(appendix_title); r.bold = True; r.font.size = DPt(12)
    for title, body in cards:
        p = doc.add_paragraph(); r = p.add_run(title); r.bold = True; r.font.size = DPt(10)
        for line in body.split("\n"):
            p = doc.add_paragraph(); r = p.add_run(line); r.font.size = DPt(10)
    for ttitle, intro, head, trows in tables:
        p = doc.add_paragraph(); r = p.add_run(ttitle); r.bold = True; r.font.size = DPt(10)
        if intro:
            p = doc.add_paragraph(); r = p.add_run(intro); r.italic = True; r.font.size = DPt(9)
        tt = doc.add_table(rows=1 + len(trows), cols=len(head)); tt.style = 'Table Grid'
        for j, htxt in enumerate(head): _set(tt.rows[0].cells[j], htxt, bold=True, size=10)
        for i, vals in enumerate(trows, start=1):
            for j, v in enumerate(vals): _set(tt.rows[i].cells[j], v, size=10)
    doc.add_paragraph()
    p = doc.add_paragraph(); r = p.add_run(teacher_key); r.font.size = DPt(10)
    doc.add_paragraph()
    p = doc.add_paragraph(); r = p.add_run("Prepared by ______ Date ______    Checked by ______ Date ______"); r.font.size = DPt(10)
    doc.save(out); return out

def build_notes_docx(out, title, lines):
    doc = Document()
    h = doc.add_paragraph(); r = h.add_run(title); r.bold = True; r.font.size = DPt(15)
    for line in lines:
        if line.startswith("## "):
            p = doc.add_paragraph(); r = p.add_run(line[3:]); r.bold = True; r.font.size = DPt(12)
        elif line.startswith("|"):
            p = doc.add_paragraph(); r = p.add_run(line.replace("|", " · ")); r.font.size = DPt(11)
        else:
            p = doc.add_paragraph(); r = p.add_run(line); r.font.size = DPt(11)
    doc.save(out); return out
