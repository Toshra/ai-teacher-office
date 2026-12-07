# Lente v3 — "SCIENCE EXPLORERS with Teacher Reyn" — Sineskwela / Matanglawin-style episode
## Science 8 · Term 3 · Week 1 — Where Typhoons Are Born

**Format DNA:** Sineskwela segment structure (opening skit → discussion → Experiment-ko! → Alam N'yo Ba? trivia → musical break → Quiz Beebo!) with a Matanglawin mix of studio hosting + field footage.

**THE HOST IS TEACHER REYN HIMSELF** (cartoon character from his own model sheets, `host-models/`):
- **Lab-coat Reyn** (glasses, white lab coat, teacher ID lanyard, clipboard/flask look) — studio, discussions, Experiment-ko!, trivia, quiz, wrap-up. Scenes: `scenes3/scene-r1-studio.png`, `scene-r2-ocean.png`, `scene-r3-experiment.png`, `scene-r4-trivia.png`, `scene-r5-quiz.png`, `scene-r6-thumbsup.png` (all generated with the lab-coat model sheet as identity reference).
- **Explorer Reyn** (glasses, khaki explorer vest over blue shirt, backpack, map — the Kuya Kim look) — field segment (why-the-Philippines). Scene: `scenes3/scene-r7-explorer.png` (generated with the explorer model sheet).

**MIX — animated + real:** animated character scenes for skit/host/experiment/quiz; REAL visuals from Tanghal's deck for the hard-science evidence beats: `slides/slide-01.png` (real NASA Haiyan satellite photo), `slides/slide-07.png` (stage ladder), `slides/slide-08.png` (eye/eyewall/rainbands diagram), `slides/slide-10.png` (PAR map with Bislig star).

**Reused from the paused attempt:** `scene-b.png` (kids + storm-warning phone, Bislig coast), `scene-d.png` (spiral typhoon formation), `scene-j.png` (calm Bislig coast + rainbow). The generic-host scenes (old scene-a/c/f/g/h/i) were NOT used — every host appearance is Reyn. Old scene-c/f also contained the generic host, so the ocean board and bottle-vortex scenes were regenerated with lab-coat Reyn (scene-r2, scene-r3).

**Voices:** Host (Reyn) = avocado_v2:MAI_03 @ speed 105 (`audio3/n02–n20`). Kid in the skit = same single available TTS voice @ speed 115 + pitch-up in post (`audio3/n01_kid.mp3`, carried over from the paused attempt — only one TTS voice exists in the tool; noted honestly). Language: English main with Taglish show phrases ("Alam n'yo ba?", "Experiment-ko!", "Quiz Beebo!", "Mga ka-explorers!").

**Facts:** every science claim matches `../lente-video-lesson-script.md` exactly (26.5 °C fuel; disturbance/moist air/Coriolis/weak shear; TD ≤61, TS 62–88, STS 89–117, Typhoon 118–184, Super 185+ km/h; eye calm, eyewall most dangerous, rainbands; warm Pacific east, 5–20° N, ITCZ + monsoons, ~20 cyclones/yr, 8–9 landfall; PAR = PAGASA watch zone, local name + bulletins on entry, Bislig near the eastern edge). No new claims.

**Build:** `build_v3.py` — Ken Burns (zoompan) on every visual, show-style segment title cards, Quiz Beebo 5-second thinking pauses (music only, question on screen), burned-in captions (bold white in semi-transparent black box, MarginV 64), `music-loop.wav` low under voice, loudnorm to ≈ −17 LUFS. Narration text: `narration3/n01–n20`.

---

## Segment rundown (as aired)

| # | Segment | Visual | Narration |
|---|---|---|---|
| 0 | SHOW TITLE CARD (2.5 s, music only) | Card: "SCIENCE EXPLORERS — with Teacher Reyn" | — |
| 1 | COLD OPEN SKIT — kids in Bislig hear "Signal No. 1 over Surigao del Sur!"; kid asks where the storm came from | scene-b (animated) | n01_kid |
| 2 | REAL PHOTO BEAT (5 s, music only) — caption: "REAL PHOTO: Typhoon Haiyan, seen from space (NASA, 2013)" | slide-01 (REAL NASA photo) | — |
| 3 | HOST POP-IN — "Magandang tanong, mga ka-explorers! 'Yan ang aalamin natin ngayon!" | scene-r1 studio (Lab-coat Reyn) | n02_host_pop |
| 4 | HOST INTRO + OBJECTIVES — "I am Teacher Reyn, your storm-chasing science teacher!"; the week's 4 objectives | scene-r1 studio | n03_intro |
| 5 | DISCUSSION 1a — typhoon = engine, fuel = warm ocean water 26.5 °C+; evaporation feeds the storm | scene-r2 ocean board (Lab-coat Reyn) | n04_disc1a |
| 6 | DISCUSSION 1b — four more conditions + birth sequence (evaporate → rise/cool → clouds/heat → spin → eye) | scene-d spiral (animated) | n05_disc1b |
| 7 | TITLE CARD "ALAM N'YO BA?" (2 s) | card | — |
| 8 | ALAM N'YO BA? #1 — the eye is calm, but the eyewall around it is the most dangerous part | scene-r4 trivia (Lab-coat Reyn) | n06_trivia1 |
| 9 | DISCUSSION 2a — growth stages ladder with all wind speeds | slide-07 (REAL deck ladder) | n07_disc2a |
| 10 | DISCUSSION 2b — parts: eye (calm center), eyewall (strongest winds/heaviest rain), rainbands | slide-08 (REAL deck diagram) | n08_disc2b |
| 11 | TITLE CARD "EXPERIMENT-KO!" (2 s) | card | — |
| 12 | EXPERIMENT-KO! — tornado-in-a-bottle vortex; steps narrated to copy; stated clearly as a MODEL (a real typhoon is spinning air, not water) | scene-r3 experiment (Lab-coat Reyn) | n09_exp |
| 13 | DISCUSSION 3a (FIELD) — why the Philippines: warm Pacific east, 5–20° N band, ITCZ + monsoons, ~20 cyclones/yr, 8–9 landfall | scene-r7 coast + PH map (EXPLORER Reyn) | n10_disc3 (part 1) |
| 14 | DISCUSSION 3b — the PAR: PAGASA watch zone, local name + bulletins on entry; Bislig gold star near the eastern edge | slide-10 (REAL deck PAR map) | n10_disc3 (part 2) |
| 15 | TITLE CARD "ALAM N'YO BA?" (2 s) | card | — |
| 16 | ALAM N'YO BA? #2 — Bislig sits near the eastern edge of the PAR, so storms reach us early | scene-r4 trivia | n11_trivia2 |
| 17 | TITLE CARD "MUSICAL BREAK" (2 s) | card | — |
| 18 | MUSICAL BREAK — spoken-rhythm chant of the recipe over the music loop; lyrics as captions | scene-r1 studio | n12_chant |
| 19 | TITLE CARD "QUIZ BEEBO!" (2 s) | card | — |
| 20 | QUIZ BEEBO! Q1 — "What is the fuel of a typhoon?" → 5 s thinking pause → Answer: warm ocean water, 26.5 °C or warmer | scene-r5 podium (Lab-coat Reyn) | n13_q1 / n14_a1 |
| 21 | QUIZ BEEBO! Q2 — "Winds at 100 km/h — what stage?" → 5 s pause → Answer: severe tropical storm (89–117 km/h) | scene-r5 podium | n15_q2 / n16_a2 |
| 22 | QUIZ BEEBO! Q3 — "Eye or eyewall — which is more dangerous?" → 5 s pause → Answer: the eyewall | scene-r5 podium | n17_q3 / n18_a3 |
| 23 | WRAP-UP + EXIT TICKET — recap chain (conditions → growth → Philippines → PAR); exit ticket: list the recipe from memory + one sentence why the Philippines is prone to typhoons | scene-r6 thumbs up (Lab-coat Reyn) | n19_wrap |
| 24 | GOODBYE — next episode: plotting a typhoon track on the PAR map; "stay curious, stay safe" | scene-j calm coast (animated) | n20_bye |

## Musical break chant (lyrics = captions)
Warm ocean, twenty-six point five! / Moist air rising — the storm's alive! / A disturbance starts the show, / Coriolis makes it flow, / Weak wind shear — let it grow! / Depression! Storm! Typhoon! Go, go, go!
