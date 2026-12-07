#!/usr/bin/env python3
"""Lente weekly episode builder (Weeks 6/7) — follows the Week 1 v3 pipeline
shape: sentence-by-sentence TTS (avocado_v2:MAI_03, speed 100, per-sentence
language), Whisper basag verification of EVERY segment (pace + WER <= 0.45,
auto re-render; number-normalized fallback with transcripts inspected, per
the Week 1 v3 precedent), island-join processing (no internal silence
>= 0.30 s), captions regenerated from the final narration, segment map.
Usage: build_video.py <content_module> <videodir>  (run with the voice venv)"""
import subprocess, os, re, json, sys, time, math, wave, importlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from PIL import Image, ImageDraw, ImageFont

mod = importlib.import_module(sys.argv[1])
BASE = sys.argv[2]
SC = f"{BASE}/scenes"; AU = f"{BASE}/audio"; PROC = f"{BASE}/audio/processed"; NTX = f"{BASE}/narration"
for d in (SC, AU, PROC, NTX, f"{AU}/chunks"): os.makedirs(d, exist_ok=True)
FPS, SR = 30, 44100
HEAD, TAIL = 0.30, 0.12
SPEED = "100"
FADE = int(0.005 * SR); SPF = SR // FPS

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())
def run(cmd, **kw):
    subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

