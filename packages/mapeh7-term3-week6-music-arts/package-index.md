# Package Index — Grade 7 MAPEH (Music and Arts), Term 3, Week 6
## "Production I: We Start Making Our Work"

Teacher: Rhain Laurence P. Congayo · Grade 7 JHS · Section ____ (blank — teacher-owned)
Sessions: **S1 · Production launch: plan, roles, safety, first parts** | **S2 · Build and Rehearse I** | **S3 · Build and Rehearse II + Feldman self-check + milestone** (3 sessions × 50 min)
**Scope:** Competency 5 (DepEd Q4 L5): "Produce integrative creative works using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts, showing an informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries." Week 6 is PRODUCTION I of the Weeks 6–8 production block: groups start making the works they planned in Week 4. **Pacing: office-assigned pacing, for teacher approval** (the BOW leaves weeks to the teacher).
**Class profile:** Grade 7 MAPEH profile supplied by the teacher **2026-12-05** (hyper-active, very energetic; some learners — a group — cannot yet read; kid-to-teen transition mindset), with language/foundations confirmed the same day ("the same as grade 8": Bisaya common language, English not solid, weak foundations). Guro and Bata simulations ran on this full profile.

## Files
- `planning-meeting.md` — planning meeting (all roles), scope decisions, Siyasat's quality criteria, DepEd YouTube check record.
- `ilaw-plan.md` / `ilaw-plan.docx` — ILAW in the teacher's format, 3 sessions.
- `lesson-ppt.pptx` (+ `lesson-ppt.pdf`, `build_ppt.py`, `slides6.py`) — the deck.
- `quiz.md` — Tanong's 10-item formative quiz.
- `summative-test.md` — Sukat's 25-item summative with TOS + 3-column key.
- `performance-task.md` — the Week 6 production milestone + rubric.
- `student-notes.md` / `student-notes.docx` (+ `build_docs.py`) — guided notes; teacher key on a separate final page.
- `video/` — chaptered episode (3 chapters), `captions.srt`, `weekly-segment-map.txt`, `weekly-build-plan.json`, build/render scripts + content module.
- `guro-simulation-report.md`, `bata-simulation-report.md` — tester simulations on the supplied profile.

## DepEd YouTube check (done before the deck; also in planning-meeting.md)
No DepEd TV / MELC-based YouTube lesson on the Week 6 production topic (producing integrative creative works, Q4 L5) was found (search 2026-12-05). Closest verified related lesson (background viewing only): "Grade 7 Music & Arts: Contemporary Southeast Asian Art (Term 1, Week 3)" — https://www.youtube.com/watch?v=8jEiuL9E8js . The week's spine is the term arc: the Week 4 group Creative-Work Plans (8 components) + the DepEd Q4 L1 exemplar (integrative-art definition, four lenses) + Feldman's Model (Week 5).

## Siyasat Gate — Week 6 Package (2026-12-05)

**VERDICT: PASS** (with untested scope stated below; no criterion waived).

**ILAW — PASS.** Teacher's format: 7-row header (Designed by blank, section blank, "3 sessions · 50 minutes each (150 minutes total)", AI declaration naming Muse/desciple per DO 016 s. 2026); one framework table (FRAMEWORK COMPONENTS | SESSION 1 | SESSION 2 | SESSION 3) with I/L/A/W groups and the template's intro paragraphs; Flows total 45 min each in timed segments ending with an exit check; session totals honestly fit 50 min including settling beats written into the Pre-Lesson and Flow; appendix role cards, safety cards, Feldman strip, technique cards, storage routine + teacher key; final line exactly "Prepared by ______ Date ______ Checked by ______ Date ______".

**Deck — PASS.** Programmatic verification (python-pptx): **78 slides; minimum text run 24pt; SAY/ASK/POINT AT + WRITE THIS + NON-READER ROUTE notes on all 78 slides; BISAYA BRIDGE lines on 25 slides.** Both standards verbatim on slide 2 (verified programmatically); integrative-art definition verbatim on slide 4; the safety rules are plain and demo-first (cut away on a board; hot glue = teacher only; carry closed, points down; tools down when the teacher speaks). All visuals are original shape-built panels (no photos, no AI images of named artworks). Render-checked (LibreOffice → PDF/PNG) on the standards slide and Safety Rule 1 slide: clean, no overflow or clipping.

**Quiz — PASS.** 10 items, **6 LOTS / 3 MOTS / 1 HOTS**, labeled FORMATIVE — not for grading; feedback move per item; read-aloud administration note; **key re-solved from taught content only: 10/10 match**; answer positions distributed (A1/B3/C3/D3).

