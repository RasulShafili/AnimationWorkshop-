"""film-level blind set: first 125 s as 24 frames; hits, misses, ours; same size, no titles"""
import json,os,glob,random,subprocess
from concurrent.futures import ThreadPoolExecutor
random.seed(31); H=os.path.expanduser('~/blindlab/films/'); os.makedirs(H,exist_ok=True)
P=[(h,m) for h,m in json.load(open('twins.json')) if all(os.path.exists(f"tw/{x['id']}.mp4") for x in (h,m))]
S=[('hit',f"tw/{h['id']}.mp4",h['t']) for h,_ in P]+[('miss',f"tw/{m['id']}.mp4",m['t']) for _,m in P]+[('ours',f,os.path.basename(f)[:-4]) for f in sorted(glob.glob('blind2/ours/*.mp4'))]
random.shuffle(S); K={}
def go(z):
    i,(k,f,t)=z; q=f"V{i:02}"; K[q]=dict(kind=k,f=f,t=t); subprocess.run(['ffmpeg','-nostdin','-y','-v','error','-threads','1','-ss','2','-t','122','-i',f,'-vf','fps=24/120,scale=320:180:force_original_aspect_ratio=increase,crop=320:180,tile=6x4','-frames:v','1','-q:v','4',H+q+'.jpg'])
with ThreadPoolExecutor(4) as p: list(p.map(go,enumerate(S,1)))
json.dump(K,open('lead_only/films_key.json','w')); print(len(K),len(os.listdir(H)))
