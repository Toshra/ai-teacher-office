#!/usr/bin/env python3
"""Lente v4 render — restart-resistant edition. Renders each of the 31
segments as its own MP4 (captions burned per segment from captions4.srt),
then stream-copy concats them and muxes the assembled audio track with
loudnorm. Idempotent: segments already rendered with the exact frame
count are skipped. Timing comes from v4-build-plan.json (build_v4_redo.py)
so cuts land exactly on v4-segment-map.txt times."""
import subprocess, os, re, json

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
SC3, SL, A4 = f"{BASE}/scenes3", f"{BASE}/slides", f"{BASE}/scenes4"
SEGDIR = f"{BASE}/segv4"; os.makedirs(SEGDIR, exist_ok=True)
FPS = 30
STYLE = ("FontName=DejaVu Sans,FontSize=20,Bold=1,PrimaryColour=&HFFFFFF,"
         "BackColour=&H80000000,BorderStyle=3,Outline=1,Shadow=0,Alignment=2,MarginV=42")

R = {i: f"{SC3}/scene-r{i}-{n}.png" for i, n in
     [(1, "studio"), (2, "ocean"), (4, "trivia"), (5, "quiz"), (6, "thumbsup"), (7, "explorer")]}
IMAGES = [
    f"{SC3}/scene-b.png", f"{A4}/title.png", R[1], f"{A4}/chapter-what.png",
    f"{A4}/surprised.png", f"{A4}/chapter-how.png", R[2],
    f"{A4}/cond-disturbance.png", f"{A4}/cond-moist.png", f"{A4}/cond-coriolis.png",
    f"{A4}/cond-shear.png", f"{SC3}/scene-d.png", f"{A4}/chapter-stages.png",
    f"{A4}/stages-fixed.png", f"{A4}/chapter-parts.png", f"{SL}/slide-08.png",
    f"{A4}/chapter-why.png", R[7], f"{SL}/slide-10.png", f"{A4}/chapter-trivia.png",
    R[4], f"{A4}/thinking.png", f"{A4}/chapter-quiz.png", R[5],
    f"{A4}/thinking.png", R[6], R[5], f"{A4}/thinking.png",
    f"{A4}/stages-fixed.png", f"{A4}/waving.png", f"{A4}/outro.png",
]
plan = json.load(open(f"{BASE}/v4-build-plan.json"))["plan"]
assert len(plan) == len(IMAGES) == 31

def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True, text=True)

def nb_frames(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v",
                        "-show_entries", "stream=nb_frames", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try: return int(r.stdout.strip())
    except Exception: return -1

def parse_srt(path):
    cues = []
    for block in open(path, encoding="utf-8").read().strip().split("\n\n"):
        lines = block.split("\n")
        m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", lines[1])
        t = lambda g: int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
        cues.append((t(m.groups()[:4]), t(m.groups()[4:]), "\n".join(lines[2:])))
    return cues

def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

cues = parse_srt(f"{BASE}/captions4.srt")
seg_files = []
for i, (p, img) in enumerate(zip(plan, IMAGES)):
    out = f"{SEGDIR}/seg-{i:02d}.mp4"
    seg_files.append(out)
    if os.path.exists(out) and nb_frames(out) == p["frames"]:
        print(f"seg {i:02d} cached ({p['frames']}f)", flush=True); continue
    start, end = p["offset"], p["offset"] + p["frames"] / FPS
    local = [(max(a, start) - start, min(b, end) - start, txt)
             for a, b, txt in cues if a < end - 0.01 and b > start + 0.01]
    vf = ("scale=1280:720:force_original_aspect_ratio=decrease,"
          "pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30")
    if local:
        srt_path = f"{SEGDIR}/seg-{i:02d}.srt"
        with open(srt_path, "w") as f:
            for j, (a, b, txt) in enumerate(local, 1):
                f.write(f"{j}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
        esc = srt_path.replace(":", "\\:").replace("'", "\\'")
        vf += f",subtitles={esc}:force_style='{STYLE}'"
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", img,
         "-vf", vf, "-frames:v", str(p["frames"]), "-c:v", "libx264", "-crf", "19",
         "-preset", "medium", "-tune", "animation", "-pix_fmt", "yuv420p", "-r", "30", out])
    got = nb_frames(out)
    assert got == p["frames"], f"seg {i}: {got} frames != {p['frames']}"
    print(f"seg {i:02d} rendered ({p['frames']}f, {len(local)} cues)", flush=True)

with open(f"{SEGDIR}/concat.txt", "w") as f:
    for s in seg_files: f.write(f"file '{s}'\n")
video_only = f"{SEGDIR}/video-only.mp4"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
     f"{SEGDIR}/concat.txt", "-c", "copy", video_only])
total_frames = nb_frames(video_only)
print("video-only frames:", total_frames, flush=True)

final = f"{BASE}/science8-term3-week1-typhoon-video-lesson-v4-reftype.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", video_only, "-i", f"{BASE}/audio4/track-v4.wav",
     "-filter_complex", "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]",
     "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
     "-ar", "44100", "-movflags", "+faststart", final])
d = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                             "-of", "csv=p=0", final]).strip().decode()
print("BUILT:", final, d + "s", f"({total_frames} frames)", flush=True)
