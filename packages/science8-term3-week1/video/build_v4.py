#!/usr/bin/env python3
"""Lente v4 — reference-type rebuild. STATIC stills + HARD CUTS ONLY.
No zoompan, no crop animation, no per-frame transforms: each segment is one
still image looped for its duration. Single host TTS voice, no music bed.
Outputs: v4 mp4, captions4.srt, segment map for the Siyasat gate."""
import subprocess, os, re, sys
from concurrent.futures import ThreadPoolExecutor

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
SC3, SL, A4 = f"{BASE}/scenes3", f"{BASE}/slides", f"{BASE}/scenes4"
AU, NT = f"{BASE}/audio4", f"{BASE}/narration4"
os.makedirs(AU, exist_ok=True); os.makedirs(NT, exist_ok=True)
FPS = 30
HEAD, TAIL = 0.06, 0.02

NARR = {
 "n01_cold": "Wind is shaking the palms in Bislig, and PAGASA has raised Signal Number One over Surigao del Sur. But wait — what is a typhoon, really? And where was this storm before it reached us?",
 "n02_intro": "I'm Teacher Reyn. In the next few minutes, we'll trace a typhoon from its birth over warm water to the warning bulletins we hear in Bislig. Ready? Let's start with the big idea.",
 "n03_def": "A typhoon is a powerful tropical cyclone: a spinning storm powered by warm, moist air. Think of it as a heat engine. Its fuel is not gasoline — it's warm ocean water.",
 "n04_warm": "Ingredient one is a warm ocean — at least twenty-six point five degrees Celsius. Warm water evaporates, moist air rises, and the storm keeps feeding on that heat and moisture.",
 "n05_disturbance": "Ingredient two is a disturbance — a cluster of thunderstorms that gives the storm a starting swirl.",
 "n06_moist": "Ingredient three is moist air in the atmosphere, so the rising air keeps making clouds instead of drying out.",
 "n07_coriolis": "Ingredient four is spin — the Coriolis effect, which turns the rising air as the storm forms.",
 "n08_shear": "Ingredient five is weak wind shear. If winds change too much with height, they can tear the young storm apart.",
 "n09_formation": "Put the recipe together: evaporation, rising moist air, clouds, spin — and an eye forms at the center. As long as the storm stays over warm water, the cycle repeats, and it can grow.",
 "n10_stages": "A disturbance starts with weak winds. A tropical depression reaches up to sixty-one kilometers per hour. A tropical storm: sixty-two to eighty-eight. A severe tropical storm: eighty-nine to one hundred seventeen. A typhoon: one hundred eighteen to one hundred eighty-four. And above one hundred eighty-five? A super typhoon!",
 "n11_parts": "At the center is the eye — calm, quiet air. Around it, the eyewall is the danger zone, with the strongest winds and the heaviest rain. Farther out, the rainbands bring bands of rain — heavy on the inside, lighter on the outside.",
 "n12_why": "Why us? East of the Philippines lies the warm Pacific — the most active typhoon basin on Earth. We also sit five to twenty degrees north of the equator, the band where storms can spin. And the ITCZ and the monsoons feed storms and push them our way.",
 "n13_par": "About twenty cyclones enter our area each year, and eight or nine reach land. Inside the PAR — the Philippine Area of Responsibility — PAGASA gives a cyclone a local name and issues bulletins. And Bislig sits near the eastern edge, so storms can reach us early.",
 "n14_trivia1": "Trivia time! The calmest place in a typhoon is the eye — but don't relax yet. The eyewall around it is the most dangerous part of the whole storm.",
 "n15_trivia2": "Here's another one. Bislig sits near the eastern edge of the PAR, so when a storm enters our watch zone, it can reach us early. Early warnings matter!",
 "n16_q1": "Quiz time! Question one: What is a typhoon's fuel?",
 "n17_a1": "Warm ocean water — twenty-six point five degrees Celsius, or warmer!",
 "n18_q2": "Question two: A storm's winds blow at one hundred kilometers per hour. What stage is it?",
 "n19_a2": "A severe tropical storm — because one hundred is inside eighty-nine to one hundred seventeen.",
 "n20_bye": "That's the birth of a typhoon! Remember: warm water starts it, the stages grow it, and inside the PAR, PAGASA watches it. Stay curious, and stay safe, explorers!",
}

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())

def synth(name):
    txt_path = f"{NT}/{name}.txt"; out = f"{AU}/{name}.mp3"
    with open(txt_path, "w") as f: f.write(NARR[name])
    if os.path.exists(out) and os.path.getsize(out) > 1000:
        return name, dur(out)
    subprocess.run(["/opt/hatch/bin/tts", "speak", "--text", NARR[name],
                    "--voice", "avocado_v2:MAI_03", "--speed", "108",
                    "--output", out], check=True, capture_output=True, timeout=300)
    return name, dur(out)

