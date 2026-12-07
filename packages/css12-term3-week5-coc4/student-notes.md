# Student Notes — Grade 12 CSS NC II (COC 4) · Term 3, Week 5
## "Diagnose II: Networks, Measurement, Contingency" (TR Unit ELC724334, Element 3, second third)

## 1. Network faults in layers (8.1)
**Physical → link → configuration → services.** Clear each layer before suspecting the next — upper layers cannot be tested on dead lower ones. **Scope first:** one drop / one segment / the whole LAN is the first evidence. A link light proves a link — not speed, not service. Wireless layers the same way (association → link → configuration → services).

## 2. Cables and the LAN tester
- **Prove the tester** on a known-good cable before trusting it (Week 1's rule).
- The tester proves per conductor: **continuity · pairing/order · shorts** (read per its manual). Conductors break inside intact jackets — **looks are not a test**.
- **Intermittents:** reproduce the condition — the **flex test**. **Installed runs:** diagnose precisely; their repair is construction. **Label** every tested cable (ID, result, date).
- Condemned cable: tag, remove from service, record. Replacement: made to standard, **tested before service**.

## 3. The multimeter in diagnosis
**Question → mode → prove → measure → record (mode, point, figure, condition).**
- **Continuity** = "is this path unbroken?" — on **UNPOWERED** circuits only.
- **Voltage** = "is the expected power present?" — live, per the manual, compared to the unit's **own label/manual values**. Values are model-dependent: learn the check, not someone else's numbers.
- The meter testifies about electricity; it cannot judge a PSU under load or validate data signals.

## 4. Contingency measures (3.3) — the week's scored habit
Contingency protects **three things, before the risky step**:
- **State** — restore point (the rollback path).
- **Data** — backup / evacuation, verified.
- **Service** — a workaround + users warned, in an agreed window.
Measures must be **managed AND implemented**: planned, owned, and **verified** — an unverified backup is a story, not a contingency. Contingency is priced by the failures, not the successes. Skipped contingency + harmed system = the job's defining failure.

## 5. Unplanned events in diagnosis (3.4)
Respond per established procedures: **stop, protect, record.** The event is diagnostic information and joins the fault log; event patterns feed the maintenance schedule (2.3).

---
## Teacher key (separate page — do not distribute with learner copies)
- Layer order, prove-the-instrument, mode discipline, and 3.3's three protections are the week's non-negotiables.
- Quiz/summative keys live in quiz.md and summative-test.md (generated and re-solved from this week's taught content).
- Session exit-check keys are in ilaw-plan.md, Assessment row.
