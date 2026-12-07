#!/usr/bin/env python3
"""Build ilaw-plan.docx and student-notes.docx from the .md sources."""
from docx import Document
from docx.shared import Pt
import re, sys

def md_to_docx(md_path, docx_path):
    doc = Document()
    lines = open(md_path, encoding="utf-8").read().split("\n")
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.strip().startswith("|") and i + 1 < len(lines) and re.match(r"^\|[\s\-\|]+\|$", lines[i+1].strip()):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                if not re.match(r"^\|[\s\-\|]+\|$", lines[i].strip()):
                    cells = [c.strip().replace("**", "") for c in lines[i].strip().strip("|").split("|")]
                    rows.append(cells)
                i += 1
            if rows:
                t = doc.add_table(rows=len(rows), cols=max(len(r) for r in rows))
                t.style = "Table Grid"
                for ri, row in enumerate(rows):
                    for ci, val in enumerate(row):
                        if ci < len(t.columns):
                            cell = t.cell(ri, ci); cell.text = ""
                            p = cell.paragraphs[0]; run = p.add_run(val); run.font.size = Pt(10)
                            if ri == 0: run.bold = True
            continue
        if ln.startswith("# "): doc.add_heading(ln[2:].replace("**",""), level=1)
        elif ln.startswith("## "): doc.add_heading(ln[3:].replace("**",""), level=2)
        elif ln.strip() == "---": pass
        elif ln.strip():
            txt = ln.replace("**", "")
            p = doc.add_paragraph(style="List Bullet") if txt.startswith("- ") else doc.add_paragraph()
            p.add_run(txt[2:] if txt.startswith("- ") else txt)
        i += 1
    doc.save(docx_path)
    print("wrote", docx_path)

md_to_docx("ilaw-plan.md", "ilaw-plan.docx")
md_to_docx("student-notes.md", "student-notes.docx")
