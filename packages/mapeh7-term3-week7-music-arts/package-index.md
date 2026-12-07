# Package Index — Grade 7 MAPEH (Music and Arts), Term 3, Week 7
## "Production II: Deepen, Listen, Revise"

Teacher: Rhain Laurence P. Congayo · Grade 7 JHS · Section ____ (blank — teacher-owned)
Sessions: **S1 · Build III: The Finishing Layers** | **S2 · Peer Eyes: Feldman Feedback** | **S3 · Revise: Fix, Build, Snapshot** (3 sessions × 50 min)
**Scope:** Competency 5 (production continues): "Produce integrative creative works using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts, showing an informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries." Week 7 = PRODUCTION II: groups deepen their Week 6 works with the finishing layers, receive structured peer Feldman feedback, record a revision decision (one or two fixes), and apply it, closing with teacher conferences and a progress snapshot. **Pacing: office-assigned pacing, for teacher approval** (the BOW leaves weeks to the teacher).
**Class profile:** Grade 7 MAPEH profile supplied by the teacher **2026-12-05** (hyper-active, very energetic; some learners — a group — cannot yet read; kid-to-teen transition mindset), with language/foundations confirmed the same day ("the same as grade 8": Bisaya common language, English not solid, weak foundations). Guro and Bata simulations ran on this full profile.

## Files
- `planning-meeting.md` — planning meeting (all roles), scope decisions, Siyasat's quality criteria, DepEd YouTube check record.
- `ilaw-plan.md` / `ilaw-plan.docx` — ILAW in the teacher's format, 3 sessions.
- `lesson-ppt.pptx` (+ `lesson-ppt.pdf`, `build_ppt.py`) — the deck.
- `quiz.md` — Tanong's 10-item formative quiz.
- `summative-test.md` — Sukat's 25-item summative with TOS + 3-column key.
- `performance-task.md` — Week 7 PT (revised work-in-progress + peer-evaluation exchange) + rubric.
- `student-notes.md` / `student-notes.docx` (+ `build_docs.py`) — guided notes; teacher key on a separate final page.
- `video/` — chaptered episode (3 chapters), `captions.srt`, `weekly-segment-map.txt`, `weekly-build-plan.json`, build/render scripts + content module.
- `guro-simulation-report.md`, `bata-simulation-report.md` — tester simulations on the supplied profile.

## DepEd YouTube check (done before the deck; also in planning-meeting.md)
No DepEd TV / MELC-based YouTube lesson on creative-work production for Grade 7 Music & Arts was found (searches 2026-12-05). Closest verified related lesson: "Grade 7 Music & Arts: Contemporary Southeast Asian Art (Term 1, Week 3)" — https://www.youtube.com/watch?v=8jEiuL9E8js (background viewing). The week's spine is the program brief: Competency 5, the four-lens table and integrative-art definition (DepEd Q4 L1 exemplar), Feldman's Model (DepEd Q4 L5 exemplar, taught Week 5), and the groups' own Week 4 Creative-Work Plans.

## Siyasat Gate — Week 7 Package (2026-12-05)

**VERDICT: PASS** (with untested scope stated below; no criterion waived).

