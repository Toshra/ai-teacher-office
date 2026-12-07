#!/usr/bin/env python3
"""Build ilaw-plan.docx (v2 rebuild) in Reyn's ILAW format — landscape, wide table."""
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.shared import Pt, Inches, RGBColor
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

OUT = "/home/hatch/workspace/teacher-office-trial/science8-term3-week1-v2/ilaw-plan.docx"

COMPETENCY = ("Gather information from secondary sources to explain (a) how typhoons develop and "
              "(b) why the Philippines is prone to typhoons; use a map and a record of tracking data "
              "to trace the path of typhoons that enter the Philippine Area of Responsibility (PAR). "
              "DepEd BOW, Term 3, Weeks 1–2.")

DIAGNOSIS = ("Competency diagnosis. The BOW competency is explanation-from-evidence, not recall: learners must "
             "(a) explain development from secondary sources and (b) use a map plus tracking data on the PAR. "
             "The week's load-bearing ideas are the formation conditions (warm water ≈26.5 °C as fuel), the "
             "development sequence with PAGASA categories, and the PAR boundary as a decision line. "
             "Likely misconceptions, planned for in advance: (1) the eye is the most dangerous part (it is calm; "
             "the eyewall is most dangerous) — corrected head-on in Session 2; (2) a typhoon \"starts\" at landfall "
             "— surfaced in Session 1's Pre-Lesson; (3) Mindanao does not get typhoons — tested in Session 3 and "
             "in the quiz; (4) PAGASA bulletins begin at landfall rather than at PAR entry — targeted in Session 4.")

HEADER = [
    ("Lesson Title", "Where Typhoons Are Born: How Typhoons Develop, Why the Philippines Is Prone to Them, and the PAR"),
    ("Learning Area/s", "Science · Term 3, Week 1"),
    ("Designed by Teacher/s", ""),
    ("Grade Level and Section", "Grade 8 JHS · Section ____"),
    ("No. of Sessions", "5 sessions · 50 minutes each (250 minutes total)"),
    ("References", "DepEd Grade 8 Science Three-Term Budget of Work, April 8, 2026 revision, Term 3, Weeks 1–2 "
                   "(Typhoons block; Week 1 covers formation, proneness, and PAR/tracking introduction — deep "
                   "map-tracing continues in Week 2). DepEd Science 8 SLM \"Understanding Typhoons\" (Module 4, "
                   "Caraga, 2020). DepEd MATATAG Lesson Exemplars, Science 8 Q3, Lessons 4–5 (Typhoon Formation; "
                   "Impact of Landmasses and Bodies of Water). DOST-PAGASA tropical cyclone information and PAR "
                   "references (pagasa.dost.gov.ph)."),
    ("Declaration of AI Use", "Drafted with Muse/desciple assistance for lesson organization and formative assessment. Teacher review pending."),
]

SESSIONS = ["SESSION 1 · Model the typhoon recipe",
            "SESSION 2 · Investigate how a storm grows",
            "SESSION 3 · Compare cases on the map",
            "SESSION 4 · Test an explanation: the PAR",
            "SESSION 5 · Apply and assess: first track"]

INTRO_I = ("Meaningful learning experiences are anchored in how we frame them. Start by deciding what you want "
           "learners to master by the end of the lesson—keep it clear and simple. Understanding your learners' "
           "evolving context and designing around it ensure that your lessons connect with and are relevant to them.")
INTRO_L = ("A learning experience is like a thoughtfully designed journey. Each activity and interaction builds "
           "towards meaningful understanding and growth. Identify activities and interactions to help learners gain "
           "knowledge, skills, or understanding in a purposeful way.")
INTRO_A = ("Assessments reveal what learners have gained and what they still need help with. These are helpful in "
           "providing you with information to guide your future instruction throughout the entire session.")
INTRO_W = ("Meaningful learning can also happen beyond the classroom—for both the learners and the teacher. "
           "Pause and reflect on what happened today.")

