"""our early level vs the same table; and is the 'before the first hit' level only later lift? use fresh first hits"""
import json,statistics as st
from ages2 import R,now
o=json.load(open('ch/UC_xu2znsq6bMu4XTtijAuuw.json'))['v']; o=sorted(o,key=lambda x:x['ts']); print("ours: films",len(o),"median films 1-6:",st.median(x['v'] for x in o[:6]),"all:",st.median(x['v'] for x in o),[x['v'] for x in o])
A=[];B=[]
for r in R:
    if r['age']>62: continue
    v=sorted(r['v'],key=lambda x:(x['ts'],-r['v'].index(x))); i=next((j for j,x in enumerate(v) if x['v']>=1e4),None)
    if i is not None and i>=4:
        d=(now-v[i]['ts'])/86400; (A if d<=6 else B).append((st.median(x['v'] for x in v[:i]),i))
N=[st.median(x['v'] for x in r['v'][-8:]) for r in R if r['age']<=62 and len(r['v'])>=8 and max(x['v'] for x in r['v'])<1e4]
for n,L in (("first hit is 0-6 days old (little time to lift old films)",A),("first hit is older",B)): print(n,"n",len(L),"median views of earlier films",st.median(x[0] for x in L) if L else None)
print("channels without a hit, n",len(N),"median",st.median(N))
