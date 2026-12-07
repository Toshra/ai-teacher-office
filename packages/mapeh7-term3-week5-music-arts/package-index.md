# Package Index — Grade 7 MAPEH (Music and Arts), Term 3, Week 5
## "Judging Art Fairly: Feldman's Four Steps"

Teacher: Rhain Laurence P. Congayo · Grade 7 JHS · Section ____ (blank — teacher-owned)
Sessions: **S1 · Describe and Analyze: The Starry Night** | **S2 · Interpret and Judge: The Komedya** | **S3 · My Turn: Evaluating Biag ni Lam-Ang** (3 sessions × 50 min)
**Scope:** Competency 4 (DepEd Q4 L4): "Evaluate representative pieces or their creative work based on the conventions/criteria of the integrative creative works of Philippine and selected Southeast Asian performing and visual arts." The evaluation tool — Feldman's Model for Art Criticism (Description · Analysis · Interpretation · Judgement, Edmund Burke Feldman) — is taught from the DepEd Q4 L5 exemplar so Weeks 6–10 can use it. **Pacing: office-assigned pacing, for teacher approval** (the BOW leaves weeks to the teacher).
**Class profile:** Grade 7 MAPEH profile supplied by the teacher **2026-12-05** (hyper-active, very energetic; some learners — a group — cannot yet read; kid-to-teen transition mindset), with language/foundations confirmed the same day ("the same as grade 8": Bisaya common language, English not solid, weak foundations). Guro and Bata simulations ran on this full profile.

## Files
- `planning-meeting.md` — planning meeting (all roles), scope decisions, Siyasat's quality criteria, DepEd YouTube check record.
- `ilaw-plan.md` / `ilaw-plan.docx` — ILAW in the teacher's format, 3 sessions.
- `lesson-ppt.pptx` (+ `lesson-ppt.pdf`, `build_ppt.py`) — the deck.
- `quiz.md` — Tanong's 10-item formative quiz.
- `summative-test.md` — Sukat's 25-item summative with TOS + 3-column key.
- `performance-task.md` — "The Feldman Evaluation" PT + rubric.
- `student-notes.md` / `student-notes.docx` (+ `build_docs.py`) — guided notes; teacher key on a separate final page.
- `video/` — chaptered episode (3 chapters), `captions.srt`, `weekly-segment-map.txt`, `weekly-build-plan.json`, build/render scripts + content module.
- `guro-simulation-report.md`, `bata-simulation-report.md` — tester simulations on the supplied profile.

## DepEd YouTube check (done before the deck; also in planning-meeting.md)
No DepEd TV / MELC-based YouTube lesson on Feldman's Model / Grade 7 art criticism was found (searches 2026-12-05). Closest verified related lesson: "Grade 7 Music & Arts: Contemporary Southeast Asian Art (Term 1, Week 3)" — https://www.youtube.com/watch?v=8jEiuL9E8js (background viewing). The week's spine is the DepEd Q4 L4/L5 exemplar content (Feldman steps verbatim; Starry Night and TORNEO Komedya ng San Dionisio worked examples; Biag ni Lam-Ang task).

## Siyasat Gate — Week 5 Package (2026-12-05)

**VERDICT: PASS** (with untested scope stated below; no criterion waived).

**ILAW — PASS.** Teacher's format: 7-row header (Designed by blank, section blank, "3 sessions · 50 minutes each (150 minutes total)", AI declaration naming Muse/desciple per DO 016 s. 2026); one framework table (FRAMEWORK COMPONENTS | SESSION 1 | SESSION 2 | SESSION 3) with I/L/A/W groups and the template's intro paragraphs; Flows total 45 min each in timed segments ending with an exit check; session totals honestly fit 50 min including the settling beats written into the Pre-Lesson and Flow; appendix cards/strips/sheets + teacher key; final line exactly "Prepared by ______ Date ______ Checked by ______ Date ______".

**Deck — PASS after fixes.** Programmatic verification (python-pptx): **81 slides; minimum text run 24pt; SAY/ASK/POINT AT notes on all 81 slides; NON-READER ROUTE on all 81; BISAYA BRIDGE lines on 25 slides.** Both standards verbatim on slide 2; integrative-art definition verbatim on slide 4; Feldman's four steps taught verbatim (slides 15, 25, 39, 42). No fake picture of The Starry Night or any named artwork — word-pictures and labeled schematic diagrams only. Render-checked (LibreOffice → PNG) on slides 2, 19, 42, 45, 57: defect found and fixed — 30 over-long WRITE THIS strips wrapped and overflowed their strip; all shortened to fit one line and the deck re-rendered clean. Tester fixes applied (see below).

**Quiz — PASS.** 10 items, **6 LOTS / 3 MOTS / 1 HOTS**, labeled FORMATIVE — not for grading; feedback move per item; read-aloud administration note; **key re-solved from taught content only: 10/10 match**; answer positions distributed (A3/B3/C1/D3).

**Summative — PASS.** Recount: **25 items, 15 LOTS / 7 MOTS / 3 HOTS**; TOS table present and consistent with item topics; 3-column key (Item | Answer | Competency/Level); read-aloud administration note; **every key independently re-solved from taught content only: 25/25 match**; answer positions distributed across A–D (6/8/6/5).

