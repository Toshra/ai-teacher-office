# Package Index — Grade 7 MAPEH (Music and Arts), Term 3, Week 10
## "Judge Our Own Work: Evaluate, Revise, and Build the Portfolio"

Teacher: Rhain Laurence P. Congayo · Grade 7 JHS · Section ____ (blank — teacher-owned)
Sessions: **S1 · Judge our own work (Feldman on our own showcase work)** | **S2 · Fix one thing (revision)** | **S3 · Build the portfolio** (3 sessions × 50 min)
**Scope:** DepEd BOW Term 3 Music and Arts **Competencies 4 + 5** — evaluate their creative work based on the conventions/criteria of the integrative creative works; produce integrative creative works showing an informed understanding of customs and traditions. Week 10 = judge the Week 9 showcase work, fix one thing, keep the evidence. **Pacing: office-assigned pacing, for teacher approval** (the BOW leaves weeks to the teacher).
**Class profile:** Grade 7 MAPEH profile supplied by the teacher **2026-12-05** (hyper-active, very energetic; some learners — a group — cannot yet read; kid-to-teen transition mindset), with language/foundations confirmed the same day ("the same as grade 8": Bisaya common language, English not solid, weak foundations). Guro and Bata simulations ran on this full profile (see reports). The NON-READER ROUTE is built into the package from the start (deck speaker notes on 77/78 slides; read-aloud administration notes on quiz + summative; reflection may be written, dictated, or drawn + captioned; portfolio checklist picture-led and read aloud).

## Files
- `planning-meeting.md` — planning meeting (all roles), scope decisions, Siyasat's quality criteria, DepEd YouTube check record.
- `ilaw-plan.md` / `ilaw-plan.docx` — ILAW in the teacher's format, 3 sessions (+ `lesson-ppt.pdf` print copy of the deck).
- `lesson-ppt.pptx` — **78 slides** (`build_ppt.py`).
- `quiz.md` — Tanong's 10-item formative quiz + read-aloud administration note.
- `summative-test.md` — 25 items + TOS + 3-column key + read-aloud administration note.
- `performance-task.md` — portfolio + applied revision; rubric /20 from Competencies 4 + 5.
- `student-notes.md` / `.docx` — guided notes following the deck; teacher key on a separate final page marked "TEACHER KEY — remove before printing".
- `video/` — chaptered episode (3 chapters, one per session), `captions.srt`, `weekly-segment-map.txt`, `weekly-build-plan.json`, build/render scripts + content module.
- `guro-simulation-report.md`, `bata-simulation-report.md` — tester simulations on the teacher-supplied profile.

## DepEd YouTube check (done before the deck; also in planning-meeting.md)
No DepEd TV / MELC-based YouTube lesson specifically on evaluating one's own work, revision, or portfolio-building for Grade 7 Music and Arts was found (searches 2026-12-05). The deck's spine is the official DepEd material verified in the same searches: the MATATAG Music and Arts 7 Lesson Exemplar, Quarter 4, Lesson 5 (Weeks 6–8), whose objectives include "Evaluate others and their own integrative creative works," and the Quarter 4 Lesson 4 (Week 5) Learning Activity Sheet on Feldman's Model (both via the DepEd NCR LRMS portal), plus the office's Weeks 1, 4, 5, and 9 packages.

## Siyasat Gate — Week 10 (2026-12-05)

**VERDICT: PASS** (with untested scope stated below; no criterion waived).

