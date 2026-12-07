#!/usr/bin/env python3
"""Lente — MAPEH 7 episode v3 render (TEACHER FEEDBACK BUILD, 2026-12-02).
Segment 0 is v2's rendered file copied byte-identical (Canva clip opening,
teacher-approved motion exception — untouched). Segments 1-52 are rendered
from the v3 plan (new slower, low-vocabulary narration): same stills, same
burned-caption style, hard cuts only. Audio: audio4/track4.wav (segment 0 =
v1 hook.wav verbatim + new speed-95 processed segments), same loudnorm mux
as v1/v2 (I=-16)."""
import subprocess, os, re, json, shutil

BASE = os.path.expanduser("~/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health")
VID = f"{BASE}/video"
SEGDIR = f"{VID}/seg4"; os.makedirs(SEGDIR, exist_ok=True)
STYLE = ("FontName=DejaVu Sans,FontSize=20,Bold=1,PrimaryColour=&HFFFFFF,"
         "BackColour=&H80000000,BorderStyle=3,Outline=1,Shadow=0,Alignment=2,MarginV=42")
plan = json.load(open(f"{VID}/episode-build-plan-v4.json"))["plan"]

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

cues = parse_srt(f"{VID}/captions-v4.srt")

def img_path(img):
    if img == "CANVA":
        return f"{VID}/canva-hook-still.png"
    return f"{BASE}/slides_png/{img}.png"

# --- segment 0: v2's file, byte-identical copy ---
seg0 = f"{SEGDIR}/seg-000.mp4"
shutil.copyfile(f"{VID}/seg2/seg-000.mp4", seg0)
assert nb_frames(seg0) == plan[0]["frames"] == 467, "seg0 copy mismatch"
print("seg 000 = v2 file copied byte-identical (467f)", flush=True)

seg_files = [seg0]
for i, p in enumerate(plan):
    if i == 0: continue
    out = f"{SEGDIR}/seg-{i:03d}.mp4"
    seg_files.append(out)
    if os.path.exists(out) and nb_frames(out) == p["frames"]:
        continue
    start, end = p["offset"], p["offset"] + p["frames"] / 30
    local = [(max(a, start) - start, min(b, end) - start, txt)
             for a, b, txt in cues if a < end - 0.01 and b > start + 0.01]
    vf = ("scale=1280:720:force_original_aspect_ratio=decrease,"
          "pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30")
    if local:
        srt_path = f"{SEGDIR}/seg-{i:03d}.srt"
        with open(srt_path, "w") as f:
            for j, (a, b, txt) in enumerate(local, 1):
                f.write(f"{j}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
        esc = srt_path.replace(":", "\\:").replace("'", "\\'")
        vf += f",subtitles={esc}:force_style='{STYLE}'"
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", img_path(p["img"]),
         "-vf", vf, "-frames:v", str(p["frames"]), "-c:v", "libx264", "-crf", "19",
         "-preset", "veryfast", "-tune", "animation", "-pix_fmt", "yuv420p", "-r", "30", out])
    got = nb_frames(out)
    assert got == p["frames"], f"seg {i}: {got} != {p['frames']}"
    print(f"seg {i:03d} ok ({p['frames']}f)", flush=True)

with open(f"{SEGDIR}/concat.txt", "w") as f:
    for s in seg_files: f.write(f"file '{s}'\n")
video_only = f"{SEGDIR}/video-only.mp4"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
     f"{SEGDIR}/concat.txt", "-c", "copy", video_only])
total_frames = nb_frames(video_only)
expected = sum(p["frames"] for p in plan)
print("video-only frames:", total_frames, "expected:", expected, flush=True)
assert total_frames == expected

final = f"{VID}/mapeh7-term3-week1-first-aid-episode-v4.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", video_only, "-i", f"{VID}/audio4/track4.wav",
     "-filter_complex", "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]",
     "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
     "-ar", "44100", "-movflags", "+faststart", final])
d = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                             "-of", "csv=p=0", final]).strip().decode()
print("BUILT:", final, d + "s", f"({total_frames} frames)", flush=True)
