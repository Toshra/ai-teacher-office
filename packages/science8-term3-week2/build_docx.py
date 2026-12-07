#!/usr/bin/env python3
"""Build ilaw-plan.docx + student-notes.docx for Science 8 Term 3 Week 2
by parsing the markdown sources (single source of truth = the .md files).
Run with a python that has python-docx (~/workspace/.venv-office)."""
import re, os
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.shared import Pt, Inches
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = os.path.dirname(os.path.abspath(__file__))

def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:val'), 'clear'); shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)

def clean(t):
    return t.replace('**', '').replace('*', '').strip()

def set_cell(cell, text, bold=False, size=9, italic=False):
    cell.text = ""
    first = True
    for line in text.split('\n'):
        p = cell.paragraphs[0] if first else cell.add_paragraph()
        first = False
        r = p.add_run(clean(line)); r.bold = bold; r.italic = italic; r.font.size = Pt(size)
    return cell

def parse_md_tables(path):
    lines = open(path, encoding='utf-8').read().split('\n')
    tables, cur = [], None
    for ln in lines:
        if ln.startswith('|'):
            cells = [c.strip() for c in ln.strip().strip('|').split('|')]
            if all(set(c) <= set('-: ') for c in cells):
                continue
            if cur is None: cur = []
            cur.append(cells)
        else:
            if cur: tables.append(cur); cur = None
    if cur: tables.append(cur)
    return lines, tables

def build_ilaw():
    lines, tables = parse_md_tables(f"{BASE}/ilaw-plan.md")
    header, framework = tables[0], tables[1]
    doc = Document()
    sec = doc.sections[0]
    sec.orientation = WD_ORIENT.LANDSCAPE
    sec.page_width, sec.page_height = Inches(11.69), Inches(8.27)
    for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
        setattr(sec, m, Inches(0.4))
    h = doc.add_paragraph(); r = h.add_run("ILAW Lesson Plan"); r.bold = True; r.font.size = Pt(16)
    ht = doc.add_table(rows=len(header), cols=2); ht.style = 'Table Grid'
    for i, (label, value) in enumerate(header):
        set_cell(ht.cell(i, 0), label, bold=True, size=10)
        set_cell(ht.cell(i, 1), value, size=10)
    ht.columns[0].width = Inches(1.8); ht.columns[1].width = Inches(9.0)
    doc.add_paragraph()
    ft = doc.add_table(rows=len(framework), cols=6); ft.style = 'Table Grid'
    for i, row in enumerate(framework):
        cells = ft.rows[i].cells
        nonempty = [c for c in row[1:] if c.strip()]
        if i == 0:
            set_cell(cells[0], row[0], bold=True, size=9); shade(cells[0], "D9D9D9")
            for j in range(5):
                set_cell(cells[j+1], row[j+1], bold=True, size=9); shade(cells[j+1], "D9D9D9")
        elif len(nonempty) <= 1 and row[0].strip().startswith(('**I', '**L', '**A', '**W', 'Diagnosis')):
            merged = cells[0]
            for c in cells[1:]: merged = merged.merge(c)
            merged.text = ""
            p = merged.paragraphs[0]
            label = clean(row[0]); r = p.add_run(label); r.bold = True; r.font.size = Pt(9)
            if nonempty:
                p2 = merged.add_paragraph(); r2 = p2.add_run(clean(nonempty[0])); r2.font.size = Pt(9)
            if label.startswith(('I —', 'L —', 'A —', 'W —')): shade(merged, "F2F2F2")
        else:
            set_cell(cells[0], row[0], bold=True, size=9)
            for j in range(5):
                set_cell(cells[j+1], row[j+1] if j+1 < len(row) else "", size=9)
    widths = [Inches(1.5)] + [Inches(1.86)] * 5
    for row in ft.rows:
        for j, w in enumerate(widths): row.cells[j].width = w
    # Appendix: everything after the framework table in the md
    doc.add_paragraph()
    ap = doc.add_paragraph(); r = ap.add_run("Appendix · Typhoon case cards and recording prompts")
    r.bold = True; r.font.size = Pt(12)
    text = open(f"{BASE}/ilaw-plan.md", encoding='utf-8').read()
    appendix = text.split("## Appendix", 1)[1]
    # render appendix lines; tables become docx tables
    alines = appendix.split('\n')
    i = 0
    while i < len(alines):
        ln = alines[i]
        if ln.startswith('|'):
            rows = []
            while i < len(alines) and alines[i].startswith('|'):
                cells = [c.strip() for c in alines[i].strip().strip('|').split('|')]
                if not all(set(c) <= set('-: ') for c in cells): rows.append(cells)
                i += 1
            tt = doc.add_table(rows=len(rows), cols=len(rows[0])); tt.style = 'Table Grid'
            for ri, rcells in enumerate(rows):
                for ci, val in enumerate(rcells):
                    set_cell(tt.rows[ri].cells[ci], val, bold=(ri == 0), size=9)
            continue
        ln2 = ln.strip().lstrip('#').strip()
        if ln2:
            p = doc.add_paragraph(); r = p.add_run(clean(ln2))
            r.font.size = Pt(10); r.bold = ln.startswith('#') or ln2.startswith(('A ·', 'B ·', 'C ·', 'D ·', 'E ·'))
        i += 1
    doc.save(f"{BASE}/ilaw-plan.docx")
    print("saved ilaw-plan.docx")

def build_notes():
    doc = Document()
    sec = doc.sections[0]
    for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
        setattr(sec, m, Inches(0.6))
    lines = open(f"{BASE}/student-notes.md", encoding='utf-8').read().split('\n')
    i = 0
    while i < len(lines):
        ln = lines[i]
        if ln.startswith('|'):
            rows = []
            while i < len(lines) and lines[i].startswith('|'):
                cells = [c.strip() for c in lines[i].strip().strip('|').split('|')]
                if not all(set(c) <= set('-: ') for c in cells): rows.append(cells)
                i += 1
            tt = doc.add_table(rows=len(rows), cols=len(rows[0])); tt.style = 'Table Grid'
            for ri, rcells in enumerate(rows):
                for ci, val in enumerate(rcells):
                    set_cell(tt.rows[ri].cells[ci], val, bold=(ri == 0), size=10)
            doc.add_paragraph()
            continue
        s = ln.strip()
        if s and s != '---':
            lvl = 0
            if s.startswith('#'):
                lvl = len(s) - len(s.lstrip('#')); s = s.lstrip('#').strip()
            p = doc.add_paragraph(); r = p.add_run(clean(s))
            r.bold = lvl > 0 or s.startswith('✎ WRITE THIS')
            r.font.size = Pt(15 if lvl == 1 else 12 if lvl in (2, 3) else 11)
        i += 1
    doc.save(f"{BASE}/student-notes.docx")
    print("saved student-notes.docx")

if __name__ == '__main__':
    build_ilaw(); build_notes()
