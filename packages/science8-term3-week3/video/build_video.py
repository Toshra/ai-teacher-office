#!/usr/bin/env python3
"""Lente — Science 8 Term 3 Week 3 (Tides) episode build.
Pipeline shape copied from Week 1 v3 (build_weekly_v3.py): sentence-by-sentence
TTS (avocado_v2:MAI_03, speed 100, per-sentence en/tl), EVERY segment
Whisper-verified (pace 1.4-3.6 wps + WER <= 0.45) with auto re-render,
island-join processing with internal-silence assert, clip audit, captions
regenerated from final narration, segment map + build plan JSON.
Run with the faster-whisper venv: ~/workspace/.fwvenv/bin/python build_video.py"""
import subprocess, os, re, json, sys, time, math, wave
from concurrent.futures import ThreadPoolExecutor
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from narration_texts import SEGMENTS, PAUSES, PAUSE_TEXT

BASE = os.path.dirname(os.path.abspath(__file__))
AU, PROC, NTX = f"{BASE}/audio", f"{BASE}/audio/processed", f"{BASE}/narration"
for d in (AU, PROC, NTX, f"{AU}/chunks"): os.makedirs(d, exist_ok=True)
FPS, SR = 30, 44100
HEAD, TAIL = 0.30, 0.12
SPEED = "100"
FADE = int(0.005 * SR)
SPF = SR // FPS

TEXTS = {name: text for (_, name, _, _, text) in SEGMENTS}
for name, text in TEXTS.items():
    with open(f"{NTX}/{name}.txt", "w") as f: f.write(text + "\n")
NARR_NAMES = list(TEXTS)

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())

def run(cmd, **kw):
    subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

from faster_whisper import WhisperModel
import difflib
WMODEL = WhisperModel("small", device="cpu", compute_type="int8")

def _norm(s):
    s = s.lower().replace("\u2019", "'")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    return s.split()

def _wer(ref, hyp):
    sm = difflib.SequenceMatcher(a=ref, b=hyp)
    e = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'replace': e += max(i2 - i1, j2 - j1)
        elif tag == 'delete': e += i2 - i1
        elif tag == 'insert': e += j2 - j1
    return e / max(len(ref), 1)

def check_render(text, path):
    d = dur(path); nw = len(text.split()); wps = nw / d
    ref = _norm(text)
    def wer_for(lang):
        segs, _ = WMODEL.transcribe(path, beam_size=1, vad_filter=False, language=lang)
        hyp = " ".join(s.text for s in segs).strip()
        return _wer(ref, _norm(hyp))
    w = wer_for(None)
    if not (w <= 0.30 and 1.4 <= wps <= 3.6):
        w = min(w, wer_for("tl"))
    ok = (1.4 <= wps <= 3.6) and (w <= 0.45)
    return ok, round(wps, 2), round(w, 2)

TL_MARKERS = set("""ang ng sa ay na mo ko niyo ninyo tayo kami sila natin namin nila siya ito iyan iyon
dito doon kung para bago habang kapag dahil kasi pero at o isang mga hindi huwag pag mas lang din rin pa ba
ha po daw raw yung ngayon tandaan sabihin ibig kumusta natin si ni kay muna ano bakit paano kaya niyo
niya natin dito doon ganito iyan iyon sila tayo kami ako ikaw siya atin inyo kanila""".split())

def lang_of(sent):
    words = re.findall(r"[a-z']+", sent.lower())
    if not words: return "en"
    hits = sum(1 for w in words if w in TL_MARKERS)
    return "tl" if hits / len(words) >= 0.28 else "en"

def sentences_of(text):
    raw = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    # TTS refuses very short fragments (e.g. "A: neap.") — merge any sentence
    # under 4 words into the following one (or the previous, if last).
    out = []
    for s in raw:
        if out and len(out[-1].split()) < 4:
            out[-1] = out[-1] + " " + s
        else:
            out.append(s)
    if len(out) > 1 and len(out[-1].split()) < 4:
        out[-2] = out[-2] + " " + out[-1]; out.pop()
    return out

def render_sentence(sent, out):
    first = lang_of(sent)
    order = [first, "en" if first == "tl" else "tl"]
    for lang in order:
        for att in range(2):
            try:
                run(["/opt/hatch/bin/tts", "--text", sent, "--voice", "avocado_v2:MAI_03",
                     "--speed", SPEED, "--language", lang, "--output", out])
                return lang
            except subprocess.CalledProcessError:
                time.sleep(3)
    raise RuntimeError(f"sentence failed in both languages: {sent[:60]}")