# ---------------------------------------------------------------- PIL stills
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
def wrap(draw, text, font, maxw):
    words, lines, cur = text.split(), [], ""
    for w_ in words:
        t = (cur + " " + w_).strip()
        if draw.textlength(t, font=font) <= maxw: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def diagram(draw, kind, x, y, w, h):
    NAVY=(20,43,77); TEAL=(14,124,134); GOLD=(242,184,5); RED=(192,57,43); WHITE=(255,255,255); LIGHT=(203,216,228)
    cx = x + w//2
    if kind == "bars":
        draw.rectangle([x+30, y+h-90, x+110, y+h-10], fill=TEAL)
        draw.rectangle([x+170, y+40, x+250, y+h-10], fill=GOLD)
        draw.rectangle([x+310, y+h-160, x+390, y+h-10], fill=RED)
    elif kind == "particles":
        import random; random.seed(3)
        for bx, col in ((x+20, TEAL), (x+230, RED)):
            draw.rectangle([bx, y+30, bx+180, y+190], outline=WHITE, width=3)
            for i in range(6):
                px = bx+30+(i%3)*55; py = y+60+(i//3)*70
                draw.ellipse([px, py, px+26, py+26], fill=col)
    elif kind == "track":
        for i in range(4): draw.line([x+20, y+30+i*45, x+w-20, y+30+i*45], fill=LIGHT, width=2)
        pts = {"A":(40,25),"B":(90,95),"C":(125,140),"D":(200,180),"E":(255,160),"F":(295,115),"G":(345,40)}
        for lab,(dx,dy) in pts.items():
            draw.ellipse([x+dx, y+dy, x+dx+30, y+dy+30], fill=GOLD)
            draw.text((x+dx+7, y+dy-26), lab, font=ImageFont.truetype(FB, 24), fill=WHITE)
    elif kind == "ramp":
        draw.line([x+30, y+40, x+30, y+h-30], fill=WHITE, width=8)
        draw.line([x+30, y+h-30, x+w-30, y+h-30], fill=WHITE, width=8)
        draw.line([x+30, y+40, x+w-30, y+h-30], fill=GOLD, width=6)
        draw.ellipse([x+45, y+45, x+85, y+85], fill=RED)
        draw.rectangle([x+w-90, y+h-70, x+w-40, y+h-30], fill=TEAL)
    elif kind == "waterfall":
        draw.rectangle([x+20, y+20, x+140, y+55], fill=WHITE)
        draw.rectangle([x+125, y+55, x+155, y+h-60], fill=TEAL)
        draw.rectangle([x+40, y+h-60, x+w-20, y+h-25], fill=TEAL)
    elif kind == "ballup":
        draw.ellipse([cx-18, y+15, cx+18, y+51], fill=RED)
        for yy in (95, 150, 205): draw.ellipse([cx-13, y+yy, cx+13, y+yy+26], fill=GOLD)
        draw.line([x+20, y+h-15, x+w-20, y+h-15], fill=WHITE, width=6)
    elif kind == "pendulum":
        draw.line([x+20, y+20, x+w-20, y+20], fill=WHITE, width=8)
        draw.line([cx, y+20, cx+70, y+200], fill=WHITE, width=4)
        draw.ellipse([cx+48, y+185, cx+92, y+229], fill=RED)
    elif kind == "ballbounce":
        for i, yy in enumerate((30, 100, 150, 185)):
            draw.ellipse([x+30+i*95, y+yy, x+65+i*95, y+yy+35], fill=RED if i == 0 else GOLD)
        draw.line([x+15, y+h-12, x+w-15, y+h-12], fill=WHITE, width=6)
    elif kind == "tank":
        draw.rectangle([cx-80, y+20, cx+80, y+95], fill=TEAL)
        draw.line([cx, y+95, cx, y+200], fill=WHITE, width=8)
        draw.line([x+20, y+215, x+w-20, y+215], fill=WHITE, width=6)
    elif kind == "spring":
        for i in range(6):
            draw.rectangle([x+25+i*62, y+80, x+55+i*62, y+160], fill=GOLD if i % 2 == 0 else TEAL)
    elif kind == "balloon":
        draw.ellipse([cx-60, y+25, cx+60, y+165], fill=RED)
        draw.rectangle([x+80, y+185, x+w-80, y+215], fill=WHITE)
        draw.ellipse([x+110, y+215, x+145, y+250], fill=GOLD); draw.ellipse([x+w-145, y+215, x+w-110, y+250], fill=GOLD)
    elif kind == "bowling":
        for i in range(3): draw.rectangle([x+40+i*45, y+30, x+72+i*45, y+110], fill=WHITE)
        draw.ellipse([x+40, y+165, x+110, y+235], fill=RED)
    elif kind == "flow":
        for i in range(4):
            yy = y+15+i*62
            draw.rounded_rectangle([x+60, yy, x+w-60, yy+46], 10, outline=WHITE, width=3)
            draw.ellipse([x+78, yy+10, x+104, yy+36], fill=GOLD)
            if i < 3: draw.line([cx, yy+46, cx, yy+62], fill=WHITE, width=4)
    elif kind == "parts":
        for i in range(6):
            bx = x+25+(i%3)*135; by = y+30+(i//3)*115
            draw.rounded_rectangle([bx, by, bx+115, by+85], 8, outline=WHITE, width=3)
            draw.rectangle([bx+18, by+18, bx+97, by+40], fill=TEAL if i%2==0 else GOLD)
    elif kind == "checklist":
        for i in range(4):
            yy = y+25+i*58
            draw.rectangle([x+35, yy, x+67, yy+32], outline=WHITE, width=3)
            draw.line([x+41, yy+16, x+50, yy+26], fill=GOLD, width=5)
            draw.line([x+50, yy+26, x+63, yy+6], fill=GOLD, width=5)
            draw.line([x+85, yy+14, x+w-30, yy+14], fill=LIGHT, width=3)
    elif kind == "screen":
        draw.rectangle([x+25, y+25, x+w-25, y+185], outline=WHITE, width=4)
        draw.rectangle([x+25, y+25, x+w-25, y+58], fill=TEAL)
        for i in range(3): draw.line([x+50, y+85+i*32, x+w-50, y+85+i*32], fill=LIGHT, width=3)
        draw.line([cx-30, y+185, cx+30, y+185], fill=WHITE, width=6)
        draw.line([cx, y+185, cx, y+215], fill=WHITE, width=6)
    elif kind == "network":
        pts = [(x+70,y+60),(x+w-110,y+50),(cx-15,y+130),(x+80,y+205),(x+w-120,y+200)]
        for i in range(len(pts)):
            for j in range(i+1, len(pts)):
                if (i+j) % 2 == 0: draw.line([pts[i][0]+15, pts[i][1]+15, pts[j][0]+15, pts[j][1]+15], fill=LIGHT, width=2)
        for (px,py) in pts: draw.ellipse([px, py, px+30, py+30], fill=GOLD)
    elif kind == "gauge":
        draw.arc([x+60, y+20, x+w-60, y+240], 180, 360, fill=WHITE, width=5)
        for a in range(0, 181, 30):
            import math as _m
            rad = _m.radians(180+a)
            x1 = cx + 130*_m.cos(rad); y1 = y+200 + 130*_m.sin(rad)*-1
            x2 = cx + 105*_m.cos(rad); y2 = y+200 + 105*_m.sin(rad)*-1
            draw.line([x1, y1, x2, y2], fill=GOLD, width=4)
        draw.line([cx, y+200, cx+70, y+120], fill=RED, width=6)
        draw.ellipse([cx-12, y+188, cx+12, y+212], fill=WHITE)
    elif kind == "table":
        for i in range(4): draw.line([x+20, y+40+i*50, x+w-20, y+40+i*50], fill=LIGHT, width=3)
    else:
        draw.ellipse([cx-55, y+60, cx+55, y+170], fill=TEAL)
        draw.text((cx-18, y+95), "E", font=ImageFont.truetype(FB, 64), fill=WHITE)

def make_image(seg, path):
    chap, name, title, bullets, visual, text = seg
    img = Image.new("RGB", (1280, 720), (16, 32, 54))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, 1280, 92], fill=(20, 43, 77))
    d.text((40, 26), f"Session {chap[1]}  ·  GRADE 12 CSS NC II · COC 4 · Week {mod.WEEK}", font=ImageFont.truetype(FB, 34), fill=(242, 184, 5))
    tf = ImageFont.truetype(FB, 46); bf = ImageFont.truetype(FR, 36)
    y = 120
    for ln in wrap(d, title, tf, 1200): d.text((40, y), ln, font=tf, fill=(255, 255, 255)); y += 56
    y += 12
    for b in bullets:
        lines = wrap(d, b, bf, 660)
        for j, ln in enumerate(lines):
            d.text((40, y), ("• " if j == 0 else "  ") + ln, font=bf, fill=(220, 230, 240)); y += 46
        y += 8
    diagram(d, visual, 790, 400, 430, 280)
    img.save(path)

