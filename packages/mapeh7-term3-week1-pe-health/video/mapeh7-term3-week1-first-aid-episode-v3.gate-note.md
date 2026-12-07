# Gate note — mapeh7-term3-week1-first-aid-episode-v3.mp4
## Recorded disposition: PASS with teacher-approved exception (2026-12-02): segment 0 motion

**Why v3 exists — teacher feedback (2026-12-02), verbatim:** "Slowdown in speech
this is not a race also grade 7 students have low vocabulary." This is now a
standing narration rule for Grade 7 student videos (slower pace + low-vocabulary
English), not a one-off.

**What changed vs v2:** Segments 1–52 were re-voiced from a rewritten script —
TTS speed **95** (was 108), same voice avocado_v2:MAI_03 — with every line
rewritten for low-vocabulary Grade 7 learners: short sentences (≤ ~12 words,
verified programmatically: zero sentences over 12 words), one idea per
sentence, everyday words, and every needed term explained in plain words on
the spot (e.g. "Preserve means keep." / "A scald is a burn from hot water." /
"Fainting means the person falls. The person cannot wake up for a short
time."). Key steps are repeated slowly ("Press. Press on the cloth. Do not
stop."). Same teaching content, same order, same segment structure and same
stills as v2; style kept (child-friendly, English prevails, Tagalog only as
greetings/encouragement). Breathing room comes from the slower voice and the
shorter sentences; internal pauses keep the gate-proven processing pattern
(head 0.30 s / tail 0.12 s, gaps compressed to ≤ 0.22 s) so no silence trips
the gate. Sidecars: captions-v3.srt (260 cues, sentence-aligned chunks),
segment-map-v3.txt, plan episode-build-plan-v3.json; build/render scripts
build_episode_v3.py / render_episode_v3.py; narration texts in narration3/.

**Segment 0 is untouched:** the rendered segment file is byte-identical to
v2's (MD5 02945360084cd0c41d6d9f41cd9480ec, 467 frames — Canva clip 0–8.0 s +
final-frame hold), its audio is v1's same hook recording (processed/hook.wav
reused verbatim as the first track segment), its caption cues are copied
verbatim from v1/v2, and the first cut is still at 15.567 s. Only the shared
program loudnorm pass (I=-16, same settings as v1/v2) touches the whole track.

**New totals:** duration **693.70 s (11:34)** — up from 557.43 s (+136 s, the
expected cost of the slower pace); 20,806 frames; Chapter 1 ≈ 4:56 (295.6 s),
Chapter 2 ≈ 6:38 (397.9 s).

**Gate history:** first scripted run on v3 (siyasat-video-gate.py with
captions-v3.srt + segment-map-v3.txt) returned REVISE with two fails — the
expected SPEED exception (19 steps) plus one PERFRAME spike at 693.43 s: the
final caption cue disappearing 0.10 s before the end with no following cut to
whitelist it (the same known build-side issue as v1). Fixed the build-side
way: the final cue in captions-v3.srt was extended to the exact end of the
final segment (693.533 s), segment 52 only was re-rendered, and the episode
re-gated.

**Final raw gate output:** verdict **REVISE**, exactly ONE fail entry —
`SPEED: 18 steps > 3.0`, first 10 at t = 0.23–2.33 s (JSON:
mapeh7-term3-week1-first-aid-episode-v3.mp4.gate.json, left unaltered).

**Exception scope, verified by full enumeration** (gate logic replicated,
every violation listed): all 18 SPEED steps fall at **t = 0.23 s to 5.60 s** —
the identical set to v2's, entirely inside the Canva clip's motion window
(0.00–8.00 s). **Zero violations after 8.00 s.** The 19th step in the first
run was the final-cue disappearance, removed by the fix above — it was NOT
folded into the exception.

**All other gate checks PASS on v3:**
- DECODE: full decode, zero errors.
- PERFRAME: zero unexplained spikes (after the final-cue fix).
- AUDIO silence: no unexpected silences.
- AUDIO loudness: **−17.93 LUFS** integrated (measured on the delivered file),
  inside the −19..−14 window.
- SPECS: 1280×720 @ 30 fps; 20,806 frames = plan exactly; median diff 0.0.
- Spot frames visually verified: Ch 1 P2 slide at 100 s and Ch 2 nosebleed
  step 1 at 500 s show the new low-vocabulary captions burned correctly.

Recorded disposition: **PASS with teacher-approved exception (2026-12-02):
segment 0 motion** — the same exception the teacher approved for v2, carried
over unchanged because segment 0 is unchanged. No genuine failure was
relabelled: the one genuine failure found (final cue) was fixed and re-gated.