def decode_f32(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1",
                        "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)

def assemble_segment(name, text):
    parts = []
    for i, sent in enumerate(sentences_of(text)):
        cp = f"{AU}/chunks/{name}_{i:02d}.mp3"
        if not (os.path.exists(cp) and os.path.getsize(cp) > 800):
            render_sentence(sent, cp)
        x = decode_f32(cp)
        thr = 10 ** (-45 / 20)
        idx = np.where(np.abs(x) > thr)[0]
        if len(idx):
            a = max(0, idx[0] - int(0.06 * SR)); b = min(len(x), idx[-1] + int(0.06 * SR) + 1)
            parts.append(x[a:b])
    y = np.concatenate(parts) if parts else np.zeros(1, dtype=np.float32)
    outp = f"{AU}/{name}.wav"
    pcm = np.clip(y * 32767, -32767, 32767).astype(np.int16)
    w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    return outp

jobs = []
for name in NARR_NAMES:
    for i, sent in enumerate(sentences_of(TEXTS[name])):
        cp = f"{AU}/chunks/{name}_{i:02d}.mp3"
        if not (os.path.exists(cp) and os.path.getsize(cp) > 800):
            jobs.append((sent, cp))
print(f"sentence chunks to render: {len(jobs)}", flush=True)
if jobs:
    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(lambda j: render_sentence(j[0], j[1]), jobs))
print("sentence chunks done", flush=True)

verify = {}
if os.path.exists(f"{AU}/verify-build.json"):
    verify = json.load(open(f"{AU}/verify-build.json"))
for name in NARR_NAMES:
    wavp0 = f"{AU}/{name}.wav"
    if name in verify and verify[name].get("ok") and os.path.exists(wavp0):
        print(f"  {name}: cached ok", flush=True); continue
    text = TEXTS[name]; wavp = f"{AU}/{name}.wav"; ok = False; wps = w = None; tries = []
    for attempt in range(3):
        if not (os.path.exists(wavp) and os.path.getsize(wavp) > 5000):
            assemble_segment(name, text)
        ok, wps, w = check_render(text, wavp)
        tries.append({"attempt": attempt + 1, "wps": wps, "wer": w})
        print(f"  {name}: ok={ok} wps={wps} wer={w} try={attempt+1}", flush=True)
        if ok: break
        if os.path.exists(wavp): os.remove(wavp)
        for f in os.listdir(f"{AU}/chunks"):
            if f.startswith(name + "_"): os.remove(f"{AU}/chunks/{f}")
        for i, sent in enumerate(sentences_of(text)):
            render_sentence(sent, f"{AU}/chunks/{name}_{i:02d}.mp3")
    verify[name] = {"ok": ok, "wps": wps, "wer": w, "tries": tries}
    json.dump(verify, open(f"{AU}/verify-build.json", "w"), indent=1)
failed = [s for s, r in verify.items() if not r["ok"]]
if failed:
    print("VERIFY FAILURES REMAIN:", failed, flush=True); sys.exit(2)
print(f"all {len(NARR_NAMES)} segments verified clean", flush=True)

audit = {}
for name in NARR_NAMES:
    x = decode_f32(f"{AU}/{name}.wav")
    audit[name] = {"peak_db": round(float(20 * np.log10(max(np.max(np.abs(x)), 1e-9))), 2),
                   "clipped": int(np.sum(np.abs(x) >= 0.999))}
json.dump(audit, open(f"{AU}/clip-audit.json", "w"), indent=1)
print("clip audit: max peak dB =", max(v["peak_db"] for v in audit.values()),
      "| total clipped =", sum(v["clipped"] for v in audit.values()), flush=True)

def _silences(path, dmin=0.15, noise="-50dB"):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", f"silencedetect=noise={noise}:d={dmin}",
                        "-f", "null", "/dev/null"], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends[:len(starts)]))

def process(name):
    outp = f"{PROC}/{name}.wav"
    if os.path.exists(outp): return outp
    src = f"{AU}/{name}.wav"
    with wave.open(src, "rb") as wf:
        x = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32)
    total = len(x) / SR
    sils = _silences(src, dmin=0.10, noise="-48dB")
    islands, prev = [], 0.0
    for s, e in sils:
        if s > prev: islands.append((prev, s))
        prev = max(prev, e)
    if prev < total: islands.append((prev, total))
    SH = 0.05
    islands = [(a + (SH if i > 0 else 0.0), b - (SH if i < len(islands) - 1 else 0.0))
               for i, (a, b) in enumerate(islands) if b - a > 0.15]
    if not islands: raise RuntimeError(f"no speech found in {src}")
    ramp_up = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, FADE, dtype=np.float32))
    for gap_s in (0.22, 0.18, 0.14, 0.10):
        gap = np.zeros(int(gap_s * SR), dtype=np.float32)
        parts = []
        for i, (a, b) in enumerate(islands):
            seg = x[int(a * SR):int(b * SR)].copy()
            if len(seg) > 2 * FADE:
                seg[:FADE] *= ramp_up; seg[-FADE:] *= ramp_up[::-1]
            parts.append(seg)
            if i < len(islands) - 1: parts.append(gap)
        y = np.concatenate(parts)
        pcm = np.clip(y, -32767, 32767).astype(np.int16)
        w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
        w.writeframes(pcm.tobytes()); w.close()
        bad = [(s, e) for s, e in _silences(outp, dmin=0.30)]
        if not bad: return outp
    raise RuntimeError(f"{name}: internal silences remain {bad}")

