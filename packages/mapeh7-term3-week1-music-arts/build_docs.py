#!/usr/bin/env python3
"""Build ilaw-plan.docx (wide, 3-session), ilaw-plan-readable.docx (stacked), student-notes.docx."""
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = '/home/hatch/workspace/teacher-office-trial/mapeh7-term3-week1-music-arts'

HEADER = [
    ("Lesson Title", "Traditions in Today's Arts: Integrative Arts of Southeast Asia"),
    ("Learning Area/s", "MAPEH (Music and Arts) · Term 3, Week 1"),
    ("Designed by Teacher/s", ""),
    ("Grade Level and Section", "Grade 7 JHS · Section ____"),
    ("No. of Sessions", "3 sessions · 50 minutes each (150 minutes total)"),
    ("References", "DepEd Grade 7 MAPEH Three-Term Budget of Work, April 17, 2026 revision, Term 3, Music and Arts block (competencies 1–2 as Week 1 core; competency 3 started in Session 3; competencies 4–5 continue in later weeks — the BOW gives no week pacing, teachers assign). DepEd MATATAG Music and Arts 7 Lesson Exemplars, Quarter 4 (Integrative Creative Works). YouTube lessons cited in the PPT Watch & Learn slide."),
    ("Declaration of AI Use", "Drafted with Muse/desciple assistance for lesson organization and formative assessment. Teacher review pending."),
]

COMP = "Explain how customs, beliefs, and traditions of Southeast Asian countries shaped their integrative arts, and discuss how these traditions influence contemporary performing and visual art forms. DepEd BOW, Term 3, Music and Arts competencies 1–2 (competency 3 started in Session 3)."

SESSIONS = [
    ("SESSION 1 · Explore SEA integrative arts", {
        "Learning Objectives": "Identify four SEA integrative art forms and their countries. Name one custom, belief, or tradition shown in each form.",
        "Learner Context": "Assume learners know local festivals (e.g., Sinulog) but not other SEA forms. Use example cards + SEA map. Word bank: integrative, motif, epic, ritual.",
        "Pre-Lesson": "Prior knowledge. Show an okir curve drawing. Ask: where have you seen this pattern — boat, gate, cloth, jeepney?",
        "Flow": "10 min · Model. Map tour: pin the four forms on the SEA map (Cards A–D). 15 min · Explore. Station reading: Cards A–D; note the custom/belief inside each form. 12 min · Discuss. What makes it \"integrative\"? Music + dance + story + visual in one work. 8 min · Exit check. Name one form, its country, and the tradition inside it.",
        "Learning Resources": "SEA schematic map, Cards A–D, word bank strip, markers.",
        "Opportunities for Integration": "Araling Panlipunan · Southeast Asian countries and cultures. English · Describing artworks.",
        "Formative Assessment": "Score 0–2: one point for a correct form–country match, one for the tradition inside it correctly named.",
        "Extended Learning Opportunities": "Learners who matched fewer than three forms redo the map pinning with a partner.",
        "Reflection Prompts": "Which form was hardest to connect to a belief or tradition?",
    }),
    ("SESSION 2 · Tradition in today's arts", {
        "Learning Objectives": "Explain how one traditional motif or story appears in a contemporary SEA/PH work. Compare a traditional form with its contemporary version: what stayed, what changed.",
        "Learner Context": "Learners meet traditions daily in media and festivals without naming them. Use tradition→today pair cards. Frame: \"The tradition is __. Today it appears as __.\"",
        "Pre-Lesson": "Recall. Name one tradition from Session 1 that you still see today.",
        "Flow": "10 min · Model. Tradition→today: wayang kulit retold with Star Wars figures (Malaysia); okir/sarimanok in modern PH design. 15 min · Analyze. Pair cards E–F: circle what stayed, box what changed. 12 min · Discuss. Why artists keep traditions: identity, pride, stories worth retelling. 8 min · Exit check. Complete the frame for one pair.",
        "Learning Resources": "Pair cards E–F, markers, sentence frame strip.",
        "Opportunities for Integration": "English · Compare/contrast words (stayed, changed, modern). Values Education · Respect for other cultures.",
        "Formative Assessment": "Score 0–2: one point for the tradition correctly identified in the contemporary work, one for one change explained.",
        "Extended Learning Opportunities": "Bring one more example from home: a festival costume, logo, or song that uses a traditional motif. Describe it in two sentences.",
        "Reflection Prompts": "Could learners spot tradition inside modern works without prompting?",
    }),
    ("SESSION 3 · Plan my creative work", {
        "Learning Objectives": "Evaluate one contemporary example using three criteria. Select a subject, theme, and medium for my own integrative creative work, and justify each choice.",
        "Learner Context": "First time learners choose their own medium. Provide a choice menu + criteria checklist. Teacher approves each plan before production (later weeks).",
        "Pre-Lesson": "Retrieve. Read the three criteria aloud: Tradition shown? Subject clear? Technique fits?",
        "Flow": "10 min · Model. Teacher evaluates Card F aloud with the criteria checklist. 15 min · Evaluate. Pairs score the Card E example; justify one score. 15 min · Plan. Fill the Creative Work Plan (Appendix): subject, theme, medium, tradition source. 5 min · Exit check. Read your plan line: \"My work will show __ using __.\"",
        "Learning Resources": "Criteria checklist, Creative Work Plan sheet (Appendix), Cards E–F.",
        "Opportunities for Integration": "English · Writing justifications. Mathematics · Simple scoring with criteria.",
        "Formative Assessment": "Score out of 5: one point each for tradition source named, subject clear, theme clear, medium fits the tradition and available materials, justification sentence complete. Companion written check: Tanong's 10-item formative quiz (quiz.md). Formative results are not used for grade computation (DO 015, s. 2026).",
        "Extended Learning Opportunities": "Scores 0–3: revise the plan in a short teacher conference. Scores 4–5: sketch the first layout of the creative work. Production begins next week.",
        "Reflection Prompts": "Which criterion was hardest for learners to apply — tradition, subject, or technique?",
    }),
]

