#!/usr/bin/env python3
"""Regenerate captions4.srt for v4 with the gate fix: the LAST caption cue of
each narration segment is stretched to end 0.10s before the segment cut
(previously speech_end - 0.15 shift left it 0.27s before the cut, outside the
gate's +/-0.2s whitelist for the caption-disappearance frame diff).
Chunking logic copied verbatim from build_v4_redo.py; timings derive from
v4-build-plan.json + the processed narration WAV durations."""
import os, re, json, wave

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
HEAD = 0.30
plan = json.load(open(f"{BASE}/v4-build-plan.json"))["plan"]

def speech_dur(name):
    with wave.open(f"{BASE}/audio4/processed/{name}.wav", "rb") as wf:
        return wf.getnframes() / wf.getframerate()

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
    cps = total_chars / seg_speech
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
    seg_end = p["offset"] + p["frames"] / 30
    if p["kind"] == "narr":
        with open(f"{BASE}/narration4/{p['aname']}.txt") as f: text = f.read().strip()
        sd = speech_dur(p["aname"])
        ch = chunks_of(text, len(text), sd)
        tot = sum(len(c.replace("\n", " ")) for c in ch) or 1
        t = p["offset"] + HEAD - 0.15
        spans = []
        for c in ch:
            dd = sd * (len(c.replace("\n", " ")) / tot)
            spans.append([t, t + dd, c]); t += dd
        spans[-1][1] = seg_end - 0.10          # <-- the gate fix
        for a, b, c in spans:
            srt.append(f"{counter}\n{ts(a)} --> {ts(b)}\n{c}\n"); counter += 1
    elif p["kind"] == "pause":
        srt.append(f"{counter}\n{ts(p['offset'] + 0.25)} --> {ts(seg_end - 0.05)}\nYour turn!\n")
        counter += 1
with open(f"{BASE}/captions4.srt", "w") as f: f.write("\n".join(srt))
print(f"regenerated captions4.srt: {counter - 1} cues")
