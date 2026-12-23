"""Same as s5_words.py (crashes: PyAV version), but audio is read with the wave module. Skips finished files, writes atomically."""
import json,glob,os,time,wave,sys
import numpy as np
from faster_whisper import WhisperModel
os.makedirs("words",exist_ok=True); M=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=3,num_workers=1,local_files_only=True)
k,n=int(sys.argv[1]),int(sys.argv[2]); idle=0
while idle<60:
    L=[w for w in sorted(glob.glob("media/*.wav")) if sum(map(ord,w))%n==k and os.path.exists(w[:-3]+"json") and not os.path.exists("words/"+os.path.basename(w)[:-3]+"json")]
    if not L: idle+=1; time.sleep(15); continue
    idle=0
    for w in L:
        i=os.path.basename(w)[:-4]
        try:
            with wave.open(w) as f: x=np.frombuffer(f.readframes(f.getnframes()),np.int16).astype(np.float32)/32768
            g,info=M.transcribe(x,beam_size=1,vad_filter=True); T=[(round(s.start,1),round(s.end,1),s.text.strip()) for s in g]
        except Exception as e: print(i,repr(e),flush=True); T=None
        if T is None: continue
        json.dump(dict(lang=info.language,seg=T),open(f"words/{i}.tmp","w"),ensure_ascii=False); os.rename(f"words/{i}.tmp",f"words/{i}.json"); print(i,info.language,len(T),flush=True)
