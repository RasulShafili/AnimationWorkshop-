"""Length: is it real? + our own level + claim-3 differences (topic minus rest, pre-hit) + halo check"""
from base import *
from topics import *
R=[r for r in load() if r['old']<62 and not r['cap']]
print('WITHIN-CHANNEL length effect (log2 views per doubling), controls: film age + film number')
def L(sel,l,hitcut=None):
    A=[];B=[]
    for r in R:
        v=[x for x in r['v'] if 2.5<x['age']<33 and sel(x)]
        if hitcut and any(x['v']>=1e4 for x in r['v']): continue
        if len(v)<6: continue
        x=np.log2([q['d'] for q in v]); y=np.log2([1+q['v'] for q in v]); X=np.c_[np.ones(len(v)),[q['i'] for q in v],np.log([q['age'] for q in v])]
        x=x-X@np.linalg.lstsq(X,x,rcond=None)[0]; y=y-X@np.linalg.lstsq(X,y,rcond=None)[0]; A.append((x*y).sum());B.append((x*x).sum())
    t=boot(A,B); print(f'  {l:44} {t[0]:.2f} [{t[1]:.2f},{t[2]:.2f}] ch {len(A)}')
L(lambda x:x['d']<2400,'all <40 min'); L(lambda x:x['d']<1200,'<20 min'); L(lambda x:300<x['d']<1200 and not re.search('sleep|hour|compil',x['t'],I),'5-20 min no compilations'); L(lambda x:300<x['d']<1200,'5-20 min, channels without a hit',True); L(lambda x:540<x['d']<1500,'9-25 min')
print('BETWEEN channels: median length vs hit, 8+ films')
for lo,hi in((3,7),(7,9),(9,11),(11,14),(14,20),(20,40)):
    B=[r for r in R if r['k']>=8 and lo<=np.median([x['d'] for x in r['v']])/60<hi]; print(f'  {lo}-{hi} min ch {len(B)} 10k',s(boot([r["mx"]>=1e4 for r in B],[1]*len(B))))
u=[r for r in load('ch',0) if r['id']=='UC_xu2znsq6bMu4XTtijAuuw'][0]; v=[x['v'] for x in u['v'] if x['age']>2.5]; print('US 3+d films',len(v),'last5',v[-5:],'median',np.median(v[-5:]),'median min',np.median([x['d'] for x in u['v']])/60)
near=[]
for lo,hi in((100,400),(150,800)):
  a=[];b=[];n5=0;h5=[]
  for r in R:
    v=[x['v'] for x in r['v'] if x['age']>2.5]; p=q=0
    for i in range(10,len(v)):
        if max(v[:i])>=1e4: break
        if lo<=np.median(v[i-5:i])<hi and max(v[:i])>=1000: p+=1;q+=v[i]>=1e4
    if p:a.append(q);b.append(p)
  print(f'  like us (11+ films, best 1-10k, last5 median {lo}-{hi}): next film 10k',s(boot(a,b)),'films',sum(b),'ch',len(b),'hits',sum(a))
print('HALO: channels with first hit at film 11+: median views of films 1-5 before the hit vs 6-10 before')
P=[]
for r in R:
    v=[x['v'] for x in r['v']]; i=next((i for i,z in enumerate(v) if z>=1e4),None)
    if i and i>=10: P.append((np.median(v[i-5:i]),np.median(v[i-10:i-5])))
P=np.array(P);print('  n',len(P),np.median(P,0),'share recent higher',np.mean(P[:,0]>P[:,1]))
N=[(np.median(v[-5:]),np.median(v[-10:-5])) for v in ([x['v'] for x in r['v'] if x['age']>2.5] for r in R) if len(v)>=11 and max(v)<1e4]; N=np.array(N); print('  no-hit channels last 5 vs 5 before: n',len(N),np.median(N,0),'share higher',np.mean(N[:,0]>N[:,1]))
print('CLAIM 3, pre-hit films: ratio topic / rest (channel bootstrap)')
F=[];
for j,r in enumerate(R):
    for x in r['v']:
        if 2.5<x['age']<33: F.append((j,x['t'],x['v']>=1e4,bool(BOR.search(x['t'])),x['en']))
        if x['v']>=1e4: break
c=np.array([f[0] for f in F]);y=np.array([f[2] for f in F]);nb=~np.array([f[3] for f in F]);n=len(R);W=rng.multinomial(n,np.ones(n)/n,size=2000)
tr=re.compile(r"secretly.{0,12}train|train(ed|ing) you",I)
D={g:(lambda t,p=G[g]:p.search(t)) for g in G}; D['family is hero, not trainer']=lambda t:FAMH(t) and not tr.search(t)
for only,l in((np.ones(len(F),bool),'all'),(nb,'no borrowed')):
    print(' ',l)
    for g in('infinite IQ / genius','secret trainer / trained you','every time / every day grows','strong / training / weights / gravity','family is hero, not trainer','crush / popular girl / romance','school / teacher / class','BOR'):
        m=~nb if g=='BOR' else np.array([bool(D[g](f[1])) for f in F]); a=m&only;b=~m&only
        if a.sum()==0: continue
        z=lambda k:(W@np.bincount(c[k],y[k],n))/np.maximum(W@np.bincount(c[k],minlength=n),1); q=np.percentile(z(a)/z(b),[2.5,97.5]); print(f'   {g:40} {100*y[a].mean():.1f}% vs {100*y[b].mean():.1f}%  ratio {y[a].mean()/y[b].mean():.2f} [{q[0]:.2f}-{q[1]:.2f}] n {a.sum()} hits {y[a].sum()}')
