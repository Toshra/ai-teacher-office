#!/usr/bin/env python3
"""Week 5 markdown documents."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import week5_content as W
from common_lib import build_notes_docx

PKG = W.PKG

def ilaw_md():
    L = ["# ILAW Lesson Plan", ""]
    L.append("|  |  |"); L.append("|---|---|")
    for k, v in W.HEADER: L.append(f"| {k} | {v} |")
    L.append("")
    L.append("| FRAMEWORK COMPONENTS | " + " | ".join(W.SESSIONS) + " |")
    L.append("|" + "---|" * 6)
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

QUIZ = """# WEEK 5 FORMATIVE QUIZ — Science 8, Term 3: Interpreting Motion Graphs and Uniform Circular Motion

## FORMATIVE — not for grading
*Formative assessment is used to check learning and adjust teaching. Results are **not** used for grade computation (DO 015, s. 2026, para. 15).*
**Coverage:** Week 5 — multi-segment v–t interpretation (target 10), the corrected Lesson 2 formative data (targets 8–9), uniform circular motion and centripetal computation (targets 6–7).
**Distribution (office 60-30-10 rule):** 6 LOTS · 3 MOTS · 1 HOTS.
**Teaching decision this quiz informs:** *Are graph interpretation and the UCM ideas secure enough to close the Weeks 4–5 unit, or does the sign-of-acceleration / centrifugal misconception need a reteach before Week 6?*
**Corrections applied (approved 2026-12-01):** the corrected Part II tables (one car, a = 0.5 m/s²); Deal-or-No-Deal item 4 key = No Deal; the printed MC Q3 is NOT reproduced (it has no correct option) — its content is assessed in class as an open sketch, not in this quiz. Lesson 3 corrected keys used: 3.2 N and 133.33 N.
**AI-use category for learners:** Prohibited during the quiz itself.

---

**Directions:** Choose the best answer for Items 1–9. Item 10 is a short written response. In graph items, the horizontal axis is time t (s) and the vertical axis is velocity v (m/s) unless stated.

**1. (LOTS · Understanding · Target 10 · Decision: segment reading secure?)** On the class v–t figure A(0,0) → B(2,4) → C(4,12) → D(6,12) → E(7,0), the segment with acceleration zero is —
A. AB
B. BC
C. CD
D. DE

**2. (LOTS · Remembering · Target 6 · Decision: UCM definition secure?)** Uniform circular motion is motion —
A. In a circle with speed changing steadily
B. In a circle at constant speed, with direction changing continuously
C. In a straight line at constant speed
D. In a circle with velocity constant

**3. (LOTS · Remembering · Target 6 · Decision: tangent idea secure?)** In uniform circular motion, the velocity at any point is directed —
A. Toward the center
B. Away from the center
C. Along the tangent to the circle
D. Along the radius outward

**4. (LOTS · Remembering · Target 6 · Decision: a_c direction secure?)** Centripetal acceleration points —
A. Along the tangent
B. Toward the center of the circle
C. Away from the center
D. Opposite the velocity

**5. (LOTS · Remembering · Targets 8–9 · Decision: corrected table learned, not the printed one?)** In the CORRECTED formative tables (one car, t = 0, 2, 4, 6, 8, 10 s), the velocity at t = 8 s is —
A. 20 m/s
B. 25 m/s
C. 5 m/s
D. 4 m/s

**6. (LOTS · Understanding · Target 7 · Decision: centrifugal myth rejected?)** Which statement about centrifugal force is correct?
A. It is a real outward force that balances centripetal force
B. It is a perceived (pseudo) force felt in a rotating frame, not a real force
C. It is what makes released objects fly outward
D. It is stronger than centripetal force at high speed

**7. (MOTS · Applying · Target 10 · Decision: steep segment slope, with sign?)** Segment DE of the class figure runs from (6 s, 12 m/s) to (7 s, 0 m/s). Its acceleration is —
A. 12 m/s²
B. −1.7 m/s²
C. −12 m/s²
D. 0 m/s²