SECTIONS = [
    ("I — INTENTIONS", "Meaningful learning experiences are anchored in how we frame them. Start by deciding what you want learners to master by the end of the lesson—keep it clear and simple. Understanding your learners' evolving context and designing around it ensure that your lessons connect with and are relevant to them.",
     ["Learning Competency and Curriculum Standards", "Learning Objectives", "Learner Context"]),
    ("L — LEARNING EXPERIENCE", "A learning experience is like a thoughtfully designed journey. Each activity and interaction builds towards meaningful understanding and growth. Identify activities and interactions to help learners gain knowledge, skills, or understanding in a purposeful way.",
     ["Pre-Lesson", "Flow", "Learning Resources", "Opportunities for Integration"]),
    ("A — ASSESSMENT", "Assessments reveal what learners have gained and what they still need help with. These are helpful in providing you with information to guide your future instruction throughout the entire session.",
     ["Formative Assessment"]),
    ("W — WAYS FORWARD", "Meaningful learning can also happen beyond the classroom—for both the learners and the teacher. Pause and reflect on what happened today.",
     ["Extended Learning Opportunities", "Reflection Prompts"]),
]

APPENDIX = [
    ("A · Wayang Kulit (Indonesia)", "Flat leather puppets move behind a lit screen; only their shadows show. A puppeteer-narrator (dalang) tells the story while a gamelan orchestra plays. Stories come from the Hindu epics Ramayana and Mahabharata — tales of good against evil, told to teach moral lessons."),
    ("B · Khon (Thailand)", "Masked dancers perform the Ramakien, Thailand's national epic (its version of the Ramayana). Ornate masks and costumes, slow graceful movements, and a classical music ensemble. The masked roles and stories carry Buddhist and Hindu beliefs shared across the region."),
    ("C · Water Puppetry (Vietnam)", "Wooden puppets seem to dance on water, guided by puppeteers hidden behind a screen, standing in the water themselves. Live folk singers and musicians accompany scenes of village life — farming, fishing, festivals — and old legends. The form grew in the rice-farming villages of the Red River Delta."),
    ("D · Singkil and Okir (Philippines — Maranao, Mindanao)", "Singkil is a Maranao dance from the Darangen epic: a princess dances between moving bamboo poles, with fans and graceful steps. Okir is the Maranao curvilinear design — flowing plant-like curves carved or drawn on wood, cloth, and boats. The sarimanok, a legendary bird with a fish in its beak, is its most famous motif. This is Mindanao heritage, close to home."),
    ("E · Tradition → Today, Pair 1: Wayang with new heroes (Malaysia)", "Malaysian puppeteers, led by master puppeteer Pak Dain with artist Tintoy Chuo, perform wayang kulit using Star Wars characters — same leather puppets, screen, light, and live music; a new story in an old form. (Cited in DepEd's own MATATAG exemplar.)"),
    ("F · Tradition → Today, Pair 2: Okir and sarimanok in modern design (Philippines)", "Today the sarimanok appears in logos, festival costumes, murals, and product designs across the Philippines, and okir curves decorate modern buildings and prints — an old Maranao motif carrying identity into new materials."),
    ("Creative Work Plan (Session 3)", "My tradition source (form/motif/story): ______ · My subject: ______ · My theme: ______ · My medium: ______ · My justification: My work will show ______ using ______ because ______."),
]

