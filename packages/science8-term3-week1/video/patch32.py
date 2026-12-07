#!/usr/bin/env python3
"""v3.2 motion patch: re-render ONLY the segments whose cycle moves failed
the per-segment motion audit (frame-diff typical >2.0 or step >3.0), with
the calibrated gentle moves now recorded at the call sites in
build_v32.py. Segment durations and audio handling are identical to the
original build (asserted per segment), then the build's assembly chain
(concat -> music mix -> caption burn + loudnorm) is re-run unchanged.
"""
import subprocess, os
from PIL import Image

BASE = os.path.expanduser("~/workspace/teacher-office-trial/science8-term3-week1/video")
SC, SL, A3 = f"{BASE}/scenes3", f"{BASE}/slides", f"{BASE}/audio3"
CW, CH, FPS, LEAD, TAIL = 2048, 1152, 30, 0.5, 0.7

def dur(path):
    out = subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path])
    return float(out.strip())

def render(img, audio_path, seg_len, out, move, cx0=0.5, cx1=0.5, lead=LEAD):
    zs, ze, dx, dy = move
    frames = int(round(seg_len * FPS))
    cmd = ["ffmpeg", "-y", "-v", "error",
           "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1280x720",
           "-r", str(FPS), "-i", "-"]
    if audio_path:
        cmd += ["-i", audio_path]
    else:
        cmd += ["-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo"]
    af = ""
    if lead:
        af += f"adelay={int(lead*1000)}|{int(lead*1000)},"
    af += f"apad=whole_dur={seg_len}"
    cmd += ["-filter_complex", f"[1:a]{af}[a]",
            "-map", "0:v", "-map", "[a]", "-t", str(seg_len),
            "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
            "-ar", "44100", out]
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
        proc.stdin.write(src.transform((1280, 720), Image.EXTENT,
                                       (x0, y0, x0 + w, y0 + h),
                                       Image.BILINEAR).tobytes())
    proc.stdin.close()
    if proc.wait() != 0:
        raise RuntimeError(f"ffmpeg failed for {out}")

R1 = f"{SC}/scene-r1-studio.png"; R4 = f"{SC}/scene-r4-trivia.png"
R5 = f"{SC}/scene-r5-quiz.png";   B = f"{SC}/scene-b.png"
S1 = f"{BASE}/slides-comp/slide-01.png"

# (seg index, image, audio name or None, move, cx0, cx1)
PATCH = [
    (1,  B,  "n01_kid",     (1.00, 1.06, 0.0, 0.0),    0.5, 0.5),
    (2,  S1, None,          (1.015, 1.00, 0.0, 0.0),   0.50, 0.51),
    (3,  R1, "n02_host_pop", (1.08, 1.08, -0.012, 0.0), 0.5, 0.5),
    (8,  R4, "n06_trivia1", (1.08, 1.08, -0.02, 0.0),  0.5, 0.5),
    (16, R4, "n11_trivia2", (1.00, 1.04, 0.0, 0.0),    0.5, 0.5),
    (18, R1, "n12_chant",   (1.04, 1.00, 0.0, 0.0),    0.5, 0.5),
    (20, R5, "n13_q1",      (1.08, 1.08, -0.012, 0.0), 0.5, 0.5),
    (21, R5, None,          (1.08, 1.08, 0.007, 0.0),  0.5, 0.5),
    (22, R5, "n14_a1",      (1.00, 1.03, 0.0, 0.0),    0.5, 0.5),
    (23, R5, "n15_q2",      (1.03, 1.00, 0.0, 0.0),    0.5, 0.5),
    (24, R5, None,          (1.08, 1.08, -0.007, 0.0), 0.5, 0.5),
    (25, R5, "n16_a2",      (1.08, 1.08, 0.012, 0.0),  0.5, 0.5),
    (26, R5, "n17_q3",      (1.00, 1.025, 0.0, 0.0),   0.5, 0.5),
    (27, R5, None,          (1.025, 1.00, 0.0, 0.0),   0.5, 0.5),
    (28, R5, "n18_a3",      (1.08, 1.08, -0.012, 0.0), 0.5, 0.5),
]

for idx, img, name, move, cx0, cx1 in PATCH:
    seg = f"{BASE}/seg32-{idx:02d}.mp4"
    old = dur(seg)
    if name:
        audio = f"{A3}/{name}.mp3"
        seg_len = LEAD + dur(audio) + TAIL
        render(img, audio, seg_len, seg.replace(".mp4", ".new.mp4"), move, cx0, cx1, lead=LEAD)
    else:
        seg_len = 5.0
        render(img, None, seg_len, seg.replace(".mp4", ".new.mp4"), move, cx0, cx1, lead=0)
    new = dur(seg.replace(".mp4", ".new.mp4"))
    assert abs(new - old) < 0.05, f"seg {idx}: duration changed {old} -> {new}"
    os.replace(seg.replace(".mp4", ".new.mp4"), seg)
    print(f"seg32-{idx:02d} re-rendered ({name or 'beat'}), {new:.2f}s, move={move}")

# ---- assembly: identical to build_v32.py ----
seg_files = [f"{BASE}/seg32-{i:02d}.mp4" for i in range(31)]
with open(f"{BASE}/concat32.txt", "w") as f:
    for s in seg_files:
        f.write(f"file '{s}'\n")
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
print("ASSEMBLED ->", final)
