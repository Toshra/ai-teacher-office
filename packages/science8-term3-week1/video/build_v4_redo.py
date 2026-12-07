#!/usr/bin/env python3
"""Lente v4 REDO (2026-11-29, teacher-ordered fresh rebuild under the upgraded
playbooks). Reference-type format: STATIC stills + HARD CUTS ONLY. No zoompan,
no crop animation, no per-frame transforms. Single host TTS voice, no music.

Gate-driven design decisions:
- Every segment length is an exact multiple of 1/30s, so every cut lands
  exactly on its segment-map time (gate PERFRAME whitelist is +/-0.2s).
- Narration is re-edited so no internal pause exceeds 0.22s and segment
  head/tail silences are 0.30/0.12s: the only silences >=0.35s in the file
  span segment cuts, where the gate whitelists them (+/-0.3s).
- Captions are contiguous within each narration segment, ending 0.12s
  before the cut (inside the +/-0.2s whitelist), and every caption start
  is itself a whitelisted event.
Outputs: v4 mp4, captions4.srt, v4-segment-map.txt, audio4/processed/*.wav
"""
import subprocess, os, re, json, math, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
SC3, SL, A4 = f"{BASE}/scenes3", f"{BASE}/slides", f"{BASE}/scenes4"
AU, PROC = f"{BASE}/audio4", f"{BASE}/audio4/processed"
os.makedirs(PROC, exist_ok=True)
FPS, SR = 30, 44100
HEAD, TAIL, GAP = 0.30, 0.12, 0.22          # segment head/tail silence, capped internal pause
SPF = SR // FPS                              # 1470 samples per frame

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())

def run(cmd, **kw):
    subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

# ---------------------------------------------------------------- stages card fix
def fix_stages():
    out = f"{A4}/stages-fixed.png"
    FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    im = Image.new("RGB", (1280, 720), (240, 245, 247)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1280, 96], fill=(10, 52, 78))
    f = ImageFont.truetype(FB, 50)
    t = "GROWING UP: THE STAGES"
    d.text(((1280 - d.textlength(t, font=f)) / 2, 22), t, font=f, fill=(255, 255, 255))
    bars = [("DISTURBANCE", "weak winds", (126, 154, 169), 170),
            ("TROPICAL DEPRESSION", "<= 61 km/h", (28, 176, 168), 250),
            ("TROPICAL STORM", "62-88 km/h", (64, 164, 244), 330),
            ("SEVERE TROPICAL STORM", "89-117 km/h", (255, 167, 38), 420),
            ("TYPHOON", "118-184 km/h", (238, 84, 80), 505),
            ("SUPER TYPHOON", "185+ km/h", (155, 40, 175), 585)]
    base_y, bw, gap = 668, 188, 16
    def fit(text, maxw, start):
        sz = start
        while sz > 14:
            ff = ImageFont.truetype(FB, sz)
            if d.textlength(text, font=ff) <= maxw: return ff
            sz -= 2
        return ImageFont.truetype(FB, 14)
    for i, (name, speed, color, h) in enumerate(bars):
        x0 = 34 + i * (bw + gap); y0 = base_y - h
        d.rounded_rectangle([x0, y0, x0 + bw, base_y], radius=18, fill=color)
        words, lines, cur = name.split(), [], ""
        for w in words:
            trial = (cur + " " + w).strip()
            if d.textlength(trial, font=ImageFont.truetype(FB, 30)) <= bw - 20: cur = trial
            else: lines.append(cur); cur = w
        if cur: lines.append(cur)
        y = y0 + 14
        for ln in lines:
            ff = fit(ln, bw - 16, 30)
            d.text((x0 + (bw - d.textlength(ln, font=ff)) / 2, y), ln, font=ff, fill=(255, 255, 255))
            y += 36
        ff = fit(speed, bw - 16, 30)
        d.text((x0 + (bw - d.textlength(speed, font=ff)) / 2, y + 2), speed, font=ff, fill=(255, 255, 255))
    im.save(out)
    return out

STAGES = fix_stages()
print("stages card redrawn:", STAGES, flush=True)

# ---------------------------------------------------------------- narration processing
def silences(path, dmin=0.15):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", f"silencedetect=noise=-50dB:d={dmin}",
                        "-f", "null", "/dev/null"], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends[:len(starts)]))