**8. (MOTS · Applying · Lesson 3 · Decision: corrected key used, formula squared?)** A 50-kg rider moves at v = 8 m/s on a circular path of radius 24 m. The centripetal force is —
A. 1,875 N
B. 13.33 N
C. 1,333 N
D. 133.33 N

**9. (MOTS · Applying · Target 6 · Decision: period-to-speed computation secure?)** A point on a circle of radius 2 m completes one revolution in 4 s. Its speed is —
A. 12.57 m/s
B. 6.28 m/s
C. 3.14 m/s
D. 1.57 m/s

**10. (HOTS · Evaluating · Target 10 · Decision: can learners defeat the item-4 claim in writing?)** A classmate insists: *"If an object is speeding up, its acceleration must be positive — Deal!"* In 2–3 sentences, evaluate this claim. Use a counterexample from the Moving Man experiments.
*(Scoring guide below.)*

---

## ANSWER KEY (verified)

| Item | Answer | Why |
|---|---|---|
| 1 | **C** | CD is horizontal at 12 m/s → slope 0 |
| 2 | **B** | Constant speed, direction (and so velocity) changing |
| 3 | **C** | Velocity is tangent; a released object follows the tangent |
| 4 | **B** | a_c is center-seeking by definition |
| 5 | **D** | Corrected v = 0.5t → at 8 s, 4 m/s. A/B are values from the PRINTED (mismatched) table — the designed catch |
| 6 | **B** | Exemplar's table: centrifugal is a pseudo-force in the rotating frame |
| 7 | **C** | (0 − 12)/(7 − 6) = −12 m/s². A drops the sign; B is the height-style 12/7; D misreads the segment as flat |
| 8 | **D** | F_c = 50 × 64/24 = 133.33 N. A is the PRINTED wrong key (it used v = 30); B drops a factor of 10; C multiplies wrongly |
| 9 | **C** | v = 2πr/T = 2π(2)/4 = π ≈ 3.14 m/s. A is the circumference alone; B forgets the period division by 2 (2πr/2); D halves again |
| 10 | See scoring guide | — |

**Item 10 scoring guide (2–1–0):**
- **2 points:** Rejects the claim (No Deal) with the direction reason and a valid counterexample — e.g., Moving Man Experiment 4: the man speeds up in the negative direction with a = −2 m/s², so speeding up can have negative acceleration; the sign follows the direction of velocity change.
- **1 point:** Rejects the claim with a counterexample but no direction reason, or the reason without an example.
- **0 points:** Agrees with the claim (Deal), or gives no lesson-based reason.

---

## ITEM → OBJECTIVE MAP AND LEVEL RECOUNT

| Objective | Items |
|---|---|
| Target 10 — interpret v–t graphs | 1, 7, 10 |
| Target 6 — UCM, period, tangent, a_c | 2, 3, 4, 9 |
| Targets 8–9 — corrected graph data | 5 |
| Target 7 / Lesson 3 — centripetal vs centrifugal; F_c | 6, 8 |
| **Level totals (recounted)** | **LOTS: 1, 2, 3, 4, 5, 6 (6) · MOTS: 7, 8, 9 (3) · HOTS: 10 (1) = 10 items, 60-30-10 ✓** |

---

## FEEDBACK MOVES

| Item | If learners miss it, it likely means… | Teacher's next move |
|---|---|---|
| 1 | Segments not yet read independently | Re-read the figure aloud, one segment at a time |
| 2 | 'Constant speed' heard as 'constant velocity' | Fan-tip vote revisited with the velocity-direction arrows |
| 3 | Radius/center direction pasted onto velocity | Repeat the release prediction demo |
| 4 | a_c confused with v's direction | Draw both arrows on one circle diagram |
| 5 | The printed LAS table was memorized | Hand out Card D; redo both plots for the one corrected car |
| 6 | Centrifugal treated as real | Jeepney-lean explanation + release demo logic |
| 7 | Sign dropped or height used | Two-point slope frame on DE with the sign narrated |
| 8 | Printed key (1,875 N) trusted, or v not squared | Show the key's error (v = 30 copied) and recompute publicly |
| 9 | Circumference answered instead of speed | v = distance of one turn ÷ period, in words first |
| 10 | Claim accepted as printed in the old key | Teach the corrected key's reason again before Week 6 |
"""

SUMMATIVE = """# WEEK 5 SUMMATIVE TEST — Science 8, Term 3: Interpreting Motion Graphs and Uniform Circular Motion

