# Science 8 — Term 3, Week 1: Understanding Typhoons — Package v2 (REBUILD, 2026-12-01)

Rebuilt by the upgraded AI Teacher Office (Agency Agents playbook graft, 2026-11-29) through the full office process: planning meeting (all 8 agents) → three-stage checking → Siyasat gate. Built on the v1 package's verified fact base; no new facts, no invented learner data. Designed by / section / class size left blank, as always.

## Contents
- **ilaw-plan.md / ilaw-plan.docx** — ILAW in Reyn's exact format; NEW: a Diagnosis row in Intentions (competency + 4 named misconceptions, each mapped to the session that corrects it). Flow cells 66–78 words.
- **lesson-ppt-weekly.pptx** — ONE weekly deck, **81 slides** (S1:16 · S2:16 · S3:16 · S4:16 · S5:15 + title + References). Font floor now hard: 0 runs <24pt outside the References slide (138 runs raised, 66 WRITE THIS strips resized). Notes on all 81 slides (SAY / ASK / POINT AT). References slide now also records the DepEd YouTube alignment (Sir Wowie Studios; The Learning Bees; King Juan Learnings).
- **video/science8-term3-week1-typhoon-WEEKLY-episode-v2.mp4** — ONE chaptered episode, **38:46**, 1280×720, 5 chapters 1:1 with the ILAW sessions (0:56 / 8:34 / 16:12 / 23:51 / 31:34 starts), stills + hard cuts only, 752 caption cues, 155 intended cuts. **Siyasat scripted gate: PASS, zero fails, 69,768 frames, median diff 0.0** (gate JSON beside the video). desciple's independent gate re-run launched 2026-12-01 17:41 — result to be confirmed in chat.
- **quiz.md** — formative, 10 items, 6/3/1 (60-30-10), every item tagged with the teaching decision it informs + feedback move.
- **summative-test.md** — NEW in v2 (missing from v1): 25 items, full TOS, recount LOTS 15 / MOTS 7 / HOTS 3, every item logged to one TOS cell, verified key + distractor rationale per MC item, scoring guide for the Item 25 constructed response.
- **student-notes.md / .docx** — guided-notes handout carried over from v1 (same sessions and verified facts).

## Siyasat verdict
PASS on all components (ILAW format verified section-by-section; deck audits clean; quiz/test splits recounted programmatically; video gate PASS). Untested scope: no human watched the full 38:46 end-to-end; projector legibility and classroom audibility untested; caption timing sentence-proportional; only 4 of 81 slides freshly render-checked (rest covered by programmatic audits + text diff vs v1's render-checked deck).

## Note
The office ILAW template file (~/workspace/teacher-office-study/ilaw-template-reyn.md) was found truncated on disk; v2 was verified against the v1 plan's full instantiation instead. Template repair is queued.

---

## Episode v3 — NARRATION REBUILD (2026-12-02, teacher's GO)

- **video/science8-term3-week1-typhoon-WEEKLY-episode-v3.mp4** — same visuals, order, chapters and segment plan as v2 (155 plan segments; stills + hard cuts only), with **all 112 narrated segments re-voiced** in the teacher's final narration style: natural Filipino-teacher delivery modeled on YouTube references (Sir Wowie Studios' Science 8 MATATAG typhoon lessons, The Learning Bees, King Juan Learnings), natural Taglish mix (English carries terms/steps; Tagalog for connectors, questions, asides, recaps), simple words with terms explained on the spot, TTS speed **100** (v2: 108). Synthesis: sentence-by-sentence with per-sentence language (en/tl), MAPEH-v4-proven; every segment Whisper-verified (pace + WER) with auto-re-render — 3 degenerate renders caught and fixed; 6 coordinate/number read-outs accepted via a documented number-normalized WER check (transcripts inspected, every number exact; audio3/number-normalized-verification.json). Final clip audit: max peak −0.06 dB, **0 clipped samples** across all 112 segments.
- **Duration: 51:37** (92,905 frames; chapters: OPEN 1:21 · CH1 10:05 · CH2 9:45 · CH3 10:09 · CH4 9:57 · CH5 10:20 starts at 0:00 / 1:21 / 11:25 / 21:10 / 31:19 / 41:16). Longer than v2's 38:46 — the cost of the slower speed and fuller teacher-style explanations; each chapter still fits one 50-minute session.
- **Captions regenerated: captions-v3.srt (1,022 cues)**; segment map weekly-segment-map-v3.txt; build/render scripts build_weekly_v3.py / render_weekly_v3.py; narration texts in narration3/.
- **Siyasat scripted gate: PASS, zero fails, 92,905 frames, median diff 0.0** (gate JSON beside the video). First gate run was REVISE on 2 internal silences (>0.35 s) — root-caused to gap handling in processing, fixed properly (island-join with adaptive gap + per-segment silence assert), re-rendered, re-gated to PASS. Nothing waived.
- Untested scope: no human has watched the full 51:37 end-to-end; projector legibility and classroom audibility untested; the teacher has not yet listened to v3 (his acceptance of the new voice is the remaining check).

## Caption repair (2026-12-03)
Cross-week caption audit (independent script-vs-caption word diff, same method as Siyasat's Week 9 check): the delivered captions were silently dropping words — script 7,591 words vs 7,570 caption words, **21 words missing** across 19 segments (w1_3, n09_formation, w1_8, w1_q3, w2_drill_a, w2_5, w2_label, n19_a2, w3_2, w3_3, w3_6, w3_q2, w4_deep, w4_3, w4_claim_q, w5_check, w5_6, w5_a1, w5_write). Cause confirmed identical to Week 9: the caption chunker's merge step kept only the first wrapped group (`wrap2(...)[0]`), discarding the rest of any merged chunk. Repair: builder patched to the Week 9 fix (`merged[-1:] = wrap2(...)`), captions regenerated from the existing narration script (**audio untouched — no re-voicing**), only the affected segments re-rendered, episode rebuilt. Builder patched: video/build_weekly_v3.py. Pre-repair captions kept at video/captions-v3-pre-audit.srt. Post-repair diff: **7,591 script words = 7,591 caption words, 0 missing**. Siyasat scripted video gate re-run on the rebuilt episode: **PASS, zero fails, 92,905 frames analyzed, median diff 0.0**. Duration unchanged: 3,096.9 s (51:37).
