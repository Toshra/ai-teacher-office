#!/usr/bin/env python3
"""Lente — MAPEH 7 PE&Health Term 3 Week 1 episode build (audio + plan + captions).
ONE episode, 2 chapters mapped 1:1 to the ILAW sessions. Stills + hard cuts only.
Narration: child-friendly, ENGLISH PREVAILS, Tagalog only as light seasoning.
Pattern copied from science8 weekly v2 build (silence rules gate-proven):
 head 0.30s / tail 0.12s per segment; internal pauses compressed to <=0.22s.
"""
import subprocess, os, re, json
from concurrent.futures import ThreadPoolExecutor
import numpy as np
import wave, struct

BASE = os.path.expanduser("~/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health")
VID = f"{BASE}/video"
AU = f"{VID}/audio"; PROC = f"{VID}/processed"; NTX = f"{VID}/narration"
for d in (AU, PROC, NTX): os.makedirs(d, exist_ok=True)
FPS, SR = 30, 44100
HEAD, TAIL, MAXGAP = 0.30, 0.12, 0.22

# (segment_id, slide_png_or_special, narration)
SEGS = [
 ("hook", "CANVA", "Kumusta, class! Ready na ba kayo? Picture this: recess time. Your classmate runs across the corridor, trips, and scrapes his knee. There is a little blood, he is crying, and a crowd is gathering. What should happen in the first minute? This week, you will learn exactly what to do. This is First Aid Basics."),
 ("c1_title", "s-02", "Chapter one: what first aid is. Today we build the idea from the ground up — the definition of first aid, its three objectives called the three P's, six principles, and the qualities of a good first aider."),
 ("c1_hook", "s-05", "Here is our hook, Card A. Marco trips in the corridor and lands on his knee. The skin is scraped and bleeding a little. He is awake and crying. Before I teach anything, tell me: what would YOU do in the first minute?"),
 ("c1_what", "s-10", "Now the definition — write this one down. First aid is the immediate and temporary care given to an injured or ill person, before professional medical help arrives. Two key words: immediate — it happens right away; and temporary — it does not finish the treatment."),
 ("c1_bridge", "s-11", "Think of first aid as a bridge. The injured person is on one side; the clinic or hospital is on the other side. First aid is the bridge that keeps the person safe until the professionals take over. A bridge is not the destination — and first aid is not the full treatment."),
 ("c1_3p", "s-14", "Every first aid action serves one of three objectives. We call them the three P's. Hold up three fingers — one finger for each P. Ready? Let's learn them one by one."),
 ("c1_p1", "s-15", "P number one: PRESERVE life. This is the most important objective of all. Keep the person alive — check breathing, control severe bleeding, keep the person safe. Life first, before comfort, before anything else."),
 ("c1_p2", "s-16", "P number two: PREVENT the condition from worsening. Stop a small problem from becoming a big one. Pressure on a wound stops the bleeding from growing worse. Cooling a burn stops the damage from spreading. That is prevention at work."),
 ("c1_p3", "s-17", "P number three: PROMOTE recovery. Help the person start getting better. Reassuring the casualty, keeping them calm and comfortable — these also promote recovery. Calm helps healing begin."),
 ("c1_cue", "s-18", "Now say the three P's with your fingers. Finger one — preserve life. Finger two — prevent the condition from worsening. Finger three — promote recovery. Again, with me: preserve, prevent, promote. Kaya niyo yan!"),
 ("c1_checkq", "s-19", "Check time! Which of the following is NOT one of the three P's? A — preserve life. B — prevent the condition from worsening. C — promote recovery. D — provide a final cure. Think carefully."),
 ("c1_checka", "s-19", "The answer is D — provide a final cure. A final cure is the hospital's job. First aid preserves, prevents, and promotes — it never promises a cure. If you got that right, your three P's are solid."),
 ("c1_princ", "s-20", "Objectives tell us why we help. Now the principles tell us how to behave while helping. There are six principles of first aid. Let's meet them one at a time."),
 ("c1_pr1", "s-21", "Principle one: stay calm. Take a breath. A calm helper thinks clearly — and panic spreads to the casualty and the crowd. Your calm is contagious, in a good way."),
 ("c1_pr2", "s-22", "Principle two: check that the scene is safe. Before you touch the casualty, look around. If the scene is dangerous, do not become the next casualty. A hurt helper helps nobody."),
 ("c1_pr3", "s-23", "Principle three: call or send for help. And point to one specific person — you, call the teacher; you, go to the clinic. Helping and calling for help happen together, not one after the other."),
 ("c1_pr4", "s-24", "Principle four: do no further harm. Never do anything that makes the injury worse. Pouring alcohol on an open wound? That harms. If you are unsure about a move — do not do it."),
 ("c1_pr5", "s-25", "Principle five: reassure the casualty. Talk calmly: I am here. Help is coming. A reassured casualty breathes easier and cooperates better. Your voice is also first aid."),
 ("c1_pr6", "s-26", "Principle six: act within what you know. Give only the first aid you have learned. And here is a myth to drop: only nurses and doctors can give first aid. Not true! Any calm, willing person can give basic first aid while help is on the way — and that person can be you."),
 ("c1_qual", "s-30", "From the principles grow the qualities of a good first aider. A good first aider is calm, observant, resourceful, gentle — and quick to call for help. Five qualities. In class, you will sort scenario strips and prove which principle each one follows or breaks."),
 ("c1_exit", "s-32", "Exit check for chapter one — three items. One: define first aid in one sentence. Two: list the three P's. Three: name one quality of a good first aider, and say why it matters. Write your answers when your teacher says go."),
 ("c1_recap", "s-33", "Chapter one, done! First aid is immediate, temporary care. Its objectives are the three P's. Six principles guide our moves, and a good first aider is calm, observant, resourceful, gentle, and quick to call for help. Next chapter: the actual steps. Tara, let's go!"),
 ("c2_title", "s-34", "Chapter two: first aid procedures for common conditions. Five conditions, five procedures — wounds and bleeding, burns and scalds, fainting, nosebleed, and sprain. I will demonstrate each one, step by step."),
 ("c2_recall", "s-35", "But first, recall! Three fingers up. Say the three P's from memory: preserve life, prevent the condition from worsening, promote recovery. And here is our bridge scenario: your groupmate twists an ankle in PE class. That is a sprain — one of today's five conditions."),
 ("c2_bleed0", "s-39", "Procedure one: wounds and bleeding. Imagine a classmate cuts a finger on a can lid in the canteen, and the blood keeps flowing. Four steps. Watch carefully."),
 ("c2_bleed1", "s-40", "Step one: apply direct pressure on the wound with a clean cloth or gauze. Firm, steady pressure. Clean cloth — always."),
 ("c2_bleed2", "s-41", "Step two: elevate the injured part if possible — raise it above the level of the heart. Pressure plus elevation slows the bleeding down."),
 ("c2_bleed3", "s-42", "Step three: keep the pressure on. If blood soaks through, add another cloth on top. Do NOT remove the first cloth — removing it restarts the bleeding."),
 ("c2_bleed4", "s-43", "Step four: seek help. Send for the teacher, or bring the casualty to the clinic if the bleeding does not stop. Say the sequence with me: press, elevate, keep pressure, seek help."),
 ("c2_bleedq", "s-44", "Quick check: what is the correct order for bleeding first aid? Is it B — pressure, elevate, keep pressure and add cloth on top, then seek help? Yes! B is the correct sequence. Pressure always comes first."),
 ("c2_burn0", "s-45", "Procedure two: burns and scalds. A groupmate spills newly boiled water on her forearm during a cooking activity. Three steps — and the first one surprises many families."),
 ("c2_burn1", "s-46", "Step one: cool the burn under cool running water for about ten to twenty minutes. Write that down — ten to twenty minutes. Not ice water. Cool, running, patient."),
 ("c2_burn2", "s-47", "Step two: remove jewelry or tight items near the burn — if it is easy to do — before the swelling starts. A ring left on a swelling finger becomes a trap."),
 ("c2_burn3", "s-48", "Step three: cover the burn loosely with a clean cloth. Loose — never pressed tight. Then seek help for big or serious burns."),
 ("c2_burndont", "s-49", "Now the don'ts — tandaan niyo ha, remember this. No toothpaste on a burn: it traps heat and dirt. No soy sauce. No ice directly on burned skin. The only first move is cool running water."),
 ("c2_faint0", "s-51", "Procedure three: fainting. A student feels dizzy during flag ceremony — and faints on the ground. The crowd wants to shake him awake. Stop! Here is the correct way."),
 ("c2_faint1", "s-52", "Step one: lay the person flat on the back. Flat on the ground or floor — not sitting on a chair, and never carried while unconscious."),
 ("c2_faint2", "s-53", "Step two: elevate the legs, and loosen tight clothing — the collar, the belt, the tie. Raised legs and loose clothing both help the blood flow back to the brain."),
 ("c2_faint3", "s-54", "Step three: keep the person lying down until fully recovered. No food or drink while still groggy — a groggy person can choke. And if the person does not recover quickly, seek help right away."),
 ("c2_nose0", "s-57", "Procedure four: nosebleed. A classmate's nose starts bleeding during a basketball game on a hot afternoon. This is the procedure where the famous home habit is exactly backwards."),
 ("c2_nose1", "s-58", "Step one: sit the person down. Sitting — not lying down, not standing. Sitting keeps the head above the heart."),
 ("c2_nose2", "s-59", "Step two — the most important step of the day: lean FORWARD. Never back! Leaning back does not stop the blood; it sends the blood down the throat, where it can make the person vomit or choke. Forward, always forward."),
 ("c2_nose3", "s-60", "Step three: pinch the soft part of the nose — the soft part, below the bone — for about ten minutes. Breathe through the mouth. If bleeding continues beyond about twenty minutes, seek help."),
 ("c2_nosemyth", "s-61", "So remember: the myth says lean back, because the blood disappears. But disappearing is not stopping — the blood is flowing into the throat. The fact: lean forward and pinch, and the bleeding truly stops."),
 ("c2_sprain0", "s-63", "Procedure five: sprain. A player lands badly after a rebound and cannot put weight on one ankle — just like our recall scenario. Three steps."),
 ("c2_sprain1", "s-64", "Step one: rest the injured part. Stop the activity. No playing through a sprain — one more play can turn a small injury into a big one."),
 ("c2_sprain2", "s-65", "Step two: apply a cold pack on the injured part, and elevate it. Cold and elevation fight the swelling. And keep weight off that ankle."),
 ("c2_sprain3", "s-66", "Step three: seek help if the pain or swelling is severe, or the person cannot move the part. Severe means the clinic — not the court."),
 ("c2_beyond", "s-68", "Now, the limits. First aid is a bridge, and bridges end. Call an adult or a professional right away when: bleeding does not stop after pressure; a burn is large, or on the face or hands; a fainted person does not recover quickly; a nosebleed lasts beyond about twenty minutes; or pain and swelling are severe. Knowing the limit is also first aid."),
 ("c2_map", "s-69", "Let us read the whole map one last time. Bleeding: press, elevate, keep pressure, seek help. Burns: cool running water, remove tight items, cover loosely. Fainting: lay flat, legs up and loosen, wait for full recovery. Nosebleed: sit, lean forward, pinch the soft part. Sprain: rest, cold pack and elevate, help if severe. Five procedures — you have them all."),
 ("c2_practice", "s-70", "In class, you will practice in pairs with Card B — the five scenarios — while your partner checks every step against the step strip. Perform calmly, in order, and reassure your casualty. That is a real first aider at work."),
 ("c2_exit", "s-73", "Exit check for chapter two — three items. One: write the four bleeding steps in correct order. Two: a classmate's nose is bleeding — write the correct actions. Three: name one burn don't, and the correct action instead."),
 ("c2_wrap", "s-74", "And that is our week! You can now define first aid, say the three P's, name the principles, and perform five procedures. Next week, we continue — and because Bislig is a coastal city, road and water safety will use our own beaches and rivers. Stay safe, class. Kaya niyo yan — you can be someone's bridge. Bye for now!"),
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
             "--speed", "108", "--output", mp3])
    open(f"{NTX}/{sid}.txt", "w").write(text)
    return sid

