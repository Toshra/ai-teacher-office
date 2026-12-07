#!/usr/bin/env python3
"""Week 4 content: Science 8 Term 3 Week 4 — Acceleration and Motion Graphs I.
Sessions: S1 acceleration defined | S2 a=deltav/deltat | S3 uniform vs non-uniform
+ force-mass | S4 position/displacement-time graphs | S5 velocity-time graphs."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common_lib import *

PKG = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week4")
ASSETS = os.path.join(PKG, "assets"); os.makedirs(ASSETS, exist_ok=True)
os.makedirs(PKG, exist_ok=True)

COMPETENCY = ("Define acceleration as the rate of change of velocity; explain how forces cause acceleration; "
  "describe qualitatively the relationship between force, mass and acceleration; create position/displacement–time "
  "and velocity–time graphs showing uniform and non-uniform acceleration. DepEd Q4 BOW, targets 1–5 and 8–9, "
  "Term 3, Weeks 4–5 (Week 4 covers targets 1–5, 8, 9).")

REFERENCES = ("DepEd Grade 8 Science Budget of Work (Q4 Force, Motion and Energy), targets 1–10, Term 3, Weeks 4–5. "
  "DepEd MATATAG Lesson Exemplar for Science 8 Q4, Lesson 1 of 8 (Acceleration) and Lesson 2 of 8 (Motion Graphs), "
  "Besmonte/Logronio, SY 2025-2026, with the office's approved corrections file "
  "(grade8-science-weeks4-5-motion-graphs-corrections.md, approved 2026-12-01). PhET Moving Man simulation. "
  "Infinity Learn, 'Physics – What is Acceleration' (youtube.com/watch?v=vxFYfumAAlY) — the Lesson 1 exemplar's own video. "
  "DepEd YouTube check: no official DepEd TV lesson on Grade 8 acceleration was found (roadmap check); the exemplars' "
  "own videos were checked first, per the standing rule.")

HEADER = [
    ("Lesson Title", "Acceleration: How Velocity Changes — and Your First Motion Graphs"),
    ("Learning Area/s", "Science · Term 3, Week 4"),
    ("Designed by Teacher/s", ""),
    ("Grade Level and Section", "Grade 8 JHS · Section ____"),
    ("No. of Sessions", "5 sessions · 50 minutes each (250 minutes total)"),
    ("References", REFERENCES),
    ("Declaration of AI Use", "Drafted with Muse/desciple assistance for lesson organization and formative assessment. Teacher review pending."),
]
SESSIONS = ["SESSION 1 · What is acceleration?", "SESSION 2 · Computing acceleration: a = Δv/Δt",
            "SESSION 3 · Uniform or not? Force, mass, acceleration", "SESSION 4 · Position–time graphs",
            "SESSION 5 · Velocity–time graphs"]
INTRO_I = "Meaningful learning experiences are anchored in how we frame them. Start by deciding what you want learners to master by the end of the lesson—keep it clear and simple. Understanding your learners' evolving context and designing around it ensure that your lessons connect with and are relevant to them."
INTRO_L = "A learning experience is like a thoughtfully designed journey. Each activity and interaction builds towards meaningful understanding and growth. Identify activities and interactions to help learners gain knowledge, skills, or understanding in a purposeful way."
INTRO_A = "Assessments reveal what learners have gained and what they still need help with. These are helpful in providing you with information to guide your future instruction throughout the entire session."
INTRO_W = "Meaningful learning can also happen beyond the classroom—for both the learners and the teacher. Pause and reflect on what happened today."
DIAGNOSIS = ("Competency diagnosis. The load-bearing ideas: acceleration is the rate of change of VELOCITY (speed + direction), "
  "computed as a = Δv/Δt; and graph literacy — slope of a position/displacement–time graph = velocity, slope of a velocity–time "
  "graph = acceleration, area under a v–t graph = distance. Likely misconceptions, planned for in advance: (1) 'fast = accelerating' "
  "and 'constant speed = accelerating' — corrected in Session 1 with the truck-turning case; (2) slope-vs-height error (reading y or "
  "y/x instead of Δy/Δx) — every graph item carries a height-trap distractor and Session 4 uses a line that does NOT pass through "
  "the origin; (3) graph-as-picture — Session 5 uses a v–t graph that cannot be a path; (4) 'velocity decreasing' must never be "
  "taught as bare 'slowing down' when direction is unstated (approved wording rule) — Sessions 3 and 5; (5) F = ma is NOT computed "
  "in this unit — force–mass–acceleration stays qualitative (BOW target 3).")

ROWS = [
    ("section", "I — INTENTIONS", INTRO_I),
    ("merged", "Diagnosis — competency and likely misconceptions (Ilaw playbook: diagnose before designing)", DIAGNOSIS),
    ("cells", "Learning Competency and Curriculum Standards", [COMPETENCY] * 5),
    ("cells", "Learning Objectives", [
        "Define acceleration as the rate of change of velocity. Judge given motions as accelerating (A) or not accelerating (NA), including the constant-speed turn.",
        "Compute acceleration with a = Δv/Δt and use its rearrangements (vf = at + vi; t = Δv/a). Convert km/h to m/s before substituting.",
        "Distinguish uniform from non-uniform acceleration using equal-interval velocity changes. State qualitatively how force and mass affect acceleration.",
        "Construct and annotate a position/displacement–time graph from a data table. Read velocity from its slope (Δd/Δt), never from height alone.",
        "Construct and annotate a velocity–time graph. Read acceleration from its slope and distance from the area under the line.",
    ]),
    ("cells", "Learner Context", [
        "Assume learners use 'accelerate' to mean only 'speed up' (Diagnosis #1). Use jeepney/carabao picture analysis (Cards A–B) before any formula.",
        "Computation confidence varies. Provide the formula triangle + worked-example frame (Given–Unknown–Formula–Solution–Answer). Unit strip: km/h ÷ 3.6 = m/s.",
        "Athlete data table (Card C) makes equal intervals visible. Skydiver case needs care: uniform only in the first instants (roadmap fix).",
        "Graph paper + rulers for all. Height-trap warning strip on every worksheet (Diagnosis #2): 'Slope is rise over run — Δy/Δx, not y/x.'",
        "Keep the three graph readings posted all session: d–t slope = velocity; v–t slope = acceleration; v–t area = distance.",
    ]),
    ("section", "L — LEARNING EXPERIENCE", INTRO_L),
    ("cells", "Pre-Lesson (5 min)", [
        "Picture probe. Show the jeepney full of passengers and the carabao cart (Cards A–B). Ask: is each one accelerating right now? How can you tell?",
        "Recall. From memory: write the three ways velocity can change. Compare with a partner.",
        "Retrieve. A sprinter's velocity: 0, 1.5, 3.0, 4.5 m/s each second. What pattern do you see?",
        "Retrieve. Tell a partner: what does the slope of a graph compare? (Δy over Δx.)",
        "Warm-up. Rebuild the chain: definition → formula → uniform/non-uniform → graphs. Which link feels weakest?",
    ]),
    ("cells", "Flow (45 min)", [
        "10 min · Model. Acceleration = rate of change of velocity; velocity = speed + direction, so speed change, direction change, or both = acceleration. 15 min · Picture work. Cards A–B + A/NA set: jeepney speeding up, braking, turning; truck turning at constant speed = A. 12 min · Discuss. 'Fast but not accelerating' — the cruising car. 8 min · Exit check. A/NA five cases + one reason each.",
        "10 min · Model. a = Δv/Δt worked example: jeepney 17 → 23 m/s in 5 s = 1.2 m/s². 15 min · Guided. Rearrangements: LRT vf = 25 m/s; car t = 5.67 s; km/h ÷ 3.6 first. 12 min · Pair solve. Two problems, formula frame required. 8 min · Exit check. One computation + one unit conversion.",
        "10 min · Model. Uniform = equal Δv in equal times (athlete +1.5 m/s each second); non-uniform = changing Δv; skydiver nuance. 15 min · Race. Carabao Race: 4 team problems (1.25; −1.6; 3 s; vf = 9 m/s). 12 min · Discuss. Force–mass qualitative: same force, heavier = less acceleration; F = ma is not computed here. 8 min · Exit check. Classify 3 motions uniform/non-uniform + justify.",
        "10 min · Model. Position/displacement–time graph: axes with units; slope = velocity; horizontal = at rest; curve steepening = accelerating. 15 min · Construct. Activity data d = 5t² (0,5,20,45,80,125 m): plot, curve, interpret (a = 10 m/s²). 12 min · Learners' turn. d = 2t² table (a = 4 m/s²) + the non-origin line: slope by Δd/Δt, height trap named. 8 min · Exit check. Read one slope; say why y/x is wrong there.",
        "10 min · Model. Velocity–time graph: slope = acceleration; flat = constant velocity; area under line = distance. 15 min · Construct. Activity data (v rises 0→15, flat, falls to 0): plot and find slopes +0.5 / 0 / −0.5 m/s². 12 min · Discuss. Same shape, different graph: straight sloped line on d–t vs v–t. Say 'velocity decreasing', not bare 'slowing down'. 8 min · Exit check. One slope + one area reading.",
    ]),
    ("cells", "Learning Resources", [
        "Cards A–B pictures, A/NA case cards, board formula strip.",
        "Formula triangle, worked-example frame, calculators, unit strip.",
        "Card C athlete table, Carabao Race problem cards, skydiver prompt.",
        "Graph paper, rulers, data tables (Activities 2.3/2.4), height-trap strip.",
        "Graph paper, v–t data table (Activity 2.6 Part I), three-readings poster.",
    ]),
    ("cells", "Opportunities for Integration", [
        "Health / Road safety · Sudden acceleration and braking cause loss of control — jeepney and tricycle drivers must change velocity gradually.",
        "Mathematics · Substitution and rearranging a formula; unit conversion as ratio (÷ 3.6).",
        "Physical Education · Palarong Pambansa sprint data; what 'steady pace' means in numbers.",
        "Mathematics · Plotting points, slope as a ratio Δy/Δx.",
        "Mathematics · Area of rectangles/triangles under a graph = distance.",
    ]),
    ("section", "A — ASSESSMENT", INTRO_A),
    ("cells", "Formative Assessment", [
        "Score 0–2: one point for at least 4 of 5 A/NA judgments correct, one for a reason that names velocity change (not speed alone). Reteach the turn case if missed.",
        "Score 0–4 (exemplar rubric): given/unknown/formula (1), complete solution (2), correct answer with unit (1). Reteach conversion if km/h errors dominate.",
        "Score 0–2: one point per correct uniform/non-uniform classification with the equal-interval reason. Reteach with the athlete table if reasons cite speed size.",
        "Score 0–2: one point for a correctly plotted, labeled graph; one for slope computed as Δd/Δt. Learners who used y/x get the non-origin reteach example before Session 5.",
        "Score 0–2: one point for slope = acceleration with unit m/s²; one for area = distance. Companion checks: quiz.md (10 items, 6/3/1) and summative-test.md (25 items, 15/7/3). Formative results are not used for grade computation (DO 015, s. 2026).",
    ]),
    ("section", "W — WAYS FORWARD", INTRO_W),
    ("cells", "Extended Learning Opportunities", [
        "Learners who judged the turn 'NA' redo the A/NA set with direction arrows drawn on each case.",
        "Extra frame-guided problem (pedicab: 3 s) for learners who finished early; conversion drill for those who missed it.",
        "Extension: predict the athlete's velocity at 10 s and justify with the uniform pattern.",
        "Learners who read height instead of slope rework the non-origin line with two marked points before Week 5.",
        "Bridge to Week 5: interpret a multi-segment v–t graph (AB/BC/CD/DE) and meet circular motion.",
    ]),
    ("cells", "Reflection Prompts", [
        "Did 'fast = accelerating' survive the exit check?",
        "Were errors formula errors or unit-conversion errors?",
        "Did anyone still call the skydiver simply 'uniform' without the first-instants limit?",
        "How many learners used y/x on the non-origin line?",
        "Can learners keep slope and area apart when both are asked?",
    ]),
]

CARDS = [
    ("A · Jeepney full of passengers (picture analysis)",
     "A jeepney loaded with passengers pulls away from a stop, cruises at steady speed, brakes for a corner, then turns the corner at the same steady speed.\nFor each moment, judge: accelerating (A) or not accelerating (NA)? Give the velocity-change reason."),
    ("B · Carabao pulling a cart (picture analysis)",
     "A carabao starts from rest and pulls a cart faster and faster along a straight dirt road, then walks at a steady pace.\nWhen is the cart accelerating? When is it not? What force is the carabao applying, and what would a heavier load do to the acceleration?"),
    ("C · Palarong Pambansa athlete (uniform acceleration data)",
     "A sprinter's velocity at each second: t = 0, 1, 2, 3, 4 s → v = 3.0, 4.5, 6.0, 7.5, 9.0 m/s.\nThe velocity grows by +1.5 m/s every second — uniform acceleration, a = 1.5 m/s²."),
    ("D · Graph data tables (Sessions 4–5)",
     "Table 1 (Session 4): t = 0–5 s, d = 0, 5, 20, 45, 80, 125 m (d = 5t², a = 10 m/s²).\n"
     "Table 2 (Session 4): t = 0–5 s, d = 0, 2, 8, 18, 32, 50 m (d = 2t², a = 4 m/s²).\n"
     "Table 3 (Session 5): t = 0, 10, …, 80 s, v = 0, 5, 10, 15, 15, 15, 10, 5, 0 m/s (rise a = +0.5, flat a = 0, fall a = −0.5 m/s²)."),
]
TABLES = []
TEACHER_KEY = ("Teacher key. Card A: pulling away = A (speed increasing); cruising steady = NA; braking = A (velocity decreasing); "
  "turning at steady speed = A (direction changing). Card B: accelerating while speeding up from rest; NA at steady pace; a heavier "
  "load with the same pull accelerates less (qualitative force–mass–acceleration). Card C: uniform, a = 1.5 m/s². Card D: Table 1 "
  "d–t curve steepens, a = 10 m/s²; Table 2 a = 4 m/s²; Table 3 slopes +0.5 / 0 / −0.5 m/s², total distance = area = 900 m. "
  "Wording rules applied all week: 'velocity decreasing' (never bare 'slowing down' when direction is unstated); the graph is a "
  "position/displacement–time graph, not 'distance-time'; g ≈ 10 m/s² when quoting the exemplar, 9.8 m/s² precise.")

# ------------------------------------------------------------------ graphs
g_dt1 = graph_dt_points([0,1,2,3,4,5],[0,5,20,45,80,125],"Position–time graph: d = 5t² (a = 10 m/s²)","dt-act23.png",ASSETS,curve=True)
g_dt2 = graph_dt_points([0,1,2,3,4,5],[0,2,8,18,32,50],"Position–time graph: d = 2t² (a = 4 m/s²)","dt-act24.png",ASSETS,curve=True)
g_dtlines = graph_dt_lines([([0,5],[10,40],"Object P: d–t line (not through origin)","#0B2C4A"),
                            ([0,5],[0,30],"Object Q: d–t line (through origin)","#1B7A6E")],
                           "Slope = Δd/Δt — never height alone","dt-nonorigin.png",ASSETS)
g_dtshapes = graph_dt_lines([([0,5],[20,20],"at rest","#C0392B"),([0,5],[0,25],"constant velocity","#0B2C4A"),
                             ([0,1,2,3,4,5],[0,1,4,9,16,25],"accelerating (curve)","#1B7A6E")],
                            "Three d–t shapes","dt-shapes.png",ASSETS)
g_vt1 = graph_vt_segments([(0,0),(30,15),(50,15),(80,0)],"Velocity–time graph (Activity data)","vt-act26.png",ASSETS)
g_vtarea = graph_vt_segments([(0,0),(30,15),(50,15),(80,0)],"Area under v–t = distance (900 m)","vt-area.png",ASSETS,shade_area=True)
g_vtshapes = graph_dt_lines([([0,5],[10,10],"constant velocity","#C0392B"),([0,5],[0,20],"uniform acceleration","#0B2C4A"),
                             ([0,5],[20,0],"velocity decreasing","#1B7A6E")],
                            "Three v–t shapes","vt-shapes.png",ASSETS,ylabel="velocity v (m/s)")

def N(say, ask, point): return f"SAY: {say}\nASK: {ask}\nPOINT AT: {point}"
def S(sess, title, body, img=None, write=None, tag=None):
    return {"session": sess, "title": title, "body": body, "img": img, "write": write,
            "tag": tag or f"WEEK 4 · S{sess}", "notes": ""}

SLIDES = []
def add(sl, notes): sl["notes"] = notes; SLIDES.append(sl); return sl

add(S(0, "Science 8 · Term 3 · Week 4", ["Acceleration: How Velocity Changes", "— and Your First Motion Graphs", "Sessions 1–5 · BOW targets 1–5, 8, 9"], tag="WEEK 4"),
    N("Welcome the class to Week 4: acceleration and the first motion graphs.", "What do you think 'accelerate' means?", "The week title."))
# ---- Session 1 (15)
add(S(1, "Session 1 · What Is Acceleration?", ["Today: the true meaning of acceleration", "By the end: judge any motion — accelerating or not"], write="Acceleration = rate of change of velocity"),
    N("Frame the session goal.", "Who can give an example of accelerating?", "The two goal lines."))
add(S(1, "Standards and Competency", ["= BOW targets 1–5, 8–9 (Q4, Term 3 Weeks 4–5)", "Define acceleration as the rate of change of velocity", "Explain how forces cause acceleration", "Create and interpret motion graphs"], write="Competency: define, explain, create, interpret"),
    N("Read the competency aloud; it stays the same all week.", "Which verb tells you graphs are required?", "The target list."))
add(S(1, "Pre-Lesson · Two Pictures", ["A jeepney full of passengers (Card A)", "A carabao pulling a cart (Card B)", "For each moment: accelerating — or not?", "No formula yet. Use your eyes first."]),
    N("Run the picture probe from the ILAW.", "Jeepney pulling away — accelerating?", "Each picture in turn."))
add(S(1, "Acceleration, Defined", ["= Acceleration = rate of change of velocity", "Unit: metres per second squared (m/s²)", "It tells how fast velocity itself is changing"], write="a = Δv / Δt · unit m/s²"),
    N("State the definition slowly; learners copy it.", "Rate of change of what — speed, or velocity?", "The definition line."))
add(S(1, "Velocity = Speed + Direction", ["Speed says how fast", "Direction says which way", "Velocity carries BOTH", "= Change either one → velocity changes"], write="Velocity = speed + direction"),
    N("Contrast speed and velocity with a walking demo.", "Same speed, new direction — same velocity?", "The BOTH line."))
add(S(1, "Way 1 · Speed Increases", ["A jeepney pulls away from a stop", "Velocity grows every second", "= Accelerating ✓"]),
    N("Give the jeepney example.", "What changed — speed, direction, or both?", "The check mark."))
add(S(1, "Way 2 · Velocity Decreases", ["A tricycle brakes to a stop: 8 m/s → 0 in 5 s", "Velocity is decreasing", "= Accelerating ✓ (a = −1.6 m/s²)", "We say 'velocity decreasing' — direction matters for the sign"], write="Braking is acceleration too: a can be negative"),
    N("Insist on the approved wording: velocity decreasing.", "Is braking acceleration? Why?", "The −1.6 m/s² value."))
add(S(1, "Way 3 · Direction Changes", ["A jeepney turns a corner at steady speed", "Speed is the same — direction is not", "= Accelerating ✓"], write="Turning at constant speed IS accelerating"),
    N("This is the week's key surprise; dwell on it.", "Speed did not change — so why accelerating?", "The direction line."))
add(S(1, "The Truck Test (Exemplar Item)", ["A truck turns east at constant speed", "A bicycle rides straight at constant speed", "= Truck: ACCELERATING · Bicycle: NOT", "Direction change beats 'same speed'"], write="Truck turning = A · Bicycle straight = NA"),
    N("Run the exemplar's A/NA antidote item.", "Which one is accelerating?", "The verdict line."))
add(S(1, "Fast Is NOT Accelerating", ["A car cruises at 100 km/h on a straight highway", "Very fast — but velocity is not changing", "= NOT accelerating", "Acceleration is about CHANGE, not size"], write="Fast ≠ accelerating. Change = accelerating."),
    N("Name misconception #1 directly.", "A parked car vs a cruising car — which accelerates?", "The CHANGE line."))
add(S(1, "A / NA Practice Set", ["1 · Habal-habal speeding up — A or NA?", "2 · Bus at steady 40 km/h, straight road — ?", "3 · Jeepney braking for a corner — ?", "4 · Jeepney turning the corner steadily — ?", "5 · Ball rolling at steady speed, straight — ?"]),
    N("Learners answer with reasons, not letters alone.", "Number 4 — defend your answer.", "Each numbered case."))
add(S(1, "A / NA Answers", ["1 · A — speed increasing", "2 · NA — nothing changes", "3 · A — velocity decreasing", "4 · A — direction changing", "5 · NA — steady and straight"], write="Reasons name the velocity change, always"),
    N("Check reasons, not just letters.", "Which answer surprised you?", "Item 4."))
add(S(1, "Forces Cause Acceleration", ["The carabao pulls → the cart accelerates", "No net force → no acceleration", "Every acceleration in this unit has a force behind it", "= BOW target 2"], write="Forces cause acceleration"),
    N("Bridge to target 2 qualitatively.", "What makes the cart start moving?", "The force line."))
add(S(1, "Road Safety Link", ["Sudden acceleration or braking → loss of control", "Worst on wet roads and corners", "Good drivers change velocity gradually"]),
    N("Use the exemplar's road-safety integration.", "Why is a sudden brake dangerous?", "The gradual-change line."))
add(S(1, "Exit Check · Session 1", ["Judge 5 cases: A or NA, one reason each", "Reason must name the velocity change", "Score 0–2 — see the ILAW formative row"]),
    N("Collect the exit checks; reteach the turn case if needed.", "—", "The scoring line."))
# ---- Session 2 (15)
add(S(2, "Session 2 · Computing Acceleration", ["Today: a = Δv/Δt", "Plus its two rearrangements", "And the km/h → m/s conversion"], write="a = Δv/Δt · vf = at + vi · t = Δv/a"),
    N("Frame the computation session.", "What does Δ mean?", "The three formulas."))
add(S(2, "Recall · Three Ways Velocity Changes", ["Speed increases", "Velocity decreases", "Direction changes", "All three are Δv — a change of velocity"]),
    N("Retrieve Session 1 in one minute.", "Which way is braking?", "The Δv line."))
add(S(2, "The Formula", ["= a = Δv / Δt = (vf − vi) / t", "a in m/s² · v in m/s · t in s", "Frame: Given → Unknown → Formula → Solution → Answer"], write="a = (vf − vi) / t"),
    N("Model the frame; it is required on every problem.", "What must the units be before substituting?", "The frame line."))
add(S(2, "Worked Example · Jeepney", ["Jeepney: 17 m/s → 23 m/s in 5 s", "Δv = 23 − 17 = 6 m/s", "= a = 6 / 5 = 1.2 m/s²"], write="Jeepney: a = 1.2 m/s²"),
    N("Work it line by line (verified exemplar answer).", "Where does the 6 come from?", "The Δv line."))
add(S(2, "Convert First · km/h → m/s", ["Divide km/h by 3.6 to get m/s", "36 km/h = 10 m/s · 54 km/h = 15 m/s", "Never substitute km/h into a = Δv/Δt"], write="km/h ÷ 3.6 = m/s"),
    N("Drill the two exemplar conversions.", "54 km/h in m/s?", "The ÷ 3.6 rule."))
add(S(2, "Rearrange 1 · Find Final Velocity", ["= vf = at + vi", "LRT: from rest, a = 1.25 m/s², t = 20 s", "= vf = 1.25 × 20 + 0 = 25 m/s"], write="LRT: vf = 25 m/s"),
    N("Show the rearrangement, then the LRT numbers.", "Why is vi zero here?", "The vf line."))
add(S(2, "Rearrange 2 · Find Time", ["= t = Δv / a", "Car: a = 3.0 m/s², 8.0 → 25.0 m/s", "Δv = 17 m/s → t = 17 / 3.0", "= t = 5.67 s"], write="Car: t = 5.67 s"),
    N("Work the exemplar's car problem.", "Which rearrangement fits this unknown?", "The 5.67 s answer."))
add(S(2, "Guided Problem · Student Sprint", ["A student: 2 m/s → 7 m/s in 4 s", "Δv = 5 m/s", "= a = 5 / 4 = 1.25 m/s²", "Carabao Race Problem 1 ✓"]),
    N("Learners solve with the frame, then compare.", "—", "The answer line."))
add(S(2, "Guided Problem · Tricycle Brakes", ["Tricycle: 8 m/s → stop in 5 s", "Δv = 0 − 8 = −8 m/s", "= a = −8 / 5 = −1.6 m/s²", "Negative: velocity decreasing (forward direction taken as +)"], write="Tricycle: a = −1.6 m/s²"),
    N("Explain the sign: direction convention, not 'slowing' magic.", "Why negative?", "The Δv line."))
add(S(2, "Guided Problem · Pedicab Time", ["Pedicab: a = 2 m/s², 0 → 6 m/s", "= t = Δv / a = 6 / 2 = 3 s", "Carabao Race Problem 3 ✓"]),
    N("Quick guided solve.", "—", "The 3 s answer."))
add(S(2, "Guided Problem · Athlete Final Velocity", ["Athlete: a = 1.5 m/s², vi = 3 m/s, t = 4 s", "= vf = 1.5 × 4 + 3 = 9 m/s", "(The exemplar key's 'train' is a copy slip — it is the athlete.)"], write="Athlete: vf = 9 m/s"),
    N("Note the exemplar slip honestly if learners saw the LAS.", "—", "The 9 m/s answer."))
add(S(2, "Formative Numbers Preview", ["Car 0 → 60 m/s in 6 s → a = 10 m/s²", "Cyclist a = 7 m/s², 0 → 18 m/s → t = 2.57 s", "Motorcycle 25 m/s, a = 8 m/s², 5 s → vf = 65 m/s", "These return in the quiz — method first, answers second"]),
    N("Preview the exemplar formative set with verified answers.", "Which one needs a rearrangement?", "Each line."))
add(S(2, "Common Errors", ["Using km/h directly — convert first", "vf − vi in the wrong order", "Forgetting the unit m/s²", "Dividing by vf instead of t"]),
    N("Name the four traps before pair work.", "Which trap caught you before?", "Each trap."))
add(S(2, "Pair Solve", ["Problem A: jeepney 10 → 16 m/s in 3 s", "Problem B: a = 2.5 m/s², 5 → 20 m/s, find t", "Answers: A = 2 m/s² · B = 6 s", "Frame required: Given–Unknown–Formula–Solution–Answer"]),
    N("Circulate; check frames, not just answers.", "—", "The answers line."))
add(S(2, "Exit Check · Session 2", ["One computation + one conversion", "36 km/h = ? m/s · Car 0 → 12 m/s in 4 s: a = ?", "Answers: 10 m/s · 3 m/s² · Score 0–4 rubric"]),
    N("Score with the exemplar 0–4 rubric.", "—", "The answers."))
# ---- Session 3 (15)
add(S(3, "Session 3 · Uniform or Not?", ["Today: uniform vs non-uniform acceleration", "And how force and mass change acceleration"], write="Uniform = equal Δv in equal times"),
    N("Frame the session.", "What made the athlete's motion 'uniform'?", "The definition line."))
add(S(3, "The Athlete Table (Card C)", ["t: 0, 1, 2, 3, 4 s", "v: 3.0, 4.5, 6.0, 7.5, 9.0 m/s", "Every second: +1.5 m/s", "= Uniform acceleration, a = 1.5 m/s²"], write="Athlete: +1.5 m/s each second → uniform"),
    N("Read the table row by row.", "Is the change the same each second?", "The +1.5 line."))
add(S(3, "Uniform Acceleration", ["Velocity changes by the SAME amount in equal times", "Free fall is the textbook case", "g ≈ 10 m/s² quoting the exemplar · 9.8 m/s² precise"], write="Uniform: same Δv, equal times"),
    N("State both g values with their uses.", "Which g do we quote from the exemplar?", "The g line."))
add(S(3, "Non-Uniform Acceleration", ["Velocity changes by DIFFERENT amounts in equal times", "Example: 0, 2, 5, 9 m/s each second → +2, +3, +4", "The change itself is changing"]),
    N("Contrast with the athlete table.", "Uniform or not — how do you know?", "The +2,+3,+4 line."))
add(S(3, "The Skydiver — Careful!", ["First instants: near free fall → almost uniform", "Air resistance builds → acceleration shrinks", "= Non-uniform overall (terminal velocity at the end)", "The exemplar key oversimplifies this — teach the limit"], write="Skydiver: uniform only at the very start"),
    N("Teach the roadmap-corrected skydiver point.", "When is the skydiver uniform?", "The first-instants line."))
add(S(3, "Carabao Race · Rules", ["4 word problems · teams race", "Frame required on every problem", "Answers verified: 1.25 m/s² · −1.6 m/s² · 3 s · 9 m/s"]),
    N("Set the race rules.", "—", "The verified answers (teacher only — do not read aloud yet)."))
add(S(3, "Carabao Race · Problems 1–2", ["1 · Student 2 → 7 m/s in 4 s → a = ?", "2 · Tricycle 8 m/s → stop in 5 s → a = ?", "Answers: 1.25 m/s² · −1.6 m/s²"]),
    N("Race round 1.", "—", "The problems."))
add(S(3, "Carabao Race · Problems 3–4", ["3 · Pedicab a = 2 m/s², 0 → 6 m/s → t = ?", "4 · Athlete a = 1.5, vi = 3, t = 4 → vf = ?", "Answers: 3 s · 9 m/s"]),
    N("Race round 2.", "—", "The problems."))
add(S(3, "Force Makes Acceleration", ["Push harder → accelerate more (same object)", "A net force is behind every acceleration", "= Bigger force, same mass → bigger a"], write="Bigger force → bigger acceleration (same mass)"),
    N("Qualitative only — no F = ma computation in this unit.", "Same cart, harder push — what happens?", "The bigger-force line."))
add(S(3, "Mass Resists Acceleration", ["Same push, heavier cart → accelerates less", "The full jeepney pulls away more slowly than the empty one", "= Bigger mass, same force → smaller a"], write="Bigger mass → smaller acceleration (same force)"),
    N("Use the jeepney load example from Session 1.", "Why does the full jeepney pull away slowly?", "The mass line."))
add(S(3, "The Qualitative Triangle", ["Force up → acceleration up", "Mass up → acceleration down", "Stated in words — F = ma is NOT computed in this unit", "The computed force in this unit comes later: centripetal force (Week 5)"], write="Words only: F↑ a↑ · m↑ a↓"),
    N("Be explicit about the boundary; Sukat tests it qualitatively.", "What do we NOT compute here?", "The NOT line."))
add(S(3, "Everyday Acceleration Hunt", ["Name objects in school/community that are accelerating", "Falling mango · braking bicycle · turning fan blades (preview!)", "BOW target 5: identify them, with reasons"], write="Falling, braking, turning = accelerating"),
    N("Run the target-5 hunt.", "Is the ceiling fan accelerating? Hold that thought for Week 5.", "The examples."))
add(S(3, "Classify · Uniform or Non-Uniform?", ["A · Ball in free fall (first instants)", "B · Jeepney in stop-and-go traffic", "C · Athlete of Card C", "Answers: A uniform · B non-uniform · C uniform"]),
    N("Classify with equal-interval reasons.", "B — why non-uniform?", "The answers."))
add(S(3, "Speed Size Is Not the Test", ["A slow object can accelerate uniformly", "A fast object may not be accelerating at all", "The test is always: equal Δv in equal times?"], write="Test = equal changes, not speed size"),
    N("Close the misconception loop from Session 1.", "—", "The test line."))
add(S(3, "Exit Check · Session 3", ["Classify 3 motions + justify with intervals", "Score 0–2 — reasons must cite equal/unequal changes"]),
    N("Collect; reteach with Card C if reasons cite speed.", "—", "The scoring line."))
# ---- Session 4 (15)
add(S(4, "Session 4 · Position–Time Graphs", ["Today: build a position/displacement–time graph", "Read velocity from its slope"], write="d–t slope = velocity"),
    N("Frame the graph session; use the approved name position/displacement–time.", "What does slope compare?", "The slope line."))
add(S(4, "Why 'Position–Time', Not 'Distance-Time'", ["The graph plots position/displacement", "Go out and come back: distance grows, the graph FALLS", "For one-way motion from the origin they coincide — say so"], write="Position/displacement–time graph"),
    N("Teach the approved terminology point.", "You walk out and back — what does distance do? The graph?", "The FALLS line."))
add(S(4, "Anatomy of the Graph", ["x-axis: time t (s) · y-axis: position d (m)", "Axes ALWAYS labeled, with units", "Points plotted in order, then joined"], write="Label axes + units, always"),
    N("Model the anatomy.", "Which axis carries time?", "The axis line."))
add(S(4, "Slope = Velocity", ["= slope = Δd / Δt = velocity", "Steeper line → faster", "Horizontal line → at rest"], write="Slope Δd/Δt = velocity"),
    N("State the first graph reading.", "Steeper means what?", "The slope formula."))
add(S(4, "Three d–t Shapes", ["Horizontal: at rest", "Straight slope: constant velocity", "Curve steepening: accelerating"], img=g_dtshapes),
    N("Walk the three shapes on the rendered graph.", "Which shape is accelerating?", "The curve."))
add(S(4, "Activity Data · Table 1", ["t = 0, 1, 2, 3, 4, 5 s", "d = 0, 5, 20, 45, 80, 125 m", "d = 5t² — the gaps grow: 5, 15, 25, 35, 45 m"]),
    N("Read the growing gaps aloud.", "Are the gaps equal?", "The gaps line."))
add(S(4, "Plot Table 1", ["Plot the six points, join with a smooth curve", "The curve steepens — the car accelerates", "= a = 10 m/s² behind this table"], img=g_dt1),
    N("Plot together on the rendered graph.", "Why a curve, not a straight line?", "The steepening curve."))
add(S(4, "Interpret Table 1", ["Distance increases non-linearly", "Each second, more distance than the last", "= Uniform acceleration (equal Δv each second)"], write="Steepening d–t curve = accelerating"),
    N("Interpret in words before numbers.", "—", "The verdict line."))
add(S(4, "Learners' Turn · Table 2", ["t = 0–5 s · d = 0, 2, 8, 18, 32, 50 m", "Gaps: 2, 6, 10, 14, 18 — each 4 more", "d = 2t² → a = 4 m/s²"]),
    N("Learners plot Table 2 themselves.", "What is the pattern in the gaps?", "The gaps line."))
add(S(4, "Plot Table 2", ["Same shape family: steepening curve", "Less steep than Table 1 — smaller acceleration", "= a = 4 m/s² vs 10 m/s²"], img=g_dt2),
    N("Compare the two curves side by side.", "Which car accelerates more?", "Both curves."))
add(S(4, "The Height Trap — Read This!", ["Slope is Δy/Δx between TWO points", "NOT the height y, and NOT y/x from the origin", "Over half of students in studies used y/x — and got it wrong", "Every graph question this week hides this trap"], write="Slope = Δy/Δx — never y/x"),
    N("Name the research-backed trap explicitly (Beichner; Wemyss & van Kampen).", "At t = 5, is velocity 40/5?", "The Δy/Δx line."))
add(S(4, "A Line NOT Through the Origin", ["Object P starts at d = 10 m", "At t = 5 s it is at 40 m", "Height trap says 40/5 = 8 m/s ✗", "= Slope = (40 − 10)/5 = 6 m/s ✓"], img=g_dtlines, write="P: slope = Δd/Δt = 6 m/s (not 8)"),
    N("Work the non-origin line — the design-rule graph.", "Why is 8 wrong?", "The ✓ line."))
add(S(4, "Check · Read the Slope", ["Object Q: (0, 0) to (5 s, 30 m)", "Slope = 30/5 = 6 m/s — here y/x works ONLY because it starts at the origin", "Same answer, different reason — know which one you used"]),
    N("Contrast P and Q deliberately.", "When does y/x accidentally work?", "The origin line."))
add(S(4, "Graph-as-Picture Trap", ["A d–t graph is NOT a picture of the path", "A hill-shaped graph does not mean the object climbed a hill", "It means position rose, then fell — the object came back"]),
    N("Name the second graph misconception.", "Does the curve show a hill?", "The NOT line."))
add(S(4, "Exit Check · Session 4", ["Read one slope from a fresh graph", "Say why y/x is wrong on the non-origin line", "Score 0–2 — see the ILAW formative row"]),
    N("Collect; flag y/x users for the Week 5 reteach.", "—", "The scoring line."))
# ---- Session 5 (15)
add(S(5, "Session 5 · Velocity–Time Graphs", ["Today: build a velocity–time graph", "Slope = acceleration · Area = distance"], write="v–t slope = a · v–t area = distance"),
    N("Frame the second graph session.", "What did d–t slope give us? What will v–t slope give?", "The two readings."))
add(S(5, "Anatomy · v–t Graph", ["x-axis: time t (s) · y-axis: velocity v (m/s)", "Same plotting care: labels + units", "But the READINGS change — slope is now acceleration"], write="v–t: slope = acceleration"),
    N("Stress the graph-type switch.", "Same axes habit, new meaning — what is it?", "The readings line."))
add(S(5, "Three v–t Shapes", ["Horizontal: constant velocity (a = 0)", "Straight slope up: uniform acceleration", "Straight slope down: velocity decreasing (a negative)"], img=g_vtshapes),
    N("Walk the shapes; use 'velocity decreasing', never bare 'slowing down'.", "What does the flat line's acceleration equal?", "The flat line."))
add(S(5, "Same Shape, Different Meaning", ["Straight sloped line on a d–t graph = constant velocity", "The SAME line on a v–t graph = uniform acceleration", "Always read the axis labels first"], write="Read the axes before the shape"),
    N("Teach graph-type confusion head-on.", "—", "The axes line."))
add(S(5, "Activity Data · The Long Table", ["t = 0, 10, …, 80 s", "v = 0, 5, 10, 15, 15, 15, 10, 5, 0 m/s", "Three acts: rise, hold, fall"]),
    N("Read the table as a story in three acts.", "Where does it hold steady?", "The three acts."))
add(S(5, "Plot the v–t Graph", ["Plot all nine points, join in order", "Rise 0–30 s · flat 30–50 s · fall 50–80 s"], img=g_vt1),
    N("Plot together.", "How many segments?", "The three segments."))
add(S(5, "Slope of the Rise", ["Rise: (15 − 10)/(30 − 20) using table points", "= a = +0.5 m/s²", "Uniform acceleration for 30 s"], write="Rise slope = +0.5 m/s²"),
    N("Use the exemplar's own slope computation.", "Which two points did we use?", "The formula."))
add(S(5, "Slope of the Flat and the Fall", ["Flat: slope 0 → a = 0, constant velocity 15 m/s", "Fall: (0 − 15)/(80 − 50) → a = −0.5 m/s²", "Velocity decreasing at a steady rate"], write="Flat a = 0 · Fall a = −0.5 m/s²"),
    N("Compute both remaining slopes.", "Fall — is the object 'slowing down'? Careful: say what about velocity?", "The fall line."))
add(S(5, "Area Under the Line = Distance", ["Area counts the distance travelled", "Rise triangle+rectangle pieces, flat rectangle, fall triangle", "= Total area = 900 m for the Activity graph"], img=g_vtarea, write="v–t area = distance (900 m here)"),
    N("Shade the area on the rendered graph; add the pieces.", "What are the area's units? (m/s × s = m)", "The shaded area."))
add(S(5, "Slope vs Area — Do Not Swap", ["Question asks 'how fast is velocity changing?' → SLOPE", "Question asks 'how far did it go?' → AREA", "Matched distractors in the test punish the swap"], write="Change → slope · Distance → area"),
    N("Name the third graph confusion.", "Distance from a v–t graph — slope or area?", "The swap line."))
add(S(5, "A Graph That Cannot Be a Path", ["A v–t line can dip BELOW the time axis", "Negative velocity = moving in the opposite direction", "Not 'going downhill' — graphs are not pictures"]),
    N("Use the below-zero case against graph-as-picture.", "Below the axis means what?", "The direction line."))
add(S(5, "Check · Slope Reading", ["v–t line from (0, 0) to (5 s, 10 m/s)", "Slope = 10/5 = 2 m/s²", "This exact reading returns in Week 5's formative (MC Q4, key verified)"]),
    N("Quick check; foreshadow Week 5.", "—", "The 2 m/s² answer."))
add(S(5, "Check · Area Reading", ["v–t rectangle: v = 6 m/s for 4 s", "Area = 6 × 4 = 24 m travelled", "Height trap version (24 read as velocity) is wrong — it is a distance"]),
    N("Pair the area check with its trap.", "24 what — m/s or m?", "The units."))
add(S(5, "Week 4 Recap", ["Definition → formula → uniform/non-uniform → two graphs", "Three readings: d–t slope = velocity · v–t slope = acceleration · v–t area = distance", "Week 5: interpret multi-segment graphs, then circular motion"], write="Three readings — memorize all three"),
    N("Recap the week chain.", "Say the three readings from memory.", "The readings line."))
add(S(5, "Exit Check · Session 5", ["One slope reading + one area reading", "Score 0–2 — slope with unit m/s², area as a distance in m"]),
    N("Collect; this feeds Week 5 Session 1 directly.", "—", "The scoring line."))
add(S(0, "References", ["DepEd Q4 BOW targets 1–10 · Lesson Exemplars 1–2 of 8 (Besmonte/Logronio, SY 2025-2026)", "Approved corrections: grade8-science-weeks4-5-motion-graphs-corrections.md (2026-12-01)", "PhET Moving Man · Physics Classroom p–t / v–t pages · Hewitt, Conceptual Physics", "Videos checked first (exemplars' own): Infinity Learn vxFYfumAAlY; Professor Dave Explains SZj6DuB0vvo (Week 5)", "DepEd YouTube check: no official DepEd TV Grade 8 acceleration lesson found — exemplars' videos used (roadmap)"], tag="WEEK 4"),
    N("Close on sources; the YouTube check is recorded here per the standing rule.", "—", "The references."))

if __name__ == "__main__":
    n = build_deck(SLIDES, os.path.join(PKG, "lesson-ppt-weekly.pptx"), "WEEK 4")
    print("slides:", n)
    print(audit_deck(os.path.join(PKG, "lesson-ppt-weekly.pptx")))
    build_ilaw_docx(os.path.join(PKG, "ilaw-plan.docx"), HEADER, SESSIONS, ROWS,
                    "Appendix · Case cards and data tables", CARDS, TABLES, TEACHER_KEY)
    print("docx built")
