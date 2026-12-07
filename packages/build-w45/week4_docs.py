#!/usr/bin/env python3
"""Week 4 markdown documents: ilaw-plan.md, quiz.md, summative-test.md, student-notes.md (+docx)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import week4_content as W
from common_lib import build_notes_docx

PKG = W.PKG

def ilaw_md():
    L = ["# ILAW Lesson Plan", ""]
    L.append("|  |  |"); L.append("|---|---|")
    for k, v in W.HEADER: L.append(f"| {k} | {v} |")
    L.append("")
    hdr = "| FRAMEWORK COMPONENTS | " + " | ".join(W.SESSIONS) + " |"
    L.append(hdr); L.append("|" + "---|" * 6)
    for row in W.ROWS:
        if row[0] == "section":
            L.append(f"| **{row[1]}** | *{row[2]}* |  |  |  |  |")
        elif row[0] == "merged":
            L.append(f"| {row[1]} | {row[2]} |  |  |  |  |")
        else:
            L.append(f"| {row[1]} | " + " | ".join(row[2]) + " |")
    L.append("")
    L.append("*Note: in this markdown version, each section's introductory paragraph and the Diagnosis statement sit in the Session 1 column of their rows; in the Word version (`ilaw-plan.docx`) those rows are merged full width, as in the teacher's template.*")
    L.append("")
    L.append("## Appendix · Case cards and data tables")
    for title, body in W.CARDS:
        L.append(f"\n### {title}\n"); L.append(body)
    L.append(f"\n**{W.TEACHER_KEY}**")
    L.append("\nPrepared by ______ Date ______ Checked by ______ Date ______")
    return "\n".join(L) + "\n"

QUIZ = """# WEEK 4 FORMATIVE QUIZ — Science 8, Term 3: Acceleration and Motion Graphs I

## FORMATIVE — not for grading
*Formative assessment is used to check learning and adjust teaching. Results are **not** used for grade computation (DO 015, s. 2026, para. 15).*
**Coverage:** Week 4 — acceleration defined and computed (targets 1–3), uniform vs non-uniform, position/displacement–time and velocity–time graphs (targets 8–9).
**Distribution (office 60-30-10 rule):** 6 LOTS · 3 MOTS · 1 HOTS.
**Teaching decision this quiz informs:** *Which link of the week chain (definition → computation → uniform/non-uniform → graphs) is secure enough to build Week 5's graph interpretation and circular motion on, and which needs a reteach first?*
**AI-use category for learners:** Prohibited during the quiz itself.

---

**Directions:** Choose the best answer for Items 1–9. Item 10 is a short written response.

**1. (LOTS · Remembering · Target 1 · Decision: is the definition secure?)** Acceleration is best defined as —
A. The rate of change of distance
B. The rate of change of velocity
C. How fast an object is moving
D. The force divided by the time

**2. (LOTS · Remembering · Target 1 · Decision: is the unit attached to the concept?)** The SI unit of acceleration is —
A. m/s
B. m/s²
C. km/h
D. m·s

**3. (LOTS · Understanding · Target 1 · Decision: is the direction-change case secure?)** Which object is accelerating?
A. A car cruising straight at a constant 60 km/h
B. A bicycle going straight at a constant speed
C. A truck turning east at a constant speed
D. A parked jeepney

**4. (LOTS · Understanding · Target 1 · Decision: is 'uniform' understood as equal changes?)** Uniform acceleration means —
A. Velocity is constant
B. Velocity changes by the same amount in equal intervals of time
C. The object moves very fast
D. Acceleration changes every second

**5. (LOTS · Remembering · Target 8 · Decision: is the first graph reading secure?)** The slope of a position/displacement–time graph gives the object's —
A. Acceleration
B. Distance travelled
C. Velocity
D. Mass

**6. (LOTS · Understanding · Target 9 · Decision: is the flat v–t line read correctly?)** A horizontal line on a velocity–time graph means the object —
A. Is at rest
B. Moves at constant velocity, with zero acceleration
C. Is speeding up steadily
D. Has stopped being measured

**7. (MOTS · Applying · Exemplar L1 · Decision: can learners run a = Δv/Δt?)** A jeepney changes velocity from 17 m/s to 23 m/s in 5 s. Its acceleration is —
A. 8 m/s²
B. 6 m/s²
C. 1.2 m/s²
D. 0.83 m/s²