TEACHER_KEY = ("Teacher key. Card A: Indonesia; Hindu epics; moral teaching through story. Card B: Thailand; Ramakien; masked dance-drama. "
               "Card C: Vietnam; village/rice-farming life on water. Card D: Philippines (Maranao, Mindanao); Darangen epic; okir/sarimanok motifs. "
               "Card E: stayed — puppets, screen, light, live music; changed — story and characters (Star Wars). Card F: stayed — sarimanok/okir motif; "
               "changed — materials and uses (logos, murals, products). Exit checks: S1 any correct form–country–tradition triple; S2 frame completed with a real "
               "tradition and its modern form; S3 plan line matches the learner's plan sheet.")
SIGNATURE = "Prepared by ______ Date ______ Checked by ______ Date ______"


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), hexcolor); shd.set(qn('w:val'), 'clear')
    tcPr.append(shd)


def cell_text(cell, text, size=9.5, bold=False, italic=False):
    cell.text = ""
    p = cell.paragraphs[0]
    r = p.add_run(text); r.font.size = Pt(size); r.bold = bold; r.italic = italic
    p.paragraph_format.space_after = Pt(1)
    return p


def add_header_table(doc, size=9.5):
    t = doc.add_table(rows=len(HEADER), cols=2)
    t.style = 'Table Grid'; t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, (k, v) in enumerate(HEADER):
        cell_text(t.cell(i, 0), k, size, bold=True)
        cell_text(t.cell(i, 1), v, size)
    return t


def add_appendix(doc, size=10):
    doc.add_heading("Appendix · Example cards and planning sheet", level=1)
    for title, body in APPENDIX:
        p = doc.add_paragraph(); r = p.add_run(title); r.bold = True; r.font.size = Pt(size)
        p2 = doc.add_paragraph(); r2 = p2.add_run(body); r2.font.size = Pt(size)
    p = doc.add_paragraph(); r = p.add_run(TEACHER_KEY); r.font.size = Pt(size)
    p = doc.add_paragraph(); r = p.add_run(SIGNATURE); r.font.size = Pt(size)


# ---------- Wide version ----------
doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, m, Cm(1.2))
doc.add_heading("ILAW Lesson Plan", level=1)
add_header_table(doc)
doc.add_paragraph()
cols = 1 + len(SESSIONS)
t = doc.add_table(rows=0, cols=cols)
t.style = 'Table Grid'
hdr = t.add_row().cells
cell_text(hdr[0], "FRAMEWORK COMPONENTS", 9.5, bold=True)
for j, (title, _) in enumerate(SESSIONS):
    cell_text(hdr[j + 1], title, 9.5, bold=True)
for secname, intro, rows in SECTIONS:
    r = t.add_row().cells
    a = r[0]
    for j in range(1, cols):
        a = a.merge(r[j])
    cell_text(a, secname, 9.5, bold=True)
    shade(a, "D9E2F3")
    r2 = t.add_row().cells
    b = r2[0]
    for j in range(1, cols):
        b = b.merge(r2[j])
    cell_text(b, intro, 9, italic=True)
    for rowname in rows:
        r = t.add_row().cells
        cell_text(r[0], rowname, 9.5, bold=True)
        for j, (_, data) in enumerate(SESSIONS):
            val = COMP if rowname.startswith("Learning Competency") else data[rowname]
            cell_text(r[j + 1], val, 9.5)
add_appendix(doc)
doc.save(BASE + '/ilaw-plan.docx')
print("wide docx ok")

