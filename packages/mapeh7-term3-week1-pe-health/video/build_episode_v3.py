#!/usr/bin/env python3
"""Lente — MAPEH 7 episode v3 audio + plan + captions (TEACHER FEEDBACK, 2026-12-02).
Teacher, after hearing v2: "Slowdown in speech this is not a race also grade 7
students have low vocabulary." So segments 1-52 are RE-VOICED:
 - TTS speed 95 (was 108), same voice avocado_v2:MAI_03.
 - Script rewritten for low-vocabulary Grade 7 learners: short sentences
   (<= ~12 words), one idea per sentence, everyday words, every needed term
   explained in plain words on the spot, key steps repeated slowly.
 - Style kept: child-friendly, English prevails, Tagalog = seasoning only.
Segment 0 (hook) is UNTOUCHED: v1's processed hook.wav is reused as-is and its
467 frames / v1 caption cues are carried over verbatim — the Canva-clip opening
stays exactly as v2 (teacher-approved motion exception already recorded).
Processing pattern identical to v1 (gate-proven): head 0.30s / tail 0.12s per
segment; internal pauses compressed to <=0.22s (gate silence limit is 0.35s
outside whitelisted cuts, so pauses stay inside segments, never longer)."""
import subprocess, os, re, json
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import wave

BASE = os.path.expanduser("~/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health")
VID = f"{BASE}/video"
AU = f"{VID}/audio3"; PROC = f"{VID}/processed3"; NTX = f"{VID}/narration3"
for d in (AU, PROC, NTX): os.makedirs(d, exist_ok=True)
FPS, SR = 30, 44100
HEAD, TAIL, MAXGAP = 0.30, 0.12, 0.22