## SUMMATIVE — for grading
**Coverage:** Week 5 — BOW targets 6, 7, 10, with targets 8–9 consolidated through the corrected Lesson 2 formative data. Together with the Week 4 summative, this completes the assessment of Q4 BOW targets 1–10.
**Design (Sukat playbook — TOS is a contract, built before the items):** JHS summative = **25 items**, office 60-30-10 rule → **15 LOTS / 7 MOTS / 3 HOTS**. Every item is logged to one TOS cell below; the split was recounted after the final edit.
**Item formats:** Items 1–24 multiple choice (1 point each); Item 25 constructed response (scored 0–3). Total = 27 points.
**AI-use category for learners:** Prohibited during the test.
**Corrections applied (binding):** corrected Part II tables (v = 0, 1, 2, 3, 4, 5 m/s for the d = 0, 1, 4, 9, 16, 25 m car, a = 0.5 m/s²); Deal-or-No-Deal item 4 key = No Deal; the printed MC Q3 is not reproduced anywhere in this paper (no correct option as printed) — its skill is assessed in the Session 2 open sketch, which is formative. Lesson 3 corrected keys: Activity 3.5 #2 = 3.2 N; Activity 3.6 #2 (v = 8 m/s) = 133.33 N. Wording: 'velocity decreasing', never bare 'slowing down' when direction is unstated; position/displacement–time, not 'distance-time'; centripetal acceleration = constant magnitude, changing direction.
**Design rules applied:** every graph item carries a height-trap (y/x) distractor; Item 18's line does NOT pass through the origin; axes are named with units in every graph stem; slope and area readings are both tested.

---

## TABLE OF SPECIFICATIONS (TOS)

| Competency (Week 5) | LOTS (60%) | MOTS (30%) | HOTS (10%) | Items |
|---|---|---|---|---|
| C1 · Interpreting multi-segment v–t graphs (Target 10) | 1, 2, 3 (3) | 16, 17 (2) | 23 (1) | 6 |
| C2 · Graph construction and the corrected data set (Targets 8, 9, 10) | 4, 5, 6, 7 (4) | 18 (1) | — (0) | 5 |
| C3 · Uniform circular motion: period, speed, directions (Target 6) | 8, 9, 10, 11 (4) | 19 (1) | 24 (1) | 6 |
| C4 · Centripetal acceleration and force (Lesson 3 Obj 4) | 12, 13 (2) | 20, 21 (2) | — (0) | 4 |
| C5 · Linear vs circular; centripetal vs centrifugal (Target 7) | 14, 15 (2) | 22 (1) | 25 (1) | 4 |
| **Totals** | **15** | **7** | **3** | **25** |

---

## TEST ITEMS

**Directions:** Choose the best answer for Items 1–24. Item 25 is a written task. The class v–t figure for Items 1, 2, 16, 17 has points A(0 s, 0 m/s), B(2 s, 4 m/s), C(4 s, 12 m/s), D(6 s, 12 m/s), E(7 s, 0 m/s); axes are time t (s) and velocity v (m/s).

### LOTS — Remembering / Understanding (Items 1–15)

**1. (C1 · Understanding)** On the class figure, the segment where the object moves at constant velocity is —
A. AB
B. BC
C. CD
D. DE

**2. (C1 · Understanding)** On the class figure, segment DE shows —
A. Velocity increasing steadily
B. Velocity decreasing to zero in 1 s
C. Constant velocity
D. The object at rest for 1 s

**3. (C1 · Understanding)** An object speeds up while moving in the negative direction. Its acceleration is —
A. Positive, because it is speeding up
B. Zero, because direction does not matter
C. Negative, because its velocity is changing in the negative direction
D. Positive, because acceleration is always positive

