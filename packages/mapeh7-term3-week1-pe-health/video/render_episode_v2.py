#!/usr/bin/env python3
"""Lente — MAPEH 7 episode v2 render (TEACHER-APPROVED MOTION EXCEPTION, 2026-12-02).
Segment 0 rebuilt: the moving Canva AI clip (8.0 s, native motion) plays first as
the opening hook under the SAME hook narration (audio track unchanged); the clip's
final frame then holds for the remainder of the 467-frame hook segment. Segments
1-52 are v1's rendered files, untouched. Same captions timing, same segment map,
same loudnorm mux as v1."""
import subprocess, os, json, shutil

BASE = os.path.expanduser("~/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health")
VID = f"{BASE}/video"
SEG2 = f"{VID}/seg2"; os.makedirs(SEG2, exist_ok=True)
STYLE = ("FontName=DejaVu Sans,FontSize=20,Bold=1,PrimaryColour=&HFFFFFF,"
         "BackColour=&H80000000,BorderStyle=3,Outline=1,Shadow=0,Alignment=2,MarginV=42")
HOOK_FRAMES = 467          # v1 plan: hook segment = 467 frames @30fps (15.5667 s)
CLIP_FRAMES = 240          # canva-clip.mp4 = 240 frames @30fps (8.0 s)
HOLD_S = (HOOK_FRAMES - CLIP_FRAMES) / 30  # 7.5667 s of cloned final frame

def run(cmd):
    subprocess.run(cmd, check=True, capture_output=True, text=True)

def nb_frames(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v",
                        "-show_entries", "stream=nb_frames", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try: return int(r.stdout.strip())
    except Exception: return -1

# --- segment 0 (v2): Canva clip + final-frame hold + v1's burned hook captions ---
seg0 = f"{SEG2}/seg-000.mp4"
if not (os.path.exists(seg0) and nb_frames(seg0) == HOOK_FRAMES):
    srt_path = f"{VID}/seg/seg-000.srt"
    esc = srt_path.replace(":", "\\:").replace("'", "\\'")
    vf = ("scale=1280:720:force_original_aspect_ratio=decrease,"
          "pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30,"
          f"tpad=stop_mode=clone:stop_duration={HOLD_S:.4f},"
          f"subtitles={esc}:force_style='{STYLE}'")
    run(["ffmpeg", "-y", "-v", "error", "-i", f"{VID}/canva-clip.mp4",
         "-vf", vf, "-frames:v", str(HOOK_FRAMES), "-an",
         "-c:v", "libx264", "-crf", "19", "-preset", "veryfast", "-tune", "animation",
         "-pix_fmt", "yuv420p", "-r", "30", seg0])
    got = nb_frames(seg0)
    assert got == HOOK_FRAMES, f"seg0 v2: {got} != {HOOK_FRAMES}"
print("seg-000 v2 ok (467f: 240 clip + 227 hold)", flush=True)

# --- concat: new seg0 + v1 seg-001..052 (stream copy, identical codec params) ---
seg_files = [seg0] + [f"{VID}/seg/seg-{i:03d}.mp4" for i in range(1, 53)]
with open(f"{SEG2}/concat.txt", "w") as f:
    for s in seg_files: f.write(f"file '{s}'\n")
video_only = f"{SEG2}/video-only.mp4"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
     f"{SEG2}/concat.txt", "-c", "copy", video_only])
total_frames = nb_frames(video_only)
print("video-only frames:", total_frames, flush=True)
assert total_frames == 16723, f"total frames {total_frames} != 16723 (v1)"

# --- mux with v1's assembled audio track, identical loudnorm settings ---
final = f"{VID}/mapeh7-term3-week1-first-aid-episode-v2.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", video_only, "-i", f"{VID}/audio/track.wav",
     "-filter_complex", "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]",
     "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
     "-ar", "44100", "-movflags", "+faststart", final])
d = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                             "-of", "csv=p=0", final]).strip().decode()
print("BUILT:", final, d + "s", f"({total_frames} frames)", flush=True)

# --- v2 sidecar files: identical timing (audio/boundaries unchanged) ---
shutil.copyfile(f"{VID}/captions.srt", f"{VID}/captions-v2.srt")
shutil.copyfile(f"{VID}/segment-map.txt", f"{VID}/segment-map-v2.txt")
print("captions-v2.srt + segment-map-v2.txt written (timing identical to v1)", flush=True)
