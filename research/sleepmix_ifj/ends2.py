import json,subprocess,numpy as np
from faster_whisper import WhisperModel
import sys; F=json.load(open('films.json'))[int(sys.argv[1]):int(sys.argv[2])]; m=WhisperModel('small.en',device='cpu',compute_type='int8',cpu_threads=5,local_files_only=True)
out={}
for k,p,t in F:
    D=float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',p])); s=max(0,D-42)
    x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-ss',f'{s}','-i',p,'-vn','-ac','1','-ar','16000','-f','f32le','-']),np.float32)
    segs,_=m.transcribe(x,word_timestamps=True,beam_size=1)
    W=[(round(s+w.start,2),round(s+w.end,2),w.word.strip()) for g in segs for w in g.words]; out[k]=dict(D=D,W=W)
    print(f'## {k} D={D:.1f}'); line=[]
    for a,b,w in W:
        line.append(w)
        if w[-1] in '.?!': print(f'   {st if len(line)>1 else a:.2f}-{b:.2f} {" ".join(line)}'); line=[]
        elif len(line)==1: st=a
json.dump(out,open('ends_'+sys.argv[1]+'.json','w'))
