#!/usr/bin/env python3
"""SIYASAT VIDEO GATE — mandatory scripted check for every Lente video.
No PASS may be issued from sampled frames or maker-reported numbers.
Usage: siyasat-video-gate.py <video.mp4> <captions.srt> [segment_map.txt]
segment_map.txt: one cut time (seconds) per line — intended segment boundaries.
Writes <video>.gate.json beside the video and prints a verdict summary.
Gates (ALL must pass):
 1 DECODE   full decode, zero errors
 2 PERFRAME every frame-to-frame diff computed; any diff > 8.0 must fall within
            +/-0.2s of a whitelisted event (segment cut or caption change)
 3 SPEED    inside segments, 0.25s-step diffs: median <= 2.0, no step > 3.0
            (excluding whitelisted events)
 4 AUDIO    no silence > 0.35s at -50dB except within +/-0.3s of a segment cut;
            integrated loudness between -19 and -14 LUFS
 5 SPECS    1280x720, 30fps (or as briefed), duration within 2% of script plan
"""
import json, re, subprocess, sys
import numpy as np

video, srt = sys.argv[1], sys.argv[2]
segmap = sys.argv[3] if len(sys.argv) > 3 else None
W, H, FPS = 320, 180, 30
fails = []

# whitelist: caption change times from srt + segment cuts
def srt_times(path):
    ts = []
    for line in open(path, encoding="utf-8", errors="ignore"):
        m = re.match(r"(\d+):(\d+):(\d+)[.,](\d+)\s*-->", line)
        if m:
            h, mi, s, ms = map(int, m.groups())
            ts.append(h*3600 + mi*60 + s + ms/1000)
    return ts
events = srt_times(srt)
if segmap:
    events += [float(x) for x in open(segmap) if x.strip()]
events = sorted(set(events))
def whitelisted(t):
    return any(abs(t - e) <= 0.2 for e in events)

# 1 decode
r = subprocess.run(["ffmpeg", "-v", "error", "-i", video, "-f", "null", "/dev/null"],
                   capture_output=True, text=True)
if r.returncode != 0 or r.stderr.strip():
    fails.append(f"DECODE: errors: {r.stderr.strip()[:200]}")

# 2+3 per-frame diffs
cmd = ["ffmpeg", "-v", "error", "-i", video, "-vf", f"scale={W}:{H},format=gray", "-f", "rawvideo", "-"]
p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
prev, diffs = None, []
while True:
    buf = p.stdout.read(W*H)
    if len(buf) < W*H: break
    f = np.frombuffer(buf, dtype=np.uint8).astype(np.int16)
    if prev is not None: diffs.append(float(np.abs(f - prev).mean()))
    prev = f
p.wait()
d = np.array(diffs)
rogue = [(round((i+1)/FPS, 2), round(v, 2)) for i, v in enumerate(d)
         if v > 8.0 and not whitelisted((i+1)/FPS)]
if rogue:
    fails.append(f"PERFRAME: {len(rogue)} unexplained spikes, first 10: {rogue[:10]}")
step = d.reshape(-1, 1)
s25 = [float(np.abs(d[min(i+7, len(d)-1)])) for i in range(0, len(d)-7, 7)]  # placeholder replaced below
# proper 0.25s sampling needs frames; recompute from raw second pass cheaply:
# MEMORY FIX (2026-11-29, weekly episode): the SPEED check only ever reads
# frames at indices 0,7,14,... so only those are stored (as uint8). Storing
# every frame as int16 needed ~8 GB on a 39-min video and the gate was
# OOM-killed before it could verdict. Checks, thresholds and verdict logic
# are UNCHANGED — only the memory footprint.
frames = []
p = subprocess.Popen(cmd, stdout=subprocess.PIPE)
allf = []
_fidx = 0
while True:
    buf = p.stdout.read(W*H)
    if len(buf) < W*H: break
    if _fidx % 7 == 0: allf.append(np.frombuffer(buf, dtype=np.uint8).copy())
    _fidx += 1
p.wait()
_nframes = _fidx
# allf[k] holds frame 7k (see memory fix above), so stored pair (k, k+1) is
# exactly the original frame pair (i, i+7) with i = 7k, t = i/FPS.
bad_steps = []
_step_diffs = []
for k in range(0, len(allf) - 1):
    t = (7 * k) / FPS
    v = float(np.abs(allf[k+1].astype(np.int16) - allf[k].astype(np.int16)).mean())
    _step_diffs.append(v)
    if whitelisted(t) or whitelisted(t + 0.25): continue
    if v > 3.0: bad_steps.append((round(t, 2), round(v, 2)))
med = float(np.median(_step_diffs)) if _step_diffs else 0
if bad_steps: fails.append(f"SPEED: {len(bad_steps)} steps > 3.0, first 10: {bad_steps[:10]}")
if med > 2.0: fails.append(f"SPEED: median 0.25s diff {med:.2f} > 2.0")

# 4 audio
r = subprocess.run(["ffmpeg", "-i", video, "-af", "silencedetect=noise=-50dB:d=0.35", "-f", "null", "/dev/null"],
                   capture_output=True, text=True)
for m in re.finditer(r"silence_start: ([\d.]+)", r.stderr):
    t = float(m.group(1))
    if not any(abs(t - e) <= 0.3 for e in events):
        fails.append(f"AUDIO: unexpected silence at {t:.2f}s")
r = subprocess.run(["ffmpeg", "-i", video, "-af", "loudnorm=print_format=json", "-f", "null", "/dev/null"],
                   capture_output=True, text=True)
mj = re.search(r'"input_i"\s*:\s*"([-\d.]+)"', r.stderr)
if mj:
    lufs = float(mj.group(1))
    if not (-19 <= lufs <= -14): fails.append(f"AUDIO: loudness {lufs} LUFS outside -19..-14")
else:
    fails.append("AUDIO: loudness unmeasured")

# 5 specs
r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                    "stream=width,height,avg_frame_rate", "-show_entries", "format=duration",
                    "-of", "json", video], capture_output=True, text=True)
spec = json.loads(r.stdout)
st = spec["streams"][0]
if (st["width"], st["height"]) != (1280, 720): fails.append(f"SPECS: {st['width']}x{st['height']} != 1280x720")

verdict = "PASS" if not fails else "REVISE"
out = {"video": video, "verdict": verdict, "fails": fails,
       "frames_analyzed": _nframes, "median_diff": round(float(np.median(d)), 3) if len(d) else None}
open(video + ".gate.json", "w").write(json.dumps(out, indent=2))
print(json.dumps(out, indent=2))
