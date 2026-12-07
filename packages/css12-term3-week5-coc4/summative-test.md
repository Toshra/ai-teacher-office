# Summative Test — Grade 12 CSS NC II (COC 4) · Term 3, Week 5
## "Diagnose II: Networks, Measurement, Contingency"

**30 items · TOS 60-30-10 (18 LOTS / 9 MOTS / 3 HOTS).** Scored under the SHS written-work component. Every item is answerable from this week's taught content only; keys verified by re-solving from the week's deck and notes.

## Table of Specifications

| Topic | Items | LOTS | MOTS | HOTS |
|---|---|---|---|---|
| Network connectivity faults (range 8.1) | 1, 2, 3, 4, 5, 6, 25, 26, 30 | 5 | 3 | 1 |
| Cable faults and the LAN tester | 7, 8, 9, 10, 11, 12, 27 | 4 | 2 | 1 |
| The multimeter in diagnosis | 13, 14, 15, 16, 17, 18, 28 | 4 | 2 | 1 |
| Contingency measures (3.3) | 19, 20, 21, 22, 23, 24, 29 | 5 | 2 | 0 |
| **Total** | **30** | **18** | **9** | **3** |

**Directions: Read each item carefully and choose the letter of the correct answer.**

## Items

1. A missing link light at a drop directs the diagnosis to ____. **(LOTS)**
A. the user's profile · B. the antivirus · C. the services layer · D. the physical layer: cable, port, connection

2. 'Flapping' describes a link that ____. **(LOTS)**
A. is very fast · B. repeatedly drops and returns · C. is wireless · D. uses two cables

3. A service is down but the link is up and configuration matches the record. The fault lives ____. **(LOTS)**
A. in the monitor · B. nowhere; it is impossible · C. in the cable · D. above the cable: at the services layer — server-side evidence joins the hunt

4. A drop fails 'sometimes,' worst when the desk is bumped. The discriminating test is ____. **(MOTS)**
A. a flex test with the LAN tester: testing while gently stressing the cable exposes the intermittent conductor/connector · B. a virus scan · C. waiting a week · D. a full OS reinstall

5. Cable tests good; the drop is dead on port 4 but alive on port 7 with the same cable. The localized fault is ____. **(MOTS)**
A. the whole switch, certainly · B. the cable · C. port 4 (or its device path) — substitution localized it · D. the client PC's OS

6. A wireless client shows strong signal but cannot reach any service, while wired clients are fine. Layered reading: ____. **(MOTS)**
A. the cable is cut · B. association exists (lower layers alive); suspicion climbs to configuration/services for the wireless path — signal strength is not service reachability · C. the server is down · D. the client needs a new battery

7. A LAN tester proves, per conductor, ____. **(LOTS)**
A. continuity, correct pairing/order, and shorts — read per the tester's manual · B. the cable's age · C. the network speed · D. the cable's price

8. A newly made replacement cable enters service ____. **(LOTS)**
A. when the old one is thrown away · B. immediately; new means good · C. only after it is tested — a spare/replacement is proven, not assumed · D. after a week of rest

9. Installed cable runs are diagnosed more precisely than patch cables before repair because ____. **(LOTS)**
A. they are prettier · B. their repair is construction (re-pulling cable), not a swap — the diagnosis must be exact before that cost is committed · C. they are longer · D. the tester prefers them

10. The tester condemns a patch cable (open conductor). The complete action set is ____. **(MOTS)**
A. tape it and reuse it · B. tag and remove it from service, replace with a tested cable, and record the condemnation and the replacement's ID · C. hide it in the drawer · D. test it until it passes

11. Two testers give different verdicts on the same cable. Before believing either, you ____. **(MOTS)**
A. condemn the cable to be safe · B. average the verdicts · C. prove both testers on a known-good cable — an unproven instrument manufactures diagnoses · D. believe the newer tester

12. A lab's practice: 'if a cable looks fine, skip the tester to save time.' The evaluation is ____. **(HOTS)**
A. Sound for short cables · B. Sound on Fridays · C. Efficient and sound · D. Unsound: internal breaks are invisible; the practice converts layer-1 evidence into appearance, and every later layer's work inherits the error

13. The meter discipline order is ____. **(LOTS)**
A. plug → poke → hope · B. voltage for everything · C. measure → guess → record · D. state the question → select the mode → prove the meter → measure → record

14. Continuity answers the question ____. **(LOTS)**
A. 'is this path unbroken?' — fuses, conductors, switches, on unpowered circuits · B. 'is the data correct?' · C. 'who owns this PC?' · D. 'how much power is here?'

15. A multimeter cannot, by itself, ____. **(LOTS)**
A. measure continuity · B. judge a PSU's health under full load or validate data signals — its evidence joins observation, logs, and substitution · C. measure voltage · D. be proven on a reference

16. Dead PC; the outlet is proven live with a known load; the PSU shows no output at its connector per the manual's procedure. The diagnosis is ____. **(MOTS)**
A. a software fault · B. user error · C. the motherboard, certainly · D. the power chain localized to the PSU — condemned on measurement, to be replaced as a unit

17. A reading is logged as 'power OK.' A second technician cannot use it because ____. **(MOTS)**
A. it lacks mode, measurement point, figure, and condition — evidence must be re-checkable to be evidence · B. logs are private · C. figures are optional · D. the handwriting is bad

