# Package Index — Grade 7 MAPEH (Music and Arts), Term 3, Week 3
## "Old Roots, New Art: How Tradition Lives Inside Today's Arts"

Teacher: Rhain Laurence P. Congayo · Grade 7 JHS · Section ____ (blank — teacher-owned)
Sessions: **S1 · Tradition in today's performing arts** | **S2 · Tradition in today's visual arts** | **S3 · Trace the root, defend the link** (3 sessions × 50 min)
**Scope:** Competency 2 (DepEd Q4 L2): "Discuss the influence of traditional concepts, principles, beliefs, traditions, and/or ideas on contemporary performing and visual art forms." **Pacing: office-assigned pacing, for teacher approval** (the BOW leaves weeks to the teacher).
**Class profile:** Grade 7 MAPEH profile supplied by the teacher **2026-12-05** (hyper-active, very energetic; some learners — a group — cannot yet read; kid-to-teen transition mindset), with language/foundations confirmed the same day ("the same as grade 8": Bisaya common language, English not solid, weak foundations). Guro and Bata simulations ran on this full profile.

## Files
- `planning-meeting.md` — planning meeting (all roles), scope decisions, Siyasat's quality criteria, DepEd YouTube check record.
- `ilaw-plan.md` / `ilaw-plan.docx` — ILAW in the teacher's format, 3 sessions.
- `lesson-ppt.pptx` (+ `lesson-ppt.pdf`, `build_ppt.py`) — the deck.
- `quiz.md` — Tanong's 10-item formative quiz.
- `summative-test.md` — Sukat's 25-item summative with TOS + 3-column key.
- `performance-task.md` — "Roots Tracker" PT + rubric.
- `student-notes.md` / `student-notes.docx` (+ `build_docs.py`) — guided notes; teacher key on a separate final page.
- `video/` — chaptered episode (3 chapters), `captions.srt`, `weekly-segment-map.txt`, `weekly-build-plan.json`, build/render scripts + content module.
- `guro-simulation-report.md`, `bata-simulation-report.md` — tester simulations on the supplied profile.

## DepEd YouTube check (done before the deck; also in planning-meeting.md)
No DepEd TV / MELC-based YouTube lesson specifically on the Q4 Lesson 2 (Week 3) topic was found (searches 2026-12-05). Closest verified related lesson: "Grade 7 Music & Arts: Contemporary Southeast Asian Art (Term 1, Week 3)" — https://www.youtube.com/watch?v=8jEiuL9E8js (background viewing). The week's spine is the official DepEd Q4 Lesson 2 exemplar plus the office-verified content anchors.

## Siyasat Gate — Week 3 Package (2026-12-05)

**VERDICT: PASS** (with untested scope stated below; no criterion waived).

**ILAW — PASS.** Teacher's format: 7-row header (Designed by blank, section blank, "3 sessions · 50 minutes each (150 minutes total)", AI declaration naming Muse/desciple per DO 016 s. 2026); one framework table (FRAMEWORK COMPONENTS | SESSION 1 | SESSION 2 | SESSION 3) with I/L/A/W groups and the template's intro paragraphs; Flows total 45 min each in timed segments ending with an exit check; session totals honestly fit 50 min including the settling beats written into the Pre-Lesson and Flow; appendix cards/strips/sheet + teacher key; final line exactly "Prepared by ______ Date ______ Checked by ______ Date ______".

**Deck — PASS after fixes.** Programmatic verification (python-pptx): **78 slides; minimum text run 24pt; SAY/ASK/POINT AT notes on all 78 slides; NON-READER ROUTE on all 78; BISAYA BRIDGE lines on 20 slides.** Both standards verbatim on slide 2; integrative-art definition verbatim on slide 4; original shape-built visuals only (no photos, no AI images of named artworks). Render-checked (LibreOffice → PNG) on slides 2, 29, 72: defects found and fixed — eyebrow/title overlap (eyebrow shortened, title lowered), bullet overlap on long-bullet slides (dynamic line spacing; standards slide set full-width), one off-slide artifact removed. Tester vocabulary fixes applied ("choreographer" and "indigenous" glossed at first use).

**Quiz — PASS.** 10 items, **6 LOTS / 3 MOTS / 1 HOTS**, labeled FORMATIVE — not for grading; feedback move per item; read-aloud administration note; **key re-solved from taught content only: 10/10 match**; answer positions distributed.

**Summative — PASS.** Recount: **25 items, 15 LOTS / 7 MOTS / 3 HOTS**; TOS table present and consistent; 3-column key (Item | Answer | Competency/Level); read-aloud administration note; **every key independently re-solved from taught content only: 25/25 match**; answer positions distributed across A–D (5/10/6/4).