print("processing...", flush=True)
speech_pcm, speech_dur = {}, {}
for name in NARR_NAMES:
    p = process(name)
    with wave.open(p, "rb") as wf:
        speech_pcm[name] = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    speech_dur[name] = len(speech_pcm[name]) / SR

plan, offset_f = [], 0
for (chap, name, title, lines, text) in SEGMENTS:
    frames = math.ceil((HEAD + speech_dur[name] + TAIL) * FPS)
    plan.append({"chapter": chap, "kind": "narr", "img": f"{BASE}/scenes/{name}.png",
                 "aname": name, "frames": frames, "offset": offset_f / FPS})
    offset_f += frames
    if name in PAUSES:
        pf = int(PAUSES[name] * FPS)
        plan.append({"chapter": chap, "kind": "pause", "img": f"{BASE}/scenes/{name}.png",
                     "aname": None, "frames": pf, "offset": offset_f / FPS})
        offset_f += pf
TOTAL_F, TOTAL = offset_f, offset_f / FPS
chap_times = {}
for p in plan:
    c = chap_times.setdefault(p["chapter"], [p["offset"], 0])
    c[1] = p["offset"] + p["frames"] / FPS
print(f"planned total: {TOTAL:.2f}s ({TOTAL_F} frames)", flush=True)
for c, (a, b) in chap_times.items(): print(f"  {c}: {a:.2f} -> {b:.2f} ({b-a:.1f}s)", flush=True)

track = np.zeros(TOTAL_F * SPF, dtype=np.int16)
for p in plan:
    if p["kind"] != "narr": continue
    start = int(round((p["offset"] + HEAD) * SR))
    pcm = speech_pcm[p["aname"]]
    track[start:start + len(pcm)] = pcm
wav_path = f"{AU}/track-week3.wav"
with wave.open(wav_path, "wb") as wf:
    wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(track.tobytes())
print("audio track assembled", flush=True)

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
        if merged and len(flat) / cps < 1.1 and len(merged[-1].replace("\n", " ")) + len(flat) <= 84:
            merged[-1:] = wrap2(merged[-1].replace("\n", " ") + " " + flat)
        else: merged.append(c)
    return merged

srt, counter = [], 1
for p in plan:
    if p["kind"] == "narr":
        text = TEXTS[p["aname"]]; sd = speech_dur[p["aname"]]
        ch = chunks_of(text, sd)
        tot = sum(len(c.replace("\n", " ")) for c in ch) or 1
        t = p["offset"] + HEAD - 0.15
        spans = []
        for c in ch:
            dd = sd * (len(c.replace("\n", " ")) / tot)
            spans.append([t, t + dd, c]); t += dd
        spans[-1][1] = p["offset"] + p["frames"] / FPS - 0.10
        for a, b, c in spans:
            srt.append(f"{counter}\n{ts(a)} --> {ts(b)}\n{c}\n"); counter += 1
    else:
        base_name = p["img"].split("/")[-1].replace(".png", "")
        txt = PAUSE_TEXT.get(base_name, "Your turn!")
        srt.append(f"{counter}\n{ts(p['offset'] + 0.25)} --> {ts(p['offset'] + p['frames']/FPS - 0.05)}\n{txt}\n")
        counter += 1
with open(f"{BASE}/captions.srt", "w") as f: f.write("\n".join(srt))
cuts = [round(p["offset"], 3) for p in plan[1:]] + [round(TOTAL, 3)]
with open(f"{BASE}/segment-map.txt", "w") as f: f.write("\n".join(str(c) for c in cuts) + "\n")
print(f"captions: {counter-1} cues; segment map: {len(cuts)} events", flush=True)
json.dump({"total": TOTAL, "chapters": chap_times, "plan": plan},
          open(f"{BASE}/build-plan.json", "w"), indent=1)
print("plan saved", flush=True)
