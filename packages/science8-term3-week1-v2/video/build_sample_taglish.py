#!/usr/bin/env python3
"""STYLE SAMPLE build — Taglish conyo narration, OPENING section only.
Mirrors build_weekly_v2.py / render_weekly_v2.py method exactly (same voice,
speed, island-join processing, caption chunking, subtitle style, loudnorm),
but only for plan segments 0-3 (cold open, title card, contents, objectives).
Segment lengths are recomputed from the NEW speech durations, same formula:
frames = ceil((HEAD + speech + TAIL) * 30); title card keeps its 78 frames."""
import subprocess, os, re, math, wave, json
import numpy as np

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1-v2/video")
S = f"{BASE}/sampleS"
AU, PROC, SEG = f"{S}/audio", f"{S}/processed", f"{S}/seg"
for d in (AU, PROC, SEG): os.makedirs(d, exist_ok=True)
FPS, SR = 30, 44100
HEAD, TAIL, GAP = 0.30, 0.12, 0.22
SPF = SR // FPS
STYLE = ("FontName=DejaVu Sans,FontSize=20,Bold=1,PrimaryColour=&HFFFFFF,"
         "BackColour=&H80000000,BorderStyle=3,Outline=1,Shadow=0,Alignment=2,MarginV=42")

TEXTS = {
    "s_cold": "Uy, ang lakas ng hangin! Yumanig na ang mga palmera dito sa Bislig. At ayan na nga — itinaas na ng PAGASA ang Signal Number One sa Surigao del Sur. Pero teka muna — ano ba talaga ang isang typhoon? At nasaan ang bagyong ito bago pa siya dumating sa atin?",
    "s_contents": "Welcome back, explorers! Ako si Teacher Reyn, at this week, sasagutin natin ang isang malaking tanong: saan ba nanggagaling ang mga typhoon — at bakit ba sila palaging bumibisita sa Philippines? Eto ang journey natin. Session one: ang typhoon recipe — ano ang kailangan ng bagyo para mabuo. Session two: paano lumalaki ang bagyo — ang stages at parts niya. Session three: magko-compare tayo ng dalawang cases sa mapa. Session four: ang PAR — ang watch zone ng PAGASA. At session five: tayo mismo ang magpa-plot ng typhoon track! Five sessions, one story. Simulan na natin!",
    "s_obj": "Sa dulo ng week na ito, apat na bagay ang kaya niyo nang gawin. One: pangalanan kung ano ang kailangan ng typhoon para mabuo. Two: ikuwento kung paano lumalaki ang typhoon, step by step. Three: ipaliwanag kung bakit maraming typhoon ang Philippines. At four: hanapin ang PAR sa mapa, at i-plot ang path ng bagyo. Tandaan niyo ang apat na goals na ito, ha — kasi bawat session, isa ang bubuuin natin. Kaya niyo yan!",
}
SEGMENTS = [  # (kind, img, aname or card_seconds)
    ("narr", f"{BASE}/scenes3/scene-b.png", "s_cold"),
    ("card", f"{BASE}/scenes4/title.png", 2.6),
    ("narr", f"{BASE}/scenesW/contents.png", "s_contents"),
    ("narr", f"{BASE}/scenesW/contents.png", "s_obj"),
]

def run(cmd, **kw):
    subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())

# ---------------------------------------------------------------- TTS
def tts_one(name):
    out = f"{AU}/{name}.mp3"
    if os.path.exists(out): return
    cmd = ["/opt/hatch/bin/tts", "--text", TEXTS[name], "--voice", "avocado_v2:MAI_03",
           "--speed", "108", "--output", out]
    try:
        run(cmd)
    except subprocess.CalledProcessError:
        print(f"TTS retry: {name}", flush=True)
        run(cmd)  # one direct retry, per brief
    print(f"TTS ok: {name} ({dur(out):.2f}s raw)", flush=True)

for n in TEXTS: tts_one(n)

# ------------------------------------------------- narration processing (v2 method)
def silences(path, dmin=0.15):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", f"silencedetect=noise=-50dB:d={dmin}",
                        "-f", "null", "-"], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends))

