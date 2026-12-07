#!/usr/bin/env python3
"""Lente video pipeline for Weeks 4-5 — mirrors Week 1 v3 shape:
sentence-by-sentence TTS (avocado_v2:MAI_03, speed 100, per-sentence en/tl),
Whisper basag check per segment (pace 1.4-3.6 wps + WER <= 0.45, auto re-render),
island-join processing with silence assert, captions from final narration,
segment map, render with burned captions, loudnorm -16 LUFS."""
import subprocess, os, re, json, sys, time, math, wave, difflib
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from faster_whisper import WhisperModel

FPS, SR = 30, 44100
HEAD, TAIL = 0.30, 0.12
SPEED = "100"
FADE = int(0.005 * SR)
SPF = SR // FPS

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())

def run(cmd, **kw):
    subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

WMODEL = None
def wmodel():
    global WMODEL
    if WMODEL is None: WMODEL = WhisperModel("small", device="cpu", compute_type="int8")
    return WMODEL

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

def check_render(text, path):
    d = dur(path); nw = len(text.split()); wps = nw / d
    ref = _norm(text)
    def wer_for(lang):
        segs, _ = wmodel().transcribe(path, beam_size=1, vad_filter=False, language=lang)
        hyp = " ".join(s.text for s in segs).strip()
        return _wer(ref, _norm(hyp))
    w = wer_for(None)
    if not (w <= 0.30 and 1.4 <= wps <= 3.6):
        w = min(w, wer_for("tl"))
    ok = (1.4 <= wps <= 3.6) and (w <= 0.45)
    return ok, round(wps, 2), round(w, 2)

TL_MARKERS = set("""ang ng sa ay na mo ko niyo ninyo tayo kami sila natin namin nila siya ito iyan iyon
dito doon kung para bago habang kapag dahil kasi pero at o isang mga hindi huwag pag mas lang din rin pa ba
ha po daw raw yung ngayon tandaan sabihin ibig kumusta si ni kay muna natin natin ano ba daw nga rin lang""".split())

def lang_of(sent):
    words = re.findall(r"[a-z']+", sent.lower())
    if not words: return "en"
    hits = sum(1 for w in words if w in TL_MARKERS)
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

