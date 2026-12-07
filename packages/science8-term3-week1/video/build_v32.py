#!/usr/bin/env python3
"""Lente v3 — Sineskwela / Matanglawin-style episode.
Host = Teacher Reyn (cartoon model sheets): lab-coat Reyn for studio /
discussion / Experiment-ko!, Explorer Reyn for the field segment.
Animated scenes mixed with REAL deck visuals (slide-01 NASA Haiyan photo,
slide-07 stage ladder, slide-08 typhoon diagram, slide-10 PAR map).
Segment cards, Quiz Beebo thinking pauses, boxed burned-in captions,
v2 music loop low under voice, final loudnorm."""
import subprocess, os, re

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
SC = f"{BASE}/scenes3"
SL = f"{BASE}/slides"
A3 = f"{BASE}/audio3"
N3 = f"{BASE}/narration3"
FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
LEAD, TAIL, FPS = 0.5, 0.7, 30

def dur(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path])
    return float(out.strip())

def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

MOVES = [  # Ken Burns cycle (zoom start, zoom end, x drift, y drift)
    (1.00, 1.12, 0.0, 0.0), (1.12, 1.00, 0.0, 0.0),
    (1.08, 1.08, -0.03, 0.0), (1.08, 1.08, 0.03, 0.0),
]

srt, counter = [], 1
def add_caption(start, end, text):
    global counter
    srt.append(f"{counter}\n{ts(start)} --> {ts(end)}\n{text}\n")
    counter += 1

def sentences_of(text):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+", text) if s.strip()]

def captions_for(text, t0, adur, lines=None):
    """Sentence-proportional captions starting at t0 over adur seconds."""
    parts = lines if lines else sentences_of(text)
    total = sum(len(p) for p in parts) or 1
    t = t0
    for p in parts:
        d = adur * (len(p) / total)
        add_caption(t, t + d, p)
        t += d

seg_files, offset, move_i = [], 0.0, 0

CW, CH = 2048, 1152  # render canvas (scenes are native 2048x1152)