**8. (MOTS · Applying · Target 8 · Decision: height trap — slope or y/x?)** A position–time graph line runs from (0 s, 10 m) to (5 s, 40 m). The object's velocity is —
A. 8 m/s
B. 10 m/s
C. 30 m/s
D. 6 m/s

**9. (MOTS · Applying · Target 9 · Decision: area reading secure?)** A velocity–time graph is a rectangle at v = 6 m/s from t = 0 to t = 4 s. The distance travelled is —
A. 6 m
B. 24 m
C. 1.5 m
D. 24 m/s

**10. (HOTS · Evaluating · Target 1 · Decision: can learners evaluate the 'fast = accelerating' claim?)** A classmate says: *"That car on the highway is doing 100 km/h, so it has a big acceleration."* In 2–3 sentences, evaluate this claim using the definition of acceleration.
*(Scoring guide below.)*

---

## ANSWER KEY (verified)

| Item | Answer | Why |
|---|---|---|
| 1 | **B** | Acceleration = rate of change of velocity (speed + direction) |
| 2 | **B** | (m/s) per second = m/s² |
| 3 | **C** | Direction changes at constant speed → velocity changes (exemplar item, verified) |
| 4 | **B** | Equal Δv in equal times; velocity itself is NOT constant |
| 5 | **C** | d–t slope = Δd/Δt = velocity |
| 6 | **B** | Flat v–t = constant velocity, a = 0 (at rest would be a line ON the time axis at v = 0 on a d–t graph; on v–t a flat line above zero is motion) |
| 7 | **C** | a = (23 − 17)/5 = 6/5 = 1.2 m/s². A is the height-style trap (17 + 23)/5 = 8; B is Δv alone; D inverts the division |
| 8 | **D** | Slope = Δd/Δt = (40 − 10)/5 = 6 m/s. A is the height trap y/x = 40/5 = 8; B is the starting height; C is Δd alone |
| 9 | **B** | Area = 6 × 4 = 24 m. D keeps the area's number but the wrong quantity/unit (slope-area confusion) |
| 10 | See scoring guide | — |

**Item 10 scoring guide (2–1–0):**
- **2 points:** Rejects the claim with the definition — acceleration is change of velocity, not speed size; a car cruising steadily at 100 km/h on a straight road has zero acceleration; acceleration would appear only if its speed or direction changed.
- **1 point:** Rejects the claim but the reason is vague ("fast is different") without the change-of-velocity definition.
- **0 points:** Agrees with the claim, or gives no reason from the lesson.

---

## ITEM → OBJECTIVE MAP AND LEVEL RECOUNT

| Objective | Items |
|---|---|
| Target 1 — define acceleration; A/NA | 1, 2, 3, 10 |
| Target 1/Exemplar L1 — uniform acceleration | 4 |
| Target 8 — position/displacement–time graphs | 5, 8 |
| Target 9 — velocity–time graphs | 6, 9 |
| Computation (a = Δv/Δt) | 7 |
| **Level totals (recounted)** | **LOTS: 1, 2, 3, 4, 5, 6 (6) · MOTS: 7, 8, 9 (3) · HOTS: 10 (1) = 10 items, 60-30-10 ✓** |

---

## FEEDBACK MOVES

| Item | If learners miss it, it likely means… | Teacher's next move |
|---|---|---|
| 1 | 'Accelerate = speed up' everyday meaning still rules | Re-teach with the three-ways chart before Week 5 |
| 2 | Formula used without its unit | Unit strip drill: (m/s)/s = m/s² |
| 3 | Direction change not yet seen as velocity change | Redo the truck/bicycle contrast with arrows |
| 4 | 'Uniform' confused with 'constant velocity' | Athlete table: equal steps, changing velocity |
| 5 | Graph readings swapped | Three-readings poster drill |
| 6 | Flat v–t read as 'at rest' (d–t habit) | Contrast flat d–t (rest) vs flat v–t (constant velocity) side by side |
| 7 | Δv or division errors; A-choosers added the velocities | Frame drill: Δv first, then divide by t |
| 8 | Height trap (y/x) — the designed catch | Non-origin reteach example before Week 5 Session 1 |
| 9 | Slope/area swap | Area shading exercise on the Activity graph |
| 10 | Claim accepted because the number is big | Model a 2-point answer; the claim returns in Week 5 |
"""

SUMMATIVE = """# WEEK 4 SUMMATIVE TEST — Science 8, Term 3: Acceleration and Motion Graphs I

