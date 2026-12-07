# Package Index — Science 8 · Term 3 · Week 8: Work and Power

**Scope:** Q4 BOW targets 18–23 (define work; state conditions; give examples of work done; define power; state the work–power relationship; give examples of differences in power output). Source exemplar: Lesson 4 of 8 (Work and Power, Bua-ay; reviewed Auditor) + its LAS Activities 4.1–4.5, local copies in `~/workspace/teacher-office-study/sources/`. Week 9 (targets 24–27, mechanical energy) is a separate package.

## Contents
- `ilaw-plan.md` + `ilaw-plan.docx` — ILAW in the teacher's format (7-row header, Designed by Teacher/s BLANK, Section ____, one framework table, Sessions 1–5, Diagnosis row, appendix case cards A–D + teacher key, signature line).
- `lesson-ppt-weekly.pptx` — ONE deck, **79 slides**, speaker notes on every slide (SAY / ASK / POINT AT), WRITE THIS strips, References slide last.
- `quiz.md` — formative, 10 items, **6 LOTS / 3 MOTS / 1 HOTS**, every item tagged with level, LO, teaching decision, feedback move; header states results are NOT for grade computation (DO 015, s. 2026).
- `summative-test.md` — 25 items, **15 / 7 / 3**, full TOS table, key + distractor rationale per MC item, scoring guide for constructed response.
- `student-notes.md` + `student-notes.docx` — learner notes with fill-in worked examples.
- `video/` — chaptered episode (below) + `captions.srt` + `weekly-segment-map.txt` + gate `.json` + build/render scripts and logs.
- Build scripts: `content8.py`, `build_pptx.py`, `build_docx.py`, `recount.py`.

## Session split (ILAW = deck = video chapters)
1. Work — the physics meaning (definition, W = Fd, two conditions, Activity 4.1 WORK/NO WORK)
2. Direction matters — the cosθ ladder as three pictured cases first (0° max positive, 90° zero, 180° max negative), formula second; block problem; Activity 4.3 block pull
3. Negative work and the kWh trap (friction/gravity negative work; kWh = energy, not power)
4. Power — the rate of doing work (P = W/t, P = Fv; Nathan vs Jesse; Hannah)
5. Your own power, and the elevator (Activity 4.4 stair climb; elevator + Activity 5 with corrected keys; bridge line to Week 9 only)

## Planning-meeting note
desciple (chair) + Siyasat + Ilaw, Tanghal, Tanong, Sukat, Lente. Siyasat's quality criteria for this week, set in the meeting: (1) no printed exemplar key may be copied where the roadmap flags it — Joshua item must key 240 J, Activity 5 Q1b must key 288 W; (2) cosθ taught as three pictured cases before the formula; (3) computation is ONE strand of the summative, not the whole paper (BOW verbs are define/state/explain); (4) all nine roadmap misconceptions designed against, each mapped to its correcting session in the ILAW Diagnosis row; (5) video chapters ≈7–9 min of genuine teaching or the shortfall is flagged, never padded; (6) scripted Siyasat gate PASS required, no waivers.

## Binding corrections applied (verified against the roadmap)
- Lesson 4 formative Q1 (Joshua, 120 N × 2 m): keyed **240 J (d)** — printed key b (120 J) is WRONG.
- Activity 5 Q1b (swimmer, 144 J/stroke at 120 strokes/min): keyed **288 W** — printed 168 W is WRONG.
- Block example (exemplar prints NO solutions): office key used — applied **200 J**, friction **−100 J**, normal **0 J**, gravity **0 J**, net **100 J**.
- Elevator (exemplar prints NO solutions): office key — 75 kg × 4.6 m → **3,381 J / −3,381 J**; 1,000 kg × 100 m at 4 m/s → t = **25 s**, W = **980,000 J**, P = **39,200 W**.
- Verified-clean values reused as-is: Hannah 102.9 J / 51.45 W; Activity 4.1 key YES/YES/NO/YES/NO/NO/NO/NO; Activity 5 Q1a 144 J, Q2a 13.1 s, Q2b 5.54 m, Q3 3,640 J / 242.7 W.
- DepEd YouTube check (standing rule): no official DepEd TV lesson for this topic (roadmap session 24); exemplar resources (Physics Classroom, UCLA, LibreTexts, TeachEngineering) used first and recorded on the References slide. Nash trap avoided: Lesson 4 exemplar taken from the local portal copy, never from Nash's "Q4 W4" Drive title (which links to Lesson 3).

