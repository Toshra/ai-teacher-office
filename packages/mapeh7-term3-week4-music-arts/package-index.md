# Package Index — Grade 7 MAPEH (Music and Arts), Term 3, Week 4
## "Plan It, Then Make It: Planning Our Own Integrative Creative Work"

Teacher: Rhain Laurence P. Congayo · Grade 7 JHS · Section ____ (blank — teacher-owned)
Sessions: **S1 · Choose the subject and theme** | **S2 · Choose mediums, materials, techniques** | **S3 · Complete the plan and pitch it** (3 sessions × 50 min)
**Scope:** Competency 3 (DepEd Q4 L3): "Select appropriate subjects, themes, concepts, mediums, processes, techniques, and/or practices in making a creative work." The week's product is the group **Creative-Work Plan** with the 8 components named in the DepEd Q4 L4/L5 exemplars: (1) Introduction selection, (2) Media and materials, (3) Sketches and Drafts, (4) Concept Development, (5) Techniques and Processes, (6) Research Notes, (7) Project Timeline, (8) Theme Selection. Production of the planned work runs in Weeks 6–8. **Pacing: office-assigned pacing, for teacher approval** (the BOW leaves weeks to the teacher).
**Class profile:** Grade 7 MAPEH profile supplied by the teacher **2026-12-05** (hyper-active, very energetic; some learners — a group — cannot yet read; kid-to-teen transition mindset), with language/foundations confirmed the same day ("the same as grade 8": Bisaya common language, English not solid, weak foundations). Guro and Bata simulations ran on this full profile.

## Files
- `planning-meeting.md` — planning meeting (all roles), scope decisions, Siyasat's quality criteria, DepEd YouTube check record.
- `ilaw-plan.md` / `ilaw-plan.docx` — ILAW in the teacher's format, 3 sessions (`build_docs.py`).
- `lesson-ppt.pptx` (+ `lesson-ppt.pdf`, `build_ppt.py`) — the deck, 78 slides.
- `quiz.md` — Tanong's 10-item formative quiz.
- `summative-test.md` — Sukat's 25-item summative with TOS + 3-column key.
- `performance-task.md` — the group Creative-Work Plan PT + rubric /20.
- `student-notes.md` / `student-notes.docx` — guided notes; teacher key on a separate final page.
- `video/` — chaptered episode (3 chapters), `captions.srt`, `weekly-segment-map.txt`, `weekly-build-plan.json`, build/render scripts + content module (`content_mapeh4.py`).
- `guro-simulation-report.md`, `bata-simulation-report.md` — tester simulations on the supplied profile.

## DepEd YouTube check (done before the deck; also in planning-meeting.md)
No DepEd TV / MELC-based YouTube lesson specifically on the Q4 Lesson 3 (Week 4) planning topic was found (searches 2026-12-05). The week's spine is the official **DepEd Q4 Lesson 3 exemplar** (DepEd NCR LRMS portal: https://portal.depedncrlrms.com/public/ebooks/lesson-exemplar-for-music-arts-7-quarter-4-lesson-3/download/4f5467324e413d3d), whose competency, objectives, content list, and materials line ("Any available local (natural and synthetic) materials") the package follows; the 8 plan components are named in the Q4 L4/L5 exemplars from the same portal.

## Siyasat Gate — Week 4 Package (2026-12-05)

**VERDICT: PASS** (with untested scope stated below; no criterion waived).

**ILAW — PASS.** Teacher's format: 7-row header (Designed by blank, section blank, "3 sessions · 50 minutes each (150 minutes total)", AI declaration naming Muse/desciple per DO 016 s. 2026); one framework table (FRAMEWORK COMPONENTS | SESSION 1 | SESSION 2 | SESSION 3) with I/L/A/W groups and the template's intro paragraphs; Flows total 45 min each in timed segments ending with an exit check (S3 rebalanced at the tester stage — see red flags); session totals honestly fit 50 min including the settling/transition time written into the segments; appendix = subject menu cards + plan sheet + pitch checklist + teacher key; final line exactly "Prepared by ______ Date ______ Checked by ______ Date ______".

**Deck — PASS after fixes.** Programmatic verification (python-pptx): **78 slides; minimum text run 24pt; 0 runs without an explicit size; SAY/ASK/POINT AT notes on all 78 slides; NON-READER ROUTE on all 78; BISAYA BRIDGE lines on 22 slides.** Both standards verbatim on slide 2 (checked programmatically); integrative-art definition verbatim on slide 4; original shape-built visuals only (no photos, no AI images of named artworks). Render-checked (LibreOffice → PNG) on slides 2, 5, 13, 57, 66, 70: defects found and fixed — slide 57's 8 bullets overflowed behind the WRITE THIS strip (paired into 4 bullets), and 9 over-long WRITE THIS strips wrapped and clipped (shortened to single lines, re-rendered clean).

**Quiz — PASS.** 10 items, plain MC, **6 LOTS / 3 MOTS / 1 HOTS**, labeled FORMATIVE — not for grading; feedback move per item; read-aloud administration note; **key independently re-solved from taught content only: 10/10 match**; answer positions distributed (A2/B3/C3/D2).