## SUMMATIVE — for grading
**Coverage:** Week 4 — BOW targets 1–5, 8, 9 as taught this week (Week 5 completes targets 6, 7, 10 and has its own summative).
**Design (Sukat playbook — TOS is a contract, built before the items):** JHS summative = **25 items**, office 60-30-10 rule → **15 LOTS / 7 MOTS / 3 HOTS**. Every item is logged to one TOS cell below; the split was recounted after the final edit.
**Item formats:** Items 1–24 multiple choice (1 point each); Item 25 constructed response (scored 0–3). Total = 27 points.
**AI-use category for learners:** Prohibited during the test.
**Fact base:** all values hand-verified against the roadmap's checked exemplar answers (jeepney 1.2 m/s²; LRT vf = 25 m/s; athlete a = 1.5 m/s²; Tables d = 5t² / d = 2t²; Activity v–t slopes ±0.5 m/s²). Design rules applied: every graph item carries a height-trap (y/x) distractor; Item 20's line does NOT pass through the origin; axes are named with units in every graph stem; slope and area readings are both tested. F = ma is not computed anywhere in this paper (BOW target 3 is qualitative).

---

## TABLE OF SPECIFICATIONS (TOS)

| Competency (Week 4) | LOTS (60%) | MOTS (30%) | HOTS (10%) | Items |
|---|---|---|---|---|
| C1 · Acceleration defined; A/NA judgments (Targets 1, 4, 5) | 1, 2, 3 (3) | 16 (1) | — (0) | 4 |
| C2 · Computing a = Δv/Δt and rearrangements (Exemplar L1 Obj 3) | 4, 5 (2) | 17, 18 (2) | 23 (1) | 5 |
| C3 · Uniform vs non-uniform; force–mass–acceleration qualitative (Targets 2, 3) | 6, 7, 8 (3) | 19 (1) | 24 (1) | 5 |
| C4 · Position/displacement–time graphs (Target 8) | 9, 10, 11, 12 (4) | 20, 21 (2) | — (0) | 6 |
| C5 · Velocity–time graphs (Target 9) | 13, 14, 15 (3) | 22 (1) | 25 (1) | 5 |
| **Totals** | **15** | **7** | **3** | **25** |

---

## TEST ITEMS

**Directions:** Choose the best answer for Items 1–24. Item 25 is a written task. In graph items, the horizontal axis is time t (s) and the vertical axis is as named, with units.

### LOTS — Remembering / Understanding (Items 1–15)

**1. (C1 · Remembering)** Acceleration is the rate of change of —
A. Distance
B. Speed only
C. Velocity
D. Force

**2. (C1 · Understanding)** Which motion is NOT accelerating?
A. A jeepney pulling away from a stop
B. A car cruising on a straight highway at a constant speed
C. A tricycle braking to a stop
D. A jeepney turning a corner at a steady speed

**3. (C1 · Remembering)** The SI unit of acceleration is —
A. m/s
B. m
C. m/s²
D. s/m

**4. (C2 · Remembering)** The formula for acceleration is —
A. a = Δv × Δt
B. a = Δv / Δt
C. a = Δt / Δv
D. a = vf + vi

**5. (C2 · Understanding)** In a = Δv/Δt, the symbol Δv means —
A. The final velocity only
B. The change in velocity, vf − vi
C. The average of the two velocities
D. The distance travelled

**6. (C3 · Understanding)** Uniform acceleration is shown when —
A. Velocity changes by equal amounts in equal intervals of time
B. Velocity stays the same every second
C. The object moves at a very high speed
D. Acceleration changes by equal amounts each second

**7. (C3 · Understanding)** The same push is applied to an empty cart and to the same cart loaded with sacks of rice. The loaded cart accelerates less because —
A. Its velocity is bigger
B. Its mass is bigger, and for the same force a bigger mass accelerates less
C. Friction disappears when a cart is loaded
D. Its direction keeps changing

**8. (C3 · Remembering)** For the same object, a bigger net force produces —
A. A smaller acceleration
B. No acceleration
C. A bigger acceleration
D. A constant velocity

**9. (C4 · Remembering)** The slope of a position/displacement–time graph (d in m, t in s) gives —
A. Acceleration in m/s²
B. Velocity in m/s
C. Distance in m
D. Time in s

**10. (C4 · Understanding)** A horizontal line on a position/displacement–time graph means the object —
A. Moves at constant velocity
B. Is accelerating
C. Is at rest
D. Is moving backward

**11. (C4 · Understanding)** A position–time graph that curves and gets steeper and steeper shows an object that is —
A. At rest
B. Moving at constant velocity
C. Accelerating
D. Moving backward at constant velocity