def slide_canvas(path):
    """v3.2: deck slides sit at 96% on a blurred, darkened fill of themselves.
    A gentle zoom (<=3%) then crops only the blurred margin -- slide text and
    edge content (slide-08's labels sit ~1.5% from the edge) are never cut.
    Cached under slides-comp/."""
    from PIL import Image, ImageFilter, ImageEnhance
    out = f"{BASE}/slides-comp/{os.path.basename(path)}"
    if os.path.exists(out):
        return out
    os.makedirs(f"{BASE}/slides-comp", exist_ok=True)
    src = Image.open(path).convert("RGB")
    bg = src.resize((CW, CH), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
    bg = ImageEnhance.Brightness(bg).enhance(0.55)
    fg = src.resize((int(CW * 0.96), int(CH * 0.96)), Image.LANCZOS)
    bg.paste(fg, ((CW - fg.width) // 2, (CH - fg.height) // 2))
    bg.save(out)
    return out

def kb_segment(img, audio_path, seg_len, lead=LEAD, atrim=None,
               move=None, cx0=0.5, cx1=0.5):
    """One Ken Burns segment. audio_path None -> silent track.

    v3.1 SMOOTH MOTION: v3 used ffmpeg zoompan, whose whole-pixel steps made
    the picture freeze-then-lurch (the visible "glitch": frame-diffs ~0.02
    alternating with 4-8 spikes). ffmpeg crop/scale evaluate w/h only once,
    so zoom is rendered here per-frame with PIL EXTENT transforms using
    FLOAT crop boxes (true sub-pixel motion), piped as rawvideo to ffmpeg.

    v3.2 GENTLE SLIDE MOVES: `move` overrides the MOVES cycle for this call
    (the cycle slot is still consumed, so animated scenes keep their exact
    v3.1 moves). cx0/cx1 are the crop-center x fractions at start/end
    (default 0.5/0.5 = the v3.1 behaviour). The crop box is clamped inside
    the canvas so a frame can never sample outside the image.
    """
    from PIL import Image
    global move_i
    frames = int(round(seg_len * FPS))
    zs, ze, dx, dy = MOVES[move_i % 4]; move_i += 1
    if move is not None:
        zs, ze, dx, dy = move
    seg = f"{BASE}/seg32-{len(seg_files):02d}.mp4"
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720",
           "-r", str(FPS), "-i", "-"]
    if audio_path:
        cmd += ["-i", audio_path]
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    af = ""
    if atrim:
        af += f"atrim={atrim[0]}:{atrim[1]},asetpts=PTS-STARTPTS,"
    if lead:
        af += f"adelay={int(lead*1000)}|{int(lead*1000)},"
    af += f"apad=whole_dur={seg_len}"
    cmd += ["-filter_complex", f"[1:a]{af}[a]",
            "-map", "0:v", "-map", "[a]", "-t", str(seg_len),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
            "-ar", "44100", seg]
    src = Image.open(img).convert("RGB")
    if src.size != (CW, CH):
        src = src.resize((CW, CH), Image.LANCZOS)
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    last = max(frames - 1, 1)
    for n in range(frames):
        p = n / last
        z = zs + (ze - zs) * p
        w, h = CW / z, CH / z
        cx = CW * (cx0 + (cx1 - cx0) * p) + dx * CW * p
        cy = CH / 2 + dy * CH * p
        x0 = min(max(cx - w / 2, 0.0), CW - w)
        y0 = min(max(cy - h / 2, 0.0), CH - h)
        box = (x0, y0, x0 + w, y0 + h)
        frame = src.transform((1280, 720), Image.EXTENT, box, Image.BILINEAR)
        proc.stdin.write(frame.tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"ffmpeg failed for {seg}")
    seg_files.append(seg)
    return seg

def narrate(img, name, lead=LEAD, tail=TAIL, move=None, cx0=0.5, cx1=0.5):
    """Standard narration segment: captions from narration3/<name>.txt."""
    global offset
    audio = f"{A3}/{name}.mp3"
    ad = dur(audio)
    seg_len = lead + ad + tail
    kb_segment(img, audio, seg_len, lead=lead, move=move, cx0=cx0, cx1=cx1)
    text = open(f"{N3}/{name}.txt").read().strip()
    captions_for(text, offset + lead, ad)
    print(f"{name}: audio {ad:.1f}s seg {seg_len:.1f}s @ {offset:.1f}s img={os.path.basename(img)}")
    offset += seg_len

def card(name, bg, lines, seg_len=2.0):
    """Show-style segment title card (silent; music plays under it)."""
    global offset
    tf = f"{BASE}/card32-{name}.txt"
    filters = []
    for text, size, color, y in lines:
        lf = f"{BASE}/card32-{name}-{len(filters)}.txt"
        with open(lf, "w") as f: f.write(text)
        filters.append(f"drawtext=fontfile={FONT}:textfile={lf}:fontcolor={color}"
                       f":fontsize={size}:x=(w-text_w)/2:y={y}")
    seg = f"{BASE}/seg32-{len(seg_files):02d}.mp4"
    subprocess.run(["ffmpeg", "-y", "-v", "error",
        "-f", "lavfi", "-i", f"color=c={bg}:s=1280x720:r={FPS}",
        "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo",
        "-vf", ",".join(filters), "-t", str(seg_len),
        "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", "-ar", "44100", seg],
        check=True)
    seg_files.append(seg)
    print(f"card {name}: {seg_len:.1f}s @ {offset:.1f}s")
    offset += seg_len

def silent_beat(img, seg_len, caption=None, move=None, cx0=0.5, cx1=0.5):
    global offset
    kb_segment(img, None, seg_len, lead=0, move=move, cx0=cx0, cx1=cx1)
    if caption:
        add_caption(offset + 0.2, offset + seg_len - 0.2, caption)
    print(f"beat {os.path.basename(img)}: {seg_len:.1f}s @ {offset:.1f}s")
    offset += seg_len

R1 = f"{SC}/scene-r1-studio.png";  R2 = f"{SC}/scene-r2-ocean.png"
R3 = f"{SC}/scene-r3-experiment.png"; R4 = f"{SC}/scene-r4-trivia.png"
R5 = f"{SC}/scene-r5-quiz.png";    R6 = f"{SC}/scene-r6-thumbsup.png"
R7 = f"{SC}/scene-r7-explorer.png"
B = f"{SC}/scene-b.png"; D = f"{SC}/scene-d.png"; J = f"{SC}/scene-j.png"

# ---------- Episode ----------
card("title", "0x0B3954", [
    ("SCIENCE EXPLORERS", 84, "0xFFD23F", 250),
    ("with Teacher Reyn", 46, "white", 370),
    ("Where Typhoons Are Born - Science 8 - Term 3 - Week 1", 30, "white", 450)], 2.5)
narrate(B, "n01_kid", move=(1.00, 1.06, 0.0, 0.0))           # cold-open skit
# v3.2: this 5 s beat ran the full 12% cycle zoom in v3/v3.1 -- a visible
# lunge with the title cropped (teacher-caught glitch at ~16 s). Now a
# gentle 1.5% zoom-OUT on the 96% slide composite, centre drifting toward
# the Haiyan photo (right half); the title is never cropped. (Calibrated:
# 1.5% measures 320x180 gray frame-diff median 1.81 / max 2.54 on this
# high-texture photo; 3% still measured 3.53.)
silent_beat(slide_canvas(f"{SL}/slide-01.png"), 5.0,
            "REAL PHOTO: Typhoon Haiyan, seen from space (NASA, 2013)",
            move=(1.015, 1.00, 0.0, 0.0), cx0=0.50, cx1=0.51)
narrate(R1, "n02_host_pop", move=(1.08, 1.08, -0.012, 0.0))  # host pop-in
narrate(R1, "n03_intro")                                     # intro + objectives
narrate(R2, "n04_disc1a")                                    # recipe pt 1
narrate(D, "n05_disc1b")                                     # recipe pt 2 + birth
card("alam1", "0xE8871E", [("ALAM N'YO BA?", 84, "white", 310)])
narrate(R4, "n06_trivia1", move=(1.08, 1.08, -0.02, 0.0))    # trivia 1
narrate(slide_canvas(f"{SL}/slide-07.png"), "n07_disc2a",
        move=(1.00, 1.03, 0.0, 0.0))                         # stages (real ladder)
narrate(slide_canvas(f"{SL}/slide-08.png"), "n08_disc2b",
        move=(1.03, 1.00, 0.0, 0.0))                         # parts (real diagram)
card("exp", "0x2E933C", [("EXPERIMENT-KO!", 84, "white", 310)])
narrate(R3, "n09_exp")                                       # experiment-ko!

# Discussion 3: one narration, two visuals (explorer field -> real PAR map)
text10 = open(f"{N3}/n10_disc3.txt").read().strip()
ad10 = dur(f"{A3}/n10_disc3.mp3")
split_marker = "Now look at this red dashed line."
idx = text10.index(split_marker)
t_split = ad10 * (idx / len(text10))
seg_a = LEAD + t_split
kb_segment(R7, f"{A3}/n10_disc3.mp3", seg_a, lead=LEAD, atrim=(0, t_split))
sents10 = sentences_of(text10)
pre = [s for s in sents10 if text10.index(s) < idx]
post = [s for s in sents10 if text10.index(s) >= idx]
captions_for(" ".join(pre), offset + LEAD, t_split)
print(f"n10a explorer: {seg_a:.1f}s @ {offset:.1f}s")
offset += seg_a
seg_b = (ad10 - t_split) + TAIL
kb_segment(slide_canvas(f"{SL}/slide-10.png"), f"{A3}/n10_disc3.mp3", seg_b,
           lead=0, atrim=(t_split, ad10), move=(1.00, 1.03, 0.0, 0.0))
captions_for(" ".join(post), offset, ad10 - t_split)
print(f"n10b PAR map: {seg_b:.1f}s @ {offset:.1f}s")
offset += seg_b

card("alam2", "0xE8871E", [("ALAM N'YO BA?", 84, "white", 310)])
narrate(R4, "n11_trivia2", move=(1.00, 1.04, 0.0, 0.0))      # trivia 2
card("music", "0x6C3483", [("MUSICAL BREAK", 76, "white", 280),
                           ("Sing the recipe!", 38, "0xFFD23F", 390)])
# chant with lyric-line captions
audio = f"{A3}/n12_chant.mp3"; ad = dur(audio); seg_len = LEAD + ad + TAIL
kb_segment(R1, audio, seg_len, lead=LEAD, move=(1.04, 1.00, 0.0, 0.0))
LYRICS = ["Warm ocean, twenty-six point five!", "Moist air rising - the storm's alive!",
          "A disturbance starts the show,", "Coriolis makes it flow,",
          "Weak wind shear - let it grow!", "Depression! Storm! Typhoon! Go, go, go!"]
captions_for("", offset + LEAD, ad, lines=LYRICS)
print(f"n12_chant: audio {ad:.1f}s seg {seg_len:.1f}s @ {offset:.1f}s")
offset += seg_len

card("quiz", "0xC0392B", [("QUIZ BEEBO!", 84, "white", 310)])
QUESTIONS = {
    "n13_q1": "Q1: What is the fuel of a typhoon? - Think, explorers!",
    "n15_q2": "Q2: Winds at 100 km/h - what stage is it? - Think, explorers!",
    "n17_q3": "Q3: Eye or eyewall - which is more dangerous? - Think, explorers!",
}
# v3.2: the detailed quiz-podium scene measures high frame-diffs even at
# the old cycle rates (pan 0.03/5 s = 5.9) -- every quiz move is gentled
# and calibrated (pan <=0.012, zoom <=3%; 2.5% on the ~5 s Q3 pair).
QUIZ_MOVES = [
    # (question move, thinking-beat move, answer move)
    ((1.08, 1.08, -0.012, 0.0), (1.08, 1.08, 0.007, 0.0), (1.00, 1.03, 0.0, 0.0)),
    ((1.03, 1.00, 0.0, 0.0), (1.08, 1.08, -0.007, 0.0), (1.08, 1.08, 0.012, 0.0)),
    ((1.00, 1.025, 0.0, 0.0), (1.025, 1.00, 0.0, 0.0), (1.08, 1.08, -0.012, 0.0)),
]
for (q, a), (qm, bm, am) in zip(
        [("n13_q1", "n14_a1"), ("n15_q2", "n16_a2"), ("n17_q3", "n18_a3")],
        QUIZ_MOVES):
    narrate(R5, q, move=qm)
    silent_beat(R5, 5.0, QUESTIONS[q], move=bm)              # thinking pause
    narrate(R5, a, move=am)                                  # answer reveal
narrate(R6, "n19_wrap")                                      # wrap-up + exit ticket
narrate(J, "n20_bye")                                        # goodbye, calm coast

# ---------- Assemble ----------
with open(f"{BASE}/captions3.srt", "w") as f: f.write("\n".join(srt))
with open(f"{BASE}/concat32.txt", "w") as f:
    for s in seg_files: f.write(f"file '{s}'\n")
joined = f"{BASE}/joined32.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0",
    "-i", f"{BASE}/concat32.txt", "-c", "copy", joined], check=True)

mixed = f"{BASE}/mixed32.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", joined,
    "-stream_loop", "-1", "-i", f"{BASE}/music-loop.wav",
    "-filter_complex", "[1:a]volume=0.10[mus];[0:a][mus]amix=inputs=2:duration=first:dropout_transition=0[a]",
    "-map", "0:v", "-map", "[a]", "-c:v", "copy", "-c:a", "aac", "-ar", "44100", mixed], check=True)

final = f"{BASE}/science8-term3-week1-typhoon-video-lesson-v3-sineskwela-fixed2.mp4"
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", mixed,
    "-vf", "subtitles=" + f"{BASE}/captions3.srt" +
           ":force_style='FontName=DejaVu Sans,FontSize=19,Bold=1,PrimaryColour=&HFFFFFF,"
           "BackColour=&H90000000,BorderStyle=3,Outline=1,Shadow=0,Alignment=2,MarginV=64'",
    "-c:v", "libx264", "-pix_fmt", "yuv420p",
    "-af", "loudnorm=I=-17:TP=-1.5:LRA=11", "-c:a", "aac", "-ar", "44100", final], check=True)
print("TOTAL:", round(offset, 1), "s ->", final)
