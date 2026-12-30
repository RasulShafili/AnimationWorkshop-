"""Search for what the lead missed: copies of proven hits, length, discovery age, last-5 level, concentration, week trend"""
from base import *
from topics import *
import pickle
d=pickle.load(open(H+'ref/f.pkl','rb'));T,y,cid,F,pre,seen=d['T'],d['y'],d['cid'],d['F'],d['pre'],d['seen'];n=len(T);nc=cid.max()+1
bor=np.array([bool(BOR.search(t)) for t in T])
C=lambda m:s(boot(np.bincount(cid[m],y[m],nc),np.bincount(cid[m],minlength=nc)))
def row(l,m): print(f"  {l:44} films {m.sum():5} ch {len(set(cid[m])):4} 10k {C(m)} | pre-hit {C(m&pre)} ({(m&pre).sum()}) med {np.median([F[i]['v'] for i in np.where(m)[0]]) if m.any() else 0:.0f}")
dur=np.array([x['d']/60 for x in F]); print('LENGTH')
for lo,hi in((3.3,5),(5,7),(7,9),(9,11),(11,14),(14,20),(20,40),(40,999)): row(f'{lo}-{hi} min',(dur>=lo)&(dur<hi))
# within channel length effect
ly=np.array([np.log2(1+x['v']) for x in F]); 
a=np.zeros(nc);b=np.zeros(nc)
for c in range(nc):
    i=np.where((cid==c)&(dur<40))[0]
    if len(i)>=5: x=np.log2(dur[i]);x=x-x.mean(); a[c]=(x*(ly[i]-ly[i].mean())).sum(); b[c]=(x*x).sum()
print('  within channel: log2 views per doubling of length',boot(a,b))
# copies: token overlap with an EARLIER film on ANOTHER channel (all folders) with >=100k
S=set("what if you were was a the an of and in to your with for is it that on but at had could got".split())
def tok(t): return frozenset(w for w in re.sub(r"[^a-z0-9 ]"," ",t.lower()).split() if w not in S)
E=[(tok(x['t']),x['ts'],x['c'],x['v']) for r in load()+load('ch',0) for x in r['v']]; inv=collections.defaultdict(list)
BIG=[e for e in E if e[3]>=1e5 and len(e[0])>=2]
for j,e in enumerate(BIG):
    for w in e[0]: inv[w].append(j)
AL=collections.defaultdict(list)
for e in E:
    if len(e[0])>=2: AL[e[0]].append(e)
sim=np.zeros(n);gap=np.full(n,np.nan);same=np.zeros(n,int);mxs=np.zeros(n)
for i,x in enumerate(F):
    t=tok(x['t']); 
    if len(t)<2: sim[i]=np.nan; continue
    cnt=collections.Counter(j for w in t for j in inv[w])
    for j,k in cnt.items():
        e=BIG[j]
        if e[2]==x['c'] or e[1]>=x['ts']-86400: continue
        z=k/len(t|e[0]); g=(x['ts']-e[1])/86400
        if z>sim[i]: sim[i]=z; gap[i]=g
        elif z==sim[i]: gap[i]=min(gap[i],g)
    same[i]=len({e[2] for e in AL[t] if e[2]!=x['c'] and e[1]<x['ts']-86400})
print('COPY of an earlier 100k+ film from another channel (word overlap)',len(BIG))
for lo,hi in((0,.2),(.2,.35),(.35,.5),(.5,.75),(.75,1.01)): row(f'overlap {lo}-{hi}',(sim>=lo)&(sim<hi))
for lo,hi in((0,8),(8,22),(22,62),(62,9999)): row(f'overlap>=.5, hit was {lo}-{hi} d before',(sim>=.5)&(gap>=lo)&(gap<hi))
row('overlap>=.5 not borrowed',(sim>=.5)&~bor); row('overlap<.35 not borrowed',(sim<.35)&~bor)
print('SAME title already used by N other channels')
for lo,hi in((0,0),(1,2),(3,9),(10,999)): row(f'{lo}-{hi}',(same>=lo)&(same<=hi))
# within-channel copy effect
m=(sim>=.5).astype(float);a=np.zeros(nc);b=np.zeros(nc)
for c in range(nc):
    i=np.where(cid==c)[0]
    if len(i)>=4: x=m[i]-m[i].mean(); a[c]=(x*(ly[i]-ly[i].mean())).sum(); b[c]=(x*x).sum()
print('  within channel copy effect log2',boot(a,b))
print('CONCENTRATION')
R=[r for r in load() if r['old']<62 and not r['cap']]; tot=np.array(sorted((r['tot'] for r in R),reverse=True)); print('  top 1/5/10% of channels hold',[round(tot[:int(len(tot)*q)].sum()/tot.sum(),2) for q in(.01,.05,.1)])
print('  hits of channels with >=1 hit per film',np.mean([np.mean([x['v']>=1e4 for x in r['v']]) for r in R if r['mx']>=1e4]))
print('LEVEL of last 5 films (3+ d) no hit so far -> next film is 10k / any of next 5')
for lo,hi in((0,30),(30,100),(100,200),(200,500),(500,1500),(1500,1e4)):
    a=[];b=[];a5=[];b5=[]
    for r in R:
        v=[x['v'] for x in r['v'] if x['age']>2.5]; p=q=u=w=0
        for i in range(5,len(v)):
            if max(v[:i])>=1e4: break
            if lo<=np.median(v[i-5:i])<hi:
                p+=1;q+=v[i]>=1e4
                if i+5<=len(v): u+=1;w+=max(v[i:i+5])>=1e4
        if p:a.append(q);b.append(p);a5.append(w);b5.append(u)
    print(f'  median last5 {lo}-{hi:.0f}: next {s(boot(a,b))} n {sum(b)} ch {len(b)} | next five {s(boot(a5,b5))} n {sum(b5)}')
print('AFTER first hit: next film 10k'); a=[];b=[]
for r in R:
    v=[x['v'] for x in r['v'] if x['age']>2.5]; i=next((i for i,z in enumerate(v) if z>=1e4),None)
    if i is not None and i+1<len(v): a.append(sum(z>=1e4 for z in v[i+1:i+6]));b.append(len(v[i+1:i+6]))
print('  next 5 films',s(boot(a,b)),len(b))