print("TTS...")
with ThreadPoolExecutor(max_workers=6) as ex:
    list(ex.map(tts_one, SEGS))

def process(sid):
    """mp3 -> wav 44100 mono; trim head/tail silence; compress internal gaps to <=MAXGAP; add HEAD/TAIL."""
    raw = f"{PROC}/{sid}-raw.wav"
    run(["ffmpeg", "-y", "-v", "error", "-i", f"{AU}/{sid}.mp3", "-ar", str(SR), "-ac", "1", raw])
    w = wave.open(raw); n = w.getnframes()
    x = np.frombuffer(w.readframes(n), dtype=np.int16).astype(np.float32); w.close()
    thr = 32768 * (10 ** (-50 / 20))
    loud = np.abs(x) > thr
    idx = np.where(loud)[0]
    x = x[idx[0]:idx[-1] + 1]
    # compress internal silent runs
    out = []; i = 0; L = len(x)
    maxgap = int(MAXGAP * SR)
    while i < L:
        if abs(x[i]) <= thr:
            j = i
            while j < L and abs(x[j]) <= thr: j += 1
            run_len = j - i
            keep = min(run_len, maxgap)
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

print("processing...")
wavs = {}
with ThreadPoolExecutor(max_workers=6) as ex:
    for sid, p in zip([s[0] for s in SEGS], ex.map(process, [s[0] for s in SEGS])):
        wavs[sid] = p

