# Build .docx companions from the .md sources with python-docx:
# markdown tables become real tables; other lines become paragraphs.
import os, re
from docx import Document
D=os.path.dirname(os.path.abspath(__file__))
def build(src,out):
    lines=open(os.path.join(D,src),encoding="utf-8").read().splitlines()
    doc=Document(); i=0
    while i < len(lines):
        ln=lines[i]
        if ln.strip().startswith("|"):
            rows=[]
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells=[c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(set(c)<=set("-: ") for c in cells): rows.append(cells)
                i+=1
            if rows:
                t=doc.add_table(rows=len(rows),cols=max(len(r) for r in rows)); t.style="Table Grid"
                for ri,r in enumerate(rows):
                    for ci,c in enumerate(r):
                        if ci < len(t.rows[ri].cells): t.rows[ri].cells[ci].text=c.replace("**","")
            continue
        txt=ln.strip().lstrip("#").strip().replace("**","")
        if txt: doc.add_paragraph(txt)
        i+=1
    doc.save(os.path.join(D,out)); print("built",out)
build("ilaw-plan.md","ilaw-plan.docx")
build("student-notes.md","student-notes.docx")