**12. (C4 · Understanding)** A straight sloped line on a position/displacement–time graph shows —
A. Uniform acceleration
B. Constant velocity
C. An object at rest
D. Velocity decreasing

**13. (C5 · Remembering)** The slope of a velocity–time graph (v in m/s, t in s) gives —
A. Velocity in m/s
B. Distance in m
C. Acceleration in m/s²
D. Position in m

**14. (C5 · Understanding)** A horizontal line above zero on a velocity–time graph means —
A. The object is at rest
B. Constant velocity and zero acceleration
C. Uniform acceleration
D. The object's velocity is decreasing

**15. (C5 · Remembering)** The area under a velocity–time graph gives the —
A. Acceleration
B. Final velocity
C. Distance travelled
D. Time taken

### MOTS — Applying / Analyzing (Items 16–22)

**16. (C1 · Applying)** A habal-habal rounds a bend at a steady 30 km/h. Is it accelerating?
A. No, because its speed does not change
B. Yes, because its direction changes, so its velocity changes
C. No, because 30 km/h is slow
D. Yes, because all moving objects accelerate

**17. (C2 · Applying)** A jeepney's velocity changes from 17 m/s to 23 m/s in 5 s. Its acceleration is —
A. 8 m/s²
B. 6 m/s²
C. 0.83 m/s²
D. 1.2 m/s²

**18. (C2 · Applying)** An LRT train starts from rest and accelerates at 1.25 m/s² for 20 s. Its final velocity is —
A. 0.0625 m/s
B. 25 m/s
C. 20 m/s
D. 45 m/s

**19. (C3 · Analyzing)** A moving object's velocities at each second are 0, 2, 5, 9 m/s. Its acceleration is non-uniform because —
A. Its velocity is increasing
B. Its velocity changes by +2, +3, +4 m/s — different amounts in equal times
C. It starts from zero
D. Its final velocity is the biggest

**20. (C4 · Applying)** A position–time graph line runs from (0 s, 10 m) to (5 s, 40 m). The velocity is —
A. 8 m/s
B. 6 m/s
C. 10 m/s
D. 30 m/s

**21. (C4 · Analyzing)** On the curved position–time graph of a car (d = 5t²), the average velocity between t = 2 s (d = 20 m) and t = 4 s (d = 80 m) is —
A. 20 m/s
B. 80 m/s
C. 30 m/s
D. 25 m/s

**22. (C5 · Applying)** A velocity–time graph falls in a straight line from (50 s, 15 m/s) to (80 s, 0 m/s). The acceleration is —
A. 0.5 m/s²
B. −15 m/s²
C. −0.19 m/s²
D. −0.5 m/s²

### HOTS — Evaluating / Creating (Items 23–25)

**23. (C2 · Evaluating)** A learner claims: *"If the same velocity change takes twice as long, the acceleration is twice as big."* The best evaluation is —
A. Correct — more time always means more acceleration
B. Incorrect — a = Δv/Δt, so doubling the time for the same Δv halves the acceleration
C. Correct — time and acceleration are directly proportional
D. Incorrect — acceleration does not depend on time at all

**24. (C3 · Evaluating)** A learner claims: *"A skydiver accelerates uniformly from the jump until landing."* The best evaluation is —
A. Correct — falling is always uniform acceleration
B. Incorrect — the acceleration is uniform only in the first instants; as air resistance builds, the acceleration decreases toward zero at terminal velocity
C. Correct — air resistance makes acceleration bigger
D. Incorrect — a skydiver never accelerates

**25. (C5 · Creating)** *Written task.* A velocity–time graph rises in a straight line from (0 s, 0 m/s) to (4 s, 12 m/s), then stays flat at 12 m/s until t = 10 s. (a) Compute the acceleration during the rise. (b) Compute the total distance travelled in the 10 s, using the area under the graph. (c) In one sentence, describe the motion in words.
*(Scoring guide below.)*

---

## ANSWER KEY (verified)

| Item | Key | Item | Key | Item | Key |
|---|---|---|---|---|---|
| 1 | **C** | 10 | **C** | 19 | **B** |
| 2 | **B** | 11 | **C** | 20 | **B** |
| 3 | **C** | 12 | **B** | 21 | **C** |
| 4 | **B** | 13 | **C** | 22 | **D** |
| 5 | **B** | 14 | **B** | 23 | **B** |
| 6 | **A** | 15 | **C** | 24 | **B** |
| 7 | **B** | 16 | **B** | 25 | See guide |
| 8 | **C** | 17 | **D** |  |  |
| 9 | **B** | 18 | **B** |  |  |

