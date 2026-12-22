import subprocess as sp, os
from lines import L
for who,v in dict(N='am_fenrir',BEN='am_puck',OMAR='bm_fable').items():
    lines=[(lid,s) for _,lid,w,s in L if w==who]
    sp.run(['../../tools/kokoro/.venv/bin/python','../../tools/kokoro/say.py',v,'out/'+who+'.wav',*[s for _,s in lines]],check=True,env=dict(os.environ,SPEED='0.97'))
    for i,(lid,s) in enumerate(lines):
        sp.run(['ffmpeg','-v','error','-y','-i',f'out/{who}_{i}.wav','-ar','16000','vo16/'+lid+'.wav'],check=True)