**Performance task — PASS.** "Roots Tracker": one page, drawing + labels + short explanation naming the traditional concept and how it changed, one piece of lesson evidence; oral/partner-scribed route built in for the non-reader group; rubric criteria from Competency 2's own words, 4 criteria × 4 levels = **20 points**; DO 015 PT 60% basis stated.

**Student notes — PASS.** Guided notes follow the deck session by session; blanks match the deck's WRITE THIS lines; standing pair read/scribe routine printed at the top; teacher key on a separate final page marked "TEACHER KEY — remove before printing".

**Video — PASS, both mandatory checks.**
- Episode: `video/mapeh7-term3-week3-music-arts-WEEKLY-episode.mp4`, **709.3 s total** — Ch. 1 (S1) 238.4 s (3:58), Ch. 2 (S2) 240.3 s (4:00), Ch. 3 (S3) 230.6 s (3:51). 39 segments, stills + hard cuts only, natural-teacher Taglish, low-vocabulary English, TTS speed 100, voice avocado_v2:MAI_03, per-sentence synthesis in each sentence's dominant language, **every segment Whisper-verified** (verify-build.json; re-renders needed for v03, v08, v22, v28b — all final segments pass pace + WER). Burned captions + `captions.srt` + segment map + build plan delivered. Caption merge uses the fixed form (`merged[-1:] = wrap2(...)`, verified in the copied builder, line 378).
- (a) `siyasat-video-gate.py` → **PASS, zero fails** (21,278 frames analyzed; stills + hard cuts confirmed). Final-episode loudness **−16.96 LUFS** (inside the −14 to −17 band; true peak −0.48 dB) after a two-pass loudnorm + 0.8 dB trim on the final mux — the proven builder's single-pass loudnorm landed at −18.06 LUFS, inside the gate's band but below this brief's band, so the mux was corrected and the gate re-run on the corrected file: PASS again (see video/gate-rerun.log).
- (b) `caption-word-diff.py` → **PASS: 2,130 script words, 0 missing, 0 undeclared extra.**
- Production notes: the TTS service deterministically refuses three sentence shapes (lone "Next stop, Cambodia.", lone "Cambodia.", lone "Khene?") — reworded without content change ("Next, we go to Cambodia." / "It is Cambodia." / "And the khene?"), recorded here; v22's fragment-style sentences defeated Whisper verification and were rewritten as flowing sentences (same taught content); v08's narration was rewritten with longer words to meet the pace check; three genuine content segments (fusion map of SEA, why artists keep the root, choosing a provable work — all carried in the deck) were added so chapters meet the ~4-minute aim instead of ~3:35 — no padding.

**Tester simulations — run at the checked stage, BEFORE this gate, on the teacher-supplied profile.**
- **Guro red flags:** (1) S2's first ~27 min seated for a hyper-active class → **FIXED** (S2 hook is now a stand-and-hold-up card beat written into the ILAW Flow; longest seated stretch ~12 min; re-simulated S1 50, S2 50, S3 50, exits land). (2) Tracker cannot finish inside S3's 15-min pair block → **FIXED by design** (S3 produces the draft; completion/presentation is the PT's own time, stated in ILAW + performance-task.md; re-simulated clean). Watch item: physical stations instead of desk-standing in S1 requires trimming Discuss ~3 min.
- **Bata red flags:** (1) Reading silently assumed in first-pass activity slides → **FIXED** (NON-READER ROUTE on all 78 slides' notes; read-aloud notes on quiz + summative; PT oral/scribe route; notes pair routine; per-step re-check clean). (2) Hard words "choreographer" and "indigenous" unglossed → **FIXED** in deck (and already glossed in summative item 17); one residual instance of "indigenous" in video segment v04 is carried by context and glossed in the deck/notes/quiz used alongside — recorded in Bata's report, not hidden. (3) Bisaya-bridge check (rule 14): English-carried biography/credit stretches → **FIXED** for the deck (BISAYA BRIDGE lines on 20 slides); for the video, narration stays in the confirmed Taglish standard and the bridge is the teacher's pause-point move at check-point segments using those deck lines — disposition recorded in Bata's report.
- Per-persona item answering (majority / strong end / non-reader group via read-aloud): quiz 9–10 and 10/10; summative 23–25 and 25/25; no item unanswerable from taught content.

**Untested scope (stated plainly):** no human has watched the episode end-to-end or heard it in the real classroom (projector legibility, audibility untested); real section size and the class's actual reading spread are the teacher's to confirm in use; simulations are on the teacher's aggregate profile only (DO 003 — no learner data).

**Teacher-owned gaps:** section name and class size (blanks stand); his name in the "Designed by" line if he wants it printed; **approval of the office-assigned Week 3 pacing**; his own review/adaptation of the draft before use, as DO 016 requires. (The Grade 7 class profile is not a gap — supplied 2026-12-05.)
