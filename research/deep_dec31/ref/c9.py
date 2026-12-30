"""Claim 2 re-check: channels found through a search film; drop those films; 8+ film channels only"""
from base import *
R=[r for r in load() if r['old']<62 and not r['cap'] and r['k']>=8]
def haz(lo,hi,drop):
    a=[];b=[]
    for r in R:
        n=h=0
        for x in r['v']:
            if lo<=x['i']<=hi and x['age']>2.5 and not(drop and x['seen']): n+=1;h+=x['v']>=1e4
            if x['v']>=1e4: break
        if n:a.append(h);b.append(n)
    return s(boot(a,b))+f' n {sum(b)}'
for d in(0,1): print('8+ film channels, drop found films' if d else '8+ film channels',{f'{lo}-{hi}':haz(lo,hi,d) for lo,hi in((1,1),(2,2),(3,5),(6,10),(11,20),(21,200))})
for l,f in(('all',lambda x:True),('drop found films',lambda x:not x['seen']),('drop found, film age 14-60',lambda x:not x['seen'] and x['age']>13)):
    V=[np.array([x['v']>=1e4 for x in r['v'] if x['age']>2.5 and f(x)]) for r in R]; V=[v for v in V if len(v)>=6 and 0<v.sum()<len(v)]
    ob=np.mean([np.argmax(v)==0 for v in V]); o2=np.mean([(np.argmax(v)+.5)/len(v) for v in V]); N=np.array([[(lambda z:(z==0,(z+.5)/len(v)))(np.argmax(rng.permutation(v))) for v in V] for _ in range(1000)]).mean(1)
    print(l,'ch',len(V),f'first film is a hit {ob:.2f} vs shuffled {N[:,0].mean():.2f} [{np.percentile(N[:,0],2.5):.2f}-{np.percentile(N[:,0],97.5):.2f}]; rel pos {o2:.3f} vs {N[:,1].mean():.3f} [{np.percentile(N[:,1],2.5):.3f}-{np.percentile(N[:,1],97.5):.3f}]')