# rows: (label, [5 session cells]) ; section rows handled separately
ROWS = [
    ("section", "I — INTENTIONS", INTRO_I),
    ("merged", "Diagnosis — competency and likely misconceptions (Ilaw playbook: diagnose before designing)", DIAGNOSIS),
    ("cells", "Learning Competency and Curriculum Standards", [COMPETENCY] * 5),
    ("cells", "Learning Objectives", [
        "Name the formation conditions a typhoon needs. Explain why warm ocean water (about 26.5 °C or warmer) is its fuel.",
        "Sequence the stages: disturbance → tropical depression → tropical storm → typhoon. Label the eye, eyewall, and rainbands on a diagram.",
        "Explain two map-based reasons the Philippines is prone to typhoons. Compare a disturbance that developed with one that did not, using the formation conditions.",
        "Locate the PAR boundary on a map. Judge given points inside or outside it. Support a claim about when PAGASA begins issuing bulletins.",
        "Plot a short typhoon track from coordinate data. State when the system entered the PAR. Explain the track using the formation-to-PAR sequence.",
    ]),
    ("cells", "Learner Context", [
        "Assume learners know PAGASA wind signals but may think a typhoon only \"starts\" at landfall (Diagnosis #2). Use the recipe analogy + labeled conditions chart (Card A).",
        "Misconception risk (Diagnosis #1): the eye as the most dangerous part. Use jumbled stage cards + blank diagram; correct eye/eyewall explicitly.",
        "Map-reading skill varies. Word bank: warm pool, latitude, Coriolis, ITCZ, monsoon. Pair learners for map work. Watch for Diagnosis #3 (\"Mindanao is safe\") in discussion.",
        "Provide the frame \"My claim is __. The evidence is __. It supports my claim because __.\" Mark Bislig City on every map copy. Target Diagnosis #4 (bulletins at landfall) in the claim task.",
        "Read Card E aloud as needed. Keep plotting independent; coordinates reminder strip allowed.",
    ]),
    ("section", "L — LEARNING EXPERIENCE", INTRO_L),
    ("cells", "Pre-Lesson (5 min)", [
        "Prior knowledge. Read a PAGASA-style line: \"Tropical Cyclone Wind Signal No. 1 is raised over Surigao del Sur.\" Ask: where was this storm before PAGASA announced it?",
        "Recall. List the formation conditions from memory; compare with a partner.",
        "Retrieve. Complete the chain aloud: warm water → evaporation → rising moist air → ___.",
        "Retrieve. Tell a partner: why a storm weakens over land but strengthens over the Pacific.",
        "Warm-up. Rebuild the week chain from memory: conditions → development → why the Philippines → PAR.",
    ]),
    ("cells", "Flow (45 min)", [
        "10 min · Model. Present the recipe: sea surface about 26.5 °C or warmer, moist air, a pre-existing disturbance, distance from the equator for Coriolis spin, weak wind shear. 15 min · Pair work. Card A: match each condition to why it matters. 12 min · Discuss. Bislig link: which conditions does the Pacific east of Mindanao supply most of the year? 8 min · Exit check. Recipe card: list the conditions from memory, one reason each.",
        "10 min · Model. Walk the development sequence on a flow diagram, naming PAGASA/DOST categories per stage. 15 min · Investigate. Order jumbled stage cards; label a blank typhoon diagram (eye, eyewall, rainbands). 12 min · Compare. Which part is most dangerous, and why not the eye? Link to coastal Bislig. 8 min · Exit check. Sequence the four stages; label one part with its description.",
        "10 min · Model. On the map, locate the Philippines, the Pacific warm pool, and the 5°–20° N band. 15 min · Analyze. Cards B–C: one disturbance develops, one fizzles. Matrix: condition present or missing, outcome, evidence. 12 min · Discuss. Build the class explanation \"Why the Philippines?\" from the map evidence. 8 min · Exit check. 2–3 sentences: why the Philippines is prone to typhoons, citing the map.",
        "10 min · Model. Draw the PAR boundary on the class map; on entry, PAGASA gives a local name and issues bulletins. Mark Bislig. 15 min · Test. Card D points: inside or outside the PAR? Justify from the boundary. 12 min · Write. Claim frame: \"PAGASA starts issuing bulletins when __. The evidence is __. It supports my claim because __.\" Peer-check. 8 min · Exit check. One new point: inside or outside? Justify in one sentence.",
        "8 min · Review. Use yesterday's responses: a point's coordinates vs its PAR status. 20 min · Performance task. Card E + tracking data table (Appendix): plot the five points, connect them, mark where the system entered the PAR. 12 min · Feedback. Compare against the scoring guide after submission; correct a missing link in a different color. 5 min · Closure. Write the week chain in one sentence, plus one remaining question.",
    ]),
    ("cells", "Learning Resources", [
        "Board, conditions chart (Card A), PAGASA-style bulletin line.",
        "Jumbled stage cards, blank typhoon diagram, markers.",
        "Philippine/Pacific map, Cards B–C, comparison matrix, word bank.",
        "Map with PAR boundary overlay, Card D points list, claim frame strip.",
        "Card E, tracking data table (Appendix), map grid paper, ruler, scoring guide.",
    ]),
    ("cells", "Opportunities for Integration", [
        "Health / DRR · Wind signals and their meaning; official information sources (PAGASA/DOST, local DRRMO).",
        "English · Sequence words (first, then, finally) in describing how a storm develops.",
        "Araling Panlipunan · Latitude and map boundaries. Mathematics · Reading a comparison matrix.",
        "English · Claim–evidence–reasoning writing. Araling Panlipunan · Role of a national agency (PAGASA).",
        "Mathematics · Plotting coordinate points. English · Evidence-based explanation.",
    ]),
    ("section", "A — ASSESSMENT", INTRO_A),
    ("cells", "Formative Assessment", [
        "Score 0–2: one point for naming at least four formation conditions, one for correctly explaining why warm water matters. Reteach the most-missed condition before Session 2.",
        "Score 0–2: one point for the correct stage order, one for identifying the eyewall (not the eye) as the most dangerous part.",
        "Score 0–2: one point for each map-based reason for the Philippines' proneness that cites evidence (warm pool, latitude band, ITCZ/monsoon path).",
        "Score 0–2: one point each for a correct inside/outside judgment and a justification that uses the PAR boundary itself.",
        "Score out of 5: one point each for accurate plotting, the correct PAR-entry point, a formation condition cited, the warm-water fuel explanation, and one limit or additional observation named. Companion checks: Tanong's 10-item formative quiz (quiz.md) and Sukat's 25-item summative test (summative-test.md). Formative results are not used for grade computation (DO 015, s. 2026).",
    ]),
    ("section", "W — WAYS FORWARD", INTRO_W),
    ("cells", "Extended Learning Opportunities", [
        "Revisit the conditions chart with learners who listed fewer than three conditions on the recipe card.",
        "Sentence frame for learners whose stage order is right but part labels are swapped.",
        "Add a matrix column: evidence still missing for Card C's disturbance.",
        "Learners whose justification ignores the boundary re-plot the PAR boundary with a partner before Session 5.",
        "Reteach the missed link for scores 0–3. Extend scores 4–5: follow one real active system on PAGASA's website with a parent/guardian, log its position for two days. Bridge to Week 2: the full map-tracing performance task.",
    ]),
    ("cells", "Reflection Prompts", [
        "Which condition was hardest for learners to explain in their own words?",
        "Did the eye/eyewall misconception persist?",
        "Could learners argue from the map, or did they repeat phrases without evidence?",
        "Did learners justify inside/outside from the boundary itself?",
        "Which link in the week chain (conditions → development → proneness → PAR) needs reteaching before Week 2's tracking task?",
    ]),
]