18. 'Continuity-check it live; it saves unplugging.' The evaluation is ____. **(HOTS)**
A. Fine with gloves · B. Fine on low voltage · C. A fair shortcut · D. A safety and validity failure: the mode endangers meter and technician on a live circuit, and the reading is meaningless — mode follows the question, the question follows safety

19. Before work on a drive whose data is at risk, the mandatory contingency is ____. **(LOTS)**
A. a faster tool · B. backup/evacuation of the data, verified, before the drive is touched · C. a longer cable · D. the user's promise

20. A workaround in contingency planning is ____. **(LOTS)**
A. a temporary way to keep the service running while the fault is chased · B. skipping the record · C. a spare technician · D. a shortcut in the repair

21. An unverified backup is not a contingency because ____. **(LOTS)**
A. 3.3 requires measures implemented — a protection whose existence is unproven protects nothing when the risky step fails · B. verification is paperwork · C. the assessor dislikes it · D. backups are slow

22. Job: replace a suspect driver on the only records PC. The contingency set, in order, is ____. **(MOTS)**
A. restore point created + user data backed up and verified BEFORE the driver is touched; rollback path known · B. pray, then swap · C. ask the user to retype records if lost · D. swap first, back up later

23. Mid-diagnosis, your probe requires restarting a shared server during class hours. The 3.3-disciplined move is ____. **(LOTS)**
A. defer or window the probe, warn users, and provide the workaround — contingency includes the service and its users, not only the machine · B. restart it quietly · C. skip the probe forever · D. restart it; diagnosis is urgent

24. A diagnosis harmed a system that had no restore point, though the step was known-risky. The job's defining failure is ____. **(MOTS)**
A. the tool's quality · B. the probe itself · C. the skipped contingency: the harm was foreseeable and unprotected — 3.3 exists precisely for this step · D. the user's data habits

25. Configuration faults on a network are chased with ____. **(LOTS)**
A. a bigger switch · B. new cables · C. the recorded configuration and the change history — a configuration fault has a birthday · D. louder complaints

26. Whole LAN down vs one drop down: the scope difference changes the diagnosis because ____. **(LOTS)**
A. one-drop faults are always servers · B. it doesn't · C. one drop localizes to that drop's path; the whole LAN points at shared infrastructure (switch, server, power) — scope is the first evidence · D. whole-LAN faults are always cables

27. Labeling tested cables (ID, result, date) matters because ____. **(LOTS)**
A. labels look professional · B. the next diagnosis starts from your labels — labeling is diagnosis infrastructure and a records habit · C. labels are required by the cable · D. unlabeled cables break

28. 'Localize' means ____. **(LOTS)**
A. buy locally · B. narrow a fault to a point in a chain by measurement · C. translate the manual · D. work alone

29. Contingency is recorded in the job's documentation because ____. **(LOTS)**
A. forms are free · B. paperwork is graded · C. if a probe later harms the system, the record shows the protection was real — and if it was skipped, the record shows that too · D. the user asks

30. For a dead network point, a technician begins by rebuilding the server's services. The layered verdict is ____. **(HOTS)**
A. Fast · B. Standard · C. Thorough · D. Inverted: services cannot be tested on an unproven physical/link path — the rebuild risks adding a configuration fault on top of the original one

## Teacher Key

| Item | Answer | Topic / Level |
|---|---|---|
| 1 | D | Network connectivity faults (range 8.1) / LOTS |
| 2 | B | Network connectivity faults (range 8.1) / LOTS |
| 3 | D | Network connectivity faults (range 8.1) / LOTS |
| 4 | A | Network connectivity faults (range 8.1) / MOTS |
| 5 | C | Network connectivity faults (range 8.1) / MOTS |
| 6 | B | Network connectivity faults (range 8.1) / MOTS |
| 7 | A | Cable faults and the LAN tester / LOTS |
| 8 | C | Cable faults and the LAN tester / LOTS |
| 9 | B | Cable faults and the LAN tester / LOTS |
| 10 | B | Cable faults and the LAN tester / MOTS |
| 11 | C | Cable faults and the LAN tester / MOTS |
| 12 | D | Cable faults and the LAN tester / HOTS |
| 13 | D | The multimeter in diagnosis / LOTS |
| 14 | A | The multimeter in diagnosis / LOTS |
| 15 | B | The multimeter in diagnosis / LOTS |
| 16 | D | The multimeter in diagnosis / MOTS |
| 17 | A | The multimeter in diagnosis / MOTS |
| 18 | D | The multimeter in diagnosis / HOTS |
| 19 | B | Contingency measures (3.3) / LOTS |
| 20 | A | Contingency measures (3.3) / LOTS |
| 21 | A | Contingency measures (3.3) / LOTS |
| 22 | A | Contingency measures (3.3) / MOTS |
| 23 | A | Contingency measures (3.3) / LOTS |
| 24 | C | Contingency measures (3.3) / MOTS |
| 25 | C | Network connectivity faults (range 8.1) / LOTS |
| 26 | C | Network connectivity faults (range 8.1) / LOTS |
| 27 | B | Cable faults and the LAN tester / LOTS |
| 28 | B | The multimeter in diagnosis / LOTS |
| 29 | C | Contingency measures (3.3) / LOTS |
| 30 | D | Network connectivity faults (range 8.1) / HOTS |