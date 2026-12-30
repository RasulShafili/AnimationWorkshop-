import json,os,re,subprocess,statistics as st,glob
from concurrent.futures import ThreadPoolExecutor
P=[(h,m) for h,m in json.load(open('twins.json')) if all(os.path.exists(f"tw/{x['id']}.mp4") for x in (h,m))]
def cuts(f,t=125):
    e=subprocess.run(['ffmpeg','-hide_banner','-nostats','-threads','1','-t',str(t),'-i',f,'-an','-vf',"fps=8,scale=160:-2,select='gt(scene,0.25)',showinfo",'-f','null','-'],capture_output=True,text=True).stderr
    return e.count('pts_time')/t*60
F=[f"tw/{x['id']}.mp4" for p in P for x in p]+glob.glob('blind2/ours/*.mp4')
with ThreadPoolExecutor(3) as p: C=dict(zip(F,p.map(cuts,F)))
a=[C[f"tw/{h['id']}.mp4"] for h,m in P]; b=[C[f"tw/{m['id']}.mp4"] for h,m in P]; o=[v for k,v in C.items() if 'ours' in k]
print("pairs",len(P),"cuts/min hit %.1f miss %.1f, hit faster in %d; ours %.1f"%(st.median(a),st.median(b),sum(x>y for x,y in zip(a,b)),st.median(o)))
for (h,m),x,y in zip(P,a,b): print(f"  {x:5.1f} vs {y:5.1f} | {h['v']} vs {m['v']} | {h['d']//60} vs {m['d']//60} min | {h['t'][:60]}")