## Three-stage checking record
1. **Maker self-checks:** recount.py — quiz 10 items 6/3/1 OK; summative 25 items 15/7/3 OK, every item logged to one TOS cell. Deck audit (python-pptx): 79 slides, notes on all 79, 0 runs <24 pt outside the References slide (4 runs at 20 pt, References only — allowed). ILAW format checked against the teacher's template (header rows, blank Designed-by, signature line).
2. **Cross-checks:** all binding values above re-verified against the roadmap's hand-checked figures at build time; misconception mapping in the Diagnosis row matches the roadmap's nine; Bislig beats present (rice sack up stairs, jeepney climbing a hill, banca against current, water pump to hillside tank, chainsaw vs handsaw).
3. **Siyasat gate (scripted):** `siyasat-video-gate.py` on the final episode with captions + segment map — **PASS**, zero fails, 55,916 frames analyzed (gate .json beside the mp4).

## Video
- File: `video/science8-term3-week8-work-and-power-WEEKLY-episode.mp4` — 1280×720@30, stills + hard cuts only, burned captions + `captions.srt` (665 cues), loudness inside the gate's −19..−14 LUFS band.
- Narration: confirmed standard — natural-teacher Taglish, low-vocabulary English for terms/steps, TTS speed 100, voice avocado_v2:MAI_03, sentence-by-sentence with per-sentence language. **Basag check: all 55 segments Whisper-verified** (pace window + WER ≤ 0.45; number-normalized check used on 2 segments per the Week 1 v3 precedent, transcripts inspected). Zero clipped samples in the final file (final peak −1.38 dB; one raw segment, v10b_slowblock, had a single clipped sample pre-normalization — removed by the render loudnorm, verified on the final mp4).
- **Duration: 1,863.9 s (31.1 min). Chapter lengths: S1 324.0 s (5.4 min) · S2 339.1 s (5.7 min) · S3 369.6 s (6.2 min) · S4 414.1 s (6.9 min) · S5 417.1 s (7.0 min).** FLAGGED per the brief's honest-coverage rule: S1–S3 fall short of the ≈7–9 min chapter standard. The narration was already expanded once with genuine teaching (units/joule scale, FBD reading, cosine practice, brake/downhill/ferry cases, electric-bill kWh, horsepower, pump race, safety) — no padding or repeated filler was added to chase the number, so the actual lengths are reported here instead.

## Siyasat verdict
**PASS** — documents (recounts, deck audit, ILAW format, binding keys) and scripted video gate (PASS, zero fails) all evidenced above.

## Untested scope (stated plainly)
- Nobody has watched the full 31-minute episode end to end; the gate is scripted (decode, per-frame diffs, silence, loudness, specs), not a human viewing.
- The deck has not been projected in a classroom; projector legibility of diagrams is untested.
- Learner-facing items have not been piloted with the class; difficulty is by design against the roadmap misconceptions only.
- Board visibility: this build's handoffs/verdict could not be posted to the office board (ai-office-with-omniroute) from the builder session — `artifact.invoke_action` is not available in the subagent tool list (verified by a direct call). The exact missed writes were listed in the builder's final report for desciple to post.

## Caption repair (2026-12-03)
Cross-week caption audit (independent script-vs-caption word diff, same method as Siyasat's Week 9 check): the delivered captions were silently dropping words — script 5,299 words vs 5,288 caption words, **11 words missing** across 8 segments (v04b_why3, v07b_cosine, v10_block2, v14_gravityneg, v15b_ferry, v23_fv, v25b_safety, v28b_strokes). Cause confirmed identical to Week 9: the caption chunker's merge step kept only the first wrapped group (`wrap2(...)[0]`), discarding the rest of any merged chunk. Repair: builder patched to the Week 9 fix (`merged[-1:] = wrap2(...)`), captions regenerated from the existing narration script (**audio untouched — no re-voicing**), only the affected segments re-rendered, episode rebuilt. Builder patched: video/build_video.py. Pre-repair captions kept at video/captions-pre-audit.srt. Post-repair diff: **5,299 script words = 5,299 caption words, 0 missing**. Siyasat scripted video gate re-run on the rebuilt episode: **PASS, zero fails, 55,916 frames analyzed, median diff 0.0**. Duration unchanged: 1,863.9 s (31:06).