print("synthesizing TTS (speed 108, single host voice)...", flush=True)
raw_dur = {}
with ThreadPoolExecutor(max_workers=4) as ex:
    for name, dd in ex.map(synth, list(NARR)):
        raw_dur[name] = dd
        print(f"  {name}: {dd:.1f}s", flush=True)

# ---------- tighten pauses: cap every internal silence at 0.24s, trim ends to 0.05s ----------
# (fast conversational pacing, reference-style; also keeps narration free of dead air)
import re as _re
def tighten(name):
    src = f"{AU}/{name}.mp3"; out = f"{AU}/{name}_t.mp3"
    total = raw_dur[name]
    r = subprocess.run(["ffmpeg", "-i", src, "-af", "silencedetect=noise=-50dB:d=0.20",
                        "-f", "null", "/dev/null"], capture_output=True, text=True)
    starts = [float(x) for x in _re.findall(r"silence_start: ([\d.]+)", r.stderr)]
    ends = [float(x) for x in _re.findall(r"silence_end: ([\d.]+)", r.stderr)]
    sils = list(zip(starts, ends[:len(starts)]))
    if not sils:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-c:a", "libmp3lame",
                        "-q:a", "2", out], check=True)
        return dur(out)
    regions, cursor = [], 0.0
    for s, e in sils:
        if s <= 0.01:                      # leading silence -> keep last 0.03s of it
            cursor = max(0.0, e - 0.03); continue
        if e >= total - 0.05:              # trailing silence -> handled at the end
            regions.append((cursor, s + 0.03)); cursor = None; break
        regions.append((cursor, s + 0.09)); cursor = e - 0.09   # internal pause -> 0.18s
    if cursor is not None:
        regions.append((cursor, total))
    regions = [(a, b) for a, b in regions if b - a > 0.03]
    fc = ";".join(f"[0:a]atrim=start={a:.3f}:end={b:.3f},asetpts=PTS-STARTPTS[a{i}]"
                  for i, (a, b) in enumerate(regions))
    fc += ";" + "".join(f"[a{i}]" for i in range(len(regions))) + f"concat=n={len(regions)}:v=0:a=1[a]"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", src, "-filter_complex", fc,
                    "-map", "[a]", "-c:a", "libmp3lame", "-q:a", "2", out], check=True)
    return dur(out)

print("tightening pauses...", flush=True)
audio_dur = {}
for name in NARR:
    audio_dur[name] = tighten(name)
    print(f"  {name}: {raw_dur[name]:.1f}s -> {audio_dur[name]:.1f}s", flush=True)

# ---------- segment plan: (kind, image, audio_name_or_None, fixed_len, caption_text) ----------
R1, R2, R4, R5, R6, R7 = (f"{SC3}/scene-r{i}-{n}.png" for i, n in
    [(1, "studio"), (2, "ocean"), (4, "trivia"), (5, "quiz"), (6, "thumbsup"), (7, "explorer")])
SEGMENTS = [
    ("narr", f"{SC3}/scene-b.png",       "n01_cold",       None),
    ("card", f"{A4}/title.png",          None,             2.6),
    ("narr", R1,                         "n02_intro",      None),
    ("card", f"{A4}/chapter-what.png",   None,             1.5),
    ("narr", f"{A4}/surprised.png",      "n03_def",        None),
    ("card", f"{A4}/chapter-how.png",    None,             1.5),
    ("narr", R2,                         "n04_warm",       None),
    ("narr", f"{A4}/cond-disturbance.png", "n05_disturbance", None),
    ("narr", f"{A4}/cond-moist.png",     "n06_moist",      None),
    ("narr", f"{A4}/cond-coriolis.png",  "n07_coriolis",   None),
    ("narr", f"{A4}/cond-shear.png",     "n08_shear",      None),
    ("narr", f"{SC3}/scene-d.png",       "n09_formation",  None),
    ("card", f"{A4}/chapter-stages.png", None,             1.5),
    ("narr", f"{A4}/stages.png",         "n10_stages",     None),
    ("card", f"{A4}/chapter-parts.png",  None,             1.5),
    ("narr", f"{SL}/slide-08.png",       "n11_parts",      None),
    ("card", f"{A4}/chapter-why.png",    None,             1.5),
    ("narr", R7,                         "n12_why",        None),
    ("narr", f"{SL}/slide-10.png",       "n13_par",        None),
    ("card", f"{A4}/chapter-trivia.png", None,             1.5),
    ("narr", R4,                         "n14_trivia1",    None),
    ("narr", f"{A4}/thinking.png",       "n15_trivia2",    None),
    ("card", f"{A4}/chapter-quiz.png",   None,             1.5),
    ("narr", R5,                         "n16_q1",         None),
    ("pause", f"{A4}/thinking.png",      None,             5.0),
    ("narr", R6,                         "n17_a1",         None),
    ("narr", R5,                         "n18_q2",         None),
    ("pause", f"{A4}/thinking.png",      None,             5.0),
    ("narr", f"{A4}/stages.png",         "n19_a2",         None),
    ("narr", f"{A4}/waving.png",         "n20_bye",        None),
    ("card", f"{A4}/outro.png",          None,             3.0),
]

