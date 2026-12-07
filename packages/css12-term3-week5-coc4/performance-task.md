# Performance Task — Grade 12 CSS NC II (COC 4) · Term 3, Week 5
## "Mixed-Fault Circuit"

**Competency:** TESDA TR ELC724334 — 3.2 (diagnose per standard procedures), 3.3 (contingency measures managed and implemented), range 8.1 with 8.2/8.3 members, 2.10 (identifying/isolating faults).
**Nature of the task:** a DEMONSTRATED skill at mixed-fault stations — diagnosis only, with contingencies implemented unprompted. Scored with the observable checklist below plus the rubric.

## The task
Rotate through the circuit's stations. Each station hides a **pack** of faults (e.g., a cable fault masking a misconfiguration; an intermittent connector making a healthy service look broken; a no-power PC on a live network point). For each station:

1. **Gather** (records pack: baseline, configuration record, change history; symptom card; observation).
2. **Separate the pack** — clear the lower layer/member first; re-test; let the next member show itself.
3. **Implement contingency (3.3) before any risky probe** — restore point / data protection / service workaround as the station card requires, **without being prompted**.
4. **Log each member separately**: evidence, tests, diagnosis (class + cause), confidence.

**No rectification**: condemned items are tagged and recorded for Weeks 7–8.
**Time:** one session (Session 5 lab), stations time-boxed. **Output:** the fault log for the circuit.

## Tools and materials
Seeded stations + records packs · LAN tester + known-good cables · multi-meter (proven) + reference · diagnostic utilities · PPE incl. grounded wrist wrap · tags + fault log forms.

## Safety steps (scored, not decorative)
- Continuity only on unpowered circuits; voltage per the manual's procedure.
- ESD discipline at every opened device; PSUs never opened.
- A probe that produces smoke/spark/spread: stop, protect, record (3.4).

## Observable checklist
| # | Observable behavior | TR reference |
|---|---|---|
| 1 | Scope established first (drop/segment/whole) and recorded | 2.10.2 |
| 2 | Layers cleared bottom-up; no upper-layer work on unproven lower layers | 3.2 |
| 3 | Tester/meter proven before their verdicts are used | 2.10.1 discipline |
| 4 | Intermittents chased with condition-reproducing tests (flex/load) | 2.10 |
| 5 | Contingency implemented BEFORE risky probes, unprompted, and verified | 3.3 |
| 6 | Pack members separated and logged as distinct diagnoses | 3.2 |
| 7 | Measurements recorded with mode, point, figure, condition | evidence |
| 8 | Condemned items tagged and removed from service, not replaced | 3.2 (before 4.2) |
| 9 | Unplanned events handled by procedure and logged | 3.4 |
| 10 | Log complete: another technician could begin rectification from it | evidence |

## Rubric — 4 criteria × 4 levels = 20 points
| Criterion | 4 — To TR standard | 3 — Minor lapse | 2 — Partial | 1 — Beginning |
|---|---|---|---|---|
| **Layer discipline** | Bottom-up throughout; scope first | One layer skipped, recovered | Layers frequently inverted | Top-down guessing |
| **Instrument discipline** | Instruments proven; modes correct; figures logged | One unproven reading used | Mode errors | Instruments trusted blindly |
| **Contingency (3.3)** | Unprompted, complete (state/data/service), verified | Prompted once, then complete | Partial protections | Risky probes unprotected |
| **Pack separation & log** | Members distinct, evidenced, confidences honest | One member merged/thin | Pack treated as one fault | Log is narrative, not evidence |

**Score bands:** 17–20 To standard · 13–16 Minor lapses · 9–12 Re-run needed · 4–8 Not yet.
**Critical fails (task repeated regardless of points):** continuity measured on a live circuit; a risky probe run on an unprotected system after prompting was exhausted; a condemned cable returned to service.
