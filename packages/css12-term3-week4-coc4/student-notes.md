# Student Notes — Grade 12 CSS NC II (COC 4) · Term 3, Week 4
## "Diagnose I: Method and Fault Classes" (TR Unit ELC724334, Element 3, first third)

## 1. The method (3.2, 2.10) — memorize the order
**Gather information (2.10.2) → hypothesize → isolate → verify.**
- Gather from three sources: the **user's report**, the **records** (baseline, history), and **observation** (reproduce safely).
- A **hypothesis** is testable or it is a guess: it names a test that could disprove it.
- **Isolate** one variable at a time. **Verify**: the diagnosis is proven when a test matches the prediction.
- **Never replace first** (misconception 4): 3.2 diagnose comes before 4.2 replace — replacement without diagnosis spends parts and destroys evidence.

## 2. The three fault classes (range 8) — only three
**8.1 network connectivity · 8.2 software issues · 8.3 hardware issues.** Every diagnosis files into one, from evidence — not from the symptom's reputation.

## 3. Hardware (8.3)
- **Power:** chase the chain wall-inward (outlet → cable → PSU → switch); measure against the unit's own label/manual. **PSU: test at connectors, replace as a unit, NEVER open it** (stored charge).
- **Storage:** clicking/vanishing/corrupting = dying drive signs. **Evacuate the data first.**
- **Memory/boot:** POST beep/LED codes are **model-specific** — the manual is the dictionary.
- **Display:** separate machine state (sounds, disk activity) from the display chain; isolate by known-good substitution.
- **Cooling:** heat throttles and shuts down — cooling faults wear performance costumes. "Known-good" means **verified** working, not merely new.

## 4. Software (8.2)
- Ask for the **birthday**: what changed (install, update, setting, download)?
- Families: **configuration** (baseline is the witness) · **drivers** (device status + timeline) · **OS** (system-wide) · **applications** (one program, healthy system) · **malware** (diagnose as software, remove as an incident — W3).
- **Scope tests:** machine vs user profile vs application — one login under another profile splits profile from machine.
- **Restore-as-test:** restore to a pre-change point; symptom gone → the fault is in the changed set.

## 5. Diagnostic utilities (2.10.1) — witnesses, not judges
**Event log** (the diary: timestamped errors around the birthday) · **resource monitors** (who saturates what) · **device status** (state + driver per device) · **disk/file checkers** (storage testifies about itself). Rule: **name the question before the tool; record the answer after.** A utility reports what it measures — a green result covers only what was measured. Beware **tool tourism**.

## 6. The fault log
Symptom · gathered facts · hypothesis · isolation test · result · diagnosis (class + cause) · confidence (**proven / probable / unproven**). Element 4 spends parts only on "proven."

---
## Teacher key (separate page — do not distribute with learner copies)
- Method order and the 3.2-before-4.2 rule are the week's non-negotiables.
- Quiz/summative keys live in quiz.md and summative-test.md (generated and re-solved from this week's taught content).
- Session exit-check keys are in ilaw-plan.md, Assessment row.