**4. (C2 · Remembering)** In the corrected formative tables (one car), the velocity at t = 6 s is —
A. 15 m/s
B. 3 m/s
C. 9 m/s
D. 25 m/s

**5. (C2 · Understanding)** The corrected position/displacement–time graph (d = 0, 1, 4, 9, 16, 25 m at t = 0–10 s) is —
A. A straight line through the origin
B. A horizontal line
C. An upward-opening parabola (curve that steepens)
D. A downward-opening parabola

**6. (C2 · Understanding)** "The acceleration of an object that is speeding up is positive." The correct judgment is —
A. Deal — always true
B. No Deal — speeding up in the negative direction gives negative acceleration
C. Deal — because the printed LAS key says so
D. No Deal — because speeding up is impossible

**7. (C2 · Understanding)** The corrected velocity–time graph is a straight line through the origin with slope 0.5. The car's acceleration is —
A. 5 m/s²
B. 0.5 m/s²
C. 10 m/s²
D. 0 m/s²

**8. (C3 · Remembering)** Uniform circular motion means moving —
A. In a circle at constant speed
B. In a circle at constant velocity
C. In a straight line at constant speed
D. In a circle with increasing speed

**9. (C3 · Remembering)** The period T of circular motion is —
A. The number of revolutions per second
B. The time for one complete revolution
C. The distance of one revolution
D. The speed around the circle

**10. (C3 · Understanding)** The velocity of an object in uniform circular motion is directed —
A. Toward the center
B. Along the tangent to the path
C. Away from the center
D. Along the radius

**11. (C3 · Understanding)** A stone on a string is released while circling. It flies —
A. Radially outward
B. Toward the center
C. Along the tangent to the circle
D. In a continued curve

**12. (C4 · Remembering)** Centripetal acceleration is computed as —
A. a_c = v × r
B. a_c = v / r
C. a_c = v² / r
D. a_c = r² / v

**13. (C4 · Remembering)** Centripetal force is computed as —
A. F_c = m v / r
B. F_c = m v² / r
C. F_c = m r² / v
D. F_c = v² / (m r)

**14. (C5 · Understanding)** Centrifugal force is best described as —
A. A real outward force acting on circling objects
B. A perceived (pseudo) force in a rotating frame, not a real force
C. The force that holds objects in a circle
D. Another name for centripetal force

**15. (C5 · Understanding)** In uniform circular motion, the quantity that stays constant is —
A. The velocity
B. The direction of motion
C. The speed (magnitude of velocity)
D. The direction of acceleration

### MOTS — Applying / Analyzing (Items 16–22)

**16. (C1 · Applying)** The acceleration on segment BC of the class figure is —
A. 3 m/s²
B. 8 m/s²
C. 6 m/s²
D. 4 m/s²

**17. (C1 · Applying)** The distance travelled during segment CD of the class figure (v = 12 m/s from t = 4 s to t = 6 s) is —
A. 12 m
B. 24 m
C. 6 m
D. 24 m/s

**18. (C2 · Applying)** A position/displacement–time graph line runs from (0 s, 15 m) to (6 s, 45 m). The velocity is —
A. 7.5 m/s
B. 5 m/s
C. 15 m/s
D. 30 m/s

**19. (C3 · Applying)** A point on a Ferris wheel of radius 5 m completes one revolution in 2 s. Its speed is about —
A. 31.4 m/s
B. 7.9 m/s
C. 15.7 m/s
D. 3.1 m/s

**20. (C4 · Applying)** A jeepney travels at 10 m/s around a rotunda of radius 17 m. Its centripetal acceleration is —
A. 0.59 m/s²
B. 1.7 m/s²
C. 58.8 m/s²
D. 5.88 m/s²

**21. (C4 · Applying)** A 0.10-kg ball on a string moves at 4 m/s in a circle of radius 0.5 m. The centripetal force is —
A. 0.32 N
B. 0.8 N
C. 3.2 N
D. 32 N

