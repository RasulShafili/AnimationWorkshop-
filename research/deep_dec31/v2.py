"""wave again: no borrowed characters, only channels with no 10k film yet at that moment, both directions, plus size of wave"""
import io,contextlib,re,statistics as st,collections,random
with contextlib.redirect_stdout(io.StringIO()):
    import b6; import v1
from ages2 import R
random.seed(2); W=b6.W; nh=set()
for r in R:
    for x in sorted(r['v'],key=lambda x:(x['ts'],-r['v'].index(x))):
        nh.add((r['id'],x['t'])); 
        if (x['v'] or 0)>=1e4: break
F=[x for x in v1.F if not W.search(x['t']) and not re.search('hours|sleep',x['t'],re.I)]; G=[x for x in F if (x['c'],x['t']) in nh]
near=lambda x:v1.has(x,-3.5,3.5); mid=lambda x:v1.has(x,3.5,25) and not near(x); no=lambda x:not x['g']
C=collections.defaultdict(list); [C[x['c']].append(x) for x in G]; ids=list(C)
def rate(f,s): 
    q=[y for c in s for y in C[c] if f(y)]; return st.mean(y['v']>=1e4 for y in q) if q else 0
for n,f in (("hot now (+-3 days)",near),("topic older than 3 days",mid),("no big film",no)):
    b=sorted(rate(f,[random.choice(ids) for _ in ids]) for _ in range(200)); q=[x for x in G if f(x)]; print(f"{n:26} no-hit-yet channels: films {len(q)} >=10k {100*rate(f,ids):.1f}% [{100*b[5]:.1f}-{100*b[194]:.1f}] median {st.median(x['v'] for x in q):.0f}   | all: {100*st.mean(x['v']>=1e4 for x in F if f(x)):.1f}%")
CR=b6.CR
for n,f in (("hot, no romance",lambda x:near(x) and not CR.search(x['t'])),("not hot, no romance",lambda x:not near(x) and not CR.search(x['t'])),("hot + romance",lambda x:near(x) and CR.search(x['t'])),("romance, not hot",lambda x:not near(x) and CR.search(x['t']))):
    q=[x for x in G if f(x)]; print(f"{n:22} n {len(q):5} >=10k {100*st.mean(x['v']>=1e4 for x in q):.1f}% median {st.median(x['v'] for x in q):.0f}")
import math
D=collections.defaultdict(lambda:([],[])); [D[x['c']][0 if near(x) else 1].append(math.log2(1+x['v'])) for x in G]; L=[st.mean(a)-st.mean(b) for a,b in D.values() if a and b]; print(f"inside channel hot vs not x{2**st.mean(L):.2f} se {st.stdev(L)/len(L)**.5:.2f} n {len(L)}")
