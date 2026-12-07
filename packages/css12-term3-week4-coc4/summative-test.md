# Summative Test — Grade 12 CSS NC II (COC 4) · Term 3, Week 4
## "Diagnose I: Method and Fault Classes"

**30 items · TOS 60-30-10 (18 LOTS / 9 MOTS / 3 HOTS).** Scored under the SHS written-work component. Every item is answerable from this week's taught content only; keys verified by re-solving from the week's deck and notes.

## Table of Specifications

| Topic | Items | LOTS | MOTS | HOTS |
|---|---|---|---|---|
| The diagnostic method (2.9, 2.10) | 1, 2, 3, 4, 5, 6, 25, 26, 27 | 7 | 2 | 0 |
| Hardware faults (range 8.3) | 7, 8, 9, 10, 11, 12, 28 | 4 | 2 | 1 |
| Software faults (range 8.2) | 13, 14, 15, 16, 17, 18, 29 | 3 | 3 | 1 |
| Diagnostic software utilities (2.10.1) | 19, 20, 21, 22, 23, 24, 30 | 4 | 2 | 1 |
| **Total** | **30** | **18** | **9** | **3** |

**Directions: Read each item carefully and choose the letter of the correct answer.**

## Items

1. A hypothesis in diagnosis is ____. **(LOTS)**
A. the most expensive possibility · B. any guess · C. an evidence-based explanation that names a test which could disprove it · D. the user's opinion

2. Isolation means ____. **(LOTS)**
A. removing the machine from the room · B. unplugging everything · C. working alone · D. narrowing the fault's location by controlled tests, changing one variable at a time

3. A diagnosis is considered proven when ____. **(LOTS)**
A. the technician feels confident · B. a test result matches the hypothesis's prediction · C. the part has been replaced · D. the user stops complaining

4. Diagnosis reads the records (baseline, maintenance history) FIRST because ____. **(LOTS)**
A. records are kept near the door · B. the tools need warming up · C. the assessor likes paperwork · D. a fault with a baseline is a measurable difference; without records it is a mystery

5. Baseline boot time was 42 s; the same PC now boots in 95 s and storage headroom is 2%. The evidence-based hypothesis is ____. **(MOTS)**
A. the network is down · B. the monitor is failing · C. storage pressure / startup load — testable by checking headroom and startup items · D. the keyboard is dirty

6. Two tests are available for a no-display fault: (a) reseat every component at once, (b) connect a known-good monitor. The method chooses (b) first because ____. **(MOTS)**
A. it is faster to buy · B. one variable at a time: (b) discriminates the display chain without disturbing the rest; (a) changes everything and teaches nothing · C. (a) is forbidden by law · D. monitors are cheap

7. POST is ____. **(LOTS)**
A. a type of cable · B. a software license · C. a mail service · D. the power-on self-test — the machine's first evidence about itself at boot

8. Power faults are chased ____. **(LOTS)**
A. by opening the PSU · B. from the motherboard outward · C. along the chain from the wall inward: outlet, cable, PSU, switch · D. by replacing the PSU first

9. Beep and LED codes must be read from the machine's own manual because ____. **(LOTS)**
A. codes are model-specific — another model's code table diagnoses the wrong machine · B. the codes change daily · C. teachers require it · D. manuals are free

10. A PC shows no display, but boot sounds and disk activity are normal. The evidence points first to ____. **(MOTS)**
A. a virus · B. the user's eyesight · C. a dead motherboard · D. the display chain: monitor, cable, port, graphics path — isolated by known-good substitution

11. A PC shuts down under load; its fan is silent and vents are hot. The cooling hypothesis is tested by ____. **(MOTS)**
A. adding more load · B. ignoring it; shutdowns are normal · C. reinstalling the OS · D. checking the fan's operation and the cooling path (with Week 3's dust check) before condemning parts

12. Machine A: no power at all, no lights. Machine B: boots, then dies under load with heat. The fault families are ____. **(HOTS)**
A. identical · B. different: A is the power chain (no energy anywhere); B has power and points to cooling/thermal — same element, different evidence paths · C. both are software · D. both are the user's fault

13. Software fault sources in range 8.2's scope include ____. **(LOTS)**
A. only the user's documents · B. only games · C. configuration, drivers, operating system, applications, malware · D. only viruses

14. The first question for a software fault is ____. **(LOTS)**
A. 'Who is to blame?' · B. 'What changed?' — installs, updates, settings, downloads give the fault a birthday · C. 'Can we reinstall?' · D. 'Is it Friday?'

15. A symptom that appears under one user profile but not another points to ____. **(LOTS)**
A. a network fault · B. a dead drive · C. hardware failure · D. profile-level configuration — the scope test splits machine faults from profile faults

16. After a Friday driver update, the printer fails Monday with a driver error in device status; the printer itself tests fine on another PC. The diagnosis is ____. **(MOTS)**
A. hardware fault in the printer (8.3) · B. a driver fault (8.2) — the timeline and device status indict the driver; isolation: roll back on one machine · C. a network fault (8.1) · D. user error

17. You restore a PC to last week's restore point and the fault vanishes. The proven conclusion is ____. **(MOTS)**
A. the fault arrived with a change made after that point — the diagnosis is software-class, in the changed set · B. restore points fix hardware · C. the PC was never faulty · D. the hardware healed itself

