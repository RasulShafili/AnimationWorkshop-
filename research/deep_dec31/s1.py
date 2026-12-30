"""do channels that broke out use Shorts? sample 70 hits, 110 nones: number of Shorts"""
import subprocess,json,random
from concurrent.futures import ThreadPoolExecutor
from ages2 import R
random.seed(2); Y=[r for r in R if r['age']<=35 and r['k']>=8]; H=[r for r in Y if r['mx']>=1e5]; N=[r for r in Y if r['mx']<1e4]
S=[(1,r) for r in random.sample(H,min(70,len(H)))]+[(0,r) for r in random.sample(N,100)]
def go(a):
    k,r=a; p=subprocess.run(["yt-dlp","--flat-playlist","--playlist-end","60","-J",f"https://www.youtube.com/channel/{r['id']}/shorts"],capture_output=True,text=True,timeout=60)
    if "does not have a shorts" in p.stderr: return k,0,0
    try: e=json.loads(p.stdout)["entries"]; return k,len(e),max([x.get('view_count') or 0 for x in e] or [0])
    except Exception: return k,None,0
with ThreadPoolExecutor(6) as p: O=[o for o in p.map(go,S) if o[1] is not None]
for k in (1,0):
    L=[o for o in O if o[0]==k]; print("HIT" if k else "NONE",len(L),"with Shorts %.0f%%"%(100*sum(o[1]>0 for o in L)/len(L)),"5+ Shorts %.0f%%"%(100*sum(o[1]>=5 for o in L)/len(L)))
