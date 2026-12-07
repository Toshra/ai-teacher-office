#!/usr/bin/env python3
"""Build ilaw-plan.docx and student-notes.docx from the package's markdown.
ILAW docx: landscape, header table (7 rows) + framework table transcribed
from ilaw-plan.md, appendix as text, exact signature line. Run: python3 build_docx.py"""
import re, os
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE = os.path.dirname(os.path.abspath(__file__))

def clean(t):
    return t.replace("**", "").replace("*", "").strip()

def parse_tables(md):
    tables, cur = [], []
    for line in md.splitlines():
        if line.strip().startswith("|"):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(set(c) <= set("-: ") for c in cells):
                continue
            cur.append(cells)
        else:
            if cur: tables.append(cur); cur = []
    if cur: tables.append(cur)
    return tables

def fill_table(doc, rows, widths=None):
    ncols = max(len(r) for r in rows)
    t = doc.add_table(rows=0, cols=ncols)
    t.style = "Table Grid"
    for r in rows:
        cells = t.add_row().cells
        for i, c in enumerate(r):
            if i < ncols:
                cells[i].text = clean(c)
                for p in cells[i].paragraphs:
                    for run in p.runs: run.font.size = Pt(9)
    return t

# ---------- ILAW ----------
md = open(os.path.join(BASE, "ilaw-plan.md")).read()
tables = parse_tables(md)
doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Inches(13), Inches(8.5)
sec.left_margin = sec.right_margin = Inches(0.4)
style = doc.styles["Normal"]; style.font.name = "Calibri"; style.font.size = Pt(10)
h = doc.add_heading("ILAW Lesson Plan", level=1)
fill_table(doc, tables[0])          # header table
doc.add_paragraph("")
fill_table(doc, tables[1])          # framework table
doc.add_paragraph("")
# appendix: everything after the framework table marker line
app = md.split("## Appendix", 1)[1]
app = "## Appendix" + app
for line in app.splitlines():
    line = line.strip()
    if not line: continue
    if line.startswith("|") or set(line) <= set("|-: "): continue
    if line.startswith("### "): doc.add_heading(clean(line[4:]), level=3)
    elif line.startswith("## "): doc.add_heading(clean(line[3:]), level=2)
    else:
        p = doc.add_paragraph(clean(line))
        for run in p.runs: run.font.size = Pt(10)
# appendix data table (Card A) — tables[2] if present
if len(tables) > 2:
    doc.add_paragraph("")
    fill_table(doc, tables[2])
doc.save(os.path.join(BASE, "ilaw-plan.docx"))
print("ilaw-plan.docx saved")

# ---------- student notes ----------
md2 = open(os.path.join(BASE, "student-notes.md")).read()
doc2 = Document()
doc2.styles["Normal"].font.name = "Calibri"; doc2.styles["Normal"].font.size = Pt(11)
for line in md2.splitlines():
    line = line.strip()
    if not line: continue
    if line.startswith("# "): doc2.add_heading(clean(line[2:]), level=1)
    elif line.startswith("## "): doc2.add_heading(clean(line[3:]), level=2)
    elif line.startswith("- "): doc2.add_paragraph(clean(line[2:]), style="List Bullet")
    else:
        p = doc2.add_paragraph(clean(line.replace("&nbsp;", " ")))
doc2.save(os.path.join(BASE, "student-notes.docx"))
print("student-notes.docx saved")