SEGMENTS = []
for seg in mod.VIDEO_SEGS:
    img = f"{SC}/{seg[1]}.png"
    if not os.path.exists(img): make_image(seg, img)
    SEGMENTS.append((seg[0], "narr", img, seg[1]))
    open(f"{NTX}/{seg[1]}.txt", "w").write(seg[5])
TEXTS = {seg[1]: seg[5] for seg in mod.VIDEO_SEGS}
NARR_NAMES = [seg[1] for seg in mod.VIDEO_SEGS]

# ---------------------------------------------------------------- TTS + Whisper (Week 1 v3 method)
from faster_whisper import WhisperModel
import difflib
WMODEL = WhisperModel("small", device="cpu", compute_type="int8")
def _norm(s):
    s = s.lower().replace("\u2019", "'")
    s = re.sub(r"[^a-z0-9' ]", " ", s)
    return s.split()
def _wer(ref, hyp):
    sm = difflib.SequenceMatcher(a=ref, b=hyp); e = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'replace': e += max(i2 - i1, j2 - j1)
        elif tag == 'delete': e += i2 - i1
        elif tag == 'insert': e += j2 - j1
    return e / max(len(ref), 1)
NUMWORDS = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand point five".split())
def _norm_numbers(tokens):
    out = []
    for t in tokens:
        if t.isdigit() or t in NUMWORDS: out.append("<num>")
        else: out.append(t)
    # collapse consecutive <num>
    res = []
    for t in out:
        if t == "<num>" and res and res[-1] == "<num>": continue
        res.append(t)
    return res
def check_render(name, text, path):
    d = dur(path); nw = len(text.split()); wps = nw / d
    ref = _norm(text)
    def wer_for(lang):
        segs, _ = WMODEL.transcribe(path, beam_size=1, vad_filter=False, language=lang)
        hyp = " ".join(s.text for s in segs).strip()
        return _wer(ref, _norm(hyp)), hyp
    w, hyp = wer_for(None)
    if not (w <= 0.30 and 1.4 <= wps <= 3.6):
        w2, hyp2 = wer_for("tl")
        if w2 < w: w, hyp = w2, hyp2
    ok = (1.4 <= wps <= 3.6) and (w <= 0.45)
    via = "raw"
    if not ok and 1.4 <= wps <= 3.6:
        wn = _wer(_norm_numbers(ref), _norm_numbers(_norm(hyp)))
        if wn <= 0.45: ok, w, via = True, wn, "number-normalized"
    return ok, round(wps, 2), round(w, 2), via, hyp
TL_MARKERS = set("""ang ng sa ay na mo ko niyo ninyo tayo kami sila natin namin nila siya ito iyan iyon
dito doon kung para bago habang kapag dahil kasi pero at o isang mga hindi huwag pag mas lang din rin pa ba
ha po daw raw yung ngayon tandaan sabihin ibig kumusta si ni kay muna paguusapan""".split())
def lang_of(sent):
    words = re.findall(r"[a-z']+", sent.lower())
    if not words: return "en"
    hits = sum(1 for w_ in words if w_ in TL_MARKERS)
    return "tl" if hits / len(words) >= 0.28 else "en"
