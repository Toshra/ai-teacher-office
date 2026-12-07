# Package Index — Grade 7 MAPEH (Music and Arts), Term 3, Week 8
## "Production III: Finish, Trailer, Run-Through"

Teacher: Rhain Laurence P. Congayo · Grade 7 JHS · Section ____ (blank — teacher-owned)
Sessions: **S1 · Final Build and Rehearse** | **S2 · Build the Trailer** | **S3 · Full Run-Through** (3 sessions × 50 min)
**Scope:** Competency 5 (production completes): "Produce integrative creative works using relevant conventional, contemporary, and/or emerging concepts, processes, and/or practices in Music and Arts, showing an informed understanding of the customs and traditions of the Philippines and selected Southeast Asian countries." Week 8 = PRODUCTION III: groups finish their works, make a live 60-second trailer, and run the whole show once before Week 9's showcase "It's Showtime." **Pacing: office-assigned pacing, for teacher approval** (the BOW leaves weeks to the teacher).
**Class profile:** Grade 7 MAPEH profile supplied by the teacher **2026-12-05** (hyper-active, very energetic; some learners — a group — cannot yet read; kid-to-teen transition mindset), with language/foundations confirmed the same day ("the same as grade 8": Bisaya common language, English not solid, weak foundations). Guro and Bata simulations ran on this full profile.

## Files
- `planning-meeting.md` — planning meeting (all roles), scope decisions, Siyasat's quality criteria, DepEd YouTube check record.
- `ilaw-plan.md` / `ilaw-plan.docx` — ILAW in the teacher's format, 3 sessions.
- `lesson-ppt.pptx` (+ `lesson-ppt.pdf`, `build_ppt.py`) — the deck.
- `quiz.md` — Tanong's 10-item formative quiz.
- `summative-test.md` — Sukat's 25-item summative with TOS + 3-column key.
- `performance-task.md` — Week 8 PT (finished work at run-through standard + live 60-second trailer) + rubric.
- `student-notes.md` / `student-notes.docx` (+ `build_docs.py`) — guided notes; teacher key on a separate final page.
- `video/` — chaptered episode (3 chapters), `captions.srt`, `weekly-segment-map.txt`, `weekly-build-plan.json`, build/render scripts + content module.
- `guro-simulation-report.md`, `bata-simulation-report.md` — tester simulations on the supplied profile.

## DepEd YouTube check (done before the deck; also in planning-meeting.md)
No DepEd TV / MELC-based YouTube lesson on creative-work production or trailer-making for Grade 7 Music & Arts was found (searches 2026-12-05). Closest verified related lesson: "Grade 7 Music & Arts: Contemporary Southeast Asian Art (Term 1, Week 3)" — https://www.youtube.com/watch?v=8jEiuL9E8js (background viewing). The week's spine is the program brief: Competency 5, the four-lens table and integrative-art definition (DepEd Q4 L1 exemplar), the 60-second group trailer (DepEd Q4 L5 exemplar), and the groups' own Week 4 Creative-Work Plans as revised in Week 7. The trailer is designed **device-free** (live performance + picture-led plan sheet); filming is recorded as the teacher's option only, never a requirement.

## Siyasat Gate — Week 8 Package (2026-12-05)

**VERDICT: PASS** (with untested scope stated below; no criterion waived).

**ILAW — PASS.** Teacher's format: 7-row header (Designed by blank, section blank, "3 sessions · 50 minutes each (150 minutes total)", AI declaration naming Muse/desciple per DO 016 s. 2026); one framework table (FRAMEWORK COMPONENTS | SESSION 1 | SESSION 2 | SESSION 3) with I/L/A/W groups and the template's intro paragraphs; Flows total 45 min each in timed segments ending with an exit check; session totals honestly fit 50 min including settling beats in the Pre-Lesson/Flow; appendix cards/sheets/strips + teacher key; final line exactly "Prepared by ______ Date ______ Checked by ______ Date ______".

**Deck — PASS.** Programmatic verification (python-pptx): **85 slides; minimum text run 24pt; SAY/ASK/POINT AT notes on all 85 slides; NON-READER ROUTE on all 85; BISAYA BRIDGE lines on 21 slides.** Both standards verbatim on slide 2; integrative-art definition verbatim on slide 4. No AI images of named real artworks and no unlicensed photos — original shape visual panels only. Render-checked (LibreOffice → PDF/PNG) on slides 2, 30, 60: no overflow or clipping found.

**Quiz — PASS.** 10 items, **6 LOTS / 3 MOTS / 1 HOTS**, labeled FORMATIVE — not for grading (with "formative" explained in plain words in the header); feedback move per item; read-aloud administration note; **key re-solved from taught content only: 10/10 match**; answer positions distributed (A2/B3/C2/D3).

**Summative — PASS.** Recount: **25 items, 15 LOTS / 7 MOTS / 3 HOTS**; TOS table present and consistent with item topics; 3-column key (Item | Answer | Competency/Level); read-aloud administration note; **every key independently re-solved from taught content only: 25/25 match**; answer positions distributed across A–D (6/7/6/6).

