#!/usr/bin/env python3
"""Assemble Lente's video lesson: slide PNGs held for narration length,
voiceover per slide, burned-in captions (narration sentences, timed by length)."""
import subprocess, os, re, json, sys

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
LEAD = 0.6   # silence before narration on each slide
TAIL = 0.9   # hold after narration ends

def dur(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path])
    return float(out.strip())

def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

slides = []
offset = 0.0
srt = []
seg_files = []
counter = 1
for i in range(1, 14):
    n = f"{i:02d}"
    audio = f"{BASE}/audio/s{n}.mp3"
    ad = dur(audio)
    seg_len = LEAD + ad + TAIL
    # captions: split narration into sentences, allocate by char length
    text = open(f"{BASE}/narration/s{n}.txt").read().strip()
    sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]
    total_chars = sum(len(s) for s in sentences) or 1
    t = offset + LEAD
    for s in sentences:
        d = ad * (len(s) / total_chars)
        srt.append(f"{counter}\n{ts(t)} --> {ts(t + d)}\n{s}\n")
        counter += 1
        t += d
    seg = f"{BASE}/seg{n}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error",
        "-loop", "1", "-i", f"{BASE}/slides/slide-{n}.png",
        "-i", audio,
        "-filter_complex",
        f"[1:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=whole_dur={seg_len}[a]",
        "-map", "0:v", "-map", "[a]",
        "-t", str(seg_len), "-r", "30",
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100",
        seg], check=True)
    seg_files.append(seg)
    offset += seg_len
    print(f"slide {n}: audio {ad:.1f}s, segment {seg_len:.1f}s, starts {offset-seg_len:.1f}s")

with open(f"{BASE}/captions.srt", "w") as f:
    f.write("\n".join(srt))
with open(f"{BASE}/concat.txt", "w") as f:
    for s in seg_files:
        f.write(f"file '{s}'\n")

joined = f"{BASE}/joined.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
    "-i", f"{BASE}/concat.txt", "-c", "copy", joined], check=True)

final = f"{BASE}/science8-term3-week1-typhoon-video-lesson.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", joined,
    "-vf", "subtitles=" + f"{BASE}/captions.srt" +
           ":force_style='FontSize=17,PrimaryColour=&HFFFFFF,OutlineColour=&H80000000,"
           "BorderStyle=1,Outline=2,Shadow=0,Alignment=2,MarginV=18'",
    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "copy", final], check=True)
print("TOTAL:", round(offset, 1), "s ->", final)