def process_narration(src_mp3, out_wav):
    if os.path.exists(out_wav): return out_wav
    tmp = out_wav.replace(".wav", "-raw.wav")
    run(["ffmpeg", "-y", "-v", "error", "-i", src_mp3, "-ac", "1", "-ar", str(SR),
         "-c:a", "pcm_s16le", tmp])
    with wave.open(tmp, "rb") as wf:
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    total = len(pcm) / SR
    sils = silences(src_mp3)
    islands, prev = [], 0.0
    for s, e in sils:
        if s > prev: islands.append((prev, s))
        prev = max(prev, e)
    if prev < total: islands.append((prev, total))
    islands = [(a, b) for a, b in islands if b - a > 0.05]
    if not islands: raise RuntimeError(f"no speech found in {src_mp3}")
    gap = np.zeros(int(GAP * SR), dtype=np.int16)
    parts = []
    for i, (a, b) in enumerate(islands):
        parts.append(pcm[int(a * SR):int(b * SR)])
        if i < len(islands) - 1: parts.append(gap)
    joined = np.concatenate(parts)
    with wave.open(out_wav, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes(joined.tobytes())
    os.remove(tmp)
    return out_wav

speech_pcm, speech_dur = {}, {}
for name in TEXTS:
    w = process_narration(f"{AU}/{name}.mp3", f"{PROC}/{name}.wav")
    with wave.open(w, "rb") as wf:
        speech_pcm[name] = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    speech_dur[name] = len(speech_pcm[name]) / SR
    print(f"speech {name}: {speech_dur[name]:.2f}s", flush=True)

# ---------------------------------------------------------------- plan + track
plan, offset_f = [], 0
for kind, img, x in SEGMENTS:
    if kind == "narr":
        frames = math.ceil((HEAD + speech_dur[x] + TAIL) * FPS)
        plan.append({"kind": kind, "img": img, "aname": x, "frames": frames, "offset": offset_f / FPS})
    else:
        frames = round(x * FPS)
        plan.append({"kind": kind, "img": img, "aname": None, "frames": frames, "offset": offset_f / FPS})
    offset_f += frames
TOTAL = offset_f / FPS
print(f"sample total: {TOTAL:.2f}s ({offset_f} frames)", flush=True)

track = np.zeros(offset_f * SPF, dtype=np.int16)
for p in plan:
    if p["kind"] != "narr": continue
    start = int(round((p["offset"] + HEAD) * SR))
    pcm = speech_pcm[p["aname"]]
    track[start:start + len(pcm)] = pcm
track_wav = f"{S}/track.wav"
with wave.open(track_wav, "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(track.tobytes())

# ---------------------------------------------------------------- captions (v2 method)
def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

def wrap2(text, width=42):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        if len(cur) + len(w_) + 1 <= width: cur = (cur + " " + w_).strip()
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return ["\n".join(lines[i:i + 2]) for i in range(0, len(lines), 2)]

def chunks_of(text, seg_speech):
    cps = len(text) / seg_speech
    max_chars = min(84, int(4.7 * cps))
    pieces = []
    for sent in [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]:
        if len(sent) <= max_chars: pieces.append(sent)
        else:
            subs = [x.strip() for x in re.split(r"(?<=,)\s+|\s+—\s+|(?<=;)\s+", sent) if x.strip()]
            cur = ""
            for sub in subs:
                if len(cur) + len(sub) + 1 <= max_chars: cur = (cur + " " + sub).strip()
                else:
                    if cur: pieces.append(cur)
                    cur = sub
            if cur: pieces.append(cur)
    chunks = []
    for p in pieces: chunks.extend(wrap2(p))
    merged = []
    for c in chunks:
        flat = c.replace("\n", " ")
        if merged and len(flat) / cps < 1.1 and \
           len(merged[-1].replace("\n", " ")) + len(flat) <= 84:
            merged[-1] = wrap2(merged[-1].replace("\n", " ") + " " + flat)[0]
        else: merged.append(c)
    return merged

cues = []  # (start, end, text) global
for p in plan:
    if p["kind"] != "narr": continue
    text, sd = TEXTS[p["aname"]], speech_dur[p["aname"]]
    ch = chunks_of(text, sd)
    tot = sum(len(c.replace("\n", " ")) for c in ch) or 1
    t = p["offset"] + HEAD - 0.15
    spans = []
    for c in ch:
        dd = sd * (len(c.replace("\n", " ")) / tot)
        spans.append([t, t + dd, c]); t += dd
    spans[-1][1] = p["offset"] + p["frames"] / FPS - 0.10
    cues.extend((a, b, c) for a, b, c in spans)

# ---------------------------------------------------------------- render segments
def nb_frames(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v",
                        "-show_entries", "stream=nb_frames", "-of", "csv=p=0", path],
                       capture_output=True, text=True)
    try: return int(r.stdout.strip())
    except Exception: return -1

BMPDIR = f"{SEG}/bmp"; os.makedirs(BMPDIR, exist_ok=True)
def bmp_of(img):
    b = f"{BMPDIR}/" + re.sub(r"[^A-Za-z0-9_.-]", "_", img.replace(BASE, "").lstrip("/")) + ".bmp"
    if not os.path.exists(b):
        run(["ffmpeg", "-y", "-v", "error", "-i", img, b])
    return b

seg_files = []
for i, p in enumerate(plan):
    out = f"{SEG}/seg-{i:03d}.mp4"; seg_files.append(out)
    if os.path.exists(out) and nb_frames(out) == p["frames"]: continue
    start, end = p["offset"], p["offset"] + p["frames"] / FPS
    local = [(max(a, start) - start, min(b, end) - start, txt)
             for a, b, txt in cues if a < end - 0.01 and b > start + 0.01]
    vf = ("scale=1280:720:force_original_aspect_ratio=decrease,"
          "pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30")
    if local:
        srt_path = f"{SEG}/seg-{i:03d}.srt"
        with open(srt_path, "w") as f:
            for j, (a, b, txt) in enumerate(local, 1):
                f.write(f"{j}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
        esc = srt_path.replace(":", "\\:").replace("'", "\\'")
        vf += f",subtitles={esc}:force_style='{STYLE}'"
    run(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", bmp_of(p["img"]),
         "-vf", vf, "-frames:v", str(p["frames"]), "-c:v", "libx264", "-crf", "19",
         "-preset", "veryfast", "-tune", "animation", "-pix_fmt", "yuv420p", "-r", "30", out])
    assert nb_frames(out) == p["frames"], f"seg {i} frame mismatch"
    print(f"seg {i} rendered ({p['frames']}f)", flush=True)

with open(f"{SEG}/concat.txt", "w") as f:
    for s in seg_files: f.write(f"file '{s}'\n")
video_only = f"{SEG}/video-only.mp4"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i",
     f"{SEG}/concat.txt", "-c", "copy", video_only])
final = f"{BASE}/narration-sample-taglish-opening.mp4"
run(["ffmpeg", "-y", "-v", "error", "-i", video_only, "-i", track_wav,
     "-filter_complex", "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]",
     "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
     "-ar", "44100", "-movflags", "+faststart", final])
print("BUILT:", final, f"{dur(final):.2f}s", flush=True)
