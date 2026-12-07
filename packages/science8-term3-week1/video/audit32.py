#!/usr/bin/env python3
"""Siyasat Item 6 audit for v3.2: per-segment motion table.
Frames sampled at 0.25 s steps from the FINAL file (captions burned in),
320x180 grayscale mean-abs-diff -- same meter as the v3/v3.1 checks.
Steps are classified: CUT (straddles a segment boundary), CAPTION (an SRT
boundary falls in the step), or MOTION (everything else). Acceptance:
typical (median) MOTION diff <= ~2.0 and max MOTION step <= ~3.0 per segment.
"""
import subprocess, os, re, statistics, json

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
FINAL = f"{BASE}/science8-term3-week1-typhoon-video-lesson-v3-sineskwela-fixed2.mp4"

LABELS = [
    "card: TITLE", "n01 skit (scene B)", "slide-01 REAL PHOTO beat",
    "n02 host pop-in (R1)", "n03 intro (R1)", "n04 disc1a recipe (R2)",
    "n05 disc1b birth (scene D)", "card: ALAM N'YO BA? 1",
    "n06 trivia 1 (R4)", "n07 slide-07 STAGES", "n08 slide-08 PARTS",
    "card: EXPERIMENT-KO!", "n09 experiment (R3)", "n10a explorer (R7)",
    "n10b slide-10 PAR MAP", "card: ALAM N'YO BA? 2", "n11 trivia 2 (R4)",
    "card: MUSICAL BREAK", "n12 chant (R1)", "card: QUIZ BEEBO!",
    "n13 Q1 (R5)", "beat Q1 think (R5)", "n14 A1 (R5)", "n15 Q2 (R5)",
    "beat Q2 think (R5)", "n16 A2 (R5)", "n17 Q3 (R5)",
    "beat Q3 think (R5)", "n18 A3 (R5)", "n19 wrap (R6)", "n20 bye (scene J)",
]

def dur(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path])
    return float(out.strip())

bounds, t = [], 0.0
for i in range(31):
    d = dur(f"{BASE}/seg32-{i:02d}.mp4")
    bounds.append((t, t + d))
    t += d
total = t
print(f"segment map total: {total:.2f}s over {len(bounds)} segments")

# caption boundary times from the SRT actually burned in
srt = open(f"{BASE}/captions3.srt").read()
def parse_ts(s):
    h, m, rest = s.split(":")
    sec, ms = rest.split(",")
    return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000.0
cap_times = sorted({parse_ts(x) for x in
                    re.findall(r"(\d\d:\d\d:\d\d,\d\d\d) --> (\d\d:\d\d:\d\d,\d\d\d)", srt)
                    for x in x})
print(f"caption boundaries: {len(cap_times)}")

# stream frames at 4 fps, 320x180 gray
W, H, FS = 320, 180, 320 * 180
proc = subprocess.Popen(["ffmpeg", "-v", "error", "-i", FINAL,
                         "-vf", "fps=4,scale=320:180,format=gray",
                         "-f", "rawvideo", "-"],
                        stdout=subprocess.PIPE)
frames = []
while True:
    buf = proc.stdout.read(FS)
    if len(buf) < FS:
        break
    frames.append(buf)
proc.wait()
print(f"frames sampled: {len(frames)}")

import numpy as np
arr = [np.frombuffer(f, dtype=np.uint8).astype(np.int16) for f in frames]
steps = []  # (t_start, diff)
for i in range(len(arr) - 1):
    steps.append((i * 0.25, float(np.abs(arr[i + 1] - arr[i]).mean())))

bound_times = [b[0] for b in bounds[1:]]
def near(x, times, tol=0.14):
    return any(abs(x - tt) <= tol for tt in times)

rows = []
problems = []
for idx, (s, e) in enumerate(bounds):
    motion, cap = [], []
    for (ts_, d) in steps:
        te = ts_ + 0.25
        if ts_ < s - 0.01 or te > e + 0.01:
            continue
        mid = (ts_ + te) / 2
        if near(mid, bound_times, 0.26):      # step contains/neighbours a cut
            continue
        if near(ts_, cap_times) or near(te, cap_times):
            cap.append((ts_, d))
        else:
            motion.append((ts_, d))
    med = statistics.median([d for _, d in motion]) if motion else 0.0
    mx = max([d for _, d in motion], default=0.0)
    mx_t = max(motion, key=lambda p: p[1])[0] if motion else None
    cap_mx = max([d for _, d in cap], default=None)
    ok = med <= 2.0 and mx <= 3.0
    if not ok:
        problems.append((idx, LABELS[idx], med, mx, mx_t))
    rows.append(dict(idx=idx, label=LABELS[idx], start=round(s, 2), end=round(e, 2),
                     n=len(motion), median=round(med, 2), max=round(mx, 2),
                     max_at=mx_t, caption_max=(round(cap_mx, 2) if cap_mx else None),
                     ok=ok))

print(f"\n{'#':>2} {'segment':<28} {'window':>15} {'med':>5} {'max':>5}  verdict")
for r in rows:
    print(f"{r['idx']:>2} {r['label']:<28} {r['start']:>6.1f}-{r['end']:<7.1f} "
          f"{r['median']:>5.2f} {r['max']:>5.2f}  {'OK' if r['ok'] else 'FAIL'}"
          f"  (caption max: {r['caption_max']})")
print("\nPROBLEMS:", problems if problems else "none")
with open(f"{BASE}/audit32-motion.json", "w") as f:
    json.dump(dict(total=total, rows=rows, problems=problems), f, indent=1)