# (segment_id, slide_png, NEW low-vocabulary narration) — same order/visuals as v1/v2.
SEGS = [
 ("c1_title", "s-02", "Chapter one. What is first aid? Today we learn step by step. We learn what first aid means. We learn the three P's. We learn six rules for helping. And we learn how a good helper acts."),
 ("c1_hook", "s-05", "This is Card A. Marco runs in the corridor. He trips and falls on his knee. The skin is cut. A little blood comes out. He is awake, and he is crying. Think first. What would YOU do in the first minute?"),
 ("c1_what", "s-10", "Now, what is first aid? Write this down. First aid is help we give right away. We give it to a person who is hurt or sick. We give it before the nurse or doctor comes. Two big words are in it. Immediate means right away, now. Temporary means for a short time only. First aid is not the full cure."),
 ("c1_bridge", "s-11", "Think of a bridge. A hurt person is on one side. The clinic is on the other side. First aid is the bridge. The bridge keeps the person safe. Then the nurse or doctor takes over. A bridge is not the end of the road. First aid is not the full cure."),
 ("c1_3p", "s-14", "Every first aid action has a goal. There are three goals. We call them the three P's. Hold up three fingers. One finger for each P. Ready? We learn them one by one."),
 ("c1_p1", "s-15", "P number one: preserve life. Preserve means keep. Keep the person alive. This is the most important goal of all. Check: is the person breathing? Stop strong bleeding fast. Keep the person safe. Life comes first. Life comes before comfort. Life comes before all else."),
 ("c1_p2", "s-16", "P number two: prevent things from getting worse. Prevent means stop. Stop a small problem. Do not let it grow big. Press on a cut, and the bleeding stops. Cool a burn, and the skin stays safe. That is prevent at work."),
 ("c1_p3", "s-17", "P number three: promote recovery. Recovery means getting better. Help the person start to get better. Talk in a calm, soft voice. Keep the person calm and at rest. A calm person heals faster."),
 ("c1_cue", "s-18", "Now say the three P's with me. Finger one: preserve life. Finger two: prevent things from getting worse. Finger three: promote recovery. Again! Preserve. Prevent. Promote. Kaya niyo yan!"),
 ("c1_checkq", "s-19", "Check time! Which one is NOT a P? A: preserve life. B: prevent things from getting worse. C: promote recovery. D: give the final cure. Think well before you answer."),
 ("c1_checka", "s-19", "The answer is D: give the final cure. A cure is the hospital's job. First aid does three things only. It preserves. It prevents. It promotes. It never promises a full cure. Did you get it right? Then your three P's are strong."),
 ("c1_princ", "s-20", "The three P's tell us WHY we help. Now we learn HOW to act when we help. There are six principles. A principle is a rule for how to act. We meet them one at a time."),
 ("c1_pr1", "s-21", "Principle one: stay calm. Take a slow breath. A calm helper thinks well. Fear can spread to the hurt person. Fear can spread to the crowd. But calm can spread too. Your calm helps everyone."),
 ("c1_pr2", "s-22", "Principle two: check if the place is safe. Look around first. Look before you touch the hurt person. Is the place dangerous? Then do not go in. A hurt helper can help no one."),
 ("c1_pr3", "s-23", "Principle three: call for help. Or send someone to call. Point to one person. Say the words: you, call the teacher. You, run to the clinic. Help and call at the same time. Do not wait."),
 ("c1_pr4", "s-24", "Principle four: do no more harm. Never make the hurt worse. Do not pour alcohol on an open cut. That hurts and harms the skin. Are you not sure about a move? Then do not do it."),
 ("c1_pr5", "s-25", "Principle five: talk to the hurt person. Use a calm, soft voice. Say this: I am here. Help is coming. Kind words help the person breathe slow. Kind words help the person work with you. Your voice is first aid too."),
 ("c1_pr6", "s-26", "Principle six: use only what you know. Give only the first aid you learned. Now, one wrong idea must go. Some say only nurses and doctors can give first aid. Not true! Any calm person can give basic first aid. Help can start with you. Yes, you."),
 ("c1_qual", "s-30", "A good first aider has five qualities. Calm. Observant, that means watching well. Resourceful, that means using what is near. Gentle, with soft hands and a soft voice. And fast to call for help. In class, you will sort story strips. You will show which rule each story follows. Or which rule it breaks."),
 ("c1_exit", "s-32", "Exit check for chapter one. Three things to write. One: what is first aid? Write one sentence. Two: write the three P's. Three: name one quality of a good first aider. Tell why it matters. Write when your teacher says go."),
 ("c1_recap", "s-33", "Chapter one is done! First aid is fast help for a short time. Its goals are the three P's. Six rules guide our hands. A good first aider is calm. A good first aider watches well. A good first aider is gentle. And a good first aider calls for help fast. Next chapter: the real steps. Tara, let's go!"),
 ("c2_title", "s-34", "Chapter two. Now we learn the steps. Five problems, five ways to help. One: cuts and bleeding. Two: burns. Three: fainting. Four: nosebleed. Five: sprain. I will show each way, step by step."),
 ("c2_recall", "s-35", "First, recall! Hold up three fingers. Say the three P's from memory. Preserve life. Prevent things from getting worse. Promote recovery. Now a story. Your groupmate twists an ankle in PE class. The foot hurts and starts to swell. That is a sprain. A sprain is a twisted foot that hurts. It is one of our five problems today."),
 ("c2_bleed0", "s-39", "Way one: cuts and bleeding. Think of this story. A classmate cuts a finger on a can lid. She is in the canteen. The blood does not stop. There are four steps. Watch well."),
 ("c2_bleed1", "s-40", "Step one: press on the cut. Use a clean cloth. Press hard and steady. Press. Press on the cloth. Do not stop. Clean cloth, always."),
 ("c2_bleed2", "s-41", "Step two: lift the hurt part up. Lift it higher than the heart. Press and lift together. This slows the blood down."),
 ("c2_bleed3", "s-42", "Step three: keep pressing. Do not stop. Is the cloth full of blood? Put a new cloth on top. Do NOT take off the first cloth. If you take it off, the bleeding starts again."),
 ("c2_bleed4", "s-43", "Step four: get help. Send for the teacher. Or take the person to the clinic. Go if the bleeding does not stop. Now say the steps with me. Press. Lift. Keep pressing. Get help."),
 ("c2_bleedq", "s-44", "Quick check. What is the right order for bleeding? Is it B? Press, lift, keep pressing, add cloth on top, then get help. Yes! B is right. Press always comes first."),
 ("c2_burn0", "s-45", "Way two: burns and scalds. A scald is a burn from hot water. Think of this story. A groupmate spills hot water on her arm. It happens in a cooking activity. There are three steps. Step one will surprise many families."),
 ("c2_burn1", "s-46", "Step one: cool the burn with water. Use cool running water. Hold the burn under the water. Do it for ten to twenty minutes. Write that down: ten to twenty minutes. Not ice water. Cool water only. Cool, running, and slow."),
 ("c2_burn2", "s-47", "Step two: take off rings near the burn. Take off tight things too. Do it fast, if it is easy. Do it before the skin swells. A ring on a swollen finger is a trap."),
 ("c2_burn3", "s-48", "Step three: cover the burn with a clean cloth. Cover it loose. Not tight. Then get help for big burns. Get help for bad burns too."),
 ("c2_burndont", "s-49", "Now the don'ts. Remember this well. No toothpaste on a burn. Toothpaste traps heat and dirt in the skin. No soy sauce. No ice on burned skin. The first move is only one: cool running water."),
 ("c2_faint0", "s-51", "Way three: fainting. Fainting means the person falls. The person cannot wake up for a short time. Think of this story. A student feels dizzy at flag ceremony. He faints and falls to the ground. The crowd wants to shake him. Stop! Here is the right way."),
 ("c2_faint1", "s-52", "Step one: lay the person flat on his back. Flat on the ground. Not on a chair. Never carry a person who has fainted."),
 ("c2_faint2", "s-53", "Step two: lift the legs up. And loosen tight clothes. Loosen the collar. Loosen the belt. Loosen the tie. Legs up and loose clothes help blood flow to the brain."),
 ("c2_faint3", "s-54", "Step three: keep the person lying down. Wait until he is fully awake and strong. Give no food and no drink yet. A weak person can choke. Does he not wake up fast? Then get help right away."),
 ("c2_nose0", "s-57", "Way four: nosebleed. Think of this story. A classmate's nose bleeds in a basketball game. It is a hot afternoon. For this problem, the old home habit is wrong. The habit is backwards."),
 ("c2_nose1", "s-58", "Step one: sit the person down. Sitting, not lying down. Sitting, not standing. Sitting keeps the head higher than the heart."),
 ("c2_nose2", "s-59", "Step two: lean forward. This is the most important step of the day. Lean FORWARD. Never back! Blood that goes back flows down the throat. The person can choke on it. The person can vomit. Forward. Always forward."),
 ("c2_nose3", "s-60", "Step three: pinch the soft part of the nose. The soft part is below the bone. Pinch for about ten minutes. Breathe through the mouth. Is the blood still flowing after twenty minutes? Then get help."),
 ("c2_nosemyth", "s-61", "So remember this. The old habit says: lean back. The blood seems to stop. But it does not stop. It only flows into the throat. You just cannot see it. The true way is this: lean forward and pinch. Then the bleeding truly stops."),
 ("c2_sprain0", "s-63", "Way five: sprain. Think of this story. A player jumps for the ball. He lands badly. Now he cannot step on one ankle. This is like our story at the start. There are three steps."),
 ("c2_sprain1", "s-64", "Step one: rest the hurt part. Stop the game. Do not play with a sprain. One more play can make a small hurt big."),
 ("c2_sprain2", "s-65", "Step two: put something cold on the hurt part. A cold pack is good. And lift the part up. Cold and up fight the swelling. Keep all weight off that ankle."),
 ("c2_sprain3", "s-66", "Step three: get help if the pain is bad. Get help if the swelling is big. Get help if the person cannot move the part. Bad pain means the clinic. Not the court."),
 ("c2_beyond", "s-68", "Now, the limits of first aid. First aid is a bridge. Every bridge has an end. Call an adult fast when these happen. One: bleeding does not stop after pressing. Two: a burn is big, or on the face or hands. Three: a fainted person does not wake up fast. Four: a nosebleed lasts more than twenty minutes. Five: pain and swelling are very bad. Knowing the limit is first aid too."),
 ("c2_map", "s-69", "Let us say the whole map one last time. Bleeding: press, lift, keep pressing, get help. Burns: cool running water, take off tight things, cover loose. Fainting: lay flat, legs up, loosen clothes, wait. Nosebleed: sit, lean forward, pinch the soft part. Sprain: rest, cold pack, lift, get help if bad. Five problems. Five ways to help. You know them all now."),
 ("c2_practice", "s-70", "In class, you will practice in pairs. You will use Card B, with five stories. Your partner checks each step on the step strip. Act calm. Act in order. Talk soft to your partner. That is a real first aider at work."),
 ("c2_exit", "s-73", "Exit check for chapter two. Three things to write. One: write the four bleeding steps in order. Two: a classmate's nose is bleeding. Write what to do. Three: name one burn don't. Write the right action too."),
 ("c2_wrap", "s-74", "And our week is done! Now you can say what first aid is. You can say the three P's. You can name the rules. And you can do five ways to help. Next week we go on. Bislig is a city by the sea. So we will learn road and water safety. We will use our own beaches and rivers. Stay safe, class. Kaya niyo yan! You can be someone's bridge. Bye for now!"),
]