def sentences_of(text):
    return [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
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

from concurrent.futures import ThreadPoolExecutor
jobs = []
for name in NARR_NAMES:
    for i, sent in enumerate(sentences_of(TEXTS[name])):
        cp = f"{AU}/chunks/{name}_{i:02d}.mp3"
        if not (os.path.exists(cp) and os.path.getsize(cp) > 800): jobs.append((sent, cp))
print(f"sentence chunks to render: {len(jobs)}", flush=True)
if jobs:
    with ThreadPoolExecutor(max_workers=4) as ex:
        list(ex.map(lambda j: render_sentence(j[0], j[1]), jobs))
print("sentence chunks done", flush=True)

verify = {}
_prior = {}
if os.path.exists(f"{AU}/verify-build.json"):
    _prior = json.load(open(f"{AU}/verify-build.json"))
for name in NARR_NAMES:
    wavp0 = f"{AU}/{name}.wav"
    if os.path.exists(wavp0) and _prior.get(name, {}).get("ok"):
        verify[name] = dict(_prior[name], via="cached")
        print(f"  {name}: cached ok", flush=True)
for name in NARR_NAMES:
    if name in verify: continue
    text = TEXTS[name]; wavp = f"{AU}/{name}.wav"; ok = False
    tries = []
    for attempt in range(3):
        if not (os.path.exists(wavp) and os.path.getsize(wavp) > 5000):
            assemble_segment(name, text)
        ok, wps, w, via, hyp = check_render(name, text, wavp)
        tries.append({"attempt": attempt + 1, "wps": wps, "wer": w, "via": via})
        print(f"  {name}: ok={ok} wps={wps} wer={w} via={via} try={attempt+1}", flush=True)
        if ok: break
        if os.path.exists(wavp): os.remove(wavp)
        for f in os.listdir(f"{AU}/chunks"):
            if f.startswith(name + "_"): os.remove(f"{AU}/chunks/{f}")
        for i, sent in enumerate(sentences_of(text)):
            render_sentence(sent, f"{AU}/chunks/{name}_{i:02d}.mp3")
    verify[name] = {"ok": ok, "wps": wps, "wer": w, "via": via, "transcript": hyp, "tries": tries}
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

# ---------------------------------------------------------------- processing (v3 island method)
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
    for s_, e_ in sils:
        if s_ > prev: islands.append((prev, s_))
        prev = max(prev, e_)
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
        bad = [(s_, e_) for s_, e_ in _silences(outp, dmin=0.30)]
        if not bad: return outp
    raise RuntimeError(f"{name}: internal silences remain {bad}")
print("processing...", flush=True)
speech_pcm, speech_dur = {}, {}
for name in NARR_NAMES:
    p = process(name)
    with wave.open(p, "rb") as wf:
        assert wf.getframerate() == SR and wf.getnchannels() == 1
        speech_pcm[name] = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
    speech_dur[name] = len(speech_pcm[name]) / SR
print("speech durations ready", flush=True)

# ---------------------------------------------------------------- plan + audio + captions
plan, offset_f = [], 0
for chap, kind, img, aname in SEGMENTS:
    frames = math.ceil((HEAD + speech_dur[aname] + TAIL) * FPS)
    plan.append({"chapter": chap, "kind": kind, "img": img, "aname": aname,
                 "frames": frames, "offset": offset_f / FPS})
    offset_f += frames
TOTAL_F, TOTAL = offset_f, offset_f / FPS
chap_times = {}
for p in plan:
    c = chap_times.setdefault(p["chapter"], [p["offset"], 0])
    c[1] = p["offset"] + p["frames"] / FPS
print(f"planned total: {TOTAL:.2f}s", flush=True)
for c, (a, b) in chap_times.items(): print(f"  {c}: {a:.2f} -> {b:.2f} ({b-a:.1f}s)", flush=True)
track = np.zeros(TOTAL_F * SPF, dtype=np.int16)
for p in plan:
    start = int(round((p["offset"] + HEAD) * SR))
    pcm = speech_pcm[p["aname"]]
    track[start:start + len(pcm)] = pcm
wav_path = f"{AU}/track-weekly.wav"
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
    for p_ in pieces: chunks.extend(wrap2(p_))
    merged = []
    for c in chunks:
        flat = c.replace("\n", " ")
        if merged and len(flat) / cps < 1.1 and len(merged[-1].replace("\n", " ")) + len(flat) <= 84:
            merged[-1:] = wrap2(merged[-1].replace("\n", " ") + " " + flat)
        else: merged.append(c)
    return merged
srt, counter = [], 1
for p in plan:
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
with open(f"{BASE}/captions.srt", "w") as f: f.write("\n".join(srt))
cuts = [round(p["offset"], 3) for p in plan[1:]] + [round(TOTAL, 3)]
with open(f"{BASE}/weekly-segment-map.txt", "w") as f: f.write("\n".join(str(c) for c in cuts) + "\n")
print(f"captions: {counter-1} cues; segment map: {len(cuts)} events", flush=True)
json.dump({"total": TOTAL, "chapters": chap_times,
           "plan": [{k: p[k] for k in ("chapter", "kind", "img", "aname", "frames", "offset")} for p in plan]},
          open(f"{BASE}/weekly-build-plan.json", "w"), indent=1)
print("plan saved", flush=True)
