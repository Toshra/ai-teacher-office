# Guro Simulation Report — Grade 12 CSS NC II (COC 4) · Term 3, Week 2
## "Maintain Computer Systems and Networks I" (Element 2, first half)

**⚠️ CSS CLASS PROFILE NOT YET SUPPLIED.** The teacher has not provided the Grade 12 CSS class profile. This simulation runs on a generic SHS learner assumption only where unavoidable and judges ONLY: timing realism of lab procedures, demonstrability from the SAY/ASK/POINT AT notes alone, answerability of items from taught content only, tool/material availability assumptions, and safety-step completeness. No Grade 7 or Grade 8 profile traits were imported.

## Method
All five sessions taught from the deck notes only, honest clock. Quiz and summative attempted from taught content only.

## Findings
- **Timing:** S1–S3 flows hold. **Two machine-dependent blocks:** (a) S4's update installation — real download/install time varies with the school connection; the materials teach the offline-installer fallback and the verify step, so the session degrades gracefully, but a slow connection can still push installation past the block; (b) **S5's restore-point drill** — creating and then restoring a restore point on aging school disks can take well beyond the drill's allowance. **WATCH (both), dispositions below.**
- **Demonstrability:** baseline measurement, schedule building, update verification, and restore-point creation are each performable from the notes; the boot-time measurement protocol (three boots, median) is fully specified.
- **Answerability:** all 40 items answerable from taught content only; the 2.8-vs-7.2 source items are answerable because the distinction is taught explicitly in S3/S5 and the notes §5.
- **Tool/material availability assumptions (flagged):** (a) **administrator rights on bench machines** — restore-point creation and OS update installation normally require them; the materials assume the lab's machines permit the operations under the teacher's control; (b) internet connection or prepared offline installers for S4; (c) a timer per bench for baseline measurement (phone timers suffice).
- **Safety completeness:** PPE re-selection at Element 2 (2.1), isolation before internal cleaning-adjacent work, and the restore-point-before-change discipline are present and scored.

## Red flags
**None (content).** Two logistics WATCH items: S4 connection-dependence and S5 restore duration, plus the administrator-rights assumption — all recorded in package-index.md for teacher acceptance (they are properties of the school's machines and network, not of the materials).

**Simulation verdict: PASS to Siyasat with watch items recorded.**
