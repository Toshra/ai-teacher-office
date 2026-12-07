#!/usr/bin/env python3
"""Build docx from the office markdown: ilaw-plan.md (landscape, tables) and
student-notes.md (portrait). Usage: build_docx.py <md> <docx> <landscape|portrait>"""
import sys, re
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH

md_path, out_path, mode = sys.argv[1], sys.argv[2], sys.argv[3]
doc = Document()
sec = doc.sections[0]
if mode == "landscape":
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Inches(11), Inches(8.5)
for m in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
    setattr(sec, m, Inches(0.5))
style = doc.styles["Normal"]; style.font.name = "Calibri"; style.font.size = Pt(10)

def add_rich(par, text, size=10, bold_all=False):
    parts = re.split(r"(\*\*.+?\*\*)", text)
    for part in parts:
        if not part: continue
        b = bold_all or (part.startswith("**") and part.endswith("**"))
        r = par.add_run(part.replace("**", ""))
        r.bold = b; r.font.size = Pt(size)

lines = open(md_path, encoding="utf-8").read().split("\n")
i = 0
while i < len(lines):
    ln = lines[i]
    if ln.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s\-|]+\|$", lines[i+1]):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            if not re.match(r"^\|[\s\-|]+\|$", lines[i]):
                rows.append([c.strip() for c in lines[i].strip().strip("|").split("|")])
            i += 1
        ncol = max(len(r) for r in rows)
        t = doc.add_table(rows=len(rows), cols=ncol); t.style = "Table Grid"
        for ri, row in enumerate(rows):
            for ci in range(ncol):
                cell = t.cell(ri, ci)
                cell.text = ""
                p = cell.paragraphs[0]
                add_rich(p, row[ci] if ci < len(row) else "", 8 if mode == "landscape" else 10,
                         bold_all=(ci == 0 and ncol > 2) or (ri == 0 and ncol == 2))
        continue
    if ln.startswith("### "):
        p = doc.add_paragraph(); add_rich(p, ln[4:], 11, True)
    elif ln.startswith("## "):
        p = doc.add_paragraph(); add_rich(p, ln[3:], 12, True)
    elif ln.startswith("# "):
        p = doc.add_paragraph(); r = p.add_run(ln[2:]); r.bold = True; r.font.size = Pt(16)
    elif ln.startswith("- "):
        p = doc.add_paragraph(style="List Bullet"); add_rich(p, ln[2:], 10)
    elif ln.strip():
        p = doc.add_paragraph(); add_rich(p, ln.replace("&nbsp;", " "), 10)
    i += 1
doc.save(out_path)
print("saved", out_path)