**Summative — PASS.** Recount: **25 items, 15 LOTS / 7 MOTS / 3 HOTS**; TOS table present and consistent with the items; 3-column key (Item | Answer | Competency/Level); read-aloud administration note; **every key independently re-solved from taught content only: 25/25 match**; answer positions distributed across A–D (7/7/6/5). Spiral items (10–15) test only Weeks 1–3 forms that this week's deck re-teaches in the Session 1 subject menu.

**Performance task — PASS.** The completed group Creative-Work Plan (all 8 components on the plan sheet) + 2-minute pitch in the Session 3 carousel, with one feedback fix applied before scoring; rubric criteria built from Competency 3's own words (appropriateness of subject/theme choice, fit of mediums/techniques to the concept, completeness of the 8 components, feasibility of timeline/materials), 4 criteria × 4 levels = **20 points**; DO 015 PT 60% basis stated; non-reader route built in (plans may be drawn + dictated to a partner scribe; pitch is oral).

**Student notes — PASS.** Guided notes follow the deck session by session; blanks match the deck's WRITE THIS lines; standing pair read/scribe routine printed at the top; teacher key on a separate final page marked "TEACHER KEY — remove before printing".

**Video — PASS, both mandatory checks.**
- Episode: `video/mapeh7-term3-week4-music-arts-WEEKLY-episode.mp4`, **741.8 s total** — Ch. 1 (S1) 239.5 s (4:00), Ch. 2 (S2) 261.8 s (4:22), Ch. 3 (S3) 240.5 s (4:01). 40 segments, stills + hard cuts only, natural-teacher Taglish, low-vocabulary English, TTS speed 100, voice avocado_v2:MAI_03, per-sentence synthesis in each sentence's dominant language, **every segment Whisper-verified** (verify-build.json: 40/40 ok, final WER ≤ 0.45). Burned captions + `captions.srt` + segment map + build plan delivered. Caption merge uses the fixed form (`merged[-1:] = wrap2(...)`, verified in the copied builder, line 378).
- (a) `siyasat-video-gate.py` → **PASS, zero fails** (22,253 frames analyzed; stills + hard cuts confirmed), re-run on the final loudness-corrected file (gate-rerun.log). Final-episode loudness **−16.63 LUFS** (inside the −14 to −17 band; true peak −1.22 dB) after a second loudnorm pass on the final mux — the single-pass mux landed at −18.03 LUFS, inside the gate's band but below this brief's band, so the mux was corrected and the gate re-run: PASS again.
- (b) `caption-word-diff.py` → **PASS: 2,402 script words, 0 missing, 0 undeclared extra.**
- Production notes: four narration segments (v01, v13, v27, v37 — the opening and the three session recaps) repeatedly rendered above the builder's pace band (short-word, short-sentence style reads fast in this voice); they were rewritten with longer, flowing sentences — the Week 3 precedent — until every segment passed Whisper pace + WER verification on its own merits; no segment was waived. The segment renderer's concat step failed on relative paths in this environment; the concat + mux were completed with absolute paths, producing the identical segment sequence (22,253 frames = build plan total).

**Tester simulations — run at the checked stage, BEFORE this gate, on the teacher-supplied profile.**
- **Guro red flag:** S3's pitch carousel as first written (12 min = 3 × [2 min pitch + 2 min feedback]) had zero rotation/settling time between rounds — ≈3 min overflow against this hyper-active class → **FIXED by the maker** (ILAW S3 rebalanced: concept model 8→7, research 10→9, timeline 10→9, carousel 12→15 min as three 5-minute rounds incl. 1 min rotate/settle; deck slide 69 updated) and re-simulated clean: S1 50, S2 50, S3 50, exits land. Watch items recorded in Guro's report (pre-place S2 sample materials during the Pre-Lesson; S3 has no slack — trim the concept model, never the exit).
- **Bata red flag:** hard word "criteria" used unexplained at first use (deck slide 25; narration v11) → **FIXED** (slide 25 now opens "Criteria are the tests a choice must pass") and re-checked across deck/notes/quiz/summative. Bisaya-bridge check (rule 14): English-carried stretches (criteria, materials rule, concept development) → **FIXED** for the deck (BISAYA BRIDGE lines on 22 slides); for the video, narration stays in the confirmed Taglish standard and the bridge is the teacher's pause-point move at check-point segments using those deck lines — disposition recorded in Bata's report, not waived. Reading-assumption pass: every written step names its workaround (read-aloud, demonstration, oral exit, pair scribe, drawn + dictated plan route) — no step silently assumes reading.
- Per-persona item answering (majority / strong end / non-reader group via read-aloud): quiz 9–10 and 10/10; summative 23–25 and 25/25; no item unanswerable from taught content.

**Untested scope (stated plainly):** no human has watched the episode end-to-end or heard it in the real classroom (projector legibility, audibility untested); real section size, the actual number of groups, and the class's actual reading spread are the teacher's to confirm in use; if his Week 2 groupings no longer hold, S1 needs ~5 extra minutes for re-forming (noted in Guro's report); simulations are on the teacher's aggregate profile only (DO 003 — no learner data).

**Teacher-owned gaps:** section name and class size (blanks stand); his name in the "Designed by" line if he wants it printed; **approval of the office-assigned Week 4 pacing**; his own review/adaptation of the draft before use, as DO 016 requires. (The Grade 7 class profile is not a gap — supplied 2026-12-05.)