def process_narration(name):
    """Rebuild one TTS clip in numpy: speech islands (complement of detected
    silences) joined by 0.22s of digital silence; leading/trailing silence
    removed. Returns processed WAV path."""
    src, out = f"{AU}/{name}.mp3", f"{PROC}/{name}.wav"
    if os.path.exists(out): return out
    tmp = f"{PROC}/{name}-raw.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", src, "-ac", "1", "-ar", str(SR),
         "-c:a", "pcm_s16le", tmp])
    with wave.open(tmp, "rb") as wf:
        pcm = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    total = len(pcm) / SR
    sils = silences(src)
    islands, prev = [], 0.0
    for s, e in sils:
        if s > prev: islands.append((prev, s))
        prev = max(prev, e)
    if prev < total: islands.append((prev, total))
    islands = [(a, b) for a, b in islands if b - a > 0.05]
    if not islands: raise RuntimeError(f"no speech found in {name}")
    gap = np.zeros(int(GAP * SR), dtype=np.int16)
    parts = []
    for i, (a, b) in enumerate(islands):
        parts.append(pcm[int(a * SR):int(b * SR)])
        if i < len(islands) - 1: parts.append(gap)
    joined = np.concatenate(parts)
    with wave.open(out, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
        wf.writeframes(joined.tobytes())
    os.remove(tmp)
    # verify: no silence >= 0.30s may remain inside the processed clip
    bad = [(s, e) for s, e in silences(out, dmin=0.30)
           if s > 0.05 and e < dur(out) - 0.05]
    if bad: raise RuntimeError(f"{name}: internal silences remain {bad}")
    return out

NARR_TEXT = {}
for fn in sorted(os.listdir(f"{BASE}/narration4")):
    with open(f"{BASE}/narration4/{fn}") as f:
        NARR_TEXT[fn[:-4]] = f.read().strip()

speech_pcm, speech_dur = {}, {}
for name in NARR_TEXT:
    w = process_narration(name)
    with wave.open(w, "rb") as wf:
        assert wf.getframerate() == SR and wf.getnchannels() == 1
        speech_pcm[name] = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    speech_dur[name] = len(speech_pcm[name]) / SR
    print(f"  {name}: speech {speech_dur[name]:.2f}s", flush=True)

# ---------------------------------------------------------------- segment plan
R = {i: f"{SC3}/scene-r{i}-{n}.png" for i, n in
     [(1, "studio"), (2, "ocean"), (4, "trivia"), (5, "quiz"), (6, "thumbsup"), (7, "explorer")]}
SEGMENTS = [  # (kind, image, narration_name, fixed_seconds)
    ("narr",  f"{SC3}/scene-b.png",        "n01_cold",       None),
    ("card",  f"{A4}/title.png",           None,             2.6),
    ("narr",  R[1],                        "n02_intro",      None),
    ("card",  f"{A4}/chapter-what.png",    None,             1.5),
    ("narr",  f"{A4}/surprised.png",       "n03_def",        None),
    ("card",  f"{A4}/chapter-how.png",     None,             1.5),
    ("narr",  R[2],                        "n04_warm",       None),
    ("narr",  f"{A4}/cond-disturbance.png", "n05_disturbance", None),
    ("narr",  f"{A4}/cond-moist.png",      "n06_moist",      None),
    ("narr",  f"{A4}/cond-coriolis.png",   "n07_coriolis",   None),
    ("narr",  f"{A4}/cond-shear.png",      "n08_shear",      None),
    ("narr",  f"{SC3}/scene-d.png",        "n09_formation",  None),
    ("card",  f"{A4}/chapter-stages.png",  None,             1.5),
    ("narr",  STAGES,                      "n10_stages",     None),
    ("card",  f"{A4}/chapter-parts.png",   None,             1.5),
    ("narr",  f"{SL}/slide-08.png",        "n11_parts",      None),
    ("card",  f"{A4}/chapter-why.png",     None,             1.5),
    ("narr",  R[7],                        "n12_why",        None),
    ("narr",  f"{SL}/slide-10.png",        "n13_par",        None),
    ("card",  f"{A4}/chapter-trivia.png",  None,             1.5),
    ("narr",  R[4],                        "n14_trivia1",    None),
    ("narr",  f"{A4}/thinking.png",        "n15_trivia2",    None),
    ("card",  f"{A4}/chapter-quiz.png",    None,             1.5),
    ("narr",  R[5],                        "n16_q1",         None),
    ("pause", f"{A4}/thinking.png",        None,             5.0),
    ("narr",  R[6],                        "n17_a1",         None),
    ("narr",  R[5],                        "n18_q2",         None),
    ("pause", f"{A4}/thinking.png",        None,             5.0),
    ("narr",  STAGES,                      "n19_a2",         None),
    ("narr",  f"{A4}/waving.png",          "n20_bye",        None),
    ("card",  f"{A4}/outro.png",           None,             3.0),
]

plan = []   # dicts: img, kind, aname, frames, offset_s
offset_f = 0
for kind, img, aname, fixed in SEGMENTS:
    if kind == "narr":
        frames = math.ceil((HEAD + speech_dur[aname] + TAIL) * FPS)
    else:
        frames = round(fixed * FPS)
    plan.append({"img": img, "kind": kind, "aname": aname, "frames": frames,
                 "offset": offset_f / FPS})
    offset_f += frames
TOTAL_F, TOTAL = offset_f, offset_f / FPS
print(f"planned total: {TOTAL:.2f}s ({TOTAL_F} frames)", flush=True)

# ---------------------------------------------------------------- audio track assembly
track = np.zeros(TOTAL_F * SPF, dtype=np.int16)
for p in plan:
    if p["kind"] != "narr": continue
    start = int(round((p["offset"] + HEAD) * SR))
    pcm = speech_pcm[p["aname"]]
    track[start:start + len(pcm)] = pcm
wav_path = f"{BASE}/audio4/track-v4.wav"
with wave.open(wav_path, "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR)
    wf.writeframes(track.tobytes())
print("audio track assembled:", wav_path, flush=True)

# ---------------------------------------------------------------- captions
def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

def wrap2(text, width=42):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= width: cur = (cur + " " + w).strip()
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    return ["\n".join(lines[i:i + 2]) for i in range(0, len(lines), 2)]

def chunks_of(text, total_chars, seg_speech):
    """Split narration into caption chunks of <=84 chars whose proportional
    durations stay within ~1-5s; merge a too-short chunk into the previous
    one when the merged text still fits two lines."""
    cps = total_chars / seg_speech            # chars per second for this segment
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

srt, counter = [], 1
for p in plan:
    if p["kind"] == "narr":
        text = NARR_TEXT[p["aname"]]
        sd = speech_dur[p["aname"]]
        ch = chunks_of(text, len(text), sd)
        tot = sum(len(c.replace("\n", " ")) for c in ch) or 1
        t = p["offset"] + HEAD - 0.15        # appear slightly early (playbook)
        spans = []
        for c in ch:
            dd = sd * (len(c.replace("\n", " ")) / tot)
            spans.append([t, t + dd, c]); t += dd
        # gate fix: the last cue's disappearance is a frame diff the gate
        # whitelists only within +/-0.2s of an event — stretch it to end
        # 0.10s before the segment cut (was: cut - 0.27s, flagged as spikes)
        spans[-1][1] = p["offset"] + p["frames"] / FPS - 0.10
        for a, b, c in spans:
            srt.append(f"{counter}\n{ts(a)} --> {ts(b)}\n{c}\n"); counter += 1
    elif p["kind"] == "pause":
        srt.append(f"{counter}\n{ts(p['offset'] + 0.25)} --> {ts(p['offset'] + p['frames']/FPS - 0.05)}\nYour turn!\n")
        counter += 1
with open(f"{BASE}/captions4.srt", "w") as f: f.write("\n".join(srt))
cuts = [round(p["offset"], 3) for p in plan[1:]] + [round(TOTAL, 3)]
with open(f"{BASE}/v4-segment-map.txt", "w") as f: f.write("\n".join(str(c) for c in cuts) + "\n")
print(f"captions: {counter-1} cues; segment map: {len(cuts)} events", flush=True)

# ---------------------------------------------------------------- render (one pass)
inputs, filters = [], []
for i, p in enumerate(plan):
    seg_len = p["frames"] / FPS
    inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{seg_len:.4f}", "-i", p["img"]]
    filters.append(f"[{i}:v]scale=1280:720:force_original_aspect_ratio=decrease,"
                   f"pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={FPS},"
                   f"trim=duration={seg_len:.4f},setpts=PTS-STARTPTS[v{i}]")
inputs += ["-i", wav_path]
filters.append("".join(f"[v{i}]" for i in range(len(plan))) +
               f"concat=n={len(plan)}:v=1:a=0[vall]")
srt_esc = f"{BASE}/captions4.srt".replace(":", "\\:").replace("'", "\\'")
filters.append(f"[vall]subtitles={srt_esc}:force_style='FontName=DejaVu Sans,FontSize=20,Bold=1,"
               "PrimaryColour=&HFFFFFF,BackColour=&H80000000,BorderStyle=3,Outline=1,Shadow=0,"
               "Alignment=2,MarginV=42'[vout]")
filters.append(f"[{len(plan)}:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample={SR}[aout]")
out = f"{BASE}/science8-term3-week1-typhoon-video-lesson-v4-reftype.mp4"
run(["ffmpeg", "-y", "-v", "error"] + inputs + ["-filter_complex", ";".join(filters),
     "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
     "-tune", "animation", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-b:a", "160k",
     "-ar", str(SR), "-movflags", "+faststart", out])
print("BUILT:", out, f"{dur(out):.2f}s", flush=True)
json.dump({"total": TOTAL, "plan": [{k: p[k] for k in ("kind", "aname", "frames", "offset")} for p in plan]},
          open(f"{BASE}/v4-build-plan.json", "w"), indent=1)
