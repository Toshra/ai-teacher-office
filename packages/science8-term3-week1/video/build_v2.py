#!/usr/bin/env python3
"""Lente v2 — TV-show style: Ken Burns motion on every slide, host-energy TTS
(audio2/), synthesized C-major pluck loop under the voice, TV captions
(bold white in semi-transparent black box, above the WRITE THIS strip)."""
import subprocess, os, re, math, struct, wave

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
LEAD, TAIL, FPS = 0.5, 0.7, 30

def dur(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path])
    return float(out.strip())

def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

# ---------- 1. Music: cheerful pluck arpeggio loop in C major ----------
SR = 44100
NOTES = {"C4": 261.63, "D4": 293.66, "E4": 329.63, "F4": 349.23, "G4": 392.00,
         "A4": 440.00, "B4": 493.88, "C5": 523.25, "E5": 659.25, "G5": 783.99}
# 8 bars, I–V–vi–IV twice; melody arpeggio + soft bass note per bar
BARS = [
    (["C4", "E4", "G4", "C5"], "C4"), (["C4", "E4", "G4", "E5"], "G4"),
    (["A4", "C5", "E5", "C5"], "A4"), (["F4", "A4", "C5", "A4"], "F4"),
    (["C4", "E4", "G4", "C5"], "C4"), (["G4", "B4", "G5", "B4"], "G4"),
    (["A4", "C5", "E5", "C5"], "A4"), (["F4", "G4", "A4", "C5"], "F4"),
]
BEAT = 0.42  # per eighth note

def pluck(freq, t0, length, buf, gain):
    n0 = int(t0 * SR); n = int(length * SR)
    for k in range(n):
        idx = n0 + k
        if idx >= len(buf): break
        t = k / SR
        env = math.exp(-4.5 * t)
        buf[idx] += gain * env * (math.sin(2 * math.pi * freq * t)
                                  + 0.35 * math.sin(4 * math.pi * freq * t)
                                  + 0.12 * math.sin(6 * math.pi * freq * t))

loop_len = len(BARS) * 4 * BEAT
buf = [0.0] * int(loop_len * SR) + [0] * SR
t = 0.0
for melody, bass in BARS:
    pluck(NOTES[bass] / 2, t, 4 * BEAT, buf, 0.20)
    for note in melody:
        pluck(NOTES[note], t, BEAT * 1.8, buf, 0.30)
        t += BEAT
peak = max(abs(x) for x in buf) or 1.0
music_path = f"{BASE}/music-loop.wav"
with wave.open(music_path, "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, x / peak * 0.9)) * 32767)) for x in buf))
print(f"music loop: {loop_len:.1f}s -> {music_path}")

# ---------- 2. Segments: zoompan Ken Burns + delayed narration ----------
MOVES = [  # (zoom start, zoom end, x drift, y drift) cycled per slide
    (1.00, 1.12, 0.0, 0.0),   # zoom in
    (1.12, 1.00, 0.0, 0.0),   # zoom out
    (1.08, 1.08, -0.03, 0.0), # pan left
    (1.08, 1.08, 0.03, 0.0),  # pan right
]
srt, seg_files, offset, counter = [], [], 0.0, 1
for i in range(1, 14):
    n = f"{i:02d}"
    audio = f"{BASE}/audio2/s{n}.mp3"
    ad = dur(audio)
    seg_len = LEAD + ad + TAIL
    frames = int(round(seg_len * FPS))
    zs, ze, dx, dy = MOVES[(i - 1) % 4]
    zexpr = f"{zs}+({ze}-{zs})*on/{frames}"
    xexpr = f"iw/2-(iw/zoom/2)+({dx})*iw*on/{frames}"
    yexpr = f"ih/2-(ih/zoom/2)+({dy})*ih*on/{frames}"
    seg = f"{BASE}/seg2-{n}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error",
        "-loop", "1", "-i", f"{BASE}/slides/slide-{n}.png", "-i", audio,
        "-filter_complex",
        f"[0:v]scale=2560:1440,zoompan=z='{zexpr}':x='{xexpr}':y='{yexpr}'"
        f":d={frames}:s=1280x720:fps={FPS},setsar=1[v];"
        f"[1:a]adelay={int(LEAD*1000)}|{int(LEAD*1000)},apad=whole_dur={seg_len}[a]",
        "-map", "[v]", "-map", "[a]", "-t", str(seg_len),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100",
        seg], check=True)
    seg_files.append(seg)
    text = open(f"{BASE}/narration2/s{n}.txt").read().strip()
    sentences = [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]
    total = sum(len(s) for s in sentences) or 1
    t = offset + LEAD
    for s in sentences:
        d = ad * (len(s) / total)
        srt.append(f"{counter}\n{ts(t)} --> {ts(t + d)}\n{s}\n")
        counter += 1; t += d
    print(f"slide {n}: audio {ad:.1f}s seg {seg_len:.1f}s move {MOVES[(i-1)%4]}")
    offset += seg_len

with open(f"{BASE}/captions2.srt", "w") as f: f.write("\n".join(srt))
with open(f"{BASE}/concat2.txt", "w") as f:
    for s in seg_files: f.write(f"file '{s}'\n")
joined = f"{BASE}/joined2.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
    "-i", f"{BASE}/concat2.txt", "-c", "copy", joined], check=True)

# ---------- 3. Mix music under voice, burn TV captions, loudnorm ----------
mixed = f"{BASE}/mixed2.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", joined,
    "-stream_loop", "-1", "-i", music_path,
    "-filter_complex", "[1:a]volume=0.10[mus];[0:a][mus]amix=inputs=2:duration=first:dropout_transition=0[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-ar", "44100", mixed], check=True)

final = f"{BASE}/science8-term3-week1-typhoon-video-lesson-v2-tvshow.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mixed,
    "-vf", "subtitles=" + f"{BASE}/captions2.srt" +
           ":force_style='FontName=DejaVu Sans,FontSize=19,Bold=1,PrimaryColour=&HFFFFFF,"
           "BackColour=&H90000000,BorderStyle=3,Outline=1,Shadow=0,Alignment=2,MarginV=64'",
    "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "-af", "loudnorm=I=-17:TP=-1.5:LRA=11", "-c:a", "aac", "-ar", "44100", final], check=True)
print("TOTAL:", round(offset, 1), "s ->", final)
