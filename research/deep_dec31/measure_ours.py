"""rivals/ID.mp4 (first 130 s) -> ID.json {words, cuts, dB} + ID_sheet.jpg (one frame every 2 s, 0-70 s). Run by tools/whisper-venv/bin/python; args: worker index, workers."""
import sys,json,glob,subprocess,re,os
import numpy as np
from faster_whisper import WhisperModel
k,n=int(sys.argv[1]),int(sys.argv[2]); D=os.path.dirname(os.path.abspath(__file__))
F=sorted(glob.glob(D+"/blind2/ours/*.mp4"))[k::n]; F=[f for f in F if not os.path.exists(f[:-4]+".json")]
m=WhisperModel("base.en",device="cpu",compute_type="int8",cpu_threads=3) if F else None
for f in F:
    a=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-nostdin','-i',f,'-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    s,_=m.transcribe(a,word_timestamps=True,beam_size=1,vad_filter=False)
    W=[[round(w.start,2),round(w.end,2),w.word.strip()] for g in s for w in g.words]
    e=subprocess.run(["ffmpeg","-nostdin","-i",f,"-vf","scale=320:-2,select='gt(scene,0.18)',showinfo","-an","-f","null","-"],capture_output=True,text=True).stderr
    C=[round(float(x),2) for x in re.findall(r"pts_time:([\d.]+)",e)]
    json.dump(dict(words=W,cuts=C),open(f[:-4]+".json","w"))
    subprocess.run(["ffmpeg","-v","error","-y","-nostdin","-i",f,"-t","70","-vf","fps=1/2,scale=300:-2,tile=7x5","-frames:v","1","-q:v","4",f[:-4]+"_sheet.jpg"])
    print(os.path.basename(f),len(W),len(C),flush=True)