def run(cmd, **kw):
    subprocess.run(cmd, check=True, capture_output=True, text=True, **kw)

def dur(path):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries",
        "format=duration", "-of", "csv=p=0", path]).strip())

def tts_one(seg):
    sid, _, text = seg
    mp3 = f"{AU}/{sid}.mp3"
    if not (os.path.exists(mp3) and os.path.getsize(mp3) > 1000):
        run(["/opt/hatch/bin/tts", "--text", text, "--voice", "avocado_v2:MAI_03",
             "--speed", "95", "--output", mp3])
    open(f"{NTX}/{sid}.txt", "w").write(text)
    return sid

print("TTS (speed 95)...", flush=True)
with ThreadPoolExecutor(max_workers=6) as ex:
    list(ex.map(tts_one, SEGS))

def process(sid):
    """Identical to v1: trim head/tail silence at -50dB, compress internal gaps
    to <=MAXGAP, add HEAD/TAIL. (Copied from build_episode.py.)"""
    raw = f"{PROC}/{sid}-raw.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", f"{AU}/{sid}.mp3", "-ar", str(SR), "-ac", "1", raw])
    w = wave.open(raw); n = w.getnframes()
    x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32); w.close()
    thr = 32768 * (10 ** (-50 / 20))
    loud = np.abs(x) > thr
    idx = np.where(loud)[0]
    x = x[idx[0]:idx[-1] + 1]
    out = []; i = 0; L = len(x)
    maxgap = int(MAXGAP * SR)
    while i < L:
        if abs(x[i]) <= thr:
            j = i
            while j < L and abs(x[j]) <= thr: j += 1
            keep = min(j - i, maxgap)
            out.append(np.zeros(keep, dtype=np.float32)); i = j
        else:
            j = i
            while j < L and abs(x[j]) > thr: j += 1
            out.append(x[i:j]); i = j
    y = np.concatenate(out) if out else x
    head = np.zeros(int(HEAD * SR), dtype=np.float32); tail = np.zeros(int(TAIL * SR), dtype=np.float32)
    y = np.concatenate([head, y, tail])
    pcm = np.clip(y, -32767, 32767).astype(np.int16)
    outp = f"{PROC}/{sid}.wav"
    w = wave.open(outp, "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes(pcm.tobytes()); w.close()
    return outp

print("processing...", flush=True)
wavs = {}
with ThreadPoolExecutor(max_workers=6) as ex:
    for sid, p in zip([s[0] for s in SEGS], ex.map(process, [s[0] for s in SEGS])):
        wavs[sid] = p

# assemble v3 track: segment 0 = v1 processed hook.wav (UNTOUCHED), then new wavs
HOOK_WAV = f"{VID}/processed/hook.wav"
concat_list = f"{VID}/audio3/concat.txt"
with open(concat_list, "w") as f:
    f.write(f"file '{HOOK_WAV}'\n")
    for sid, _, _ in SEGS: f.write(f"file '{wavs[sid]}'\n")
track = f"{VID}/audio3/track3.wav"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", concat_list,
     "-c:a", "pcm_s16le", track])