**Key verification notes:** Item 17 — (23 − 17)/5 = 1.2 ✓ (exemplar value). Item 18 — vf = 1.25 × 20 = 25 ✓. Item 20 — (40 − 10)/5 = 6; the y/x height trap is 40/5 = 8 (option A) ✓. Item 21 — (80 − 20)/(4 − 2) = 30; height trap 80/4 = 20 (option A) ✓. Item 22 — (0 − 15)/(80 − 50) = −0.5; height-style trap 15/80 ≈ 0.19 (option C) ✓. Item 25 — rise slope = 12/4 = 3 m/s²; area = ½(4)(12) + (6)(12) = 24 + 72 = 96 m ✓.

**Item 25 scoring guide (3–2–1–0):**
- **3 points:** a = 3 m/s² for the rise; distance = 96 m from the area (triangle 24 m + rectangle 72 m); description states uniform acceleration for 4 s then constant velocity.
- **2 points:** Two of the three parts fully correct, or the area method is right with one arithmetic slip.
- **1 point:** Only the slope or only a partial area attempted correctly.
- **0 points:** Blank, or slope and area swapped throughout (acceleration given as a distance, etc.).

---

## DISTRACTOR RATIONALE

| Item | Wrong options and the misconception each catches |
|---|---|
| 1 | A — distance/time is speed. B — speed-only definition (the everyday meaning). D — force/time is not in this unit. |
| 2 | A, C, D all change velocity — catches learners who think only speeding up counts (C: braking; D: turning). |
| 3 | A — velocity's unit. B — position's unit. D — inverted time ratio. |
| 4 | A — multiplies instead of dividing. C — inverted ratio. D — adds velocities (Δ confusion). |
| 5 | A — final value only. C — the average trap (would give the jeepney item's 8-style error family). D — confuses Δv with d. |
| 6 | B — constant velocity is ZERO acceleration, the classic swap. C — speed size. D — describes non-uniform/change of a itself. |
| 7 | A — invents a velocity reason. C — reverses friction's role. D — direction is not changing on the straight load run. |
| 8 | A — inverts the force relation. B/D — force present but no effect claimed. |
| 9 | A — the v–t slope meaning pasted onto d–t (graph-type confusion). C — height reading. D — the x-axis quantity. |
| 10 | A — flat v–t meaning pasted onto d–t. B/D — any-line-means-accelerating / direction guessing. |
| 11 | A/B/D — shape readings that ignore steepening; B is constant-velocity straight-line confusion. |
| 12 | A — the same straight line on a v–t graph WOULD be uniform acceleration (graph-type confusion, the designed catch). C — horizontal line. D — curve direction guessing. |
| 13 | A — height reading. B — the AREA meaning (slope/area swap). D — position is the other graph. |
| 14 | A — flat d–t meaning pasted onto v–t (the pair to Item 10). C/D — slope readings applied to a flat line. |
| 15 | A/B — slope and height readings (the swap family). D — the x-axis quantity. |
| 16 | A — 'same speed = no acceleration' (the target misconception). C — speed size. D — overgeneralization. |
| 17 | A (8) — adds the velocities then divides, the (vf + vi)/t error. B (6) — Δv alone, time ignored. C (0.83) — inverted division 5/6. |
| 18 | A — divides a by t. C — time alone. D — adds a·t and t (25 + 20). |
| 19 | A — 'increasing = non-uniform' without the interval test. C/D — start/end values instead of changes. |
| 20 | A (8) — **height trap y/x = 40/5**. C (10) — starting height read as velocity. D (30) — Δd alone, time ignored. |
| 21 | A (20) — **height trap y/x = 80/4**. B (80) — height alone. D (25) — total distance over total time 125/5 from the wrong points. |
| 22 | A — sign dropped. B — Δv alone with sign. C (−0.19) — **height-style trap 15/80**. |
| 23 | A/C — direct-proportion guessing. D — denies the time dependence the formula shows. |
| 24 | A — the exemplar key's own oversimplification, taught against in Session 3. C — reverses air resistance's effect. D — denies the initial acceleration. |
| 25 | Constructed response — the 0-point descriptor names the target error (slope/area swap). |

---

## RECOUNT (Sukat playbook)

- **LOTS (15):** 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 ✓
- **MOTS (7):** 16, 17, 18, 19, 20, 21, 22 ✓
- **HOTS (3):** 23, 24, 25 ✓
- **Total: 25 items = 15 / 7 / 3**, the standing JHS summative realization of 60-30-10. ✓
- **TOS logging check:** every item 1–25 appears in exactly one TOS cell; row totals (4/5/5/6/5) and column totals (15/7/3) match the TOS table. ✓
- **Key check:** all MC keys re-derived by hand (see verification notes); every graph item carries its height-trap distractor; Item 20's line does not pass through the origin. ✓
"""

NOTES_MD = """# GUIDED NOTES — Acceleration and Your First Motion Graphs

**Science 8 · Term 3 · Week 4** &nbsp;&nbsp; Name: ___________________________ &nbsp;&nbsp; Section: ____________ &nbsp;&nbsp; Date: __________

*Follow the slides. Fill in the blanks. Write only what your teacher asks you to write.*

## 1 · What is acceleration?

Acceleration is the rate of change of ____________________. Its unit is __________.

Velocity = ____________________ + ____________________. So velocity changes when either one changes.

## 2 · Three ways to accelerate

1. Speed ____________________ (jeepney pulling away)
2. Velocity ____________________ (tricycle braking — we say "velocity decreasing")
3. ____________________ changes (jeepney turning a corner at steady speed)

A truck turning at constant speed ______ accelerating. A car cruising straight at constant speed is ______ accelerating.

## 3 · Computing acceleration

a = Δv / Δt = ( ______ − ______ ) / t

Jeepney: 17 m/s → 23 m/s in 5 s. Δv = ______ m/s. a = ______ m/s².

Convert first: km/h ÷ ______ = m/s. So 36 km/h = ______ m/s.

Rearrangements: vf = ______ + vi · t = Δv / ______

## 4 · Uniform or non-uniform?

Uniform acceleration = velocity changes by the ____________ amount in equal times.

Athlete: + ______ m/s every second → uniform, a = ______ m/s².

Skydiver: uniform only in the ____________ ____________; air resistance makes it non-uniform later.

Force and mass (words only — we do NOT compute F = ma here): bigger force → ____________ acceleration. Bigger mass (same force) → ____________ acceleration.

## 5 · Position/displacement–time graphs

Slope = Δd/Δt = ____________________. Horizontal line = ____________. Curve getting steeper = ____________.

⚠ Height trap: slope is Δy/Δx between two points — never ______/______ from the origin.

Line from (0 s, 10 m) to (5 s, 40 m): slope = (40 − ______) / 5 = ______ m/s. (Not 8!)

## 6 · Velocity–time graphs

Slope = ____________________. Area under the line = ____________________.

Flat line = constant velocity, a = ______. Activity graph slopes: rise ______, flat ______, fall ______ m/s². Its area (distance) = ______ m.

## EXIT QUESTIONS

1. A bicycle brakes from 6 m/s to a stop in 3 s. Compute its acceleration. ______________

2. On a v–t graph, how do you get (a) acceleration? (b) distance? ____________________________

3. Why is a jeepney turning a corner at steady speed accelerating? ____________________________

---

## TEACHER KEY — remove this page before printing for students

- **1 ·** velocity · m/s² · speed · direction
- **2 ·** increases · decreases · direction · is · not
- **3 ·** (vf − vi) · 6 · 1.2 · 3.6 · 10 · at · a
- **4 ·** same · 1.5 · 1.5 · first instants · bigger · smaller
- **5 ·** velocity · at rest · accelerating · y/x · 10 · 6
- **6 ·** acceleration · distance travelled · 0 · +0.5 · 0 · −0.5 · 900
- **Exit 1 ·** a = (0 − 6)/3 = −2 m/s²
- **Exit 2 ·** (a) slope of the line (b) area under the line
- **Exit 3 ·** Its direction changes, so its velocity changes, even though its speed is steady.
"""

def main():
    open(os.path.join(PKG, "ilaw-plan.md"), "w").write(ilaw_md())
    open(os.path.join(PKG, "quiz.md"), "w").write(QUIZ)
    open(os.path.join(PKG, "summative-test.md"), "w").write(SUMMATIVE)
    open(os.path.join(PKG, "student-notes.md"), "w").write(NOTES_MD)
    lines = [l for l in NOTES_MD.split("\n")]
    build_notes_docx(os.path.join(PKG, "student-notes.docx"),
                     "Guided Notes — Acceleration and Your First Motion Graphs (Science 8, Term 3, Week 4)", lines)
    print("week4 docs written")

if __name__ == "__main__":
    main()
