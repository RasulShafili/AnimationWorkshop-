import re,statistics as st
from collections import defaultdict
exec(open('mystery.py').read().split("G={")[0])
STOP=set("what if you your were was the a an and but in of to for had have with who that is it on at every never ever so idea no i my me s".split())
def tk(t): return frozenset(re.sub(r"s$","",w) for w in re.findall(r"[a-z0-9]+",t.lower()) if w not in STOP)
for f in F: f['k']=tk(f['t'])
ix=defaultdict(list)
for i,f in enumerate(F):
    for w in f['k']: ix[w].append(i)
hits=[f for f in F if f['v']>=300000 and len(f['k'])>=3 and f['ts']>1798588800-60*86400]
best={}
for h in hits:
    c=defaultdict(int)
    for w in h['k']:
        if len(ix[w])<4000:
            for i in ix[w]: c[i]+=1
    for i,n in c.items():
        f=F[i]
        if f['ch']==h['ch'] or f['m']>=20000: continue
        j=len(f['k']&h['k'])/len(f['k']|h['k']); lag=(f['ts']-h['ts'])/86400
        if lag<0 or lag>30 or j<.34: continue
        if i not in best or j>best[i][0]: best[i]=(j,lag,h)
print('hits',len(hits),'followers on small channels',len(best))
def show(n,s):
    rel=[F[i]['v']/F[i]['m'] for i in s if F[i]['m']>=50]
    if len(s)<5: print(n,len(s),'too few');return
    print(f"{n:44} n={len(s):4}  over 10k {100*sum(F[i]['v']>=10000 for i in s)/len(s):5.1f}%  under 1000 {100*sum(F[i]['v']<1000 for i in s)/len(s):4.0f}%  median vs own level x{st.median(rel):.2f}")
for a,b,n in ((.75,1.01,'same title (copy)'),(.5,.75,'same idea, changed title'),(.34,.5,'same topic, own version')):
    for lo,hi in ((0,3),(3.01,10),(10.01,30)): show(f"{n}, {lo:.0f}-{hi} days later",[i for i,x in best.items() if a<=x[0]<b and lo<=x[1]<=hi])
story=[i for i,f in enumerate(F) if f['m']<20000 and f['ts']>1798588800-60*86400]
show('all small-channel films, last 60 days',story)
print('\nbest copies:')
for i,x in sorted(best.items(),key=lambda z:-F[z[0]]['v'])[:12]: print(f"{F[i]['v']:>8} (usual {int(F[i]['m'])}) j={x[0]:.2f} {x[1]:.0f}d | {F[i]['t'][:70]} <- {x[2]['t'][:60]} {x[2]['v']}")
