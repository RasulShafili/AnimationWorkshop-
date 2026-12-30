"""python3 joins.py <film>... : sound level round every join (dB, 0.1 s steps, -0.8..+0.8 s), biggest sample jump at the join and the words there"""
import json,subprocess,sys;import numpy as np;from pathlib import Path
R=Path(__file__).resolve().parents[3]/"longform25"
for f in sys.argv[1:]:
    D=R/f;x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-i",str(D/"out/recut/audio.wav"),"-f","f32le","-ac","1","-ar","48000","-"],capture_output=True,check=True).stdout,"<f4")
    W=[l.split(" ",1) for l in (D/"out/recut/words.txt").read_text().splitlines()];at=0
    for a,b in json.loads((D/"recut.json").read_text())["blocks"][:-1]:
        at+=b-a;t=at/30;c=int(t*48000)
        L=[int(20*np.log10(np.sqrt(np.mean(x[c+k*4800:c+k*4800+4800]**2))+1e-6)) for k in range(-8,8)]
        near=" ".join(w for s,w in W if t-1.5<float(s)<t+1.5)
        print(f"{f} {t:7.2f}s {L[:8]} | {L[8:]} jump {np.abs(np.diff(x[c-480:c+480])).max():.3f}  «{near}»")
