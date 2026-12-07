#!/usr/bin/env python3
"""Build ilaw-plan.docx (wide, 3-session, teacher's format) + student-notes.docx for Week 2.
Content mirrors ilaw-plan.md and student-notes.md exactly in substance."""
from docx import Document
from docx.shared import Pt, Cm
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

BASE = '/home/hatch/workspace/teacher-office-trial/mapeh7-term3-week2-music-arts'
COMP = "Explain how relevant customs, principles, beliefs, traditions, and/or ideas from the different countries in Southeast Asia influenced the concepts, processes, techniques, and/or practices used in the integrative arts of Southeast Asian countries. (DepEd BOW, Term 3, Music and Arts, Competency 1 — continued.) Content standard: \"The learners demonstrate understanding of the interrelationships among integrative Music and Arts of the Philippines and selected Southeast Asian countries.\" Performance standard: \"The learners integrate their informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts.\""
HEADER = [
    ("Lesson Title", "The Partner Forms: Hát Bội, Ramakien, Carillo, Sinulog — Group Research and Presentation"),
    ("Learning Area/s", "MAPEH (Music and Arts) · Term 3, Week 2"),
    ("Designed by Teacher/s", ""),
    ("Grade Level and Section", "Grade 7 JHS · Section ____"),
    ("No. of Sessions", "3 sessions · 50 minutes each (150 minutes total)"),
    ("References", "DepEd Grade 7 MAPEH Three-Term Budget of Work, April 17, 2026 revision, Term 3, Music and Arts block, Competency 1 (continued; BOW gives no week pacing — office-assigned pacing, for teacher approval). DepEd MATATAG Music and Arts 7 Lesson Exemplar, Quarter 4, Lesson 1 (Weeks 1–2). Source-card facts verified 2026-12-05 (sources in package-index.md). YouTube lessons cited in the PPT Watch & Learn slide."),
    ("Declaration of AI Use", "Drafted with Muse/desciple assistance for lesson organization, source-card preparation, and formative assessment. Teacher review pending."),
]
CTX = "Grade 7 profile (teacher-supplied 2026-12-05): hyper-active, very energetic; SOME learners (a group) cannot read; kid-to-teen mindset; Bisaya common language, English not solid, weak foundations. Supports: teacher reads every source card aloud first (non-reader route); group roles include Reader and Scribe; demo-first; Bisaya bridge lines in deck notes. Assumptions and supports only — no learner data."
SESSIONS = [
    ("SESSION 1 · Research with source cards", {
        "Learning Objectives": "Sort my group into roles; read (or listen to) my form's source card; fill all four lenses for my form with facts from the card.",
        "Learner Context": CTX,
        "Pre-Lesson": "5 min · Recall the Week 1 pairs. Show the swap map: each Week 1 category gets its partner form this week.",
        "Flow": "45 min · 8 min Model: teacher fills the four-lens table for Hát Bội from Card A, ending with the influence line. 7 min Grouping + roles: 4 form-groups, role cards given. 20 min Research: teacher reads ALL FOUR cards aloud to the whole class (first pass, ~8 min — every group hears every form, which also prepares Session 3 listening); groups fill the four-lens research sheet. 5 min Pair-share. 5 min Exit check: 'My form is __. One belief inside it is __.' (Oral or partner-scribed allowed.)",
        "Learning Resources": "Source Cards A–D (printed, one set per group), four-lens research sheet, role cards, deck Session 1, video Chapter 1.",
        "Opportunities for Integration": "English · Reading for information. Araling Panlipunan · Vietnam, Thailand, Philippines in Southeast Asia.",
        "Formative Assessment": "Exit check 0–2: 1 point correct form, 1 point a belief/custom inside it correctly named. Below 2 → guided re-read in Session 2 Pre-Lesson. Formative results are not used for grade computation (DO 015, s. 2026). Companion: Tanong's 10-item formative quiz (quiz.md).",
        "Extended Learning Opportunities": "Groups with an empty lens get a guided re-read at the start of Session 2. Extension: one more fact from the Watch & Learn videos, with where it was seen.",
        "Reflection Prompts": "Did the read-aloud first pass carry the non-reader group into the research?",
    }),
    ("SESSION 2 · Build and rehearse", {
        "Learning Objectives": "Build my group's four-lens presentation on cartolina/Manila paper; rehearse so every member speaks and the talk fits 5 minutes.",
        "Learner Context": CTX + " Teacher demos the cartolina layout before building; role cards; movement built in (build standing); visible rehearsal timer.",
        "Pre-Lesson": "5 min · Recall. Each group says its form + one lens fact from memory. Teacher shows the demo cartolina layout.",
        "Flow": "45 min · 5 min Demo: cartolina layout (title, 4 lens boxes, influence line) and one finished lens box. 22 min Build: groups write/draw lens boxes + influence line; Scribe writes, Artist draws, Reader checks facts against the card. 10 min Rehearse standing; Timekeeper keeps 5 minutes; every member speaks. 3 min Peer check with lens checklist. 5 min Exit check: each group reads its influence line aloud.",
        "Learning Resources": "Demo cartolina, cartolina/Manila paper (1 per group), markers, lens checklist, visible timer, deck Session 2, video Chapter 2.",
        "Opportunities for Integration": "English · Writing short factual sentences. Visual Arts · Layout and lettering. Mathematics · Timing a 5-minute talk.",
        "Formative Assessment": "Exit check (influence line) 0–2: 1 point a real custom/belief named, 1 point a true 'shaped it by' link. Peer lens checklist: 1 point per lens box present and factual (max 4, formative only).",
        "Extended Learning Opportunities": "Groups over 5 minutes trim one lens box to its strongest fact. Extension: one drawing/symbol with its meaning in one line.",
        "Reflection Prompts": "Did the demo layout stop whole-card copying? Which group needed the timer most?",
    }),
    ("SESSION 3 · Present and synthesize", {
        "Learning Objectives": "Present my group's form in 5 minutes; listen with the lens checklist; state one way a custom or belief shaped another group's form.",
        "Learner Context": CTX + " Audience lens checklist is read aloud and may be ticked by a partner; presenters may use partner-read cue cards; exit check may be oral or partner-scribed — same scoring.",
        "Pre-Lesson": "5 min · Settle and set the order. Read the audience job aloud: listen, tick the lens checklist, prepare one question. Groups post cartolinas.",
        "Flow": "45 min · 2 min Setup: order posted, timer shown. 28 min Presentations: 4 groups × 7 min (5 min present + 2 min questions and change-over). 9 min Synthesis: class builds the big four-form lens table on the board; Week 1 partners recalled beside each form. 6 min Exit check: 'One form (not my own) is __. A custom/belief shaped it by __.' (Oral or partner-scribed allowed.)",
        "Learning Resources": "Groups' cartolinas, audience lens checklists, board lens table, timer, deck Session 3, video Chapter 3.",
        "Opportunities for Integration": "English · Speaking, listening, asking questions. Values Education · Respect for other countries' beliefs and our own.",
        "Formative Assessment": "Exit check 0–2: 1 point another group's form correctly named, 1 point the influence correctly stated. The presentation itself is the week's Performance Task (performance-task.md), scored with its rubric — PT 60% under DO 015 s. 2026. Summative test (summative-test.md, 25 items) as scheduled by the teacher.",
        "Extended Learning Opportunities": "Groups that missed a lens answer that lens orally within the week for a rubric re-check of that criterion only. Extension: a 3-line comparison of one Week 1 + Week 2 pair. Bridge to Week 3: the same lenses judge contemporary versions of these forms.",
        "Reflection Prompts": "Did every presentation land its influence line? Did the 7-minute blocks hold?",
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
    ("Card A · Hát Bội — Vietnam (Musical Play)", "Vietnam's classical opera (also called tuồng): singing, dance, music together. Influenced by Chinese opera; folk art → royal court art; village temple festivals. Stylized singing and dance. Elaborate costumes; painted faces: red = dignified, brave, loyal; green = disloyal; striped = hot-tempered; gold = gods and fairies. Stories teach loyalty to the king, patriotic duty, good over evil."),
    ("Card B · Ramakien — Thailand (Epic)", "Thailand's national epic, its version of the Indian Ramayana. Phra Ram (hero); Sida (wife); Thotsakan (ten-faced demon king); Hanuman (white monkey warrior). Performed as Khon masked dance-drama: narrators chant, dancers do not speak, piphat plays. Murals at Wat Phra Kaew, Bangkok. Rama I version prepared 1797."),
    ("Card C · Carillo — Philippines (Shadow Puppetry)", "Spanish colonial period; name from carrillo, the small cart. Cardboard figures on sticks behind a white cloth screen lit by candle/lamp; shadows watched. Stories from awit and korido, folk tales, saints' lives, moro-moro. Fiesta and harvest nights; entertainment before cinema. First recorded 1879, Quiapo, Manila."),
    ("Card D · Sinulog — Philippines (Festival)", "Cebu City, every January, honoring the Santo Niño. Step: two forward, one back — copies the sulog (Pahina River current). Dance is a prayer-offering (halad); chant 'Pit Señor!' Old dance; first festival parade 20 January 1980, organized by David S. Odilao Jr. Older relative: Ati-Atihan, 'mother of all Philippine festivals.'"),
    ("Four-Lens Research Sheet (one per group)", "Form: ______ Country: ______ Category: ______ · Lens 1 Medium & materials: ______ · Lens 2 Performance styles & techniques: ______ · Lens 3 Visual elements & symbolism: ______ · Lens 4 Cultural & historical context: ______ · Influence line: The custom/belief of ______ shaped this form by ______."),
    ("Teacher Key — expected lens answers", "Hát Bội — L1 voice/ensemble/costumes/face paint; L2 stylized singing and dance; L3 face colors (red loyal-brave, green disloyal, striped hot-tempered, gold gods); L4 Chinese opera influence, court + temple festivals, loyalty/duty. Ramakien — L1 epic verse, Khon masks/costumes, murals; L2 Khon, narrators chant, piphat; L3 Rama = good/duty, Thotsakan = evil, Hanuman = loyal helper; L4 Thai Ramayana, national epic, 1797. Carillo — L1 cardboard/sticks/screen/lamp; L2 one performer voices all, awit/korido; L3 shadow shapes; L4 Spanish period, fiesta/harvest nights, 1879 Quiapo. Sinulog — L1 dance/drums/costumes/image/candles; L2 parade, 2-forward-1-back step, 'Pit Señor!'; L3 step = river current, dance = offering; L4 Santo Niño, Cebu, January; first parade 20 Jan 1980; Ati-Atihan older relative. Accept card-true equivalents."),
]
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
    doc.add_heading("Appendix · Source cards, research sheet, and teacher key", level=1)
    for title_, body in APPENDIX:
        p = doc.add_paragraph(); r = p.add_run(title_); r.bold = True; r.font.size = Pt(size)
        p2 = doc.add_paragraph(); r2 = p2.add_run(body); r2.font.size = Pt(size)
    p = doc.add_paragraph(); r = p.add_run(SIGNATURE); r.font.size = Pt(size)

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
for j, (title_, _) in enumerate(SESSIONS):
    cell_text(hdr[j + 1], title_, 9.5, bold=True)
for secname, intro, rows in SECTIONS:
    r = t.add_row().cells
    a = r[0]
    for j in range(1, cols):
        a = a.merge(r[j])
    cell_text(a, secname, 9.5, bold=True); shade(a, "D9E2F3")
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
print("ilaw docx ok")

# ---------- Student notes docx (from student-notes.md, key on separate final page) ----------
doc = Document()
sec = doc.sections[0]
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, m, Cm(1.8))
doc.styles['Normal'].font.size = Pt(12)
lines = open(BASE + '/student-notes.md', encoding='utf-8').read().split('\n')
KEY_MARK = "# TEACHER KEY — remove before printing"
body, key, inkey = [], [], False
for ln in lines:
    if ln.startswith(KEY_MARK):
        inkey = True; continue
    (key if inkey else body).append(ln)
for ln in body:
    if ln.startswith('# '): doc.add_heading(ln[2:], level=1)
    elif ln.startswith('## '): doc.add_heading(ln[3:], level=2)
    elif ln.strip() in ('---', ''): continue
    else: doc.add_paragraph(ln.replace('**', ''))
doc.add_page_break()
doc.add_heading("TEACHER KEY — remove before printing", level=1)
for ln in key:
    if ln.strip(): doc.add_paragraph(ln.replace('**', ''))
doc.save(BASE + '/student-notes.docx')
print("notes docx ok")
