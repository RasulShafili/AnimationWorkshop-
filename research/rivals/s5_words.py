"""Stage 5: local whisper (small, auto language) on the first 180 s of every measured film -> words/<id>.json"""
import json,glob,os,time,wave
import numpy as np
from faster_whisper import WhisperModel
os.makedirs("words",exist_ok=True); M=WhisperModel("small",device="cpu",compute_type="int8",cpu_threads=4,local_files_only=True)
idle=0
while idle<40:
    L=[w for w in glob.glob("media/*.wav") if os.path.exists(w[:-3]+"json") and not os.path.exists("words/"+os.path.basename(w)[:-3]+"json")]
    if not L: idle+=1; time.sleep(15); continue
    idle=0
    for w in L:
        x=wave.open(w); a=np.frombuffer(x.readframes(x.getnframes()),np.int16).astype(np.float32)/32768
        g,i=M.transcribe(a,beam_size=1,vad_filter=True); T=[(round(s.start,1),round(s.end,1),s.text.strip()) for s in g]
        json.dump(dict(lang=i.language,seg=T),open("words/"+os.path.basename(w)[:-3]+"json","w"),ensure_ascii=False)
