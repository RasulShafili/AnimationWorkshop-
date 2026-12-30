"""CHANNEL traits of hit channels vs none, using only films BEFORE the first 10k film (no look-back from the hit in the inputs)"""
import re,statistics as st,random
from ages2 import R,now
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import b6
random.seed(3); H=[];N=[]
for r in R:
    if r['age']>62: continue
    v=sorted(r['v'],key=lambda x:(x['ts'],-r['v'].index(x))); i=next((j for j,x in enumerate(v) if x['v']>=1e4),None)
    if st.mean(bool(b6.W.search(x['t'])) for x in v)>.3: continue
    if i is not None: H.append(v[:max(i,1)])          # films up to the first hit (or the hit itself when film 1)
    elif len(v)>=6: N.append(v[:6])
f={"minutes (median)":lambda v:st.median(x['d'] for x in v)/60,"share 11+ min":lambda v:st.mean(x['d']>=660 for x in v),"share under 7 min":lambda v:st.mean(x['d']<420 for x in v),"length spread (sd min)":lambda v:st.pstdev(x['d'] for x in v)/60,"title words":lambda v:st.median(len(x['t'].split()) for x in v),"title in CAPS words":lambda v:st.mean(bool(re.search(r'\b[A-Z]{4,}\b',x['t'])) for x in v),"titles not 'what if'":lambda v:st.mean(not re.search('what if',x['t'],re.I) for x in v),"romance":lambda v:st.mean(bool(b6.CR.search(x['t'])) for x in v)}
print("channels hit",len(H),"none",len(N))
for n,g in f.items(): a=[g(v) for v in H];b=[g(v) for v in N]; w=st.mean((random.choice(a)>random.choice(b)) for _ in range(6000)); print(f"{n:26} hit {st.mean(a):6.2f}  none {st.mean(b):6.2f}")
for lo,hi in ((0,5),(5,7),(7,9),(9,11),(11,13),(13,16),(16,22),(22,60)):
    a=sum(lo<=f['minutes (median)'](v)<hi for v in H); b=sum(lo<=f['minutes (median)'](v)<hi for v in N); print(f"  channel median {lo}-{hi} min: {a+b:4} channels, got a 10k film {100*a/max(1,a+b):.0f}%")