**22. (C5 · Analyzing)** A jeepney rounds a rotunda at a steady 36 km/h. Which analysis is correct?
A. It is not accelerating because its speed is steady
B. It is accelerating toward the center because its direction changes continuously
C. It is accelerating outward because of centrifugal force
D. It is accelerating forward because the engine is running

### HOTS — Evaluating / Creating (Items 23–25)

**23. (C1 · Evaluating)** A learner says of segment DE: *"The object is slowing down, so its acceleration is positive."* The best evaluation is —
A. Correct — slowing down always means positive acceleration
B. Incorrect — the slope is (0 − 12)/(7 − 6) = −12 m/s²; 'slowing down' hides the direction, and the acceleration here is negative
C. Correct — the speed is getting smaller, which is positive change
D. Incorrect — segment DE has zero acceleration

**24. (C3 · Evaluating)** A learner claims: *"In uniform circular motion the acceleration is constant."* The best evaluation is —
A. Correct as stated
B. Incorrect as stated — the acceleration's MAGNITUDE is constant, but its direction changes continuously, so the acceleration vector is not constant
C. Incorrect — there is no acceleration in circular motion
D. Correct — because the speed is constant

**25. (C5 · Creating)** *Written task.* Two motions: (i) a sprinter accelerating in a straight line at 1.5 m/s²; (ii) a ceiling-fan tip in uniform circular motion with r = 0.30 m and v = 3.0 m/s. (a) Compute the fan tip's centripetal acceleration. (b) State ONE similarity between the two motions. (c) State TWO differences (what changes in each motion; the direction of the acceleration in each).
*(Scoring guide below.)*

---

## ANSWER KEY (verified)

| Item | Key | Item | Key | Item | Key |
|---|---|---|---|---|---|
| 1 | **C** | 10 | **B** | 19 | **C** |
| 2 | **B** | 11 | **C** | 20 | **D** |
| 3 | **C** | 12 | **C** | 21 | **C** |
| 4 | **B** | 13 | **B** | 22 | **B** |
| 5 | **C** | 14 | **B** | 23 | **B** |
| 6 | **B** | 15 | **C** | 24 | **B** |
| 7 | **B** | 16 | **D** | 25 | See guide |
| 8 | **A** | 17 | **B** |  |  |
| 9 | **B** | 18 | **B** |  |  |

**Key verification notes:** Item 4 — corrected v = 0.5t → 3 m/s at 6 s; option A (15) is the printed table's value, the designed catch ✓. Item 16 — (12 − 4)/(4 − 2) = 4; height trap 12/4 = 3 (option A) ✓. Item 17 — area = 12 × 2 = 24 m ✓. Item 18 — (45 − 15)/6 = 5; height trap 45/6 = 7.5 (option A) ✓. Item 19 — v = 2π(5)/2 = 5π ≈ 15.7 ✓. Item 20 — 100/17 = 5.88 ✓ (exemplar rotunda). Item 21 — 0.10 × 16/0.5 = 3.2 N; option A is the printed WRONG key, used deliberately as the distractor ✓. Item 25(a) — a_c = 9/0.30 = 30 m/s² ✓.

**Item 25 scoring guide (3–2–1–0):**
- **3 points:** a_c = 30 m/s²; similarity: both are accelerations — velocity changes in both; differences: the sprinter's speed changes (direction fixed) with a along the line of motion, while the fan tip's speed is constant and its direction changes, with a_c toward the center.
- **2 points:** The computation correct plus one of the two comparison parts fully correct.
- **1 point:** Only the computation, or only a partial comparison.
- **0 points:** Blank, or claims the fan tip has zero acceleration because its speed is constant.

---

## DISTRACTOR RATIONALE

