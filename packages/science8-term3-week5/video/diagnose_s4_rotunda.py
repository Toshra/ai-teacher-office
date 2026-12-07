#!/usr/bin/env python3
"""Number-normalized diagnostic for s4_rotunda (Week 5 video) — mirrors the
Week 1 v3 precedent: digit tokens and number-word phrases on both sides are
collapsed to canonical NUM<value> tokens; everything else stays strict.
Acceptance bar: normalized WER <= 0.45 (better of auto/tl) AND every number
in the hypothesis inspected against the script."""
import re, json, sys, os, glob, subprocess, wave, difflib
import numpy as np
sys.path.insert(0, os.path.expanduser("~/workspace/teacher-office-trial/build-w45"))
from faster_whisper import WhisperModel

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week5/video")
NAME = "s4_rotunda"
TEXT = open(f"{BASE}/narration/{NAME}.txt").read().strip()
SR = 44100

def decode_f32(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1",
                        "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)

chunks = sorted(glob.glob(f"{BASE}/audio/chunks/{NAME}_*.mp3"))
assert chunks, "no chunks"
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
print("assembled", outp, len(y)/SR, "s from", len(chunks), "chunks")

WM = WhisperModel("small", device="cpu", compute_type="int8")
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
    """Parse a number starting at toks[i]; return (value_str, next_i) or None."""
    val = 0.0; cur = 0.0; seen = False; frac = False; fdiv = 10.0; fval = 0.0
    j = i
    while j < len(toks):
        t = toks[j]
        if t == "and" and seen and not frac:
            j += 1; continue
        if t == "point" and seen:
            frac = True; seen = True; j += 1; continue
        if frac:
            if t in ONES and ONES[t] < 10:
                fval += ONES[t] / fdiv; fdiv *= 10; j += 1; continue
            break
        if t in ONES:
            cur += ONES[t]; seen = True; j += 1; continue
        if t in TENS:
            cur += TENS[t]; seen = True; j += 1; continue
        if t == "hundred":
            cur = (cur or 1) * 100; seen = True; j += 1; continue
        if t == "thousand":
            val += (cur or 1) * 1000; cur = 0.0; seen = True; j += 1; continue
        break
    if not seen: return None
    total = val + cur + fval
    return (f"NUM{total:g}", j)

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

result = {"script": TEXT}
for lang, key in ((None, "auto"), ("tl", "tl")):
    segs, _ = WM.transcribe(outp, beam_size=1, vad_filter=False, language=lang)
    hyp = " ".join(s.text for s in segs).strip()
    raw = wer(words_of(TEXT), words_of(hyp))
    norm = wer(normalize(words_of(TEXT)), normalize(words_of(hyp)))
    result[f"hyp_{key}"] = hyp
    result[f"wer_raw_{key}"] = round(raw, 3)
    result[f"wer_norm_{key}"] = round(norm, 3)
    print(f"--- {key}: raw={raw:.3f} normalized={norm:.3f}")
    print(hyp)
    print("normalized hyp tokens:", " ".join(normalize(words_of(hyp))))
print("normalized ref tokens:", " ".join(normalize(words_of(TEXT))))
best = min(result["wer_norm_auto"], result["wer_norm_tl"])
result["wer_normalized_best"] = best
result["accepted"] = bool(best <= 0.45)
json.dump({NAME: result}, open(f"{BASE}/audio/number-normalized-verification.json", "w"), indent=1)
print("ACCEPTED" if result["accepted"] else "NOT ACCEPTED", "best normalized WER:", best)
