from base import *
R=load(); Y=[r for r in R if r['old']<=35 and r['k']>=8]
def first(v,th=1e4): return next((x['i'] for x in v if x['v']>=th),None)
I=[first(r['v']) for r in Y if first(r['v'])]; print('lead group',len(Y),'with hit',len(I),'first hit quantiles',np.percentile(I,[10,25,50,75,90]))
print('median films per channel',np.median([r['k'] for r in Y]),'with hit',np.median([r['k'] for r in Y if first(r['v'])]))
# hazard by channel bootstrap
def haz(Rs,lo,hi,cond=lambda v:True,ma=2.5):
    a=[];b=[]
    for r in Rs:
        n=h=0;pre=[]
        for x in r['v']:
            if lo<=x['i']<=hi and x['age']>=ma and cond(pre): n+=1;h+=x['v']>=1e4
            if x['v']>=1e4: break
            pre.append(x['v'])
        if n:a.append(h);b.append(n)
    return boot(a,b),sum(b),len(b),sum(a)
A=[r for r in R if r['old']<62 and not r['cap']]
print('HAZARD next film first >=10k (no hit so far), films 3+ d old')
for lo,hi in((1,1),(2,2),(3,5),(6,10),(11,20),(21,40),(41,200)): t,n,c,h=haz(A,lo,hi); print(f'  film {lo}-{hi}: {s(t)} films {n} ch {c} hits {h}')
print('same, split on best film so far')
for l,f in(('<300',lambda p:max(p)<300),('300-1k',lambda p:300<=max(p)<1e3),('1k-10k',lambda p:max(p)>=1e3)):
    for lo,hi in((4,10),(11,20),(21,200)): t,n,c,h=haz(A,lo,hi,f); print(f'  best {l:7} film {lo}-{hi}: {s(t)} films {n} ch {c} hits {h}')
print('future of channels with no 10k in first 21: ',end='')
for l,q in(('all',lambda m:m<1e4),('best 1k-10k',lambda m:1e3<=m<1e4),('best <1k',lambda m:m<1e3)):
    B=[r for r in A if r['k']>=26 and q(max(x['v'] for x in r['v'][:21]))]; print(l,sum(any(x['v']>=1e4 for x in r['v'][21:]) for r in B),'of',len(B),'(later films median',np.median([r['k']-21 for r in B]) if B else 0,')',end='; ')
# exchangeability: fixed channel quality => hit positions uniform inside channel
def perm(S,l,B=2000):
    V=[np.array([x['v']>=1e4 for x in r['v'] if x['age']>=2.5]) for r in S]; V=[v for v in V if len(v)>=8 and 0<v.sum()<len(v)]
    ob=np.mean([(np.argmax(v)+.5)/len(v) for v in V]); om=np.median([np.argmax(v)+1 for v in V]); N=[];M=[]
    for _ in range(B):
        a=[np.argmax(rng.permutation(v)) for v in V]; N.append(np.mean([(z+.5)/len(v) for z,v in zip(a,V)])); M.append(np.median(a)+1)
    print(f'\n{l}: ch {len(V)} rel.pos first hit {ob:.3f} vs shuffled {np.mean(N):.3f} [{np.percentile(N,2.5):.3f}-{np.percentile(N,97.5):.3f}] p(earlier) {np.mean(np.array(N)<=ob):.4f} p(later) {np.mean(np.array(N)>=ob):.4f}; median number {om} vs shuffled {np.mean(M):.1f}',end='')
perm(A,'all hits'); perm([r for r in A if sum(x['v']>=1e4 for x in r['v'])==1],'exactly one hit')
perm([r for r in A if 13<r['old']<31 ],'old enough')
# pure selection model: beta-binomial fitted by ML on pre-hit sequences
from scipy.optimize import minimize
from scipy.special import betaln
S=[]
for r in A:
    v=[x['v']>=1e4 for x in r['v'] if x['age']>=2.5]
    if v: n=(v.index(True)+1 if any(v) else len(v)); S.append((n,any(v)))
S=np.array(S);n=S[:,0];h=S[:,1]
def nll(p): a,b=np.exp(p); return -np.sum(betaln(a+h,b+n-h)-betaln(a,b))
o=minimize(nll,[-1,1],method='Nelder-Mead');a,b=np.exp(o.x);print(f'\nselection-only model beta({a:.2f},{b:.2f}) predicted hazard:',{i:round(100*a/(a+b+i-1),1) for i in(1,2,4,8,15,30,60)})
print('observed at i:',{(lo,hi):round(100*haz(A,lo,hi)[0][0],1) for lo,hi in((1,1),(2,2),(3,5),(6,10),(11,20),(21,40),(41,200))})
# early test traffic: films of never-hit channels by number, same age class
print('never-hit channels 15+ films: median views by number')
Z=[r for r in A if r['mx']<1e4 and r['k']>=15]
for lo,hi in((1,1),(2,3),(4,6),(7,10),(11,15),(16,25),(26,60)): L=[x['v'] for r in Z for x in r['v'] if lo<=x['i']<=hi and 6<x['age']<31]; print(f'  {lo}-{hi}: {np.median(L):.0f} (n {len(L)})',end='')
D=[np.mean(np.log2(1+np.array([x['v'] for x in r['v'][5:15]])))-np.mean(np.log2(1+np.array([x['v'] for x in r['v'][:5]]))) for r in Z]; b=[np.mean(rng.choice(D,len(D))) for _ in range(1000)]; print(f'\n within channel films 6-15 minus 1-5, log2: {np.mean(D):.2f} [{np.percentile(b,2.5):.2f},{np.percentile(b,97.5):.2f}] n {len(D)}')
# deleted films check impossible; momentum
print('first 3 films best -> later (film 4+) 10k, channels k>=8:')
for lo,hi in((0,30),(30,100),(100,300),(300,1000),(1000,1e4),(1e4,1e12)):
    B=[r for r in A if r['k']>=8 and lo<=max(x['v'] for x in r['v'][:3])<hi]; print(f'  {lo}-{hi:.0f}:',s(boot([any(x['v']>=1e4 for x in r['v'][3:]) for r in B],[1]*len(B))),len(B))