| Item | Wrong options and the misconception each catches |
|---|---|
| 1 | A/B/D all have non-zero slopes — catches learners who pick the first/last segment by position instead of reading flatness. |
| 2 | A — sign/direction of change reversed. C — flat-segment meaning. D — confuses reaching zero velocity with being at rest throughout. |
| 3 | A — **the item-4 misconception itself** ('speeding up → positive'). B/D — direction-blindness. |
| 4 | A (15) — **the printed mismatched table's value**. C (9) — the d-table value at 6 s (table swap). D (25) — the d-table's final value. |
| 5 | A — the v–t shape pasted onto d–t. B — at-rest shape. D — curve direction reversed. |
| 6 | A — the claim itself. C — **appeal to the printed key** (the corrected key governs). D — denies the phenomenon. |
| 7 | A (5) — the final height read as slope (height trap family). C (10) — the final time. D — flat-line reading. |
| 8 | B — constant velocity in a circle is impossible (direction changes). C — straight-line motion. D — UCM with changing speed. |
| 9 | A — frequency, the partner quantity. C — circumference. D — the v = 2πr/T result without naming it. |
| 10 | A/C/D — center/outward/radius directions pasted onto velocity (v vs a_c confusion). |
| 11 | A — **the centrifugal-myth prediction**. B/D — inward pull and curve continuation after the inward force is gone. |
| 12 | A/B/D — formula scrambles; B is v/r (forgets the square). |
| 13 | A — v not squared. C/D — scrambles. |
| 14 | A — the myth as a definition. C — centripetal's job given to centrifugal. D — the two treated as synonyms. |
| 15 | A — velocity includes direction, which changes. B/D — the two changing directions. |
| 16 | A (3) — **height trap 12/4**. B (8) — Δv alone. C (6) — 12/2, height over the segment's Δt. |
| 17 | A (12) — height read as distance. C (6) — half the base. D — right number, wrong quantity/unit (area read as a rate). |
| 18 | A (7.5) — **height trap 45/6**. C (15) — starting height. D (30) — Δd alone. |
| 19 | A (31.4) — circumference alone (2πr). B — quarter-turn confusion (2πr/4 ≈ 7.85). D — π alone. |
| 20 | A (0.59) — v/r without the square, ÷10 slip family. B (1.7) — r/v inverted. C (58.8) — ×10 slip. |
| 21 | A (0.32) — **the printed wrong key**, deliberately the trap. B (0.8) — v not squared (mv/r). D (32) — ×10 slip. |
| 22 | A — Week 4's target misconception in circular dress. C — centrifugal as a real outward acceleration. D — engine-running as the criterion. |
| 23 | A/C — 'slowing down' treated as a sign rule (the wording trap the corrections ban). D — denies the steep slope. |
| 24 | A/D — the exemplar's own loose wording, taught against in Session 3. C — denies circular acceleration. |
| 25 | Constructed response — the 0-point descriptor names the target error (constant speed → zero acceleration). |

---

## RECOUNT (Sukat playbook)

- **LOTS (15):** 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15 ✓
- **MOTS (7):** 16, 17, 18, 19, 20, 21, 22 ✓
- **HOTS (3):** 23, 24, 25 ✓
- **Total: 25 items = 15 / 7 / 3**, the standing JHS summative realization of 60-30-10. ✓
- **TOS logging check:** every item 1–25 appears in exactly one TOS cell; row totals (6/5/6/4/4) and column totals (15/7/3) match the TOS table. ✓
- **Coverage check (Weeks 4–5 pair):** Week 4 summative covered targets 1–5, 8, 9; this paper covers 6, 7, 10 and consolidates 8–9 — together all ten Q4 BOW targets 1–10 are summatively assessed exactly in the week sequence taught. ✓
"""

NOTES_MD = """# GUIDED NOTES — Reading Motion Graphs and Motion in a Circle

**Science 8 · Term 3 · Week 5** &nbsp;&nbsp; Name: ___________________________ &nbsp;&nbsp; Section: ____________ &nbsp;&nbsp; Date: __________

*Follow the slides. Fill in the blanks. Write only what your teacher asks you to write.*

## 1 · The multi-segment v–t figure

Points: A(0, 0) → B(2 s, ______ m/s) → C(4 s, ______ m/s) → D(6 s, 12 m/s) → E(7 s, ______ m/s)

Slopes: AB = ______ m/s² · BC = ______ m/s² · CD = ______ · DE = ______ m/s²