**Performance task — PASS.** "Production III: The Finished Work + The Live 60-Second Trailer": rubric criteria drawn from Competency 5's own words (informed understanding of the custom/tradition in the finished work · integration of art forms · technique/process quality · trailer clarity and hook · readiness against the plan/timeline), 5 criteria × 4 levels = **20 points**; DO 015 PT 60% basis stated; device-free live trailer with picture-led plan sheet; oral-first planning, memorized titles/invitations, and roles that never depend on reading built in for the non-reader group.

**Student notes — PASS.** Guided notes follow the deck session by session; blanks match the deck's WRITE THIS lines; standing pair read/scribe routine printed at the top; teacher key on a separate final page marked "TEACHER KEY — remove before printing".

**Video — PASS, both mandatory checks.**
- Episode: `video/mapeh7-term3-week8-music-arts-WEEKLY-episode.mp4`, **750.5 s total** — Ch. 1 (S1) 265.4 s (4:25), Ch. 2 (S2) 253.4 s (4:13), Ch. 3 (S3) 231.7 s (3:52). Chapter 3 runs slightly under the ~4-minute guide because Session 3 is a procedural run-through day and the chapter was not padded (office rule: never pad). 32 segments, stills + hard cuts only, natural-teacher Taglish, low-vocabulary English, TTS speed 100, voice avocado_v2:MAI_03, per-sentence synthesis in each sentence's dominant language, **every segment Whisper-verified** (verify-build.json). Burned captions + `captions.srt` + segment map + build plan delivered. Caption merge uses the fixed form (`merged[-1:] = wrap2(...)`, verified in the copied builder, line 378).
- (a) `siyasat-video-gate.py` → **PASS, zero fails** (22,515 frames analyzed; stills + hard cuts confirmed; gate JSON saved beside the episode).
- (b) `caption-word-diff.py` → **PASS: 2,636 script words, 0 missing, 0 undeclared extra.**
- Loudness: final episode **−16.87 LUFS** (inside the −14 to −17 band) after a +0.8 dB gain correction on the final mux — the single-pass loudnorm landed at −17.66 LUFS, just below this brief's band, so the mux was corrected and both checks re-run on the corrected file.
- Production notes: five segments failed Whisper pace verification on early builds and were fixed build-side, never waived — v11_exit1 rewritten English-dominant (WER 0.75 → 0.01), v13_what / v29_fixlist / v30_store rewritten with shorter sentences and added Tagalog recap sentences until all 32 segments passed pace (≤3.6 wps) + WER. The build was interrupted twice by environment restarts/resource contention with a parallel build and was resumed from cached verified segments each time; no segment was accepted unverified.

**Tester simulations — run at the checked stage, BEFORE this gate, on the teacher-supplied profile.**
- **Guro red flag (found, FIXED by design, with a teacher-owned watch item):** S3's 30-minute run-through block fits ~6 groups × ~4-minute works + ~1-minute transitions; more/longer groups would overflow and kill the exit check. Fix written into the package: every work is timed in S1's rehearsal (teacher knows the total before S3), "cut, don't rush" taught as the timing fix, actual times recorded on the run-through sheet; if the class exceeds the block, the fix-list/storage beats move to Week 9's opening and the exit check is taken orally during storage. Re-simulated at 6 groups: S1 50, S2 50, S3 50, exits land. Group count is the teacher's fact (blank in the package) — recorded as his watch item, not silently passed.
- **Bata red flags (both FIXED at build stage):** (1) Hard word "formative" unexplained → quiz header now explains it in plain words; exit slides read "practice only — not graded." (2) Trailer plan sheet as first sketched assumed silent reading → shipped sheet is picture-led with oral-first planning and partner/scribe marking; NON-READER ROUTE on all 85 slides' notes; read-aloud notes on quiz + summative; per-step re-check clean. Bisaya-bridge check (rule 14): BISAYA BRIDGE lines on 21 deck slides including the standards/competency and trailer-rules slides; video narration stays in the confirmed Taglish standard with the teacher's deck bridge lines as the pause-point move — disposition recorded in Bata's report.
- Per-persona item answering (majority / strong end / non-reader group via read-aloud): quiz 9–10, 10/10, 9–10; summative 23–25, 25/25, 22–25; no item unanswerable from taught content.

**Untested scope (stated plainly):** no human has watched the episode end-to-end or heard it in the real classroom (projector legibility, audibility untested); the real state of each group's Week 7 work and Week 4 plans (the package teaches against them as delivered in Weeks 4/7, it cannot verify them); real section size, group count, and the class's actual reading spread are the teacher's to confirm in use (see the Guro watch item); simulations are on the teacher's aggregate profile only (DO 003 — no learner data).

**Teacher-owned gaps:** section name and class size (blanks stand); his name in the "Designed by" line if he wants it printed; **approval of the office-assigned Week 8 pacing**; whether to film trailers if devices are available (his option only); his own review/adaptation of the draft before use, as DO 016 requires. (The Grade 7 class profile is not a gap — supplied 2026-12-05.)