**ILAW — PASS.** Teacher's format: 7-row header (Designed by blank, section blank, "3 sessions · 50 minutes each (150 minutes total)", AI declaration naming Muse/desciple per DO 016 s. 2026); one framework table (FRAMEWORK COMPONENTS | SESSION 1 | SESSION 2 | SESSION 3) with I/L/A/W groups and the template's intro paragraphs; Flows total 45 min each in timed segments ending with an exit check; session totals honestly fit 50 min including the settling beats written into the Pre-Lesson and Flow (S2's gallery move + settle counted inside its block, after the tester fix below); appendix cards/sheets/strips + teacher key; final line exactly "Prepared by ______ Date ______ Checked by ______ Date ______".

**Deck — PASS after fixes.** Programmatic verification (python-pptx): **82 slides; minimum text run 24pt; SAY/ASK/POINT AT notes on all 82 slides; NON-READER ROUTE on all 82; BISAYA BRIDGE lines on 27 slides.** Both standards verbatim on slide 2; integrative-art definition verbatim on slide 4. No AI images of named real artworks and no unlicensed photos — original shape/PIL-style visual panels only. Render-checked (LibreOffice → PDF/PNG) on slides 2, 13, 41, 71: no overflow or clipping found (one long WRITE THIS strip pattern from the Week 5 build was avoided by keeping strips to one line). Tester fixes applied (see below).

**Quiz — PASS.** 10 items, **6 LOTS / 3 MOTS / 1 HOTS**, labeled FORMATIVE — not for grading; feedback move per item; read-aloud administration note; **key re-solved from taught content only: 10/10 match**; answer positions distributed (A2/B3/C2/D3).

**Summative — PASS.** Recount: **25 items, 15 LOTS / 7 MOTS / 3 HOTS**; TOS table present and consistent with item topics; 3-column key (Item | Answer | Competency/Level); read-aloud administration note; **every key independently re-solved from taught content only: 25/25 match**; answer positions distributed across A–D (6/6/7/6).

**Performance task — PASS.** "Production II: The Revised Work-in-Progress + The Peer-Evaluation Exchange": rubric criteria drawn from Competency 5's own words (informed understanding of the custom/tradition visible in the work · integration of art forms · techniques/processes applied · quality of Feldman feedback given to peers · revision actually applied), 5 criteria × 4 levels = **20 points**; DO 015 PT 60% basis stated; oral-first peer feedback with scribe support and dictated/oral snapshot routes built in for the non-reader group; no role depends on reading.

**Student notes — PASS.** Guided notes follow the deck session by session; blanks match the deck's WRITE THIS lines; standing pair read/scribe routine printed at the top; teacher key on a separate final page marked "TEACHER KEY — remove before printing".

**Video — PASS, both mandatory checks.**
- Episode: `video/mapeh7-term3-week7-music-arts-WEEKLY-episode.mp4`, **737.1 s total** — Ch. 1 (S1) 293.5 s (4:54), Ch. 2 (S2) 238.8 s (3:59), Ch. 3 (S3) 204.8 s (3:25). Chapter 3 runs under the ~4-minute guide because Session 3 is a procedural revision day and the chapter was not padded (office rule: never pad). 33 segments, stills + hard cuts only, natural-teacher Taglish, low-vocabulary English, TTS speed 100, voice avocado_v2:MAI_03, per-sentence synthesis in each sentence's dominant language, **every segment Whisper-verified** (verify-build.json). Burned captions + `captions.srt` + segment map + build plan delivered. Caption merge uses the fixed form (`merged[-1:] = wrap2(...)`, verified in the copied builder, line 378).
- (a) `siyasat-video-gate.py` → **PASS, zero fails** (22,113 frames analyzed; stills + hard cuts confirmed), re-run on the final loudness-corrected file: PASS (gate JSON saved beside the episode).
- (b) `caption-word-diff.py` → **PASS: 2,513 script words, 0 missing, 0 undeclared extra.**
- Loudness: final episode **−16.66 LUFS** (inside the −14 to −17 band) after a +1.0 dB gain correction on the final mux — the proven builder's single-pass loudnorm landed at −17.65 LUFS, just below this brief's band, so the mux was corrected and both checks re-run on the corrected file.
- Production notes: three segments failed Whisper pace verification on the first build (v04_sound, v10_viewer, v30_week8 ran over the 3.6 wps ceiling) and were fixed build-side, never waived — narrations rewritten as longer, flowing sentences (v10/v30 also given Tagalog opening sentences in the confirmed Taglish standard) until all 33 segments passed pace + WER.

**Tester simulations — run at the checked stage, BEFORE this gate, on the teacher-supplied profile.**
- **Guro red flag:** S2's gallery visit could not run as first written — if every group leaves its station to visit, no hosts remain to present. **FIXED** (visits are now staggered: round 1 half host / half visit, round 2 swap, move + settle counted inside each round — written into the ILAW Flow and the deck's gallery-route slide; re-simulated S1 50, S2 50, S3 50, exits land). Watch item: S3's 3-minute conferences fit ≈6 groups inside the 25-minute build block; a much larger group count would carry its queue into Week 8's opening — recorded, no change.
- **Bata red flags:** (1) Hard word "formative" unexplained on the three exit-check slides → **FIXED** (slides now read "practice only — not graded"; the quiz header explains its formative status in plain words). (2) Reading silently assumed in the first S2 visit design → **FIXED jointly with Guro's flag** (staggered visits + oral-first roles + the deck's read-back slide; NON-READER ROUTE on all 82 slides' notes; read-aloud notes on quiz + summative; per-step re-check clean). Bisaya-bridge check (rule 14): BISAYA BRIDGE lines on 27 deck slides including the standards/competency and Feldman-definition slides; video narration stays in the confirmed Taglish standard with the teacher's deck bridge lines as the pause-point move — disposition recorded in Bata's report.
- Per-persona item answering (majority / strong end / non-reader group via read-aloud): quiz 9–10, 10/10, 9–10; summative 23–25, 25/25, 22–25; no item unanswerable from taught content.

**Untested scope (stated plainly):** no human has watched the episode end-to-end or heard it in the real classroom (projector legibility, audibility untested); the real state of each group's Week 6 work-in-progress and Week 4 plans (the package teaches against them as delivered in Weeks 4/6, it cannot verify them); real section size, group count, and the class's actual reading spread are the teacher's to confirm in use; simulations are on the teacher's aggregate profile only (DO 003 — no learner data).

**Teacher-owned gaps:** section name and class size (blanks stand); his name in the "Designed by" line if he wants it printed; **approval of the office-assigned Week 7 pacing**; his own review/adaptation of the draft before use, as DO 016 requires. (The Grade 7 class profile is not a gap — supplied 2026-12-05.)