**ILAW — PASS.** Teacher's format adapted to 3 sessions: 7-row header (Designed by Teacher/s blank, section blank, "3 sessions · 50 minutes each (150 minutes total)", AI declaration naming Muse/desciple per DO 016 s. 2026); one framework table (FRAMEWORK COMPONENTS | SESSION 1 | SESSION 2 | SESSION 3) with I/L/A/W groups and the template's intro paragraphs; Flows total 5 + 45 min per session in timed segments, each ending with an exit check (S3's exit-equivalent is the checklist check), segment times stated to include settling/transitions; appendix Cards A–C + sentence-frame strip + teacher key; final line exactly "Prepared by ______ Date ______ Checked by ______ Date ______". No invented learner data.

**Deck — PASS.** Programmatic verification (python-pptx): **78 slides; minimum text run 24pt; 0 runs without an explicit size; SAY/ASK/POINT AT notes on all 78 slides; NON-READER ROUTE in the notes of 77/78 slides (all but the title); BISAYA BRIDGE lines on 17 slides.** Both standards verbatim on slide 2 (checked against the brief word for word). All visuals are original shape-built diagrams (no photos, no AI images of named artworks). Render-checked via LibreOffice PDF (title, standards, content, check, and closing slides inspected): one defect found and fixed — the standards slide's WRITE THIS strip wrapped under LibreOffice font metrics; shortened and re-rendered clean.

**Quiz — PASS.** 10 items, plain MC, **6 LOTS / 3 MOTS / 1 HOTS**, labeled FORMATIVE — not for grading, feedback move per item in the key, read-aloud administration note. **Every key independently re-solved from taught content only: 10/10 match.**

**Summative — PASS.** Recount: **25 items, 15 LOTS / 7 MOTS / 3 HOTS**; TOS table present and consistent with the items; 3-column key (Item | Answer | Competency/Level); read-aloud administration note. **Every key independently re-solved from taught content only: 25/25 match.** Answer positions distributed (A7 · B5 · C7 · D6 — an initial B-heavy key of 11 was rebalanced by reordering options on 6 items, keys re-verified after the reorder).

**Performance task — PASS.** Real task in three parts (group Feldman evaluation of own work → one applied revision passing the Fixable Test → individual portfolio against the five-item checklist); rubric criteria built from Competencies 4 + 5's own words, 4 levels × 5 criteria = **20 points**, DO 015 PT 60% basis stated; non-reader access routes built in (read-aloud, picture-led checklist, reflection in written/dictated/drawn forms at equal value).

**Student notes — PASS.** Blanks match the deck's WRITE THIS lines and taught frames; read-aloud pair routine printed on the notes; teacher key on a separate final page marked "TEACHER KEY — remove before printing".

**Video — PASS, both mandatory checks.**
- Episode: `video/mapeh7-term3-week10-music-arts-WEEKLY-episode.mp4`, **827.8 s total** — Ch. 1 (S1) 281.4 s (4:41), Ch. 2 (S2) 269.2 s (4:29), Ch. 3 (S3) 277.2 s (4:37). 42 segments, stills + hard cuts only, natural-teacher Taglish with Bisaya lines woven in, low-vocabulary English, TTS speed 100, voice avocado_v2:MAI_03, per-sentence synthesis in each sentence's dominant language, **every segment Whisper-verified** (`audio/verify-build.json`: 42/42 ok, all final WER ≤ 0.45). Burned captions + `captions.srt` (341 cues) + segment map + build plan delivered. Builder copied from the proven Week 1 MAPEH builder; the caption-merge fix line (`merged[-1:] = wrap2(...)`) verified present in the copy (line 378).
- (a) `siyasat-video-gate.py` → **PASS, zero fails** (24,834 frames analyzed; loudness −16.4 LUFS, inside the −19 to −14 band; no frozen segments).
- (b) `caption-word-diff.py` → **PASS: 2,362 script words, 0 missing, 0 undeclared extra.**
- Production note: chapters first built at ≈3:04–3:19; nine genuine taught-content segments (Feldman practice, fix scenarios, model reflection, spiral recalls) were added — no padding — bringing every chapter into the ~4–7 min band.

**Tester simulations — run at the checked stage, BEFORE this gate, on the teacher-supplied profile.**
- **Guro red flags:** (1) S2 quick show whole-class sequential could not land for 8–12 groups inside its 6-minute segment → **FIXED** (partner-group quick-show rounds in the ILAW + PT amended; re-simulated, exit lands). (2) S3 Build squeezed (zero slack; the individually scored reflection most at risk) → **FIXED** (folders pre-distributed in the Pre-Lesson, Model 8→6 min, Build 20→22 min; re-simulated at 50 min with the checklist check intact).
- **Bata red flags:** (1) Quiz item 10's reading load on paper alone (majority stalls; non-reader group cannot access it) → **FIXED by the package's built-in route** (read-aloud administration + oral/pair-scribed answers are part of the item's delivery, and the deck/video pre-teach the exact discrimination); re-simulated per level with that route — majority and non-reader group both answer it. Standing condition recorded in Bata's report: the read-aloud administration is part of the item, not an optional extra. (2) No other red flags: vocabulary sweep clean (evaluate, evidence, revise, portfolio, reflection, checklist all explained in plain words at first use); per-persona item answering — quiz 10/10 (strong end), summative 25/25 (strong end), majority full access via the read-aloud routes; non-reader pass found a workaround for every written step; Bisaya-bridge disposition as in Week 1 (narration in the confirmed Taglish standard + teacher pause-point bridges from the deck's 17 BISAYA BRIDGE lines), stated in Bata's report, not waived.

**Untested scope (stated plainly):** no human has watched the episode end-to-end or heard it in the real classroom (projector legibility, audibility untested); real section size, group count, and the class's actual reading spread are the teacher's to confirm in use; whether every group's Week 9 work survived storage is untested — the S1 plan + sketches + walk-through route is the package's built-in fallback; simulations are on the teacher's aggregate profile only (DO 003 — no learner data).

**Teacher-owned gaps:** section name and class size (blanks stand); his name in the "Designed by" line if he wants it printed; **approval of the office-assigned Week 10 pacing**; his own review/adaptation of the draft before use, as DO 016 requires. (The Grade 7 class profile is not a gap — supplied 2026-12-05.)
