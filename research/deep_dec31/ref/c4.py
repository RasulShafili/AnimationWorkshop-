from base import *
from scipy.stats import spearmanr
R=load(); 
for l,S in(('daily dates: oldest 4-13 d',[r for r in R if 3.5<r['old']<13.9 and r['k']>=4]),('lead: <=35 d, 8+ films',[r for r in R if r['old']<=35 and r['k']>=8])):
    print(l,len(S)); 
    rate=np.array([r['k']/(r['old']+1) for r in S]); hit=np.array([r['mx']>=1e4 for r in S]); print('  rate median hit/no',np.median(rate[hit]).round(2),np.median(rate[~hit]).round(2),'spearman rate~log best',spearmanr(rate,[r['mx'] for r in S]))
    for lo,hi in((0,.5),(.5,.9),(.9,1.3),(1.3,2),(2,99)):
        m=(rate>=lo)&(rate<hi); Q=[r for r,z in zip(S,m) if z]
        if len(Q)>4: print(f'  {lo}-{hi}/day n {len(Q)} channel 10k {s(boot([r["mx"]>=1e4 for r in Q],[1]*len(Q)))} per film {s(boot([sum(x["v"]>=1e4 for x in r["v"]) for r in Q],[r["k"] for r in Q]))} median film {np.median([x["v"] for r in Q for x in r["v"]]):.0f}')
# rate BEFORE the first hit (hit can change the rate): first 5 days only -> hit later than day 5
S=[r for r in R if 7.5<r['old']<13.9]; X=[];Y=[]
for r in S:
    o=r['old']; e=[x for x in r['v'] if o-x['age']<5]; q=[x for x in r['v'] if o-x['age']>=5 and x['age']>=2]
    if any(x['v']>=1e4 for x in e) or not q: continue
    X.append(len(e)); Y.append(any(x['v']>=1e4 for x in q))
X=np.array(X);Y=np.array(Y); print('no hit in first 5 days',len(X)); [print(f'  {lo}-{hi} films in first 5 d: later hit',s(boot(Y[(X>=lo)&(X<=hi)],np.ones(((X>=lo)&(X<=hi)).sum()))),((X>=lo)&(X<=hi)).sum()) for lo,hi in((1,2),(3,4),(5,6),(7,99))]
