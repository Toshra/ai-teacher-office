import subprocess
import numpy as np
SR=44100
def decode(path):
    r=subprocess.run(["ffmpeg","-v","error","-i",path,"-ar",str(SR),"-ac","1","-f","f32le","-"],capture_output=True)
    return np.frombuffer(r.stdout,dtype=np.float32)
import glob, os
for ver in ["processed","processed3","processed4"]:
    files=sorted(glob.glob(f"/home/hatch/workspace/teacher-office-trial/mapeh7-term3-week1-pe-health/video/{ver}/*.wav"))
    if ver=="processed": files=[f for f in files if "hook" not in f]
    rates=[]
    for f in files:
        x=decode(f); d=np.abs(np.diff(x.astype(np.float64)))
        med=np.median(d)+1e-9
        rates.append((d>max(0.15,25*med)).sum()/(len(x)/SR))
    print(f"{ver}: n={len(rates)} mean discontinuities/s = {np.mean(rates):.2f} (max file {np.max(rates):.2f})")
