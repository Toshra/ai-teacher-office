# Gate note — mapeh7-term3-week1-first-aid-episode-v4.mp4
## Recorded disposition: PASS with teacher-approved exception (2026-12-02): segment 0 motion

**Why v4 exists — teacher feedback (2026-12-02), verbatim:** "The voiceover is
basag" (broken/crackly/choppy), plus a new direction given the same evening:
make it sound like a natural Filipino teacher narrating (studied from YouTube
lesson videos) and "also taglish please".

**Diagnosis (measured before anything was changed).** Exactly ONE v3 segment
was corrupt at the source: **c2_sprain0**. Its speed-95 TTS render degenerated
into a loop ~9.5 s in — a garbled phrase ("a sprain protest for the player
stepping badly and badly hurt his ankle") repeated 3× plus invented sentences
that are not in the script; 35 script words stretched over 38.1 s (0.92
words/s). Whisper word-error rate **2.03**, versus **≤ 0.20 for all other 51
v3 segments**. Everything else the teacher might have meant by "basag" was
ruled out by measurement: zero clipped samples in any raw TTS file of v1 or
v3 (peaks −1.2…−10.4 dB); mid-word dropouts 0–2 per file, same as the
unflagged v1; splice discontinuities in v3's processed audio 4.02/s versus
v1's 10.16/s (v3 was cleaner); final loudness −17.93 LUFS, in range; spectral
balance matched v1. Speed 95 was NOT implicated chain-wide (51 of 52 segments
clean at 95) — the glitch was a one-off stochastic degeneration of a single
render. One corrupt segment looping garbled speech for ~28 s is what made the
episode's voice track feel broken.

**What changed vs v3:** segments 1–52 fully re-voiced from a new script
(narration4/) written as natural teacher Taglish, per the teacher's added
direction — warm classroom delivery modelled on Filipino teacher lesson
videos (ITeachPE MAPEH 7; DepEd TV-style Grade 7 MAPEH episodes; Teacher
Michelle Carmen's festival-dancing lesson): question-first teaching with real
pauses, rhetorical questions ("Naalala niyo pa ba…?", "Gets niyo?"), check-ins,
choral repetition of key steps, short Tagalog recaps ("So, tandaan niyo ha…").
English still carries the terms and the core steps; the low-vocabulary rule
and slow pace stand. Example — v3: "Way five: sprain. Think of this story. A
player jumps for the ball. He lands badly." → v4: "Way five: sprain. Isipin
niyo ang story na ito. Isang player, tumalon para sa bola. Paglapag niya,
mali ang bagsak."

**How v4 was voiced (new method, forced by measurement):** the TTS backends
are single-language streamers — longer Tagalog stretches kill an English-mode
stream mid-request and vice versa (measured), and English mode mangles
Tagalog phonetics. So each segment was synthesized **per sentence**, each
sentence in its dominant language (Tagalog-marker routing), then joined.
Speed **100** (v3 used 95; 95 was not the fault, and 100 is still clearly
slower than the old 108 — delivery measured 2.26–3.36 words/s across
segments). **Every segment was machine-verified right after synthesis** —
pace window plus Whisper ("small" model) word-error ≤ 0.45, with automatic
re-render on failure: **52/52 passed, WER 0.02–0.38**. (Calibration, measured:
Whisper base scores this clean Tagalog-heavy speech at 0.51 from
word-boundary noise alone, small scores the same audio 0.20, and the
degenerate v3 sprain0 scores 1.69 under small — the 0.45 line sits between
the populations.) The formerly corrupt segment, c2_sprain0, now verifies at
WER 0.17. Processing: inter-sentence gaps capped (see gate history), 5 ms
raised-cosine fades at splices, head 0.30 s / tail 0.12 s. Final caption cue
ends exactly at the final frame (the v1/v3 build-side fix, built in).
Sidecars: captions-v4.srt (293 cues), segment-map-v4.txt, plan
episode-build-plan-v4.json; build/render scripts build_episode_v4.py /
render_episode_v4.py; narration texts in narration4/.

**Segment 0 is untouched:** the rendered segment file is byte-identical to
v2/v3's (MD5 02945360084cd0c41d6d9f41cd9480ec, 467 frames — Canva clip
0–8.0 s + final-frame hold), same hook audio, first cut still at 15.567 s.
Only the shared program loudnorm pass touches the whole track.

**New totals:** duration **774.90 s (12:55)** — up from 693.70 s (the
Taglish script carries more words at the same deliberate pace); 23,247
frames; Chapter 1 ≈ 5:48 (348.4 s), Chapter 2 ≈ 7:07 (426.5 s).

**Gate history (honest):** the first scripted gate run on v4 returned REVISE
with the expected SPEED exception PLUS two genuine AUDIO fails — mid-segment
silences of 0.36 s and 0.37 s (limit 0.35 s) at 225.03 s and 445.82 s, where
the 0.28 s gap cap plus the speech shoulders around a pause measured just
over the line. Fixed build-side, NOT folded into the exception: the gap cap
was tightened to 0.20 s, all segments re-processed from the verified WAVs
(audio unchanged), the episode re-rendered and re-gated. A full silence scan
of the rebuilt track confirms zero mid-segment silences over 0.35 s (the only
remaining >0.35 s silences are the 0.42 s head/tail spans centred on segment
cuts, which the gate whitelists).

**Final raw gate output:** verdict **REVISE**, exactly ONE fail entry —
`SPEED: 18 steps > 3.0`, first 10 at t = 0.23–2.33 s (JSON:
mapeh7-term3-week1-first-aid-episode-v4.mp4.gate.json, left unaltered).

**Exception scope, verified by full enumeration** (gate logic replicated,
every violation listed): all 18 SPEED steps fall at **t = 0.23 s to 5.60 s** —
the identical set to v2/v3, entirely inside the Canva clip's motion window
(0.00–8.00 s). **Zero violations at or after 8.00 s.**

**All other gate checks PASS on v4:**
- DECODE: full decode, zero errors.
- PERFRAME: zero unexplained spikes.
- AUDIO silence: no unexpected silences (after the gap-cap fix above).
- AUDIO loudness: **−17.44 LUFS** integrated (measured on the delivered
  file), inside the −19..−14 window; true peak −1.30 dB.
- SPECS: 1280×720 @ 30 fps; 23,247 frames = plan exactly; median diff 0.0.

**Independent audio verification on the delivered file:** peak −1.31 dBFS,
**0 clipped samples**; sample-to-sample step at all 52 segment joins = 0.000
(every join falls inside the boundary silence; v3's processed joins measured
max 0.594); Whisper spot-checks sliced from the final MP4 across both
chapters — c1_title 0.25, c1_pr3 0.13, c1_exit 0.12, c2_burn2 0.23,
c2_sprain0 0.19, c2_wrap 0.07 (all ≤ 0.45; the v3 sprain0 measured 2.03).

Recorded disposition: **PASS with teacher-approved exception (2026-12-02):
segment 0 motion** — the same exception the teacher approved for v2/v3,
carried over unchanged because segment 0 is unchanged. No genuine failure
was relabelled: the two genuine failures found on the first v4 run (the
over-long pauses) were fixed and re-gated.

**Untested scope:** nobody has watched v4 end-to-end yet; projector
legibility untested — same standing caveat as v1–v3.
