#!/usr/bin/env python3
"""Build ilaw-plan.docx (landscape, tables from ilaw-plan.md) + student-notes.docx."""
import re
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH

BASE = '/home/hatch/workspace/teacher-office-trial/mapeh7-term3-week10-music-arts'

def parse_tables(path):
    tables, cur = [], []
    for line in open(path, encoding='utf-8'):
        line = line.rstrip('\n')
        if line.startswith('|') and line.endswith('|'):
            cells = [c.strip() for c in line.strip('|').split('|')]
            if all(set(c) <= set('-: ') for c in cells):
                continue
            cur.append(cells)
        else:
            if cur: tables.append(cur); cur = []
    if cur: tables.append(cur)
    return tables

def strip_md(t):
    return t.replace('**', '').replace('*', '')

# ---- ILAW docx ----
md = open(f'{BASE}/ilaw-plan.md', encoding='utf-8').read()
tables = parse_tables(f'{BASE}/ilaw-plan.md')
doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Inches(13), Inches(8.5)
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, m, Inches(0.4))
style = doc.styles['Normal']; style.font.name = 'Calibri'; style.font.size = Pt(9)
h = doc.add_heading('ILAW Lesson Plan', level=1)
for cells in tables[:2]:
    t = doc.add_table(rows=0, cols=len(cells[0])); t.style = 'Table Grid'
    for row in cells:
        r = t.add_row().cells
        for i, c in enumerate(row):
            r[i].text = strip_md(c)
            for p in r[i].paragraphs:
                for run in p.runs: run.font.size = Pt(8 if len(cells[0]) > 2 else 10)
    doc.add_paragraph()
# appendix text after the framework table
tail = md.split('## Appendix', 1)[1]
doc.add_heading('Appendix — cards, materials, and teacher key', level=2)
for line in tail.split('\n'):
    line = line.strip()
    if not line: continue
    if line.startswith('Prepared by'):
        p = doc.add_paragraph(); run = p.add_run(line); run.bold = True
    else:
        doc.add_paragraph(strip_md(line))
doc.save(f'{BASE}/ilaw-plan.docx')
print('ilaw-plan.docx built')

# ---- student notes docx ----
doc2 = Document()
style = doc2.styles['Normal']; style.font.name = 'Calibri'; style.font.size = Pt(12)
for line in open(f'{BASE}/student-notes.md', encoding='utf-8'):
    line = line.rstrip('\n')
    if line.startswith('# '): doc2.add_heading(strip_md(line[2:]), level=1)
    elif line.startswith('## '): doc2.add_heading(strip_md(line[3:]), level=1)
    elif line.startswith('### '): doc2.add_heading(strip_md(line[4:]), level=2)
    elif line.startswith('---') or line.strip() == '---': doc2.add_paragraph('—' * 20)
    elif line.strip(): doc2.add_paragraph(strip_md(line))
doc2.save(f'{BASE}/student-notes.docx')
print('student-notes.docx built')
