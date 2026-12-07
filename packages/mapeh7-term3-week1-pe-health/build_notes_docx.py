#!/usr/bin/env python3
"""Minimal md -> docx for student-notes.md (headings, bold, tables, bullets, rules)."""
import os, re
from docx import Document
from docx.shared import Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE = os.path.expanduser("~/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health")
doc = Document()
st = doc.styles["Normal"]; st.font.name = "Arial"; st.font.size = Pt(12)

def add_rich(p, text, size=12):
    for part in re.split(r"(\*\*.+?\*\*)", text):
        r = p.add_run(part.replace("**", ""))
        r.bold = part.startswith("**")
        r.font.size = Pt(size)

lines = open(f"{BASE}/student-notes.md", encoding="utf-8").read().split("\n")
i = 0
while i < len(lines):
    ln = lines[i].rstrip()
    if ln.startswith("|") and i + 1 < len(lines) and lines[i+1].startswith("|---"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            if not lines[i].startswith("|---"):
                rows.append([c.strip() for c in lines[i].strip("|").split("|")])
            i += 1
        t = doc.add_table(rows=len(rows), cols=len(rows[0])); t.style = "Table Grid"
        for ri, row in enumerate(rows):
            for ci, cell in enumerate(row):
                p = t.rows[ri].cells[ci].paragraphs[0]
                add_rich(p, cell, 11)
        continue
    if ln.startswith("# "):
        p = doc.add_heading(ln[2:], level=1)
    elif ln.startswith("## "):
        p = doc.add_heading(ln[3:], level=2)
    elif ln.startswith("### "):
        p = doc.add_heading(ln[4:], level=3)
    elif ln.startswith("---"):
        p = doc.add_paragraph("─" * 40)
    elif ln.startswith("- "):
        p = doc.add_paragraph(style="List Bullet"); add_rich(p, ln[2:])
    elif ln.strip():
        p = doc.add_paragraph(); add_rich(p, ln)
    i += 1

doc.save(f"{BASE}/student-notes.docx")
print("docx saved")
