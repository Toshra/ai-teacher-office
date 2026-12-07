#!/usr/bin/env python3
"""Weekly episode render — restart-resistant, segment-wise (v4 pattern).
Each segment is its own MP4 with captions burned per segment from
captions-v3.srt; segments are stream-copy concatenated and the assembled
audio track is muxed with loudnorm. Idempotent: a segment already rendered
with the exact frame count is skipped. Timing comes from
weekly-build-plan-v3.json so cuts land exactly on weekly-segment-map.txt times."""
import subprocess, os, re, json

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1-v2/video")
SEGDIR = f"{BASE}/seg3"; os.makedirs(SEGDIR, exist_ok=True)
STYLE = ("FontName=DejaVu Sans,FontSize=20,Bold=1,PrimaryColour=&HFFFFFF,"
         "BackColour=&H80000000,BorderStyle=3,Outline=1,Shadow=0,Alignment=2,MarginV=42")

plan = json.load(open(f"{BASE}/weekly-build-plan-v3.json"))["plan"]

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

cues = parse_srt(f"{BASE}/captions-v3.srt")

# BMP cache: looping a PNG re-decodes it every frame (~10ms/f); BMP decode is
# ~free and cut render time ~2.5x in benchmarks on this VM.
BMPDIR = f"{SEGDIR}/bmp"; os.makedirs(BMPDIR, exist_ok=True)
def bmp_of(img):
    b = f"{BMPDIR}/" + re.sub(r"[^A-Za-z0-9_.-]", "_", img.replace(BASE, "").lstrip("/")) + ".bmp"
    if not os.path.exists(b):
        run(["ffmpeg", "-y", "-v", "error", "-i", img, b])
    return b

seg_files = []
for i, p in enumerate(plan):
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
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", bmp_of(p["img"]),
         "-vf", vf, "-frames:v", str(p["frames"]), "-c:v", "libx264", "-crf", "19",
         "-preset", "veryfast", "-tune", "animation", "-pix_fmt", "yuv420p", "-r", "30", out])
    got = nb_frames(out)
    assert got == p["frames"], f"seg {i}: {got} frames != {p['frames']}"
    print(f"seg {i:03d} rendered ({p['frames']}f, {len(local)} cues)", flush=True)

with open(f"{SEGDIR}/concat.txt", "w") as f:
    for s in seg_files: f.write(f"file '{s}'\n")
video_only = f"{SEGDIR}/video-only.mp4"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
     f"{SEGDIR}/concat.txt", "-c", "copy", video_only])
total_frames = nb_frames(video_only)
print("video-only frames:", total_frames, flush=True)

final = f"{BASE}/science8-term3-week1-typhoon-WEEKLY-episode-v3.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", video_only, "-i", f"{BASE}/audio3/track-weekly-v3.wav",
     "-filter_complex", "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]",
     "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
     "-ar", "44100", "-movflags", "+faststart", final])
d = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                             "-of", "csv=p=0", final]).strip().decode()
print("BUILT:", final, d + "s", f"({total_frames} frames)", flush=True)