**Performance task — PASS.** "The Feldman Evaluation": a complete four-step evaluation of one representative piece (learner's choice from the week's set, incl. the Komedya with music and dance elements required); rubric = the four Feldman components as criteria (per the exemplar), 4 criteria × 4 levels = **20 points**; **the exemplar's note is recorded in the task: the teacher settles the final grading method with the class**; DO 015 PT 60% basis stated; dictated/pair-scribed and oral routes built in for the non-reader group.

**Student notes — PASS.** Guided notes follow the deck session by session; blanks match the deck's WRITE THIS lines; standing pair read/scribe routine printed at the top; teacher key on a separate final page marked "TEACHER KEY — remove before printing".

**Video — PASS, both mandatory checks.**
- Episode: `video/mapeh7-term3-week5-music-arts-WEEKLY-episode.mp4`, **808.7 s total** — Ch. 1 (S1) 259.6 s (4:20), Ch. 2 (S2) 281.4 s (4:41), Ch. 3 (S3) 267.7 s (4:28). 36 segments, stills + hard cuts only, natural-teacher Taglish, low-vocabulary English, TTS speed 100, voice avocado_v2:MAI_03, per-sentence synthesis in each sentence's dominant language, **every segment Whisper-verified** (verify-build.json). Burned captions + `captions.srt` + segment map + build plan delivered. Caption merge uses the fixed form (`merged[-1:] = wrap2(...)`, verified in the copied builder, line 378).
- (a) `siyasat-video-gate.py` → **PASS, zero fails** (24,259 frames analyzed; stills + hard cuts confirmed). Final-episode loudness **−16.70 LUFS** (inside the −14 to −17 band; true peak −0.31 dB) after a +1.0 dB gain correction on the final mux — the proven builder's single-pass loudnorm landed at −17.69 LUFS, just below this brief's band, so the mux was corrected and the gate re-run on the corrected file: PASS (gate JSON saved beside the episode).
- (b) `caption-word-diff.py` → **PASS: 2,585 script words, 0 missing, 0 undeclared extra.**
- Production notes: three segments failed Whisper verification on the first build and were fixed build-side, never waived — v06 and v14 ran over the pace ceiling (3.72/3.73 wps) and were rewritten with longer, flowing sentences (final 3.59 and ≤3.6 wps, WER ≤0.12); v12's fragment-style sentences defeated Whisper (only its first sentences transcribed) and were rewritten as flowing sentences with the same taught content (final WER 0.12). All 36 final segments pass pace + WER.

**Tester simulations — run at the checked stage, BEFORE this gate, on the teacher-supplied profile.**
- **Guro red flags:** (1) S2's group evaluation could not start inside its 15 minutes (group-forming, roles, Sheet D distribution to a hyper-active class) → **FIXED** (Sheet D is handed out during the preceding model segment; roles assigned by row in 1 minute — written into the ILAW Flow; re-simulated S1 50, S2 50, S3 50, exits land). (2) S3's oral-to-teacher route did not scale to a full class in the 20-minute block → **FIXED jointly with Bata flag 1** (below). Watch item: the S1 trap game needs the teacher's firm stop signal — recorded, no change.
- **Bata red flags:** (1) Reading silently assumed in the S3/PT oral route → **FIXED** (dictation to the standing pair partner is now the primary route on the deck slide, in the ILAW, and in performance-task.md; oral-to-teacher moved to pair-share/PT time; NON-READER ROUTE on all 81 slides' notes; read-aloud notes on quiz + summative; per-step re-check clean). (2) Hard word "representative" unglossed → **FIXED** in the deck (competency slide now glosses it in plain words; the rest of the vocabulary sweep was already glossed at first use). (3) Bisaya-bridge check (rule 14): the verbatim Feldman definitions are the English-heaviest stretches → **FIXED** for the deck (BISAYA BRIDGE lines on 25 slides, including every definition slide); for the video, narration stays in the confirmed Taglish standard and the bridge is the teacher's pause-point move at check-point segments using those deck lines — disposition recorded in Bata's report.
- Per-persona item answering (majority / strong end / non-reader group via read-aloud): quiz 9–10, 10/10, 9–10; summative 23–25, 25/25, 22–25; no item unanswerable from taught content.

**Untested scope (stated plainly):** no human has watched the episode end-to-end or heard it in the real classroom (projector legibility, audibility untested); real section size and the class's actual reading spread are the teacher's to confirm in use; simulations are on the teacher's aggregate profile only (DO 003 — no learner data). The Komedya evaluation is built from the exemplar's described sample work (TORNEO Komedya ng San Dionisio) in words/cards — no performance video is included in the package.

**Teacher-owned gaps:** section name and class size (blanks stand); his name in the "Designed by" line if he wants it printed; **approval of the office-assigned Week 5 pacing**; **settling the PT's final grading method with the class** (exemplar note, recorded in performance-task.md); his own review/adaptation of the draft before use, as DO 016 requires. (The Grade 7 class profile is not a gap — supplied 2026-12-05.)
