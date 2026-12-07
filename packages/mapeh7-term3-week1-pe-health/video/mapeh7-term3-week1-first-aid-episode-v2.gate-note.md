# Gate note — mapeh7-term3-week1-first-aid-episode-v2.mp4
## Recorded disposition: PASS with teacher-approved exception (2026-12-02): segment 0 motion

**What changed vs v1:** Segment 0 (hook) was rebuilt on the teacher's direct order
(2026-12-02 — "the second video will hook student attention"). The moving Canva AI
clip (canva-clip.mp4, 8.0 s, native motion) now plays FIRST as the opening hook
under the same hook narration (audio track, captions timing, segment map and total
duration are identical to v1: 557.43 s, 16,723 frames); the clip's final frame
holds for the remaining 7.57 s of the 467-frame hook segment. Segments 1–52 are
v1's rendered files, byte-identical. This is a deliberate, teacher-approved
exception to the stills-only rule, for the opening segment only.

**Raw scripted gate output** (siyasat-video-gate.py, run 2026-12-02 with
captions-v2.srt + segment-map-v2.txt; JSON: mapeh7-term3-week1-first-aid-episode-v2.mp4.gate.json):
verdict **REVISE**, with exactly ONE fail entry:

- `SPEED: 18 steps > 3.0` — first 10 at t = 0.23–2.33 s.

**Exception scope, verified by full enumeration** (gate logic replicated, every
violation listed, not just the JSON's first 10):

- All 18 SPEED step violations fall at **t = 0.23 s to 5.60 s** — entirely inside
  the Canva clip's motion window (0.00–8.00 s). Max step diff 21.45. **Zero
  violations after 8.00 s.**
- PERFRAME check: **zero** rogue spikes (> 8.0) anywhere in the video — the clip's
  per-frame diffs never breached the spike threshold outside whitelisted events.

**All other gate checks PASS on v2:**

- DECODE: full decode, zero errors.
- AUDIO silence: no unexpected silences (audio track is v1's, unchanged).
- AUDIO loudness: within −19..−14 LUFS (same loudnorm mux as v1; no AUDIO fail).
- SPECS: 1280×720 @ 30 fps; duration 557.43 s = plan/v1 exactly; 16,723 frames.
- Whole-video median per-frame diff: 0.0.

The gate JSON is left exactly as the script wrote it (REVISE) — this note is the
recorded human disposition: the sole flagged check is the motion the teacher
explicitly ordered into segment 0, so v2 stands as **PASS with teacher-approved
exception (2026-12-02): segment 0 motion**. No other segment carries motion, and
no genuine failure was relabelled.
