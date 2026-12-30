"""data-driven: which words/bigrams go with real hits on small channels (channel-weighted), final 1,542-channel sample"""
import re,json,statistics as st,collections,math
from ages2 import R,now
F=[(r['id'],x) for r in R if r['age']<=62 for x in r['v'] if 3<=(now-x['ts'])/86400<=33 and x['t'].isascii()]
med={}
for r in R:
    v=[x['v'] for x in r['v']]; med[r['id']]=st.median(v)
S=set("what if you were was a the an of and in to your with for is it that on but at had could".split())
D=collections.defaultdict(lambda:collections.defaultdict(list))
for c,x in F:
    w=re.sub(r"[^a-z0-9' ]"," ",x['t'].lower()).split(); g={a for a in w if a not in S and len(a)>2}|{a+' '+b for a,b in zip(w,w[1:]) if not(a in S and b in S)}
    for t in g: D[t][c].append(x['v'])
base=st.mean(st.mean(v>=1e4 for v in z) for z in [[x['v'] for x in r['v'] if 3<=(now-x['ts'])/86400<=33] for r in R] if z); print("channel-mean base >=10k: %.1f%%"%(100*base))
O=[]
for t,c in D.items():
    if len(c)>=16:
        h=st.mean(st.mean(v>=1e4 for v in z) for z in c.values()); n=len(c); z=(h-base)/math.sqrt(base*(1-base)/n); O.append((z,h,n,sum(map(len,c.values())),t))
O.sort(reverse=True); p=lambda o:f"{o[4]} {100*o[1]:.0f}% ({o[2]}ch)"
print("\nBEST:", " | ".join(p(o) for o in O[:70])); print("\nWORST:"," | ".join(p(o) for o in O[::-1][:60]))
