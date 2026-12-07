import re, difflib, sys
from faster_whisper import WhisperModel
def norm(s):
    s = s.lower().replace("\u2019","'")
    return re.sub(r"[^a-z0-9' ]"," ",s).split()
def wer(ref,hyp):
    sm=difflib.SequenceMatcher(a=ref,b=hyp); e=0
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='replace': e+=max(i2-i1,j2-j1)
        elif tag=='delete': e+=i2-i1
        elif tag=='insert': e+=j2-j1
    return e/max(len(ref),1)
def cer(ref,hyp):
    rj=" ".join(ref); hj=" ".join(hyp)
    return 1-difflib.SequenceMatcher(a=rj,b=hj).ratio()
V="/home/hatch/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health/video"
hook = sys.argv[1] if len(sys.argv)>1 else f"{V}/audio4/c1_hook.wav"
cases = [
  ("BAD v3 sprain0 (degenerate)", f"{V}/audio3/c2_sprain0.mp3", f"{V}/narration3/c2_sprain0.txt"),
  ("clean v4 c1_hook (Tagalog-heavy)", hook, f"{V}/narration4/c1_hook.txt"),
  ("clean v3 c2_burn1 (English)", f"{V}/audio3/c2_burn1.mp3", f"{V}/narration3/c2_burn1.txt"),
]
for name in ["base","small"]:
    m = WhisperModel(name, device="cpu", compute_type="int8")
    print(f"===== model {name} =====", flush=True)
    for label, path, txt in cases:
        ref = norm(open(txt).read())
        bw=bc=9
        for lang in (None,"tl"):
            segs,_ = m.transcribe(path, beam_size=1, vad_filter=False, language=lang)
            hyp = norm(" ".join(s.text for s in segs))
            bw=min(bw,wer(ref,hyp)); bc=min(bc,cer(ref,hyp))
        print(f"  {label}: WER={bw:.2f} CER={bc:.2f}", flush=True)
