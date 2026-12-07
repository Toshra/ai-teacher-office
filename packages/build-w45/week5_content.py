#!/usr/bin/env python3
"""Week 5 content: Science 8 Term 3 Week 5 — Interpreting Motion Graphs + Uniform Circular Motion.
Sessions: S1 v-t interpretation (Act 2.6 II, Moving Man) | S2 corrected formative |
S3 UCM + period/speed | S4 centripetal acceleration & force | S5 linear vs circular + synthesis."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_lib import *

PKG = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week5")
ASSETS = os.path.join(PKG, "assets"); os.makedirs(ASSETS, exist_ok=True)
os.makedirs(PKG, exist_ok=True)

COMPETENCY = ("Interpret data from distance/position–time and velocity–time graphs to describe the motion of objects; "
  "describe the motion of objects showing uniform circular motion; compare examples of linear acceleration and circular "
  "motion. DepEd Q4 BOW, targets 6, 7 and 10, Term 3, Weeks 4–5 (Week 5 also consolidates targets 8–9 through the "
  "corrected Lesson 2 formative).")

REFERENCES = ("DepEd Grade 8 Science Budget of Work (Q4 Force, Motion and Energy), targets 1–10, Term 3, Weeks 4–5. "
  "DepEd MATATAG Lesson Exemplars for Science 8 Q4, Lesson 2 of 8 (Motion Graphs) and Lesson 3 of 8 (Uniform Circular "
  "Motion), Besmonte/Logronio, SY 2025-2026, with the office's APPROVED corrections file "
  "(grade8-science-weeks4-5-motion-graphs-corrections.md, approved 2026-12-01): corrected formative Part II tables, "
  "Deal-or-No-Deal item 4 key = No Deal, MC Q3 asked as an open sketch (printed item has no correct option). Lesson 3 "
  "key fixes applied: Activity 3.5 #2 = 3.2 N; Activity 3.6 #2 (v = 8 m/s) = 133.33 N. PhET Moving Man simulation. "
  "Professor Dave Explains, 'Uniform Circular Motion and Centripetal Force' (youtube.com/watch?v=SZj6DuB0vvo) — the "
  "Lesson 3 exemplar's own video. DepEd YouTube check: no official DepEd TV lesson found (roadmap); exemplars' videos checked first.")

HEADER = [
    ("Lesson Title", "Reading Motion Graphs Like a Scientist — and Motion in a Circle"),
    ("Learning Area/s", "Science · Term 3, Week 5"),
    ("Designed by Teacher/s", ""),
    ("Grade Level and Section", "Grade 8 JHS · Section ____"),
    ("No. of Sessions", "5 sessions · 50 minutes each (250 minutes total)"),
    ("References", REFERENCES),
    ("Declaration of AI Use", "Drafted with Muse/desciple assistance for lesson organization and formative assessment. Teacher review pending."),
]
SESSIONS = ["SESSION 1 · Interpret a multi-segment v–t graph", "SESSION 2 · The corrected formative: graphs under the microscope",
            "SESSION 3 · Uniform circular motion", "SESSION 4 · Centripetal acceleration and force",
            "SESSION 5 · Linear vs circular: compare and synthesize"]
INTRO_I = "Meaningful learning experiences are anchored in how we frame them. Start by deciding what you want learners to master by the end of the lesson—keep it clear and simple. Understanding your learners' evolving context and designing around it ensure that your lessons connect with and are relevant to them."
INTRO_L = "A learning experience is like a thoughtfully designed journey. Each activity and interaction builds towards meaningful understanding and growth. Identify activities and interactions to help learners gain knowledge, skills, or understanding in a purposeful way."
INTRO_A = "Assessments reveal what learners have gained and what they still need help with. These are helpful in providing you with information to guide your future instruction throughout the entire session."
INTRO_W = "Meaningful learning can also happen beyond the classroom—for both the learners and the teacher. Pause and reflect on what happened today."
DIAGNOSIS = ("Competency diagnosis. Week 5 turns construction into interpretation (target 10) and adds uniform circular motion "
  "(targets 6–7). Load-bearing ideas: segment-by-segment v–t slope reading; the sign of acceleration follows the direction of "
  "velocity change, NOT whether the object speeds up; in UCM the speed is constant but velocity and acceleration change "
  "direction continuously — centripetal acceleration has constant MAGNITUDE, changing direction (never bare 'acceleration is "
  "constant'). Likely misconceptions: (1) slope-vs-height (y/x) — every graph item again carries a height-trap distractor and one "
  "line does not pass through the origin; (2) 'speeding up → positive acceleration' — the corrected Deal-or-No-Deal item 4 "
  "(key: No Deal) is taught head-on in Session 1; (3) 'centrifugal force pushes you outward' as a real force — Session 5 uses "
  "the exemplar's table (pseudo-force, rotating frame only); (4) 'constant speed in a circle = no acceleration' — the Session 3 "
  "string-release demonstration is the antidote. Binding corrections applied: formative Part II uses ONE car (d = 0,1,4,9,16,25 m; "
  "v = 0,1,2,3,4,5 m/s; a = 0.5 m/s²); formative MC Q3 is asked as an open sketch, never reproduced as MC.")

ROWS = [
    ("section", "I — INTENTIONS", INTRO_I),
    ("merged", "Diagnosis — competency and likely misconceptions (Ilaw playbook: diagnose before designing)", DIAGNOSIS),
    ("cells", "Learning Competency and Curriculum Standards", [COMPETENCY] * 5),
    ("cells", "Learning Objectives", [
        "Interpret a multi-segment velocity–time graph segment by segment (slopes AB 2, BC 4, CD 0, DE −12 m/s²). Explain the sign of acceleration using direction, including speeding up in the negative direction.",
        "Construct and interpret BOTH graphs for one corrected data set (a = 0.5 m/s²). Judge Deal-or-No-Deal statements with corrected keys. Sketch a rise-then-flat v–t graph from a written description.",
        "Describe uniform circular motion: constant speed, continuously changing direction. Compute period-based speed v = 2πr/T. Predict the path of a released circling object (tangent).",
        "Compute centripetal acceleration a_c = v²/r and centripetal force F_c = mv²/r, using the corrected exemplar answers (3.2 N; 133.33 N). Explain the speed-squared and radius effects.",
        "Compare linear acceleration and circular motion in a structured table. Judge centripetal-vs-centrifugal statements. Synthesize Weeks 4–5 in one concept chain.",
    ]),
    ("cells", "Learner Context", [
        "Week 4 exit data: learners flagged for y/x in Week 4 get the two-point slope frame on every task today (Diagnosis #1).",
        "The corrected tables are printed on Card D — learners must NOT use any photocopied exemplar LAS with the mismatched tables; check copies before the session.",
        "String-and-object twirl needs floor space and a safety briefing; use a soft object (foam ball / crumpled paper on string).",
        "Calculators for all; formula frame (Given–Unknown–Formula–Solution–Answer) still required. km/h ÷ 3.6 strip stays posted (rotunda problem).",
        "Comparison table scaffold (rows given, cells blank) for the synthesis; concept-chain strip for the exit check.",
    ]),
    ("section", "L — LEARNING EXPERIENCE", INTRO_L),
    ("cells", "Pre-Lesson (5 min)", [
        "Retrieve. From Week 4: the three graph readings, from memory. Which reading answers 'how far?'",
        "Recall. One slope from memory: v–t line (0,0) to (5 s, 10 m/s) — what is a? (2 m/s².)",
        "Probe. A ceiling fan blade tip: constant speed — is it accelerating? Vote now, revisit at the end.",
        "Retrieve. In UCM, what points toward the center? What flies along the tangent?",
        "Warm-up. Rebuild the two-week chain: definition → computation → graphs → circle. Weakest link?",
    ]),
    ("cells", "Flow (45 min)", [
        "10 min · Model. The AB/BC/CD/DE figure (LAS-verified points): read each segment's slope aloud. 15 min · Moving Man. Experiments 1–4 (v = +3, −3; a = +2, −2 m/s²); Exp 4 is the sign lesson: a = −2 while speeding up backward. 12 min · Discuss. Sign rule: acceleration's sign = direction of velocity change; 'velocity decreasing', never bare 'slowing down'. 8 min · Exit check. Two segment slopes + the sign explanation.",
        "10 min · Model. The corrected Part II: ONE car, d and v tables consistent (a = 0.5 m/s²); why the printed LAS tables could not be one car (factor of 5). 15 min · Construct. Plot both graphs from Card D; interpret each (parabola; straight line slope 0.5). 12 min · Judge + sketch. Deal or No Deal set with corrected keys (item 4 = No Deal); open sketch: accelerate from rest, then constant velocity. 8 min · Exit check. MC Q4 reading (slope = 2 m/s²) + one Deal judgment with reason.",
        "10 min · Model. UCM defined: constant speed, direction always changing → accelerating; period T; v = 2πr/T. 15 min · Demo. String-and-object twirl + release: the object flies along the TANGENT, not outward. 12 min · Discuss. Professor Dave video segment + centripetal vs centrifugal table (centrifugal = perceived, not real). 8 min · Exit check. T/F four items (tangent velocity; a_c to center; centrifugal real?; period vs mass).",
        "10 min · Model. a_c = v²/r toward the center; F_c = mv²/r. Jeepney rotunda: 36 km/h → a_c = 5.88 m/s², F_c = 47,040 N. 15 min · Guided. Square law: 54 km/h → 13.24 m/s², 105,920 N (1.5× speed → 2.25× force); Activity 3.5 radius effect (4.5 → 2.25 m/s²). 12 min · Pair solve. Corrected problems: 3.5 #2 = 3.2 N (key printed 0.32 — wrong); 3.6 #2 with v = 8 → 133.33 N; Ferris wheel 0.66 m/s², 26.32 N. 8 min · Exit check. One a_c + one F_c computation, frame required.",
        "10 min · Model. Comparison table: linear vs circular (what changes, direction of a, formulas). 15 min · Compare. Case sort: sprinter straight, jeepney rotunda, fan blade, braking tricycle — linear, circular, or both ideas? 12 min · Discuss. Synthesis chain + the centrifugal myth revisited with the release demo. 8 min · Exit check. Concept chain in one paragraph + one comparison row from memory. Companion: Week 5 summative.",
    ]),
    ("cells", "Learning Resources", [
        "AB/BC/CD/DE figure (Card A), PhET Moving Man (or printed sim frames), slope frames.",
        "Card D corrected tables, graph paper, Deal-or-No-Deal cards, sketch paper. (Check: no uncorrected LAS copies.)",
        "String + soft object, Professor Dave Explains video (SZj6DuB0vvo), T/F cards.",
        "Calculators, rotunda data card (Card B), formula frame, corrected problem set (Card C).",
        "Comparison scaffold, case-sort cards, concept-chain strip.",
    ]),
    ("cells", "Opportunities for Integration", [
        "Mathematics · Slope of a segment as a ratio; negative slopes and signed quantities.",
        "English · Justifying a judgment in one sentence ('No Deal, because…').",
        "Physical Education / Safety · Why a released shot put or hammer flies straight (tangent) — safe zones at throws.",
        "Mathematics · Squares and square-law reasoning (1.5× → 2.25×). Road safety · rotunda speed: force grows with v².",
        "English · Comparison writing (both / while / whereas).",
    ]),
    ("section", "A — ASSESSMENT", INTRO_A),
    ("cells", "Formative Assessment", [
        "Score 0–2: one point for two correct segment slopes, one for the sign explanation that cites direction of velocity change. Reteach Exp 4 if 'speeding up = positive' appears.",
        "Score /10 (exemplar rubric adapted): both graphs plotted and labeled (4), both interpretations correct for ONE car (3), Deal set ≥ 4/5 with reasons (2), sketch rise-then-flat correct (1). Any learner still using the printed mismatched tables gets Card D and a redo.",
        "Score 0–4: one point per T/F item (velocity tangent TRUE; a_c toward center TRUE; centrifugal is a real force FALSE; period independent of mass TRUE). Reteach the release demo if 'outward' persists.",
        "Score 0–4 (rubric): given/unknown/formula (1), solution (2), answer with unit (1) per problem set. Watch for the printed-key errors (0.32 N; 1,875 N) in any copied LAS — the corrected values govern.",
        "Score 0–3: one point each for a correct comparison row, a correct case sort, and a complete concept chain. Companion checks: quiz.md (10 items, 6/3/1) and summative-test.md (25 items, 15/7/3). Formative results are not used for grade computation (DO 015, s. 2026).",
    ]),
    ("section", "W — WAYS FORWARD", INTRO_W),
    ("cells", "Extended Learning Opportunities", [
        "Learners who miss segment slopes rework AB and DE with the two-point frame and marked points.",
        "Extension: compute the area under the corrected v–t graph (distance in 10 s = 25 m) and check it against the d table's final value.",
        "Learners who say the released object flies outward repeat the twirl demo prediction-first.",
        "Extension: predict F_c for the rotunda jeepney at 72 km/h before computing (square law: 4× the 36 km/h force = 188,160 N).",
        "Bridge to Week 6: the same 'rate of change' thinking returns as energy changing form — KE and PE.",
    ]),
    ("cells", "Reflection Prompts", [
        "Did the sign-of-acceleration explanation survive Exp 4?",
        "Did any learner still treat the two printed tables as one car?",
        "Did the tangent release surprise the class — and did the vote change?",
        "Which printed-key error (0.32 / 1,875) did learners meet in copied materials?",
        "Can learners state what is constant and what changes in UCM without prompting?",
    ]),
]

CARDS = [
    ("A · The multi-segment v–t figure (LAS-verified points)",
     "A(0 s, 0 m/s) → B(2 s, 4 m/s) → C(4 s, 12 m/s) → D(6 s, 12 m/s) → E(7 s, 0 m/s).\n"
     "Segment slopes: AB = 2 m/s² · BC = 4 m/s² · CD = 0 · DE = −12 m/s².\n"
     "Teacher note: past E the DE line continues below the time axis — velocity goes negative; the body reverses direction. The exemplar key stops at zero and does not say this."),
    ("B · Jeepney on the rotunda (Lesson 3 worked example)",
     "Jeepney m = 8,000 kg, rotunda radius r = 17 m.\n"
     "At 36 km/h = 10 m/s: a_c = 100/17 = 5.88 m/s² · F_c = 47,040 N.\n"
     "At 54 km/h = 15 m/s: a_c = 225/17 = 13.24 m/s² · F_c = 105,920 N.\n"
     "1.5× the speed → 2.25× the acceleration and force (square law)."),
    ("C · Corrected problem set (Session 4) — printed keys were WRONG",
     "1 · String ball: m = 0.10 kg, v = 4 m/s, r = 0.5 m → F_c = 3.2 N (printed key 0.32 N is wrong by ×10).\n"
     "2 · Rider: m = 50 kg, v = 8 m/s, r = 24 m → F_c = 133.33 N (printed key 1,875 N used v = 30 by mistake).\n"
     "3 · Ferris wheel: 40-kg boy, r = 38 m, v = 5.0 m/s → a_c = 0.66 m/s², F_c = 26.32 N (exemplar, verified).\n"
     "4 · Car on curve: v = 15 m/s, r = 50 m → a_c = 4.5 m/s²; at r = 100 m → 2.25 m/s² (double r, half a_c)."),
    ("D · CORRECTED formative Part II tables (approved 2026-12-01) — one car, a = 0.5 m/s²",
     "t (s): 0, 2, 4, 6, 8, 10 · d (m): 0, 1, 4, 9, 16, 25 · v (m/s): 0, 1, 2, 3, 4, 5.\n"
     "d = ¼t², v = 0.5t. d–t graph: upward-opening parabola. v–t graph: straight line through the origin, slope 0.5 m/s².\n"
     "The printed LAS velocity table (0, 5, 10, …, 25 m/s) described a DIFFERENT car (a = 2.5 m/s²) — do not use it."),
]
TABLES = []
TEACHER_KEY = ("Teacher key. Card A slopes: AB 2, BC 4, CD 0, DE −12 m/s² (figure points verified against the rendered LAS, study session 91). "
  "Deal or No Deal (corrected): item 1 Deal (horizontal position line = at rest); item 2 No Deal (rising diagonal = constant velocity, not "
  "accelerating); item 3 Deal (constant speed + constant direction = not accelerating); item 4 NO DEAL (approved correction — speeding up in "
  "the negative direction has negative acceleration); item 5 No Deal (uniform acceleration means velocity changes steadily, not constant). "
  "Open sketch (replaces printed MC Q3, which has no correct option): v–t graph rises diagonally from the origin, then continues horizontal. "
  "MC Q4 (verified): v–t line (0,0) to (5 s, 10 m/s), slope = 2 m/s², key B. UCM wording: centripetal acceleration = constant MAGNITUDE, "
  "changing direction; the computed force in this unit is centripetal (F_c = mv²/r) — F = ma itself is not computed.")

# ------------------------------------------------------------------ graphs
g_seg = graph_vt_segments([(0,0),(2,4),(4,12),(6,12),(7,0)],"Multi-segment v–t graph (AB · BC · CD · DE)","vt-segments.png",ASSETS)
g_corr_d = graph_dt_points([0,2,4,6,8,10],[0,1,4,9,16,25],"CORRECTED d–t: d = ¼t² (a = 0.5 m/s²)","dt-corrected.png",ASSETS,curve=True)
g_corr_v = graph_vt_segments([(0,0),(10,5)],"CORRECTED v–t: slope 0.5 m/s²","vt-corrected.png",ASSETS)
g_riseflat = graph_vt_segments([(0,0),(4,10),(9,10)],"Sketch answer: rise, then flat","vt-riseflat.png",ASSETS)
g_nonorigin = graph_dt_lines([([0,6],[15,45],"Rider P: starts at d = 15 m","#0B2C4A")],
                             "Interpretation line NOT through the origin","dt-nonorigin5.png",ASSETS)
g_circle = graph_circle("ucm-circle.png",ASSETS)
g_mm = graph_vt_segments([(0,-3),(6,-3),(6,3)],"Moving Man Exp 2 vs Exp 1 (v = −3 / +3 m/s)","vt-movingman.png",ASSETS)

def N(say, ask, point): return f"SAY: {say}\nASK: {ask}\nPOINT AT: {point}"
def S(sess, title, body, img=None, write=None, tag=None):
    return {"session": sess, "title": title, "body": body, "img": img, "write": write,
            "tag": tag or f"WEEK 5 · S{sess}", "notes": ""}

SLIDES = []
def add(sl, notes): sl["notes"] = notes; SLIDES.append(sl); return sl

add(S(0, "Science 8 · Term 3 · Week 5", ["Reading Motion Graphs Like a Scientist", "— and Motion in a Circle", "Sessions 1–5 · BOW targets 6, 7, 10 (+ 8–9 consolidation)"], tag="WEEK 5"),
    N("Welcome the class to Week 5: interpretation, then circular motion.", "What can a graph tell you that a table cannot?", "The week title."))
# ---- Session 1 (15)
add(S(1, "Session 1 · Interpret a Multi-Segment Graph", ["Today: read a v–t graph segment by segment", "And settle the sign of acceleration — properly"], write="Sign of a = direction of velocity change"),
    N("Frame the interpretation session.", "What does a v–t slope give?", "The sign line."))
add(S(1, "Standards and Competency", ["= BOW targets 6, 7, 10 (Q4, Term 3 Weeks 4–5)", "Interpret graph data to describe motion", "Describe uniform circular motion; compare linear and circular", "Week 4 targets 8–9 return in the corrected formative (Session 2)"], write="This week: interpret · describe · compare"),
    N("Read the Week 5 competency aloud.", "Which target is new — 6, 7, or 10?", "The target list."))
add(S(1, "Retrieve · The Three Readings", ["d–t slope = velocity", "v–t slope = acceleration", "v–t area = distance", "Today we live on reading number 2"]),
    N("Retrieve Week 4 in one minute.", "Which reading answers 'how far?'", "Reading 3."))
add(S(1, "The Figure · Points A to E", ["A(0, 0) → B(2 s, 4 m/s) → C(4 s, 12 m/s)", "D(6 s, 12 m/s) → E(7 s, 0 m/s)", "Points verified against the LAS figure"], img=g_seg),
    N("Introduce the figure; points were verified in the office study.", "How many segments?", "Each labeled point."))
add(S(1, "Segment AB · Slope 2 m/s²", ["v: 0 → 4 m/s in 2 s", "= a = (4 − 0)/(2 − 0) = 2 m/s²", "Uniform acceleration, gentle"], write="AB: a = 2 m/s²"),
    N("Compute AB with the two-point frame.", "—", "The slope line."))
add(S(1, "Segment BC · Slope 4 m/s²", ["v: 4 → 12 m/s between 2 s and 4 s", "= a = (12 − 4)/(4 − 2) = 4 m/s²", "BC is steeper than AB — bigger acceleration", "Height trap here: 12/4 = 3 ✗ — slope uses CHANGES"], write="BC: a = 4 m/s² (not 12/4 = 3)"),
    N("Compute BC; name its height trap explicitly.", "Why is 3 wrong?", "The trap line."))
add(S(1, "Segment CD · Slope 0", ["v holds at 12 m/s from 4 s to 6 s", "= a = 0 — constant velocity", "Fast, but NOT accelerating (Week 4's lesson, on a graph)"]),
    N("Link the flat segment to the cruising car.", "Fast — so accelerating?", "The a = 0 line."))
add(S(1, "Segment DE · Slope −12 m/s²", ["v: 12 → 0 m/s in just 1 s", "= a = (0 − 12)/(7 − 6) = −12 m/s²", "Velocity decreasing, fast", "Past E the line continues below zero — the body reverses (the key stops at zero; we do not)"], write="DE: a = −12 m/s²"),
    N("Compute DE; add the past-E note from the corrections file.", "What happens after E?", "The below-zero line."))
add(S(1, "Moving Man · Experiments 1–2", ["Exp 1: v = +3 m/s — p–t rises steadily, v–t flat at +3, a = 0", "Exp 2: v = −3 m/s — p–t falls steadily, v–t flat at −3, a = 0", "Negative velocity = moving the other way, still a = 0"], img=g_mm),
    N("Run or narrate the sim experiments 1–2.", "Exp 2: moving, negative — accelerating?", "The flat −3 line."))
add(S(1, "Moving Man · Experiments 3–4", ["Exp 3: a = +2 m/s² — v–t rises with slope +2", "Exp 4: a = −2 m/s² — v–t falls with slope −2", "In Exp 4 the man speeds up BACKWARD", "= Negative acceleration while speeding up"], write="Exp 4: a = −2 m/s² and speeding up"),
    N("Exp 4 is the week's sign lesson; dwell on it.", "Speeding up — so a must be positive?", "The Exp 4 line."))
add(S(1, "The Sign Rule", ["Acceleration's sign = direction of the velocity CHANGE", "Speeding up forward → positive a", "Speeding up backward → negative a", "Say 'velocity decreasing' — never bare 'slowing down' when direction is unstated"], write="Sign follows direction, not 'speeding up'"),
    N("State the approved sign rule and wording rule together.", "—", "The direction line."))
add(S(1, "Check · Two Slopes", ["Segment XY: v 2 → 10 m/s in 4 s → a = ?", "Segment YZ: v holds 10 m/s for 3 s → a = ?", "Answers: 2 m/s² · 0"]),
    N("Quick paired check.", "—", "The answers."))
add(S(1, "Check · The Sign Question", ["A car reverses faster and faster out of a driveway", "Its velocity is negative and growing in size", "Its acceleration is: positive or negative?", "= Negative — velocity is changing in the negative direction"]),
    N("Apply the sign rule to a local case.", "Defend your sign.", "The verdict line."))
add(S(1, "Area Under the Segments", ["Area AB–E ≈ trapezoids and triangles under the polyline", "AB: ½ × 2 × 4 = 4 m · BC: (4 + 12)/2 × 2 = 16 m", "CD: 12 × 2 = 24 m · DE: ½ × 1 × 12 = 6 m", "= Total distance ≈ 50 m — interpretation uses BOTH readings"], write="Distance A→E ≈ 50 m (area)"),
    N("Add the area reading to the interpretation so slope/area are both tested on this figure.", "Which reading gave distance?", "The total."))
add(S(1, "Exit Check · Session 1", ["Two segment slopes + one sign explanation", "Score 0–2 — the explanation must cite direction of velocity change"]),
    N("Collect; reteach Exp 4 if 'speeding up = positive' appears.", "—", "The scoring line."))
# ---- Session 2 (15)
add(S(2, "Session 2 · The Corrected Formative", ["Today: ONE car, two graphs, honest keys", "The printed LAS tables disagreed — we fixed them (approved 2026-12-01)"], write="One car: a = 0.5 m/s² in BOTH tables"),
    N("Frame the corrections session honestly: scientists fix inconsistent data.", "Can two tables describe one car if their accelerations differ?", "The one-car line."))
add(S(2, "What Was Wrong in Print", ["Printed d table: 0, 1, 4, 9, 16, 25 m → a = 0.5 m/s²", "Printed v table: 0, 5, 10, 15, 20, 25 m/s → a = 2.5 m/s²", "Same car, same times — accelerations differ by ×5", "= Impossible. One table had to change."]),
    N("Show the inconsistency with the arithmetic, not just the claim.", "What factor separates them?", "The ×5 line."))
add(S(2, "The Corrected Tables (Card D)", ["t (s): 0, 2, 4, 6, 8, 10", "d (m): 0, 1, 4, 9, 16, 25", "v (m/s): 0, 1, 2, 3, 4, 5", "d = ¼t² · v = 0.5t · a = 0.5 m/s² — consistent"], write="Corrected v: 0, 1, 2, 3, 4, 5 m/s"),
    N("Learners copy Card D, not any uncorrected LAS.", "Check: does v = at hold at t = 10?", "The v row."))
add(S(2, "Plot the Corrected d–t Graph", ["Points (0,0), (2,1), (4,4), (6,9), (8,16), (10,25)", "Upward-opening parabola", "Velocity grows — the curve steepens"], img=g_corr_d),
    N("Plot together.", "Parabola or straight line — why?", "The curve."))
add(S(2, "Plot the Corrected v–t Graph", ["Points (0,0) to (10 s, 5 m/s)", "Straight line through the origin", "Slope = 5/10 = 0.5 m/s² — matches the d table's car ✓"], img=g_corr_v, write="Both graphs, one car: a = 0.5 m/s²"),
    N("Close the consistency loop explicitly.", "Do the two graphs agree now?", "The ✓ line."))
add(S(2, "Interpret Both Graphs", ["d–t: distance grows as the square of time", "v–t: velocity grows by 1 m/s every 2 s", "One motion, two views — uniform acceleration"]),
    N("Interpret in words.", "—", "Each interpretation."))
add(S(2, "Area Check · The Two Tables Agree", ["Area under the corrected v–t line = ½ × 10 × 5 = 25 m", "The d table's final value: 25 m ✓", "Slope and area are not rivals — they cross-check"]),
    N("Use the area cross-check as a scientist's habit.", "What should the area equal?", "The 25 m match."))
add(S(2, "Deal or No Deal · Items 1–2", ["Graph A: horizontal position line → 'The object is at rest' — DEAL ✓", "Graph B: rising diagonal from origin → 'The object is accelerating' — NO DEAL (constant velocity)"]),
    N("Run items 1–2 with the verified LAS graphs.", "Item 2 — deal or no deal? Why?", "Each verdict."))
add(S(2, "Deal or No Deal · Item 3", ["'An object moving at constant speed in a constant direction is not accelerating'", "= DEAL ✓", "Nothing about its velocity is changing"]),
    N("Item 3 is keyed correctly as printed.", "—", "The verdict."))
add(S(2, "Deal or No Deal · Item 4 — CORRECTED KEY", ["'The acceleration of an object that is speeding up is positive'", "= NO DEAL (the printed key said Deal — it is wrong)", "Speeding up BACKWARD gives negative acceleration — Moving Man Exp 4 proved it"], write="Item 4: NO DEAL — sign follows direction"),
    N("Teach the approved correction with its reason.", "Where did we see the counterexample?", "The No Deal verdict."))
add(S(2, "Deal or No Deal · Item 5", ["'Uniform acceleration means velocity is constant'", "= NO DEAL", "Uniform acceleration means velocity changes STEADILY"]),
    N("Item 5 as printed, key correct.", "—", "The verdict."))
add(S(2, "The Sketch Question (Replaces MC Q3)", ["The printed MC item had NO correct option — we do not use it", "Your task: SKETCH the v–t graph of an object that accelerates from rest, then keeps a constant velocity", "Open question, drawn by hand — no options to guess from"], write="Sketch it: rise, then flat"),
    N("Explain plainly why the item is a sketch now (task instruction), without inventing approval for a redrawn MC.", "What two parts must your sketch have?", "The two parts."))
add(S(2, "Sketch Answer", ["A straight diagonal rises from the origin", "Then the line continues HORIZONTAL", "Rise = accelerating from rest · Flat = constant velocity"], img=g_riseflat),
    N("Reveal the model sketch after learners draw theirs.", "Does yours have both parts?", "The flat part."))
add(S(2, "MC Q4 · The Verified One", ["v–t line from (0, 0) to (5 s, 10 m/s)", "Slope = 10/5 = 2 m/s² — key B ✓ (verified against the printed page)", "Height trap on this item: reading 10 m/s as the answer"]),
    N("Close the formative with the verified item.", "Slope or height?", "The 2 m/s² answer."))
add(S(2, "Exit Check · Session 2", ["One slope reading + one Deal judgment with a reason", "Score toward the /10 formative rubric — see the ILAW"]),
    N("Collect; any learner using printed mismatched tables redoes with Card D.", "—", "The scoring line."))
# ---- Session 3 (15)
add(S(3, "Session 3 · Uniform Circular Motion", ["Today: motion in a circle at constant speed", "Constant speed — but accelerating. Again."], write="UCM: constant speed, changing direction"),
    N("Frame UCM; recall the Session 1 fan vote.", "Fan blade tip: constant speed — accelerating?", "The UCM line."))
add(S(3, "What Is UCM?", ["An object moves in a circle at constant speed", "Its DIRECTION changes at every instant", "So its velocity changes → it accelerates", "Ferris wheel · merry-go-round · ceiling fan · jeepney on a rotunda"], write="UCM = circle + constant speed"),
    N("Define with the local examples.", "Which example is nearest to us?", "The examples."))
add(S(3, "Period · One Full Turn", ["Period T = time for ONE revolution (s)", "Frequency counts turns per second — period is its partner", "T does not depend on the object's mass (formative T/F ✓)"], write="T = time for one revolution"),
    N("Define period carefully.", "A fan's period is 0.1 s — how many turns in 1 s?", "The T line."))
add(S(3, "Speed on a Circle · v = 2πr/T", ["One turn covers the circumference 2πr", "= v = 2πr / T", "Example: r = 17 m rotunda, T = 10.7 s → v ≈ 10 m/s"], write="v = 2πr / T"),
    N("Derive speed from circumference over period.", "Where does 2πr come from?", "The formula."))
add(S(3, "Velocity Is Tangent", ["At every point, velocity points along the TANGENT", "The tangent touches the circle at exactly that point", "Direction rotates as the object moves"], img=g_circle),
    N("Point at the tangent arrow on the diagram.", "If the string broke here, which way does v point?", "The tangent arrow."))
add(S(3, "The Twirl Demo", ["Soft object on a string, twirled in a circle", "Predict BEFORE release: which way will it fly?", "Release — observe. Then explain."]),
    N("Safety first: soft object, clear space. Prediction before release is the pedagogy.", "Predictions?", "The demo steps."))
add(S(3, "Release Result · Tangent, Not Outward", ["The released object flies along the TANGENT", "It does NOT fly radially outward", "No outward force was ever acting on it"], write="Released → tangent path"),
    N("State the result plainly; it kills the centrifugal myth.", "Outward or tangent — what did you see?", "The tangent verdict."))
add(S(3, "So What Holds It In?", ["The string's pull — a real force toward the CENTER", "Remove the inward force → straight tangent path", "That inward net force has a name: centripetal (next session)"]),
    N("Bridge to centripetal force.", "What pulls the object in?", "The center line."))
add(S(3, "Video · Professor Dave Explains", ["'Uniform Circular Motion and Centripetal Force'", "The Lesson 3 exemplar's own video (checked first, per rule)", "Watch for: tangent velocity, center-seeking acceleration"]),
    N("Play the exemplar's video segment.", "—", "The watch-fors."))
add(S(3, "Centripetal vs Centrifugal · The Table", ["Centripetal: REAL net force, toward the center", "Centrifugal: perceived 'force' in the rotating frame only — a pseudo-force", "Feeling 'pushed outward' in a turning jeepney = your body continuing straight"], write="Centrifugal = perceived, not real"),
    N("Use the exemplar's table; the jeepney-feeling explanation lands locally.", "In a turning jeepney, why do you lean outward?", "The pseudo-force line."))
add(S(3, "Acceleration in UCM — Say It Right", ["a_c points toward the center, always", "Its MAGNITUDE is constant (speed and radius fixed)", "Its DIRECTION changes continuously", "= Never say bare 'the acceleration is constant'"], write="a_c: constant magnitude, changing direction"),
    N("Teach the roadmap wording fix explicitly.", "What is constant — the vector or its size?", "The magnitude line."))
add(S(3, "Check · The Fan Vote, Again", ["Ceiling fan blade tip at constant speed", "Accelerating or not — and why?", "= Accelerating: direction changes continuously"]),
    N("Re-vote; compare with the session opener.", "Changed your vote?", "The verdict."))
add(S(3, "Check · Tangent or Outward?", ["A stone on a string is released at the top of its circle, moving right", "Path: straight right (tangent) / straight up (outward) / keeps curving?", "= Straight along the tangent"]),
    N("Quick concept check.", "—", "The tangent answer."))
add(S(3, "Everyday UCM Hunt", ["Name the UCM objects around school: fan, merry-go-round, Ferris wheel, washing-machine drum, a bike wheel's rim point", "For each: what is r? what is T?", "BOW target 6 evidence — description before computation"], write="UCM is everywhere — name r and T"),
    N("Run the everyday hunt for target 6.", "The washing machine drum — r and T?", "The examples."))
add(S(3, "Exit Check · Session 3 (T/F)", ["1 · Velocity is tangent to the path — TRUE", "2 · a_c points toward the center — TRUE", "3 · Centrifugal force is a real force — FALSE", "4 · Period is independent of mass — TRUE", "Score 0–4 — the exemplar's verified set"]),
    N("Run the verified T/F set as the exit check.", "Item 3 — defend the FALSE.", "Each verdict."))
# ---- Session 4 (15)
add(S(4, "Session 4 · Centripetal Acceleration and Force", ["Today: compute a_c = v²/r and F_c = mv²/r", "The computed force of this unit — centripetal, not F = ma"], write="a_c = v²/r · F_c = mv²/r"),
    N("Frame the computation session and the F = ma boundary.", "Which force do we compute in this unit?", "The two formulas."))
add(S(4, "Centripetal Acceleration", ["= a_c = v² / r", "Units: m/s² · direction: toward the center", "Bigger speed → much bigger a_c (squared!) · bigger radius → smaller a_c"], write="a_c = v²/r, toward the center"),
    N("State the formula with its direction and dependencies.", "Double v — what happens to a_c?", "The squared line."))
add(S(4, "Centripetal Force", ["= F_c = m v² / r = m · a_c", "It is the NET force toward the center", "Provided by string tension, friction, gravity — whoever pulls inward"], write="F_c = mv²/r"),
    N("Define F_c as the net inward force.", "—", "The formula."))
add(S(4, "Convert First · The Rotunda Speeds", ["36 km/h ÷ 3.6 = 10 m/s", "54 km/h ÷ 3.6 = 15 m/s", "Same conversion as Week 4 — no exceptions"], write="km/h ÷ 3.6 = m/s, always"),
    N("Reuse the Week 4 conversion strip.", "54 km/h in m/s?", "The conversions."))
add(S(4, "Worked · Rotunda at 36 km/h", ["Jeepney m = 8,000 kg · r = 17 m · v = 10 m/s", "a_c = 100/17 = 5.88 m/s²", "= F_c = 8,000 × 5.88 = 47,040 N"], write="36 km/h: a_c = 5.88 m/s² · F_c = 47,040 N"),
    N("Work the exemplar's rotunda case.", "—", "The answers."))
add(S(4, "Predict First · Rotunda at 54 km/h", ["Speed rises 10 → 15 m/s (×1.5)", "Predict: a_c and F_c rise by ×1.5? ×2? ×2.25?", "Commit to a prediction before computing"]),
    N("Prediction-first, per the roadmap's teaching beat.", "Your prediction?", "The options."))
add(S(4, "Worked · Rotunda at 54 km/h", ["v = 15 m/s · a_c = 225/17 = 13.24 m/s²", "= F_c = 8,000 × 13.24 = 105,920 N", "×1.5 speed → ×2.25 force — the SQUARE law", "Road safety: a little more speed, much more force needed"], write="54 km/h: F_c = 105,920 N (×2.25)"),
    N("Reveal and tie to road safety.", "Was your prediction right?", "The square-law line."))
add(S(4, "Radius Effect · Activity 3.5", ["Car v = 15 m/s · r = 50 m → a_c = 225/50 = 4.5 m/s²", "Same car, r = 100 m → a_c = 2.25 m/s²", "= Double the radius → half the a_c"], write="r ×2 → a_c ÷2"),
    N("Work the radius pair.", "—", "The halving line."))
add(S(4, "Corrected Problem 1 · String Ball", ["m = 0.10 kg · v = 4 m/s · r = 0.5 m", "F_c = 0.10 × 16 / 0.5", "= 3.2 N", "⚠ The printed key says 0.32 N — wrong by ×10. Ours is verified."], write="String ball: F_c = 3.2 N (not 0.32)"),
    N("Teach the corrected key openly.", "Compute it yourself — 0.32 or 3.2?", "The 3.2 N answer."))
add(S(4, "Corrected Problem 2 · The Rider", ["m = 50 kg · v = 8 m/s · r = 24 m", "F_c = 50 × 64 / 24", "= 133.33 N", "⚠ The printed key (1,875 N) used v = 30 from Problem 1 — wrong velocity."], write="Rider: F_c = 133.33 N (not 1,875)"),
    N("Show where the printed key went wrong: it copied v = 30.", "—", "The 133.33 N answer."))
add(S(4, "Worked · Ferris Wheel", ["Boy m = 40 kg · r = 38 m · v = 5.0 m/s", "a_c = 25/38 = 0.66 m/s²", "= F_c = 40 × 0.66 = 26.32 N", "The exemplar's formative problem — verified ✓"]),
    N("Work the Ferris wheel case.", "—", "The answers."))
add(S(4, "Pair Solve", ["A · v = 30 m/s, r = 50 m → a_c = ?", "B · m = 0.10 kg ball at v = 4, r = 0.5 — done above; now swap: v = 2 m/s → F_c = ?", "Answers: A = 18 m/s² · B = 0.8 N"]),
    N("Pair solve with frames.", "B — quarter speed effect on force?", "The answers."))
add(S(4, "Common Errors", ["Substituting km/h without converting", "Using r² in the denominator (it is v that is squared)", "Copying the printed keys 0.32 N / 1,875 N", "Forgetting the direction: toward the center"]),
    N("Name the traps, including the print traps.", "—", "Each trap."))
add(S(4, "Check · What If the Speed Doubles?", ["String ball at v = 8 m/s instead of 4 (same r, same m)", "F_c = 0.10 × 64 / 0.5 = 12.8 N", "= Four times 3.2 N — the square law again", "Predict-then-compute: this returns in the summative"], write="v ×2 → F_c ×4"),
    N("One more square-law beat before the exit check.", "Predict first: ×2 or ×4?", "The ×4 verdict."))
add(S(4, "Exit Check · Session 4", ["One a_c + one F_c, frame required", "Score 0–4 rubric — see the ILAW formative row"]),
    N("Collect with the rubric.", "—", "The scoring line."))
# ---- Session 5 (15)
add(S(5, "Session 5 · Linear vs Circular", ["Today: compare the two motion families", "And close the two-week chain"], write="Linear: velocity changes along a line · Circular: direction changes on a circle"),
    N("Frame the synthesis session.", "—", "The comparison line."))
add(S(5, "Comparison Table · What Changes?", ["Linear acceleration: speed and/or direction along a line changes", "Circular (UCM): speed constant, direction changes continuously", "Both are accelerations — velocity changes in both"], write="Both: Δv ≠ 0 — that is the unity"),
    N("Build the table row by row with the class.", "What is the same in both?", "The unity line."))
add(S(5, "Comparison Table · Direction of a", ["Linear: a along the line of motion (forward/backward)", "Circular: a toward the CENTER, perpendicular to v", "Draw both arrows before you write"]),
    N("Contrast the arrow directions on the circle diagram.", "—", "The center line."))
add(S(5, "Comparison Table · Formulas", ["Linear: a = Δv/Δt", "Circular: a_c = v²/r · F_c = mv²/r", "F = ma itself: not computed in this unit — centripetal force is"], write="a = Δv/Δt  vs  a_c = v²/r"),
    N("Keep the boundary explicit in the synthesis.", "—", "The formulas."))
add(S(5, "Case Sort · The Sprinter", ["Palarong Pambansa sprinter speeding up on a straight track", "Linear or circular?", "= Linear — speed changes along a line"]),
    N("Case sort 1 of 4.", "—", "The verdict."))
add(S(5, "Case Sort · The Rotunda Jeepney", ["Jeepney at steady 36 km/h around the rotunda", "Linear or circular?", "= Circular — direction changes at constant speed; a_c = 5.88 m/s²"]),
    N("Case sort 2 of 4.", "Constant speed — accelerating?", "The verdict."))
add(S(5, "Case Sort · The Braking Tricycle", ["Tricycle braking in a straight line, 8 m/s → 0", "Linear or circular?", "= Linear — velocity decreasing along a line, a = −1.6 m/s²"]),
    N("Case sort 3 of 4; reuse the approved wording.", "—", "The verdict."))
add(S(5, "Case Sort · The Fan Blade", ["Ceiling fan tip at constant speed", "Linear or circular?", "= Circular — the Session 3 vote, settled"]),
    N("Case sort 4 of 4.", "—", "The verdict."))
add(S(5, "The Centrifugal Myth, Settled", ["You feel 'pushed outward' in a turning jeepney", "Really: your body keeps going straight (tangent habit)", "The seat and door push you INWARD — that inward push is the real force"], write="Felt outward ≠ a real outward force"),
    N("Settle the myth with the release demo's logic.", "What pushes you inward?", "The inward line."))
add(S(5, "Interpretation Finale · A Fresh Line", ["Rider P: position–time line from (0 s, 15 m) to (6 s, 45 m)", "Velocity = Δd/Δt = 30/6 = 5 m/s", "Height trap: 45/6 = 7.5 ✗ — the line does not start at the origin"], img=g_nonorigin, write="P: v = 5 m/s (not 7.5)"),
    N("Finale graph item with its non-origin trap.", "Why is 7.5 wrong?", "The ✓ line."))
add(S(5, "The Two-Week Chain", ["Acceleration = rate of change of velocity", "→ computed with a = Δv/Δt", "→ drawn on d–t and v–t graphs (slope / slope / area)", "→ and found in a circle: a_c = v²/r toward the center"], write="Definition → formula → graphs → circle"),
    N("Recite the chain together.", "Say it from memory.", "The chain."))
add(S(5, "What Comes Next · Week 6", ["Energy: kinetic and potential", "The same habit — define carefully, then compute", "The square law returns: KE grows with v², like F_c did"]),
    N("Bridge to Weeks 6–7.", "—", "The v² line."))
add(S(5, "Judge the Claim · 'No Acceleration in UCM'", ["Claim: 'The fan tip moves at constant speed, so its acceleration is zero.'", "Evaluate with the definition: velocity = speed + direction", "= FALSE — direction changes continuously, so a_c ≠ 0 (toward the center)"], write="Constant speed ≠ zero acceleration (circle)"),
    N("A HOTS-style claim judgment to rehearse the summative.", "Defend the verdict in one sentence.", "The verdict."))
add(S(5, "Judge the Claim · 'Centrifugal Balances Centripetal'", ["Claim: 'Centripetal and centrifugal forces balance, so the object stays in the circle.'", "= FALSE — centrifugal is not a real force; the net inward force is UNbalanced, and that is exactly why the path curves"]),
    N("Second claim judgment, aimed at the balancing misconception.", "If the forces balanced, what path would follow?", "The unbalanced line."))
add(S(5, "Exit Check · Session 5", ["One comparison row from memory + the concept chain in a paragraph", "Score 0–3 — see the ILAW formative row", "Then: the Week 5 summative (25 items, targets 6, 7, 10 + graph consolidation)"]),
    N("Collect; this closes the Weeks 4–5 unit.", "—", "The scoring line."))
add(S(0, "References", ["DepEd Q4 BOW targets 1–10 · Lesson Exemplars 2–3 of 8 (Besmonte/Logronio, SY 2025-2026)", "APPROVED corrections (2026-12-01): corrected Part II tables · Deal item 4 = No Deal · MC Q3 as open sketch · L3 keys 3.2 N / 133.33 N", "PhET Moving Man · Physics Classroom (UCM) · Professor Dave Explains SZj6DuB0vvo (exemplar's own video, checked first)", "Infinity Learn vxFYfumAAlY (Week 4) · DepEd YouTube check: no official DepEd TV lesson found (roadmap)"], tag="WEEK 5"),
    N("Close on sources and corrections.", "—", "The references."))

if __name__ == "__main__":
    n = build_deck(SLIDES, os.path.join(PKG, "lesson-ppt-weekly.pptx"), "WEEK 5")
    print("slides:", n)
    print(audit_deck(os.path.join(PKG, "lesson-ppt-weekly.pptx")))
    build_ilaw_docx(os.path.join(PKG, "ilaw-plan.docx"), HEADER, SESSIONS, ROWS,
                    "Appendix · Case cards and data tables", CARDS, TABLES, TEACHER_KEY)
    print("docx built")