CARDS = [
    ("A · The recipe (conditions chart)",
     "A typhoon forms when all of these come together: warm ocean water (about 26.5 °C or warmer — the fuel), "
     "moist air, a pre-existing weather disturbance, enough distance from the equator for Coriolis spin, and weak "
     "vertical wind shear. Match each condition to why it matters."),
    ("B · A disturbance that grew",
     "East of Mindanao at 12° N: sea surface 29 °C, moist air, weak upper winds. Over three days the disturbance "
     "strengthens from a low-pressure area into a typhoon. Which conditions were present? Cite the card."),
    ("C · A disturbance that fizzled",
     "Near the equator at 2° N: sea surface 25 °C, strong upper winds. The disturbance weakens within a day. "
     "Which conditions were missing? What else would you check?"),
    ("D · PAR points",
     "For each point, decide: inside or outside the Philippine Area of Responsibility? Justify from the boundary.\n"
     "P1 — 13° N, 128° E\nP2 — 8° N, 140° E\nP3 — 18° N, 122° E\nP4 — 3° N, 130° E"),
    ("E · Performance task",
     "A fictional system east of the Philippines is recorded in the tracking data table below. Plot its path on "
     "your map, mark where it entered the PAR, and explain what the warm Pacific water did to the system along "
     "the way. Name one thing you would still want to know before predicting its next move."),
]

TRACKING = [
    ("1", "Day 1 · 8:00 AM", "9.0° N", "138.0° E", "Tropical Depression"),
    ("2", "Day 1 · 8:00 PM", "10.0° N", "134.0° E", "Tropical Storm"),
    ("3", "Day 2 · 8:00 AM", "11.0° N", "131.0° E", "Typhoon"),
    ("4", "Day 2 · 8:00 PM", "12.0° N", "128.5° E", "Typhoon"),
    ("5", "Day 3 · 8:00 AM", "13.0° N", "126.0° E", "Typhoon"),
]

TEACHER_KEY = ("Teacher key. Card B: all key conditions present (warm water 29 °C, latitude far enough from the "
               "equator for Coriolis spin, moist air, weak shear). Card C: water too cool (25 °C, below about "
               "26.5 °C), too close to the equator (weak Coriolis effect), and strong shear tears the system apart. "
               "Card D: P1 inside; P2 outside (beyond the PAR's eastern boundary at 135° E); P3 inside; P4 outside "
               "(south of the PAR's southern boundary at 5° N). Tracking table: the system enters the PAR between "
               "Point 1 (138° E, outside) and Point 2 (134° E, inside), and strengthens over warm water as it "
               "approaches. For Card E, accept ITCZ/monsoon feeding, weakening at landfall, or a change in wind "
               "shear as appropriate additional factors.")


