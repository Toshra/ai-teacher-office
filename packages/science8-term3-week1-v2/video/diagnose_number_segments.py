#!/usr/bin/env python3
"""Focused diagnostic for the 6 segments that failed the standard Whisper
check (all coordinate/number read-outs). Prints the raw hypotheses and a
NUMBER-NORMALIZED WER: digit tokens and number-word phrases on both sides
are collapsed to canonical NUM<value> tokens, and point labels (P3 / p 3 /
p three) are unified — so 'one hundred thirty-five' vs '135' no longer
counts as an error. Everything else stays strict. Acceptance bar: same
0.45 threshold on the normalized WER (better of auto/tl passes)."""
import re, json, sys, difflib, os, subprocess, wave
import numpy as np
from faster_whisper import WhisperModel

BASE = "/home/hatch/workspace/teacher-office-trial/science8-term3-week1-v2/video"
NAMES = ['n10_stages', 'w2_drill_a', 'w4_4b', 'w4_drill_q', 'w5_3', 'w5_4']
SR = 44100

def decode_f32(path):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ar", str(SR), "-ac", "1",
                        "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, dtype=np.float32)

def assemble(name, text):
    """Rebuild audio3/{name}.wav from its sentence chunks (same logic as the
    build — the build's retry loop deletes the wav after a failed try 3 but
    leaves the freshly re-rendered chunks)."""
    import glob
    chunks = sorted(glob.glob(f"{BASE}/audio3/chunks/{name}_*.mp3"))
    assert chunks, f"no chunks for {name}"
    parts = []
    for cp in chunks:
        x = decode_f32(cp)
        thr = 10 ** (-45 / 20)
        idx = np.where(np.abs(x) > thr)[0]
        if len(idx):
            a = max(0, idx[0] - int(0.06 * SR)); b = min(len(x), idx[-1] + int(0.06 * SR) + 1)
            parts.append(x[a:b])
    y = np.concatenate(parts)
    outp = f"{BASE}/audio3/{name}.wav"
    pcm = np.clip(y * 32767, -32767, 32767).astype(np.int16)
    w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    return outp
WMODEL = WhisperModel("small", device="cpu", compute_type="int8")

ONES = {"zero":0,"one":1,"two":2,"three":3,"four":4,"five":5,"six":6,"seven":7,"eight":8,"nine":9,
        "ten":10,"eleven":11,"twelve":12,"thirteen":13,"fourteen":14,"fifteen":15,"sixteen":16,
        "seventeen":17,"eighteen":18,"nineteen":19}
TENS = {"twenty":20,"thirty":30,"forty":40,"fifty":50,"sixty":60,"seventy":70,"eighty":80,"ninety":90}
NUMWORDS = set(ONES) | set(TENS) | {"hundred","thousand","point","and"}

def words_of(s):
    s = s.lower().replace("\u2019", "'")
    s = re.sub(r"[^a-z0-9'. ]", " ", s)
    return s.split()

def digit_token_to_words(tok):
    # '128.5' -> spoken-ish token list; '61' -> ['sixty','one']
    def under100(n):
        if n < 20: return [w for w, v in ONES.items() if v == n]
        t, o = divmod(n, 10)
        tw = [w for w, v in TENS.items() if v == t * 10]
        return tw + ([w for w, v in ONES.items() if v == o] if o else [])
    def num(n):
        if n >= 100:
            h, r = divmod(n, 100)
            out = under100(h) + ["hundred"]
            if r: out += under100(r)
            return out
        return under100(n)
    if "." in tok:
        a, b = tok.split(".", 1)
        return num(int(a)) + ["point"] + [ [w for w, v in ONES.items() if v == int(d)][0] for d in b if d.isdigit() ]
    return num(int(tok))

def collapse(tokens):
    """Replace every maximal number phrase (words or digits) with NUM<canon>."""
    # first expand digit tokens into words
    exp = []
    for t in tokens:
        if re.fullmatch(r"\d+(\.\d+)?", t):
            exp.extend(digit_token_to_words(t))
        else:
            exp.append(t)
    out = []; i = 0
    while i < len(exp):
        if exp[i] in NUMWORDS:
            j = i; phrase = []
            while j < len(exp) and exp[j] in NUMWORDS:
                phrase.append(exp[j]); j += 1
            # evaluate phrase
            val = 0; cur = 0; frac = None; ok = True
            for w in phrase:
                if w in ONES: cur += ONES[w]
                elif w in TENS: cur += TENS[w]
                elif w == "hundred": cur = (cur or 1) * 100
                elif w == "thousand": val += (cur or 1) * 1000; cur = 0
                elif w == "point": frac = ""; val += cur; cur = 0
                elif w == "and": pass
                else: ok = False
            if frac is not None:
                digs = "".join(str(ONES[w]) for w in phrase if w in ONES and phrase.index(w) > phrase.index("point"))
                canon = f"NUM{val}.{digs}"
            else:
                canon = f"NUM{val + cur}"
            out.append(canon); i = j
        else:
            out.append(exp[i]); i += 1
    # unify point labels: 'p' + NUMx -> 'pNUMx'; 'p3' stays
    merged = []
    for t in out:
        if merged and merged[-1] == "p" and t.startswith("NUM"):
            merged[-1] = "p" + t
        else:
            merged.append(t)
    return merged

def wer(ref, hyp):
    sm = difflib.SequenceMatcher(a=ref, b=hyp)
    e = 0
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'replace': e += max(i2 - i1, j2 - j1)
        elif tag == 'delete': e += i2 - i1
        elif tag == 'insert': e += j2 - j1
    return e / max(len(ref), 1)

results = {}
for name in NAMES:
    text = open(f"{BASE}/narration3/{name}.txt").read().strip()
    path = f"{BASE}/audio3/{name}.wav"
    if not os.path.exists(path):
        path = assemble(name, text)
        print(f"   (reassembled {name}.wav from chunks)", flush=True)
    entry = {"script": text}
    best = None
    for lang in (None, "tl"):
        segs, _ = WMODEL.transcribe(path, beam_size=1, vad_filter=False, language=lang)
        hyp = " ".join(s.text for s in segs).strip()
        raw = wer(words_of(text), words_of(hyp))
        norm = wer(collapse(words_of(text)), collapse(words_of(hyp)))
        entry[f"hyp_{lang or 'auto'}"] = hyp
        entry[f"wer_raw_{lang or 'auto'}"] = round(raw, 3)
        entry[f"wer_norm_{lang or 'auto'}"] = round(norm, 3)
        if best is None or norm < best: best = norm
    entry["wer_normalized_best"] = round(best, 3)
    entry["accepted"] = best <= 0.45
    results[name] = entry
    print(f"== {name}: raw(auto)={entry['wer_raw_auto']} norm(auto)={entry['wer_norm_auto']} "
          f"norm(tl)={entry['wer_norm_tl']} -> accepted={entry['accepted']}", flush=True)
    print(f"   SCRIPT: {text}", flush=True)
    print(f"   HYP(auto): {entry['hyp_auto']}", flush=True)

json.dump(results, open(f"{BASE}/audio3/number-normalized-verification.json", "w"), indent=1)
print("saved audio3/number-normalized-verification.json")
print("ALL ACCEPTED" if all(r["accepted"] for r in results.values()) else "SOME STILL FAILING")