# ---------- Readable (stacked) version ----------
doc = Document()
sec = doc.sections[0]
sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, m, Cm(1.8))
style = doc.styles['Normal']; style.font.size = Pt(11)
doc.add_heading("ILAW Lesson Plan", level=1)
add_header_table(doc, size=11)
for title, data in SESSIONS:
    doc.add_page_break()
    doc.add_heading(title.title().replace('Sea', 'SEA'), level=1)
    rows = []
    for secname, intro, rownames in SECTIONS:
        rows.append((secname, None))
        for rn in rownames:
            val = COMP if rn.startswith("Learning Competency") else data[rn]
            rows.append((rn, val))
    t = doc.add_table(rows=len(rows), cols=2)
    t.style = 'Table Grid'
    for i, (k, v) in enumerate(rows):
        if v is None:
            c = t.cell(i, 0); c2 = t.cell(i, 1); c = c.merge(c2)
            cell_text(c, k, 11, bold=True); shade(c, "D9E2F3")
        else:
            cell_text(t.cell(i, 0), k, 11, bold=True)
            cell_text(t.cell(i, 1), v, 11)
doc.add_page_break()
add_appendix(doc, size=11)
doc.save(BASE + '/ilaw-plan-readable.docx')
print("readable docx ok")

# ---------- Student notes docx ----------
doc = Document()
sec = doc.sections[0]
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, m, Cm(1.8))
style = doc.styles['Normal']; style.font.size = Pt(12)
doc.add_heading("Student Guided Notes — Grade 7 MAPEH (Music and Arts), Term 3, Week 1", level=1)
doc.add_paragraph("Traditions in Today's Arts: Integrative Arts of Southeast Asia")
doc.add_paragraph("Name: ______________________  Grade & Section: ____________  Date: ____________")
doc.add_paragraph("Fill in the blanks as we go through the slides. The missing words are the ones worth remembering.").italic = True
doc.add_heading("1 · What is integrative art?", level=2)
doc.add_paragraph("An integrative art work combines __________, __________, __________, and __________ art in a single work. (Word bank: music · dance · story · visual)")
doc.add_heading("2 · Four forms on the map", level=2)
t = doc.add_table(rows=5, cols=3); t.style = 'Table Grid'
data = [["Form", "Country", "Tradition inside it"],
        ["Wayang Kulit", "__________", "Stories from the Hindu epics, told with shadow puppets and __________ music"],
        ["Khon", "Thailand", "Masked dance of the __________, the Thai Ramayana"],
        ["Water Puppetry", "__________", "Village life and legends, performed on __________"],
        ["Singkil + Okir", "Philippines (Maranao)", "Dance from the __________ epic; __________ is the flowing curved design"]]
for i, row in enumerate(data):
    for j, v in enumerate(row):
        cell_text(t.cell(i, j), v, 11, bold=(i == 0))
doc.add_heading("3 · Matching task", level=2)
doc.add_paragraph("Draw a line from each motif or form to its meaning or home.\nSarimanok —— a. Shadow puppets of Indonesia\nWayang Kulit —— b. Legendary bird of the Maranao\nRamakien —— c. Curved Maranao design\nOkir —— d. Thailand's national epic")
doc.add_heading("4 · Tradition → Today", level=2)
doc.add_paragraph("Complete the frame twice.\n1. The tradition is ____________________. Today it appears as ____________________.\n2. The tradition is ____________________. Today it appears as ____________________.\nWhat stayed the same? ____________  What changed? ____________")
doc.add_heading("5 · My Creative Work Plan (start)", level=2)
doc.add_paragraph("My tradition source: ____________________\nMy subject: ____________________\nMy theme: ____________________\nMy medium: ____________________\nMy work will show ____________ using ____________ because ____________.")
doc.add_heading("Exit questions", level=2)
doc.add_paragraph("1. Name one art form, its country, and the tradition inside it. ____________________\n2. How can an old tradition appear in a new artwork? Give one example. ____________________\n3. Why do artists keep old traditions in new works? ____________________")
doc.add_page_break()
doc.add_heading("Teacher key — remove before printing for students", level=2)
doc.add_paragraph("Blanks: 1) music, dance, story, visual. 2) Wayang Kulit — Indonesia, gamelan; Khon — Ramakien; Water Puppetry — Vietnam, water; Singkil + Okir — Darangen, okir. 3) Sarimanok–b; Wayang Kulit–a; Ramakien–d; Okir–c. 4) Accept: wayang kulit → Star Wars wayang / modern shadow plays; okir/sarimanok → logos, murals, festival costumes, modern design. Stayed: the motif/form/story. Changed: materials, characters, uses. 5) Check against the plan criteria: tradition source named, subject clear, theme clear, medium fits. Exit: 1) any correct triple from Cards A–D. 2) Any valid tradition→today pair. 3) Identity, pride, passing on stories and values.")
doc.save(BASE + '/student-notes.docx')
print("notes docx ok")