# ---- plan + captions + segment map ----
def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

def parse_srt(path):
    cues = []
    for block in open(path, encoding="utf-8").read().strip().split("\n\n"):
        lines = block.split("\n")
        m = re.match(r"(\d+):(\d+):(\d+),(\d+) --> (\d+):(\d+):(\d+),(\d+)", lines[1])
        t = lambda g: int(g[0]) * 3600 + int(g[1]) * 60 + int(g[2]) + int(g[3]) / 1000
        cues.append((t(m.groups()[:4]), t(m.groups()[4:]), "\n".join(lines[2:])))
    return cues

def sentence_chunks(text, max_words=11):
    """Caption chunks aligned to sentence boundaries, <= max_words each."""
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", text) if s.strip()]
    chunks = []; cur = []
    def flush():
        nonlocal cur
        if cur: chunks.append(" ".join(cur)); cur = []
    for s in sents:
        words = s.split()
        if len(words) > max_words:
            flush()
            for i in range(0, len(words), max_words):
                chunks.append(" ".join(words[i:i + max_words]))
        elif len(cur) + len(words) > max_words:
            flush(); cur = words[:]
        else:
            cur += words
    flush()
    return chunks

HOOK_FRAMES = 467
plan = [{"id": "hook", "img": "CANVA", "offset": 0.0, "frames": HOOK_FRAMES}]
offset = HOOK_FRAMES / FPS
for sid, img, _ in SEGS:
    d = dur(wavs[sid]); frames = int(round(d * FPS))
    plan.append({"id": sid, "img": img, "offset": offset, "frames": frames})
    offset += frames / FPS