# ---------- captions ----------
def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

def wrap2(text, width=42):
    words, lines, cur = text.split(), [], ""
    for w in words:
        if len(cur) + len(w) + 1 <= width: cur = (cur + " " + w).strip()
        else: lines.append(cur); cur = w
    if cur: lines.append(cur)
    out = []
    for i in range(0, len(lines), 2):
        out.append("\n".join(lines[i:i + 2]))
    return out

def chunks_of(text):
    sents = [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]
    chunks = []
    for s in sents:
        chunks.extend(wrap2(s))
    return chunks

srt, counter, cuts, plan = [], 1, [], []
offset = 0.0
for kind, img, aname, fixed in SEGMENTS:
    if kind == "narr":
        ad = audio_dur[aname]; seg_len = HEAD + ad + TAIL
        t = offset + HEAD
        ch = chunks_of(NARR[aname]); tot = sum(len(c.replace("\n", " ")) for c in ch) or 1
        for c in ch:
            dd = ad * (len(c.replace("\n", " ")) / tot)
            srt.append(f"{counter}\n{ts(t)} --> {ts(t + dd)}\n{c}\n"); counter += 1; t += dd
    elif kind == "pause":
        seg_len = fixed
        srt.append(f"{counter}\n{ts(offset + 0.2)} --> {ts(offset + seg_len - 0.2)}\nYour turn!\n"); counter += 1
    else:
        seg_len = fixed
    plan.append((img, aname, seg_len))
    cuts.append(round(offset, 3))
    print(f"seg {len(plan):02d} {kind:5s} {os.path.basename(img):28s} {seg_len:5.1f}s @ {offset:6.1f}s")
    offset += seg_len
TOTAL = offset
print(f"TOTAL planned: {TOTAL:.1f}s")
with open(f"{BASE}/captions4.srt", "w") as f: f.write("\n".join(srt))
with open(f"{BASE}/segment-map-v4.txt", "w") as f:
    f.write("\n".join(str(c) for c in cuts[1:]) + f"\n{TOTAL:.3f}\n")

# ---------- assemble: ONE ffmpeg pass, stills looped, hard cuts via concat ----------
inputs, filters = [], []
for i, (img, aname, seg_len) in enumerate(plan):
    inputs += ["-loop", "1", "-framerate", str(FPS), "-t", f"{seg_len:.3f}", "-i", img]
    if aname:
        inputs += ["-i", f"{AU}/{aname}_t.mp3"]
    else:
        inputs += ["-f", "lavfi", "-t", f"{seg_len:.3f}", "-i", "anullsrc=r=44100:cl=stereo"]
    vi, ai = 2 * i, 2 * i + 1
    filters.append(f"[{vi}:v]scale=1280:720:force_original_aspect_ratio=decrease,"
                   f"pad=1280:720:(ow-iw)/2:(oh-ih)/2,setsar=1,fps={FPS},"
                   f"trim=duration={seg_len:.3f},setpts=PTS-STARTPTS[v{i}]")
    if aname:
        filters.append(f"[{ai}:a]aresample=44100,adelay={int(HEAD*1000)}|{int(HEAD*1000)},"
                       f"apad=whole_dur={seg_len:.3f},atrim=0:{seg_len:.3f},asetpts=PTS-STARTPTS[a{i}]")
    else:
        filters.append(f"[{ai}:a]aresample=44100,atrim=0:{seg_len:.3f},asetpts=PTS-STARTPTS[a{i}]")
concat_in = "".join(f"[v{i}][a{i}]" for i in range(len(plan)))
filters.append(f"{concat_in}concat=n={len(plan)}:v=1:a=1[vall][aall]")
filters.append("[aall]loudnorm=I=-16:TP=-1.5:LRA=11[aout]")
srt_esc = f"{BASE}/captions4.srt".replace(":", "\\:").replace("'", "\\'")
filters.append(f"[vall]subtitles={srt_esc}:force_style='FontName=DejaVu Sans,FontSize=20,Bold=1,"
               "PrimaryColour=&HFFFFFF,BackColour=&H80000000,BorderStyle=3,Outline=1,Shadow=0,"
               "Alignment=2,MarginV=42'[vout]")
out = f"{BASE}/science8-term3-week1-typhoon-video-lesson-v4-reftype.mp4"
cmd = ["ffmpeg", "-y", "-v", "error"] + inputs + ["-filter_complex", ";".join(filters),
       "-map", "[vout]", "-map", "[aout]", "-c:v", "libx264", "-crf", "19", "-preset", "medium",
       "-tune", "animation", "-pix_fmt", "yuv420p", "-r", str(FPS), "-c:a", "aac", "-ar", "44100",
       "-movflags", "+faststart", out]
subprocess.run(cmd, check=True)
print("BUILT:", out, f"{dur(out):.2f}s")
