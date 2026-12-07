# Science 8 Term 3 — Weeks 2–11 BUILD BRIEF (shared by all week-builders)

Program: complete Science 8 Term 3 Weeks 2–11 as full weekly packages, matching Week 1 v2
(`~/workspace/teacher-office-trial/science8-term3-week1-v2/`) in structure and quality.
Master reference: `~/workspace/teacher-office-study/grade8-science-term3.md` (roadmap) — read your
week's section in full before building. Exemplar/LAS PDFs are local in
`~/workspace/teacher-office-study/sources/`. Playbooks: `~/workspace/teacher-office-study/playbooks/`
(ilaw, tanghal, tanong, sukat, lente, siyasat). ILAW template:
`~/workspace/teacher-office-study/ilaw-template-reyn.md`.

## Process (no shortcuts)
1. Planning meeting first — record it in package-index.md: desciple (chair) + Siyasat + the makers
   the job touches; Siyasat sets the week's quality criteria in the meeting note.
2. Build all components. 3. Three-stage checking, documented in package-index.md.
   Siyasat defaults NEEDS WORK until evidence proves PASS. Gate fails get fixed and re-rendered,
   never waived. No motion exception exists for Science — Lente is stills + hard cuts only.

## Package folder: ~/workspace/teacher-office-trial/science8-term3-weekN/ containing
- `ilaw-plan.md` + `ilaw-plan.docx`
- `lesson-ppt-weekly.pptx`
- `quiz.md` (formative, 10 items, 6/3/1)
- `summative-test.md` (25 items, TOS, 15/7/3)
- `student-notes.md` + `student-notes.docx`
- `video/` — episode mp4 + captions .srt + segment map + gate .json (mirror Week 1 v2/video layout)
- `package-index.md` — contents, planning-meeting note, checking record, Siyasat verdict,
  slide count, video duration, untested scope stated plainly.

## ILAW rules
Teacher's format exactly (template file): 7-row header (Lesson Title; Learning Area/s =
"Science · Term 3, Week N"; **Designed by Teacher/s BLANK**; Grade Level and Section =
"Grade 8 JHS · Section ____"; No. of Sessions = "5 sessions · 50 minutes each (250 minutes total)";
References; Declaration of AI Use naming Muse/desciple, teacher review pending). One framework
table, Sessions 1–5 columns, I/L/A/W groups with his intro paragraphs, **Diagnosis row** under
Intentions (competency hard points + named misconceptions mapped to the session that corrects
each). Flow cells terse (~60–90 words), timed segments, every Flow ends with an exit check.
Formative row carries point schemes + reteach moves; formative results are NOT for grade
computation (DO 015, s. 2026). Appendix: case cards/data tables + teacher key. Signature line
exactly: **Prepared by ______ Date ______ Checked by ______ Date ______**.
NEVER invent school name, section, class size, or learner personal data — assumptions and
scaffolds only in Learner Context. Competency text verbatim from the BOW, same text in all 5
session columns, cited to the BOW term/weeks.

## Deck rules (Tanghal)
ONE deck per week, **minimum 75 slides** (~15/session: title/divider, one-idea splits, step-by-step
diagram builds, one check question per slide, per-activity setup + output slides — no padding, no
invented content). Body text ≥24pt (explicit sizes; audit: 0 runs <24pt outside References).
Visuals on content slides (draw diagrams/graphs with shapes or matplotlib renders — accurate,
axes labeled with units). Speaker notes on EVERY slide in SAY / ASK / POINT AT form. WRITE THIS
strips on copy-down content. Standards/competency verbatim on an early slide. References slide
last, including the DepEd YouTube alignment check for the week's topic (standing rule: look for
the DepEd lesson on YouTube FIRST; the roadmap records prior checks per week — verify/extend,
don't skip). Build with python-pptx; Week 1's `build_weekly_ppt_v2run.py` is the reference
implementation for layout, notes, and the font audit.

## Assessment rules (Tanong/Sukat)
Standing TOS 60-30-10 (LOTS Remembering+Understanding / MOTS Applying+Analyzing / HOTS
Evaluating+Creating). Quiz: 10 items = 6/3/1, each item tagged with cognitive level, the LO, the
teaching decision it informs, and a feedback move; verified key. Summative: 25 items = 15/7/3,
full TOS table, every item logged to one TOS cell, recount verified programmatically, key +
distractor rationale per MC item, scoring guide for any constructed-response item. Design
distractors from the week's named misconceptions (roadmap). Never copy a flagged exemplar key —
the roadmap lists every known exemplar error per week; the corrected values in the roadmap are
the office standard. Formative header states results are not used for grade computation.

## Video rules (Lente) — CONFIRMED narration standard (teacher, 2026-12-03)
Reference implementation: Week 1 v2/video `build_weekly_v3.py` / `render_weekly_v3.py`,
`narration3/`, `weekly-segment-map-v3.txt`, `captions-v3.srt`. Reuse that pipeline shape.
- ONE chaptered episode per week, chapters = the 5 ILAW sessions, 1280×720@30, stills + hard
  cuts only, loudness within −19..−14 LUFS.
- Narration: natural Filipino-teacher delivery modeled on YouTube teacher lessons; natural
  Taglish — English carries terms and core steps, Tagalog for connectors, questions, asides,
  encouragement, short recaps; simple low-vocabulary sentences; every technical term explained
  in plain words on the spot; slow pace — TTS speed 100, voice avocado_v2:MAI_03;
  sentence-by-sentence synthesis with per-sentence language (en/tl).
- **Basag check (mandatory):** EVERY voiced segment is Whisper-verified right after synthesis
  (pace window + WER ≤ 0.45) with automatic re-render on failure. Number/coordinate read-outs
  may use the documented number-normalized WER check with transcripts inspected (Week 1 v3
  precedent). Final clip audit: zero clipped samples.
- Captions regenerated from the final narration (SRT beside the mp4).
- Gate: `python3 ~/workspace/teacher-office-study/siyasat-video-gate.py <mp4> <srt> <segment-map>`
  — always with the segment map. PASS requires zero fails; fix and re-render otherwise.
  Keep the gate .json and log beside the video.

## Reporting
Your final message reports: topic, session split, deck slide count, quiz/summative recounts,
video duration + chapter starts, gate verdict, binding corrections applied (if any), untested
scope. Build scripts/logs stay in the package folder.