18. For an undiagnosed software symptom, a shop's standing first response is 'reinstall the OS.' The evaluation is ____. **(HOTS)**
A. Sound if the user agrees · B. Sound; reinstall fixes most things · C. Unsound as a FIRST response: it destroys the evidence and the user's state before the fault is known; reinstall is a last-resort rectification after diagnosis · D. Sound on Mondays

19. The event log's diagnostic value is that it ____. **(LOTS)**
A. prints reports · B. records timestamped errors, warnings and service failures — the system's diary around the symptom's birthday · C. stores user files · D. replaces the baseline

20. Resource monitors answer the question ____. **(LOTS)**
A. 'What is consuming what, right now?' — CPU, memory, disk, network load by process · B. 'Which cable is cut?' · C. 'Who logged in first?' · D. 'What changed last week?'

21. A utility's output is evidence, not a diagnosis, because ____. **(LOTS)**
A. a utility reports what it measures; combining it with observation, records and tests is the technician's diagnostic work · B. utilities lie · C. diagnosis needs no tools · D. utilities are free

22. A lab slows every day at 15:00. The first two witnesses to interview are ____. **(MOTS)**
A. the resource monitor (what saturates at 15:00) and the event log (what fires at 15:00) — the pattern is the lead · B. the power company · C. the seating plan · D. the users' horoscopes

23. A disk health tool reports the drive healthy, yet files keep corrupting. The correct reading is ____. **(MOTS)**
A. the tool measured drive health, not file-system structure or the data path — run the file-system check and widen the evidence; a green result covers only what was measured · B. corruption is impossible · C. delete the files · D. the tool is broken

24. A trainee opens six utilities, screenshots everything, and writes 'all normal' while the fault persists. The failure is ____. **(HOTS)**
A. the utilities were outdated · B. the fault is unfixable · C. too few screenshots · D. tool tourism: no question was named, so no evidence was gathered — every tool opened must close a question

25. Criterion 3.1, opening Element 3, requires ____. **(LOTS)**
A. a written report · B. appropriate PPE used in line with standard procedures · C. the user's signature · D. a new tool kit

26. Contingency thinking in diagnosis (preview of 3.3) means ____. **(LOTS)**
A. working without a log · B. diagnosing faster · C. protecting the system's state (restore point/backup) before steps that could change it, so a probe can be undone · D. skipping tests

27. At a seeded-fault station, your first test is inconclusive. The method's next step is ____. **(LOTS)**
A. declare the most likely part faulty · B. record 'inconclusive' as the result and choose the next discriminating test · C. swap three parts at once · D. move on and hide the station

28. A 'known-good' part is one that ____. **(LOTS)**
A. has been verified working — new is not the same as verified · B. is the most expensive · C. looks clean · D. is brand new in a box

29. One application crashes for every user on one machine; the OS is stable and other apps run. The scope evidence says ____. **(MOTS)**
A. all profiles are corrupt · B. the OS is faulty · C. the fault follows the application on this machine — application-level (8.2), not system-wide · D. the network is faulty

30. Boot time doubled since baseline, and the resource monitor shows disk saturation by a startup process. Combined with the baseline, this evidence ____. **(LOTS)**
A. converts 'slow' from a symptom into a measured difference with a named consumer — a testable diagnosis path · B. proves the disk is dead · C. proves a virus · D. proves nothing

## Teacher Key

| Item | Answer | Topic / Level |
|---|---|---|
| 1 | C | The diagnostic method (2.9, 2.10) / LOTS |
| 2 | D | The diagnostic method (2.9, 2.10) / LOTS |
| 3 | B | The diagnostic method (2.9, 2.10) / LOTS |
| 4 | D | The diagnostic method (2.9, 2.10) / LOTS |
| 5 | C | The diagnostic method (2.9, 2.10) / MOTS |
| 6 | B | The diagnostic method (2.9, 2.10) / MOTS |
| 7 | D | Hardware faults (range 8.3) / LOTS |
| 8 | C | Hardware faults (range 8.3) / LOTS |
| 9 | A | Hardware faults (range 8.3) / LOTS |
| 10 | D | Hardware faults (range 8.3) / MOTS |
| 11 | D | Hardware faults (range 8.3) / MOTS |
| 12 | B | Hardware faults (range 8.3) / HOTS |
| 13 | C | Software faults (range 8.2) / LOTS |
| 14 | B | Software faults (range 8.2) / LOTS |
| 15 | D | Software faults (range 8.2) / LOTS |
| 16 | B | Software faults (range 8.2) / MOTS |
| 17 | A | Software faults (range 8.2) / MOTS |
| 18 | C | Software faults (range 8.2) / HOTS |
| 19 | B | Diagnostic software utilities (2.10.1) / LOTS |
| 20 | A | Diagnostic software utilities (2.10.1) / LOTS |
| 21 | A | Diagnostic software utilities (2.10.1) / LOTS |
| 22 | A | Diagnostic software utilities (2.10.1) / MOTS |
| 23 | A | Diagnostic software utilities (2.10.1) / MOTS |
| 24 | D | Diagnostic software utilities (2.10.1) / HOTS |
| 25 | B | The diagnostic method (2.9, 2.10) / LOTS |
| 26 | C | The diagnostic method (2.9, 2.10) / LOTS |
| 27 | B | The diagnostic method (2.9, 2.10) / LOTS |
| 28 | A | Hardware faults (range 8.3) / LOTS |
| 29 | C | Software faults (range 8.2) / MOTS |
| 30 | A | Diagnostic software utilities (2.10.1) / LOTS |