# captions: segment 0 cues copied verbatim from v1 captions.srt; new cues for 1..52
cues = [c for c in parse_srt(f"{VID}/captions.srt") if c[0] < HOOK_FRAMES / FPS - 0.01]
for p, (sid, img, text) in zip(plan[1:], SEGS):
    start = p["offset"]; seg_dur = p["frames"] / FPS
    chunks = sentence_chunks(text)
    total_chars = sum(len(c) for c in chunks)
    t = start; avail = seg_dur - 0.10
    for c in chunks:
        cd = avail * (len(c) / total_chars)
        cues.append((t, t + cd, c)); t += cd

with open(f"{VID}/episode-build-plan-v3.json", "w") as f:
    json.dump({"plan": plan, "total_seconds": offset}, f, indent=1)
with open(f"{VID}/captions-v3.srt", "w") as f:
    for i, (a, b, txt) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
with open(f"{VID}/segment-map-v3.txt", "w") as f:
    for p in plan[1:]:
        f.write(f"{round(p['offset'], 3)}\n")
print("segments:", len(plan), "cues:", len(cues), "total:", round(offset, 2), "s", flush=True)
ch1 = sum(p["frames"] for p in plan if p["id"].startswith(("hook", "c1_"))) / FPS
ch2 = sum(p["frames"] for p in plan if p["id"].startswith("c2_")) / FPS
print("chapter1:", round(ch1, 1), "s · chapter2:", round(ch2, 1), "s", flush=True)