# assemble full track
concat_list = f"{VID}/audio/concat.txt"
with open(concat_list, "w") as f:
    for sid, _, _ in SEGS: f.write(f"file '{wavs[sid]}'\n")
track = f"{VID}/audio/track.wav"
run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", concat_list,
     "-c:a", "pcm_s16le", track])

# plan + captions + segment map
def ts(sec):
    h = int(sec // 3600); m = int((sec % 3600) // 60); s = sec % 60
    return f"{h:02d}:{m:02d}:{s:06.3f}".replace(".", ",")

plan = []; cues = []; cuts = []
offset = 0.0
for sid, img, text in SEGS:
    d = dur(wavs[sid]); frames = int(round(d * FPS)); seg_dur = frames / FPS
    plan.append({"id": sid, "img": img, "offset": offset, "frames": frames})
    cuts.append(round(offset, 3))
    # caption cues: chunks of <=11 words, timed proportionally by chars, within [offset, offset+seg_dur-0.10]
    words = text.split()
    chunks = []
    cur = []
    for wd in words:
        cur.append(wd)
        if len(cur) >= 11:
            chunks.append(" ".join(cur)); cur = []
    if cur: chunks.append(" ".join(cur))
    total_chars = sum(len(c) for c in chunks)
    t = offset; avail = seg_dur - 0.10
    for c in chunks:
        cd = avail * (len(c) / total_chars)
        cues.append((t, t + cd, c)); t += cd
    offset += seg_dur

with open(f"{VID}/episode-build-plan.json", "w") as f:
    json.dump({"plan": plan, "total_seconds": offset}, f, indent=1)
with open(f"{VID}/captions.srt", "w") as f:
    for i, (a, b, txt) in enumerate(cues, 1):
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{txt}\n\n")
with open(f"{VID}/segment-map.txt", "w") as f:
    for c in cuts[1:]:
        f.write(f"{c}\n")
print("segments:", len(plan), "cues:", len(cues), "total:", round(offset, 2), "s")
ch1 = sum(p["frames"] for p in plan if p["id"].startswith(("hook", "c1_"))) / FPS
ch2 = sum(p["frames"] for p in plan if p["id"].startswith("c2_")) / FPS
print("chapter1:", round(ch1, 1), "s · chapter2:", round(ch2, 1), "s")