⚠ Height trap on BC: slope is (12 − 4)/(4 − 2), NOT ______/______.

Total distance A→E (area) ≈ ______ m.

## 2 · The sign of acceleration

The sign of acceleration follows the ____________________ of the velocity change.

Speeding up forward → ____________ acceleration. Speeding up backward → ____________ acceleration.

Moving Man Experiment 4: a = ______ m/s² while speeding up backward.

Say "velocity ____________________" — never bare "slowing down" when direction is not stated.

Deal or No Deal item 4 ("speeding up → positive acceleration"): ____________ — because of the direction reason.

## 3 · The corrected tables (one car!)

t (s): 0, 2, 4, 6, 8, 10 · d (m): 0, 1, 4, 9, 16, 25 · v (m/s): 0, ______, ______, ______, ______, ______

a = ______ m/s². d–t graph: ____________________. v–t graph: ____________________ with slope ______.

(The printed v table 0, 5, 10, … was a different car — do not use it.)

Sketch task: an object accelerates from rest, then keeps constant velocity — the v–t graph ____________ from the origin, then goes ____________________.

## 4 · Uniform circular motion

UCM = moving in a ____________ at constant ____________. Direction changes at every instant, so the object is ____________________.

Period T = time for ____________ revolution. Speed: v = ____________ / T.

Velocity points along the ____________________. A released object flies along the ____________________ — not outward.

## 5 · Centripetal acceleration and force

a_c = ______ / r — direction: toward the ____________________. Its MAGNITUDE is constant; its ____________________ changes. Never say bare "acceleration is constant."

F_c = m ______ / r — the net force toward the center. Centrifugal force is ____________________ (perceived only), not a real force.

Rotunda jeepney (r = 17 m): at 10 m/s, a_c = ______ m/s², F_c = ____________ N. At 15 m/s, F_c = ____________ N. Speed ×1.5 → force ×______ (square law!)

Corrected answers: string ball F_c = ______ N (not 0.32). Rider (v = 8 m/s) F_c = ____________ N (not 1,875).

## EXIT QUESTIONS

1. Segment slope: v goes 4 → 12 m/s between 2 s and 4 s. a = ____________

2. A fan tip moves at constant speed in a circle. Is it accelerating? Why? ____________________________

3. Compute: v = 6 m/s, r = 3 m → a_c = ____________ · m = 2 kg → F_c = ____________

---

## TEACHER KEY — remove this page before printing for students

- **1 ·** 4 · 12 · 0 · AB 2 · BC 4 · CD 0 · DE −12 · 12/4 · 50
- **2 ·** direction · positive · negative · −2 · decreasing · No Deal
- **3 ·** 1, 2, 3, 4, 5 · 0.5 · upward-opening parabola · straight line · 0.5 · rises (diagonal) · horizontal (flat)
- **4 ·** circle · speed · accelerating · one · 2πr · tangent · tangent
- **5 ·** v² · center · direction · v² · a pseudo-force · 5.88 · 47,040 · 105,920 · 2.25 · 3.2 · 133.33
- **Exit 1 ·** (12 − 4)/(4 − 2) = 4 m/s²
- **Exit 2 ·** Yes — its direction changes continuously, so its velocity changes; a_c points toward the center.
- **Exit 3 ·** a_c = 36/3 = 12 m/s² · F_c = 2 × 12 = 24 N
"""

def main():
    open(os.path.join(PKG, "ilaw-plan.md"), "w").write(ilaw_md())
    open(os.path.join(PKG, "quiz.md"), "w").write(QUIZ)
    open(os.path.join(PKG, "summative-test.md"), "w").write(SUMMATIVE)
    open(os.path.join(PKG, "student-notes.md"), "w").write(NOTES_MD)
    build_notes_docx(os.path.join(PKG, "student-notes.docx"),
                     "Guided Notes — Reading Motion Graphs and Motion in a Circle (Science 8, Term 3, Week 5)",
                     NOTES_MD.split("\n"))
    print("week5 docs written")

if __name__ == "__main__":
    main()