def _silences(path, dmin=0.15, noise="-50dB"):
    r = subprocess.run(["ffmpeg", "-i", path, "-af", f"silencedetect=noise={noise}:d={dmin}",
                        "-f", "null", "/dev/null"], capture_output=True, text=True)
    starts = [float(x) for x in re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    return list(zip(starts, ends[:len(starts)]))

def build_episode(BASE, TEXTS, SEGMENTS, SILENT_FRAMES, PAUSE_TEXT, OUTNAME):
    AU = f"{BASE}/audio"; PROC = f"{AU}/processed"; NTX = f"{BASE}/narration"
    for d in (AU, PROC, NTX, f"{AU}/chunks"): os.makedirs(d, exist_ok=True)
    NARR = [a for (c, k, i, a) in SEGMENTS if k == "narr"]
    for name, text in TEXTS.items():
        with open(f"{NTX}/{name}.txt", "w") as f: f.write(text + "\n")
    assert set(NARR) == set(TEXTS), (set(NARR) ^ set(TEXTS))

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
    for name in NARR:
        for i, sent in enumerate(sentences_of(TEXTS[name])):
            cp = f"{AU}/chunks/{name}_{i:02d}.mp3"
            if not (os.path.exists(cp) and os.path.getsize(cp) > 800): jobs.append((sent, cp))
    print(f"sentence chunks to render: {len(jobs)}", flush=True)
    if jobs:
        with ThreadPoolExecutor(max_workers=4) as ex:
            list(ex.map(lambda j: render_sentence(j[0], j[1]), jobs))
    print("sentence chunks done", flush=True)

    verify = {}
    prior = {}
    if os.path.exists(f"{AU}/verify-build.json"): prior = json.load(open(f"{AU}/verify-build.json"))
    normacc = {}
    if os.path.exists(f"{AU}/number-normalized-verification.json"):
        normacc = json.load(open(f"{AU}/number-normalized-verification.json"))
    for name in NARR:
        wavp0 = f"{AU}/{name}.wav"
        if os.path.exists(wavp0) and prior.get(name, {}).get("ok"):
            verify[name] = dict(prior[name], via="cached"); continue
        if os.path.exists(wavp0) and normacc.get(name, {}).get("accepted"):
            verify[name] = {"ok": True, "wps": None, "wer": normacc[name]["wer_normalized_best"],
                            "via": "number-normalized"}
            print(f"  {name}: accepted via number-normalized check (wer={verify[name]['wer']})", flush=True)
            continue
        text = TEXTS[name]; wavp = f"{AU}/{name}.wav"; tries = []; ok = False
        for attempt in range(3):
            if not (os.path.exists(wavp) and os.path.getsize(wavp) > 5000): assemble_segment(name, text)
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
    if failed: print("VERIFY FAILURES REMAIN:", failed, flush=True); sys.exit(2)
    print(f"all {len(NARR)} segments verified clean", flush=True)

    audit = {}
    for name in NARR:
        x = decode_f32(f"{AU}/{name}.wav")
        audit[name] = {"peak_db": round(float(20 * np.log10(max(np.max(np.abs(x)), 1e-9))), 2),
                       "clipped": int(np.sum(np.abs(x) >= 0.999))}
    json.dump(audit, open(f"{AU}/clip-audit.json", "w"), indent=1)
    print("clip audit: max peak dB =", max(v["peak_db"] for v in audit.values()),
          "| total clipped =", sum(v["clipped"] for v in audit.values()), flush=True)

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
            gap = np.zeros(int(gap_s * SR), dtype=np.float32); parts = []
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
    for name in NARR:
        p = process(name)
        with wave.open(p, "rb") as wf:
            speech_pcm[name] = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
        speech_dur[name] = len(speech_pcm[name]) / SR

    plan, offset_f = [], 0
    for chap, kind, img, aname in SEGMENTS:
        frames = math.ceil((HEAD + speech_dur[aname] + TAIL) * FPS) if kind == "narr" else SILENT_FRAMES[(chap, kind, img, aname)]
        plan.append({"chapter": chap, "kind": kind, "img": img, "aname": aname, "frames": frames, "offset": offset_f / FPS})
        offset_f += frames
    TOTAL_F, TOTAL = offset_f, offset_f / FPS
    chap_times = {}
    for p in plan:
        c = chap_times.setdefault(p["chapter"], [p["offset"], 0]); c[1] = p["offset"] + p["frames"] / FPS
    print(f"planned total: {TOTAL:.2f}s ({TOTAL_F} frames)", flush=True)
    for c, (a, b) in chap_times.items(): print(f"  {c}: {a:7.2f} -> {b:7.2f} ({b-a:.1f}s)", flush=True)

    track = np.zeros(TOTAL_F * SPF, dtype=np.int16)
    for p in plan:
        if p["kind"] != "narr": continue
        start = int(round((p["offset"] + HEAD) * SR)); pcm = speech_pcm[p["aname"]]
        track[start:start + len(pcm)] = pcm
    wav_path = f"{AU}/track-weekly.wav"
    with wave.open(wav_path, "wb") as wf:
        wf.setnchannels(1); wf.setsampwidth(2); wf.setframerate(SR); wf.writeframes(track.tobytes())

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
        cps = len(text) / seg_speech; max_chars = min(84, int(4.7 * cps)); pieces = []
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

    pause_lookup = {(c, s, b): t for c, s, b, t in PAUSE_TEXT}
    srt, counter = [], 1
    for p in plan:
        if p["kind"] == "narr":
            text = TEXTS[p["aname"]]; sd = speech_dur[p["aname"]]; ch = chunks_of(text, sd)
            tot = sum(len(c.replace("\n", " ")) for c in ch) or 1
            t = p["offset"] + HEAD - 0.15; spans = []
            for c in ch:
                dd = sd * (len(c.replace("\n", " ")) / tot); spans.append([t, t + dd, c]); t += dd
            spans[-1][1] = p["offset"] + p["frames"] / FPS - 0.10
            for a, b, c in spans:
                srt.append(f"{counter}\n{ts(a)} --> {ts(b)}\n{c}\n"); counter += 1
        elif p["kind"] == "pause":
            key = (p["chapter"], p["frames"] / FPS, os.path.basename(p["img"]))
            txt = pause_lookup.get(key, "Your turn!")
            srt.append(f"{counter}\n{ts(p['offset'] + 0.25)} --> {ts(p['offset'] + p['frames']/FPS - 0.05)}\n{txt}\n"); counter += 1
    with open(f"{BASE}/captions.srt", "w") as f: f.write("\n".join(srt))
    cuts = [round(p["offset"], 3) for p in plan[1:]] + [round(TOTAL, 3)]
    with open(f"{BASE}/weekly-segment-map.txt", "w") as f: f.write("\n".join(str(c) for c in cuts) + "\n")
    print(f"captions: {counter-1} cues; segment map: {len(cuts)} events", flush=True)
    json.dump({"total": TOTAL, "chapters": chap_times,
               "plan": [{k: p[k] for k in ("chapter", "kind", "img", "aname", "frames", "offset")} for p in plan]},
              open(f"{BASE}/weekly-build-plan.json", "w"), indent=1)
    return TOTAL, chap_times

def render_episode(BASE, OUTNAME):
    SEGDIR = f"{BASE}/seg"; os.makedirs(SEGDIR, exist_ok=True)
    STYLE = ("FontName=DejaVu Sans,FontSize=20,Bold=1,PrimaryColour=&HFFFFFF,"
             "BackColour=&H80000000,BorderStyle=3,Outline=1,Shadow=0,Alignment=2,MarginV=42")
    plan = json.load(open(f"{BASE}/weekly-build-plan.json"))["plan"]
    def run2(cmd): subprocess.run(cmd, check=True, capture_output=True, text=True)
    def nb_frames(path):
        r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries",
                            "stream=nb_frames", "-of", "csv=p=0", path], capture_output=True, text=True)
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
    cues = parse_srt(f"{BASE}/captions.srt")
    BMPDIR = f"{SEGDIR}/bmp"; os.makedirs(BMPDIR, exist_ok=True)
    def bmp_of(img):
        b = f"{BMPDIR}/" + re.sub(r"[^A-Za-z0-9_.-]", "_", img.replace(BASE, "").lstrip("/")) + ".bmp"
        if not os.path.exists(b): run2(["ffmpeg", "-y", "-v", "error", "-i", img, b])
        return b
    seg_files = []
    for i, p in enumerate(plan):
        out = f"{SEGDIR}/seg-{i:03d}.mp4"; seg_files.append(out)
        if os.path.exists(out) and nb_frames(out) == p["frames"]: continue
        start, end = p["offset"], p["offset"] + p["frames"] / 30
        local = [(max(a, start) - start, min(b, end) - start, txt) for a, b, txt in cues if a < end - 0.01 and b > start + 0.01]
        vf = "scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps=30"
        if local:
            srt_path = f"{SEGDIR}/seg-{i:03d}.srt"
            with open(srt_path, "w") as f:
                for j, (a, b, txt) in enumerate(local, 1): f.write(f"{j}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
            esc = srt_path.replace(":", "\\:").replace("'", "\\'")
            vf += f",subtitles={esc}:force_style='{STYLE}'"
        run2(["ffmpeg", "-y", "-v", "error", "-loop", "1", "-framerate", "30", "-i", bmp_of(p["img"]),
              "-vf", vf, "-frames:v", str(p["frames"]), "-c:v", "libx264", "-crf", "19",
              "-preset", "veryfast", "-tune", "animation", "-pix_fmt", "yuv420p", "-r", "30", out])
        got = nb_frames(out); assert got == p["frames"], f"seg {i}: {got} != {p['frames']}"
        print(f"seg {i:03d} rendered ({p['frames']}f, {len(local)} cues)", flush=True)
    with open(f"{SEGDIR}/concat.txt", "w") as f:
        for s in seg_files: f.write(f"file '{s}'\n")
    video_only = f"{SEGDIR}/video-only.mp4"
    run2(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", f"{SEGDIR}/concat.txt", "-c", "copy", video_only])
    total_frames = nb_frames(video_only); print("video-only frames:", total_frames, flush=True)
    final = f"{BASE}/{OUTNAME}"
    run2(["ffmpeg", "-y", "-v", "error", "-i", video_only, "-i", f"{BASE}/audio/track-weekly.wav",
          "-filter_complex", "[1:a]loudnorm=I=-16:TP=-1.5:LRA=11,aresample=44100[aout]",
          "-map", "0:v", "-map", "[aout]", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k",
          "-ar", "44100", "-movflags", "+faststart", final])
    d = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", final]).strip().decode()
    print("BUILT:", final, d + "s", f"({total_frames} frames)", flush=True)
    return final

# ------------------------------------------------------------ stills (PIL)
def make_still(path, title, bullets, accent="#0B2C4A"):
    from PIL import Image, ImageDraw, ImageFont
    img = Image.new("RGB", (1280, 720), (247, 249, 252)); dr = ImageDraw.Draw(img)
    def font(sz, bold=True):
        p = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
        return ImageFont.truetype(p, sz)
    dr.rectangle([0, 0, 1280, 120], fill=(11, 44, 74))
    # wrap title
    words, lines, cur = title.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= 34: cur = (cur + " " + w).strip()
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    y = 18
    for ln in lines[:2]:
        dr.text((36, y), ln, font=font(40), fill=(255, 255, 255)); y += 48
    y = 160
    for b in bullets:
        words, lines, cur = b.split(), [], ""
        for w in words:
            if len(cur) + len(w) + 1 <= 52: cur = (cur + " " + w).strip()
            else: lines.append(cur); cur = w
        if cur: lines.append(cur)
        dr.ellipse([40, y + 10, 56, y + 26], fill=(27, 122, 110))
        for j, ln in enumerate(lines):
            dr.text((72, y), ln, font=font(30, bold=False), fill=(20, 20, 20)); y += 40
        y += 14
        if y > 660: break
    img.save(path); return path
