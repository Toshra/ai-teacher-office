#!/usr/bin/env python3
"""Generic number-normalized basag diagnostic (Week 1 v3 / Week 5 s4_rotunda
precedent): reassembles a segment wav from its chunks, transcribes with
Whisper (auto + tl), collapses digit tokens and number-word phrases on both
sides to canonical NUM<value> tokens, and accepts when the best normalized
WER <= 0.45. Merges the result into the week's
audio/number-normalized-verification.json with full transcripts for
inspection.
Usage: normalize_diagnose.py <video_base_dir> <segment_name> [<name>...]"""
import re, json, sys, os, glob, subprocess, wave, difflib
import numpy as np
from faster_whisper import WhisperModel

SR = 44100

def decode_f32(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1",
                        "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)

ONES = {"zero":0,"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,"eight":8,"nine":9,
        "ten":10,"eleven":11,"twelve":12,"thirteen":13,"fourteen":14,"fifteen":15,"sixteen":16,
        "seventeen":17,"eighteen":18,"nineteen":19}
TENS = {"twenty":20,"thirty":30,"forty":40,"fifty":50,"sixty":60,"seventy":70,"eighty":80,"ninety":90}
NUMWORDS = set(ONES) | set(TENS) | {"hundred","thousand","point"}

def words_of(s):
    s = s.lower().replace("\u2019", "'")
    s = re.sub(r"[^a-z0-9'. ]", " ", s)
    return s.split()

def parse_numphrase(toks, i):
    val = 0.0; cur = 0.0; seen = False; frac = False; fdiv = 10.0; fval = 0.0
    j = i
    while j < len(toks):
        t = toks[j]
        if t == "and" and seen and not frac: j += 1; continue
        if t == "point" and seen: frac = True; seen = True; j += 1; continue
        if frac:
            if t in ONES and ONES[t] < 10: fval += ONES[t] / fdiv; fdiv *= 10; j += 1; continue
            break
        if t in ONES: cur += ONES[t]; seen = True; j += 1; continue
        if t in TENS: cur += TENS[t]; seen = True; j += 1; continue
        if t == "hundred": cur = (cur or 1) * 100; seen = True; j += 1; continue
        if t == "thousand": val += (cur or 1) * 1000; cur = 0.0; seen = True; j += 1; continue
        break
    if not seen: return None
    return (f"NUM{val + cur + fval:g}", j)

def normalize(toks):
    out = []; i = 0
    while i < len(toks):
        t = toks[i]
        if re.fullmatch(r"\d[\d,]*(\.\d+)?", t):
            out.append(f"NUM{float(t.replace(',','')):g}"); i += 1; continue
        if t in NUMWORDS:
            r = parse_numphrase(toks, i)
            if r: out.append(r[0]); i = r[1]; continue
        out.append(t); i += 1
    return out

def wer(ref, hyp):
    sm = difflib.SequenceMatcher(a=ref, b=hyp); e = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'replace': e += max(i2 - i1, j2 - j1)
        elif tag == 'delete': e += i2 - i1
        elif tag == 'insert': e += j2 - j1
    return e / max(len(ref), 1)

BASE = sys.argv[1]; NAMES = sys.argv[2:]
WM = WhisperModel("small", device="cpu", compute_type="int8")
acc_path = f"{BASE}/audio/number-normalized-verification.json"
acc = json.load(open(acc_path)) if os.path.exists(acc_path) else {}
for NAME in NAMES:
    TEXT = open(f"{BASE}/narration/{NAME}.txt").read().strip()
    chunks = sorted(glob.glob(f"{BASE}/audio/chunks/{NAME}_*.mp3"))
    assert chunks, f"no chunks for {NAME}"
    parts = []
    for cp in chunks:
        x = decode_f32(cp)
        thr = 10 ** (-45 / 20)
        idx = np.where(np.abs(x) > thr)[0]
        if len(idx):
            a = max(0, idx[0] - int(0.06 * SR)); b = min(len(x), idx[-1] + int(0.06 * SR) + 1)
            parts.append(x[a:b])
    y = np.concatenate(parts)
    outp = f"{BASE}/audio/{NAME}.wav"
    pcm = np.clip(y * 32767, -32767, 32767).astype(np.int16)
    w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    print(f"assembled {outp} {len(y)/SR:.1f}s from {len(chunks)} chunks", flush=True)
    result = {"script": TEXT}
    for lang, key in ((None, "auto"), ("tl", "tl")):
        segs, _ = WM.transcribe(outp, beam_size=1, vad_filter=False, language=lang)
        hyp = " ".join(s.text for s in segs).strip()
        result[f"hyp_{key}"] = hyp
        result[f"wer_raw_{key}"] = round(wer(words_of(TEXT), words_of(hyp)), 3)
        result[f"wer_norm_{key}"] = round(wer(normalize(words_of(TEXT)), normalize(words_of(hyp))), 3)
        print(f"--- {NAME} {key}: raw={result[f'wer_raw_{key}']} normalized={result[f'wer_norm_{key}']}", flush=True)
        print("HYP:", hyp, flush=True)
        print("NORM HYP:", " ".join(normalize(words_of(hyp))), flush=True)
    print("NORM REF:", " ".join(normalize(words_of(TEXT))), flush=True)
    best = min(result["wer_norm_auto"], result["wer_norm_tl"])
    result["wer_normalized_best"] = best
    result["accepted"] = bool(best <= 0.45)
    acc[NAME] = result
    print(NAME, "ACCEPTED" if result["accepted"] else "NOT ACCEPTED", "best normalized WER:", best, flush=True)
json.dump(acc, open(acc_path, "w"), indent=1)
print("wrote", acc_path, flush=True)