def shade(cell, hexcolor):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:fill'), hexcolor)
    tcPr.append(shd)


def set_cell(cell, text, bold=False, size=9, italic=False):
    cell.text = ""
    p = cell.paragraphs[0]
    run = p.add_run(text)
    run.bold = bold
    run.italic = italic
    run.font.size = Pt(size)
    return cell


doc = Document()
sec = doc.sections[0]
sec.orientation = WD_ORIENT.LANDSCAPE
sec.page_width, sec.page_height = Inches(11.69), Inches(8.27)
for m in ('left_margin', 'right_margin', 'top_margin', 'bottom_margin'):
    setattr(sec, m, Inches(0.4))

h = doc.add_paragraph()
r = h.add_run("ILAW Lesson Plan")
r.bold = True
r.font.size = Pt(16)

ht = doc.add_table(rows=len(HEADER), cols=2)
ht.style = 'Table Grid'
for i, (label, value) in enumerate(HEADER):
    set_cell(ht.cell(i, 0), label, bold=True, size=10)
    set_cell(ht.cell(i, 1), value, size=10)
ht.columns[0].width = Inches(1.8)
ht.columns[1].width = Inches(9.0)

doc.add_paragraph()

ft = doc.add_table(rows=1 + len(ROWS), cols=6)
ft.style = 'Table Grid'
hdr = ft.rows[0]
set_cell(hdr.cells[0], "FRAMEWORK COMPONENTS", bold=True, size=9)
for j, s in enumerate(SESSIONS):
    set_cell(hdr.cells[j + 1], s, bold=True, size=9)
shade(hdr.cells[0], "D9D9D9")
for c in hdr.cells[1:]:
    shade(c, "D9D9D9")

for i, row in enumerate(ROWS, start=1):
    kind = row[0]
    cells = ft.rows[i].cells
    if kind == "section":
        _, title, intro = row
        merged = cells[0]
        for c in cells[1:]:
            merged = merged.merge(c)
        merged.text = ""
        p = merged.paragraphs[0]
        run = p.add_run(title)
        run.bold = True
        run.font.size = Pt(10)
        p2 = merged.add_paragraph()
        r2 = p2.add_run(intro)
        r2.italic = True
        r2.font.size = Pt(9)
        shade(merged, "F2F2F2")
    elif kind == "merged":
        _, label, text = row
        set_cell(cells[0], label, bold=True, size=9)
        merged = cells[1]
        for c in cells[2:]:
            merged = merged.merge(c)
        set_cell(merged, text, size=9)
    else:
        _, label, vals = row
        set_cell(cells[0], label, bold=True, size=9)
        for j, v in enumerate(vals):
            set_cell(cells[j + 1], v, size=9)

widths = [Inches(1.5)] + [Inches(1.86)] * 5
for row in ft.rows:
    for j, w in enumerate(widths):
        row.cells[j].width = w

doc.add_paragraph()
ap = doc.add_paragraph()
r = ap.add_run("Appendix · Typhoon case cards and recording prompts")
r.bold = True
r.font.size = Pt(12)

for title, body in CARDS:
    p = doc.add_paragraph()
    r = p.add_run(title)
    r.bold = True
    r.font.size = Pt(10)
    for line in body.split("\n"):
        p = doc.add_paragraph()
        r = p.add_run(line)
        r.font.size = Pt(10)

p = doc.add_paragraph()
r = p.add_run("Session 5 tracking data table")
r.bold = True
r.font.size = Pt(10)
p = doc.add_paragraph()
r = p.add_run("Practice data — a fictional system with realistic values, for plotting practice.")
r.italic = True
r.font.size = Pt(9)

tt = doc.add_table(rows=1 + len(TRACKING), cols=5)
tt.style = 'Table Grid'
for j, htxt in enumerate(["Point", "Date / Time", "Latitude", "Longitude", "Category"]):
    set_cell(tt.rows[0].cells[j], htxt, bold=True, size=10)
for i, vals in enumerate(TRACKING, start=1):
    for j, v in enumerate(vals):
        set_cell(tt.rows[i].cells[j], v, size=10)

doc.add_paragraph()
p = doc.add_paragraph()
r = p.add_run(TEACHER_KEY)
r.font.size = Pt(10)

doc.add_paragraph()
p = doc.add_paragraph()
r = p.add_run("Prepared by ______ Date ______    Checked by ______ Date ______")
r.font.size = Pt(10)

doc.save(OUT)
print("saved", OUT)
