import subprocess, json, re, difflib
import numpy as np
from faster_whisper import WhisperModel
SR=44100
V="/home/hatch/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health/video"
def decode(path, sr=SR):
    r=subprocess.run(["ffmpeg","-v","error","-i",path,"-ar",str(sr),"-ac","1","-f","f32le","-"],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
def dropouts(x, sr=SR):
    a=np.abs(x); thr=10**(-50/20); sil=a<thr
    d=np.diff(np.concatenate(([0],sil.view(np.int8),[0])))
    st=np.where(d==1)[0]; en=np.where(d==-1)[0]
    return [(s/sr,(e-s)/sr) for s,e in zip(st,en) if 0.04<=(e-s)/sr<=0.30]
def disc_count(x, sr=SR):
    d=np.abs(np.diff(x.astype(np.float64)))
    med=np.median(d)+1e-9
    return int((d>max(0.15,25*med)).sum()), round(float(np.max(d)),3)
def norm(s):
    s=s.lower().replace("\u2019","'")
    return re.sub(r"[^a-z0-9' ]"," ",s).split()
def wer(ref,hyp):
    sm=difflib.SequenceMatcher(a=ref,b=hyp); e=0
    for tag,i1,i2,j1,j2 in sm.get_opcodes():
        if tag=='replace': e+=max(i2-i1,j2-j1)
        elif tag=='delete': e+=i2-i1
        elif tag=='insert': e+=j2-j1
    return e/max(len(ref),1)

x=decode(f"{V}/mapeh7-term3-week1-first-aid-episode-v4.mp4")
plan=json.load(open(f"{V}/episode-build-plan-v4.json"))["plan"]
for _p in plan: _p["start"]=_p["offset"]; _p["end"]=_p["offset"]+_p["frames"]/30.0
print(f"v4 mp4 audio: {len(x)/SR:.2f}s peak={20*np.log10(np.abs(x).max()):.2f} dBFS clipped={int((np.abs(x)>=0.9999).sum())}")
mid=[(p['id'],round(s,2),round(d,2)) for p in plan[1:] for s,d in dropouts(x) if p['start']+0.3<s<p['end']-0.3]
print(f"mid-word dropouts (0.04-0.30s, inside segments): {len(mid)} {mid[:5]}")
# joins at plan boundaries
jc=[]
for p in plan[1:]:
    i=int(p['start']*SR)
    w=x[max(0,i-2205):i+2205].astype(np.float64)
    jc.append(float(np.max(np.abs(np.diff(w)))) if len(w)>1 else 0)
print(f"join windows: max step={max(jc):.3f} mean={np.mean(jc):.3f} (v3 processed was max 0.594 / mean 0.207)")
dc,mx=disc_count(x); print(f"whole-track discontinuities: {dc} ({dc/(len(x)/SR):.2f}/s) max step {mx} (v3: 4.02/s)")

m=WhisperModel("small",device="cpu",compute_type="int8")
picks=["c1_title","c1_pr3","c1_exit","c2_burn2","c2_sprain0","c2_wrap"]
print("\nWhisper spot-check on FINAL mp4 (small model, min of auto/tl):")
for p in plan:
    if p['id'] in picks:
        s,e=p['start'],p['end']
        seg=x[int(s*SR):int(e*SR)]
        pcm=np.clip(seg*32767,-32768,32767).astype(np.int16)
        import wave as wv
        w=wv.open("/tmp/spot.wav","wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes()); w.close()
        ref=norm(open(f"{V}/narration4/{p['id']}.txt").read())
        bw=9
        for lang in (None,"tl"):
            segs,_=m.transcribe("/tmp/spot.wav",beam_size=1,vad_filter=False,language=lang)
            hyp=norm(" ".join(t.text for t in segs))
            bw=min(bw,wer(ref,hyp))
        print(f"  {p['id']}: WER={bw:.2f}")
