from base import *
from topics import *
R=load(); A=[r for r in R if r['old']<62 and not r['cap']]
F=[];cid=[];pre=[];ci={r['id']:i for i,r in enumerate(A)}
for r in A:
    hit=False;b=0
    for x in r['v']:
        if 2.5<x['age']<33: F.append(x);cid.append(ci[r['id']]);pre.append(not hit); x['b']=b
        hit|=x['v']>=1e4; b=max(b,x['v'])
cid=np.array(cid);pre=np.array(pre);y=np.array([x['v']>=1e4 for x in F]);ly=np.array([np.log2(1+x['v']) for x in F])
seen=np.array([x['seen'] for x in F]);en=np.array([x['en'] for x in F]);T=[x['t'] for x in F];d=np.array([x['d']/60 for x in F])
print('films',len(F),'ch',len(set(cid)),'base',y.mean().round(4),'unseen',y[~seen].mean().round(4),'pre-hit',y[pre].mean().round(4),'pre-hit unseen',y[pre&~seen].mean().round(4),'hits prehit',y[pre].sum(),'nonEn',(~en).sum())
M={g:np.array([bool(p.search(t)) for t in T]) for g,p in G.items()}; bor=np.array([bool(BOR.search(t)) for t in T]); M={'BORROWED world':bor,**M}
nc=len(A)
def cb(m,y=y,B=2000): return boot(np.bincount(cid[m],y[m],nc)[cs],np.bincount(cid[m],minlength=nc)[cs],B)
cs=np.unique(cid)
# adjusted: linear prob / log2 views on topic + age, duration, film no., english, title length; +/- channel fixed effects; cluster bootstrap
age=np.array([x['age'] for x in F]);num=np.array([x['i'] for x in F])
def dum(v,e): b=np.digitize(v,e); return np.stack([b==i for i in range(1,len(e)+1)],1).astype(float)
Z=np.c_[np.ones(len(F)),dum(age,[4.5,7.5,13,20,29]),dum(d,[5,7,9,12,20,60]),dum(num,[2,4,8,15,30]),~en,seen]
nch=np.bincount(cid,minlength=nc)[cid]; w=1/np.sqrt(nch)
def resid(v,W,Z): 
    sw=np.sqrt(W); c=np.linalg.lstsq(Z*sw[:,None],v*sw,rcond=None)[0]; return v-Z@c
def adj(m,v,ok,Z=Z,B=1000):
    W=w*ok; tr=resid(m.astype(float),W,Z); yr=resid(v.astype(float),W,Z); a=np.bincount(cid,W*tr*yr,nc)[cs]; b=np.bincount(cid,W*tr*tr,nc)[cs]; return boot(a,b,B)
def fe(m,v,ok):  # channel fixed effects + film age
    ok=ok.astype(float); n=np.maximum(np.bincount(cid,ok,nc),1); dm=lambda q:q-(np.bincount(cid,ok*q,nc)/n)[cid]
    X=np.stack([dm(z) for z in Z.T[1:]],1); t=resid(dm(m.astype(float)),ok,X); u=resid(dm(v.astype(float)),ok,X)
    return boot(np.bincount(cid,ok*t*u,nc)[cs],np.bincount(cid,ok*t*t,nc)[cs],1000)
f=lambda t,k=1:f"{k*t[0]:5.1f}[{k*t[1]:5.1f},{k*t[2]:5.1f}]"
NB=~np.array([bool(BOR.search(t)) for t in T]); al=NB; FT=re.compile(r"secretly.{0,12}train|train(ed|ing) you",re.I); M["family is hero, not trainer"]=np.array([FAMH(t) and not FT.search(t) for t in T]); M["family trains you"]=np.array([bool(FT.search(t) and re.search(FAM,t,re.I)) for t in T])
print(f"{'topic':48} n  ch | raw 10k% | pre-hit unseen 10k% (n) | adj pp (all) | adj log2 views | within-channel log2 | top-channel share of hits")
res=[]
for g,m in M.items():
    m=m&NB
    if m.sum()<25: print(g,m.sum()); continue
    q=pre&~seen; h=np.bincount(cid[m],y[m]); 
    res.append((adj(m,y,al),g,m)); a=res[-1][0]
    print(f"{g[:48]:48} {m.sum():4} {len(set(cid[m])):4} | {f(cb(m),100)} | {f(cb(m&q),100)} ({(m&q).sum()}) | {f(a,100)} | {f(adj(m,ly,al))} | {f(fe(m,ly,al))} | {h.max()/max(1,h.sum()):.2f}")