**Summative — PASS.** Recount: **25 items, 15 LOTS / 7 MOTS / 3 HOTS**; TOS table present and consistent with the items; 3-column key (Item | Answer | Competency/Level); read-aloud administration note; **every key independently re-solved from taught content only: 25/25 match**; answer positions distributed across A–D (9/5/7/4).

**Performance task — PASS.** The Week 6 production milestone: work-in-progress shown at S3's check against the group's own plan + timeline, with the tradition and the ONE fix stated aloud; rubric criteria built from Competency 5's own words (tradition shown · art forms genuinely integrated · planned techniques/processes used · progress matches timeline · safe and cooperative work habits), 5 criteria × 4 levels = **20 points**; DO 015 PT 60% basis stated; non-reader route built in (maker/performer/materials roles, picture-led plan sheet, spoken milestone statement).

**Student notes — PASS.** Guided notes follow the deck session by session; blanks match the deck's WRITE THIS lines; standing pair read/scribe routine printed at the top; teacher key on a separate final page marked "TEACHER KEY — remove before printing".

**Video — PASS, both mandatory checks.**
- Episode: `video/mapeh7-term3-week6-music-arts-WEEKLY-episode.mp4`, **946.4 s total** — Ch. 1 (S1) 291.5 s (4:52), Ch. 2 (S2) 357.1 s (5:57), Ch. 3 (S3) 297.7 s (4:58). 36 segments, stills + hard cuts only, natural-teacher Taglish, low-vocabulary English, TTS speed 100, voice avocado_v2:MAI_03, per-sentence synthesis in each sentence's dominant language, **every segment Whisper-verified** (verify-build.json). Burned captions + `captions.srt` + segment map + build plan delivered. Caption merge uses the fixed form (`merged[-1:] = wrap2(...)`, verified in the copied builder, line 378).
- (a) `siyasat-video-gate.py` → **PASS, zero fails** (28,390 frames analyzed; stills + hard cuts confirmed). Final-episode loudness **−16.49 LUFS** (inside the −14 to −17 band) after a +0.9 dB gain correction on the final mux — the proven builder's single-pass loudnorm landed at −17.39 LUFS, just below this brief's band, so the mux was corrected and the gate re-run on the corrected file: PASS (gate JSON saved beside the episode).
- (b) `caption-word-diff.py` → **PASS: 3,157 script words, 0 missing, 0 undeclared extra.**
- Production notes: five segments (v11, v14, v15, v22, v35) failed Whisper pace verification on the first builds (3.64–4.19 wps, WER fine) and were fixed build-side, never waived — their narrations were rewritten as longer, flowing sentences with the same taught content (final pace 2.81–3.51 wps, WER ≤ 0.15). All 36 final segments pass pace + WER.

**Tester simulations — run at the checked stage, BEFORE this gate, on the teacher-supplied profile.**
- **Guro red flag:** S3's milestone showing could not fit its 7 minutes with storage if the class has more than 7 groups (1 min per showing, number order) → **FIXED** (ILAW S3 Flow now carries the spill rule: 45-second showings or last groups spill to Week 7's opening, teacher's call; storage done group-by-group right after each showing) and re-simulated clean (S1 50, S2 50, S3 50, exits land). Watch item recorded: the hot-glue teacher's-table queue in S2 — mitigated by batched glue trips; no change.
- **Bata:** no standing red flags. Reading-assumption sweep clean per step (picture-led plan, oral/partner-scribed exits, read-aloud test notes, spoken ONE fix). Vocabulary sweep clean — every production term glossed at first use. Bisaya-bridge check (rule 14): **FIXED** for the deck (BISAYA BRIDGE lines on 25 slides, including standards, competency, every safety rule, and the self-check slides); for the video, narration stays in the confirmed Taglish standard and the bridge is the teacher's pause-point move at check-point segments using those deck lines — disposition recorded in Bata's report.
- Per-persona item answering (majority / strong end / non-reader group via read-aloud): quiz 9–10, 10/10, 9–10; summative 23–25, 25/25, 22–25; no item unanswerable from taught content.

**Untested scope (stated plainly):** no human has watched the episode end-to-end or heard it in the real classroom (projector legibility, audibility untested); real section size, group count, and the class's actual reading spread are the teacher's to confirm in use (the S3 showing rule adapts to group count); the actual materials each group has on hand will decide how literally the materials check runs; simulations are on the teacher's aggregate profile only (DO 003 — no learner data).

**Teacher-owned gaps:** section name and class size (blanks stand); his name in the "Designed by" line if he wants it printed; **approval of the office-assigned Week 6 pacing**; confirming hot-glue staffing at his table (the rule is teacher-only as written); his own review/adaptation of the draft before use, as DO 016 requires. (The Grade 7 class profile is not a gap — supplied 2026-12-05.)
