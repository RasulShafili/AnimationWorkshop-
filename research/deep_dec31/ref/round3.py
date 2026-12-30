import os
os.environ['OPENBLAS_NUM_THREADS']='1'
import numpy as np, json, glob, re, collections as co, statistics as st
from scipy import sparse
from pathlib import Path
os.chdir(Path(__file__).resolve().parents[1])
rng=np.random.default_rng(314)
own='UC_xu2znsq6bMu4XTtijAuuw'
stop=set('what if you were was a the an of and in to your with for is it that on but at had could yourself did everyone every became become got have only'.split())
exclude=re.compile(r'\bscp|naruto|pok|gojo|saitama|sharingan|titan|goku|dragon ball|jujutsu|one piece|minecraft|roblox|marvel|batman|spider|sukuna|mahito|rock lee|backrooms|squid game|godzilla|superman|slayer|luffy|urban legend|teke|onna|kunekune|siren ?head|huggy|hogwarts|potter|leveling|medusa|reaper|kitsune|fox|manto|hanako|mrbeast|gta|hours|sleep')
disc={(r['id'],v[0].lower()) for r in json.load(open('disc.json')) for v in r['vid']}
data={}
for folder in ['chn','ch']:
 for file in sorted(glob.glob(folder+'/*.json')):
  r=json.load(open(file)); c=r['id']
  rows=[x for x in r.get('v',[]) if x.get('ts') and (x.get('d') or 0)>=200 and x.get('v')!=None]
  if not rows:continue
  if folder=='chn' and sum(bool(re.search(r'\bwhat if\b|\bif you\b',x['t'],re.I)) for x in rows)*2<len(rows):continue
  small=folder=='chn' and min(x['ts'] for x in rows)>=1798661990-62*86400
  prior=0
  for j,x in enumerate(sorted(rows[::-1],key=lambda x:x['ts'])):
   a=round((1798675200-x['ts'])/86400); t=x['t'].lower()
   k={w[:6] for w in re.findall('[a-z0-9]{3,}',re.split('[|#]',t)[0]) if w not in stop}
   if a<=30 and x['d']>=240:
    data.setdefault(x['id'],(c,a,t,k,x['v'],x['d'],j,small and 5<=a<=24 and len(k)>=2 and not exclude.search(t),prior))
   prior=max(prior,x['v'])
C,A,T,K,V,D,J,E,P=map(np.array,zip(*data.values()))
N=len(C); I=np.where(E|(C==own))[0]; G=E[I]&(P[I]<10000)
_,c=np.unique(C[I],return_inverse=True); n=c.max()+1
a=A[I]; y=np.log1p(V[I]); h=(V[I]>=10000)*100.
B=V>=200000; R=np.zeros(N,bool); H=R.copy()
groups=co.defaultdict(list)
for i,ch in enumerate(C):groups[ch].append(i)
for ids in groups.values():
 for i in ids:
  for mask,vals in [(R,[V[j] for j in ids if j!=i and A[j]>=4]),(H,[V[j] for j in ids if A[j]>A[i] and A[j]<28])]:
   mask[i]=len(vals)>=3 and st.median(vals)>=100000
def sims(drop=set()):
 df=co.Counter(w for k in K for w in k-drop); ix=dict(zip(df,range(len(df))))
 u,v=zip(*[(i,ix[w]) for i,k in enumerate(K) for w in k-drop])
 X=sparse.csr_matrix((np.ones(len(u)),(u,v)),shape=(N,len(df)))
 Z=X.multiply(np.log(N/np.array(list(df.values())))).tocsr()
 s=Z.sum(1).A1; m=(Z[I]@X.T).tocoo()
 q=m.data/(s[I[m.row]]+s[m.col]-m.data)
 ok=(q>=.19999999)&(C[I[m.row]]!=C[m.col])
 return m.row[ok],m.col[ok],q[ok]
edges=sims()
def lag(mask,threshold=.3,lo=0,edges=edges,dates=A):
 i,j,q=edges; d=dates[j]-a[i]; ok=mask[j]&(q>=threshold-1e-9)&(d>=lo)
 z=np.full(len(I),99);np.minimum.at(z,i[ok],d[ok]);return z
def count(m,w=None):return np.bincount(c[m],None if w is None else w[m],minlength=n)
W=rng.multinomial(n,np.ones(n)/n,2000).astype(float)
def ci(z):return np.round(np.percentile(z,[2.5,97.5]),3)
def show(name,f,g=G,b=None,Y=y):
 b=g&(~f if b is None else b); f=f&g
 l,r=count(f),count(b); ok=(l*r>0); w=W[:,ok]
 if not ok.any():return
 def diff(y):return (count(f,y)[ok]/l[ok]-count(b,y)[ok]/r[ok])
 d=diff(Y); dh=diff(h)
 def rates(m):return (W@count(m,h))/np.maximum(1,W@count(m))
 print(name,f.sum(),b.sum(),ok.sum(),round(np.exp(d.mean()),3),ci(np.exp(w@d/w.sum(1))),np.round([h[f].mean(),h[b].mean()],2),ci(rates(f)-rates(b)),round(dh.mean(),2),ci(w@dh/w.sum(1)))
L=lag(B|R); F=L<=2
for name,M in [('either',B|R),('200',B),('reliable',R),('older',H)]:
 z=lag(M);show(name,z<=2);show(name+' none',z<=2,b=z>25)
 if name=="either": print("own",V[I][(C[I]==own)&F],np.median(V[I][(C[I]==own)&~F]))
for lo,hi in [(0,0),(1,2),(3,6),(7,10),(11,25),(7,25)]:
 show(str((lo,hi)),(L>=lo)&(L<=hi),b=L>25)
show('1-2',lag(B|R,lo=1)<=2,G&(L!=0))
for s in [.2,.4,.5,.7,.8]:show(str(s),lag(B|R,s)<=2)
show('drop',lag(B|R,edges=sims({'traine','secret','infini','iq','train'}))<=2)
for name,m in [('rom',np.array([bool(re.search('crush|girl|boyfriend|kiss|wife|husband|love|marr|dating|romanc',t)) for t in T[I]])),('search',np.array([(C[i],T[i]) in disc for i in I])),('copy',lag(B|R,.8)<=2),('short',D[I]<600),('farm',(count(G)[c]>=15)|(lag(np.ones(N,bool),.8,lo=-30)<99)),('single',count(F&G)[c]<2),('words',np.array([bool(re.search('train|secret|infinit|\\biq\\b',t)) for t in T[I]]))]:
 show(name,F,G&m);show('no '+name,F,G&~m)
show('uncensored',F,E[I])
show('daily',F,G&(a<=11))
show('daily strict',(L>=1)&(L<=2),G&(a<=11)&(L!=0))
show('daily older',(lag(H)>=1)&(lag(H)<=2),G&(a<=11)&(lag(H)!=0))
show('under28',lag((B|R)&(A<28))<=2)
show('future',lag(B|R,lo=-2)<0,G&(L>25))
# Within-channel regression with age and upload number indicators, cluster resampling
def adjust(g):
 idx=np.where(g)[0]; ch=c[idx]
 X=np.column_stack([F,np.eye(22)[a.clip(max=21)][:,6:],np.eye(16)[J[I].clip(max=15)][:,1:],y,h])[idx]
 X=X[:,X.any(0)]
 sums=np.zeros((n,X.shape[1])); np.add.at(sums,ch,X)
 X-=sums[ch]/count(g)[ch,None]
 gram=np.zeros((n,X.shape[1],X.shape[1]))
 np.add.at(gram,ch,X[:,:,None]*X[:,None,:])
 def fit(m):return (np.linalg.pinv(m[...,:-2,:-2],hermitian=True)@m[...,:-2,-2:])[...,0,:]
 b=fit(gram.sum(0)); bs=fit((W@gram.reshape(n,-1)).reshape(-1,*gram.shape[1:]))
 print('adjust',np.exp(b[0]),ci(np.exp(bs[:,0])),b[1],ci(bs[:,1]))
adjust(G);adjust(G&(a<=11))
show('week vs fresh',F,b=(L>=7)&(L<=25))
show('week vs rest',(L>=7)&(L<=25))
dailyL=lag(((B|R)&(A<14)))
show('week daily',(dailyL>=7)&(dailyL<=10),G&(a<=6),dailyL>25)
show('rounded',F,G&(a>=14))
show('one',F,G&(count(F&G)[c]==1))
print('rounded fresh',sum(G&F&(a>=14)),sum(G&F&(L==0)&(a>=14)))
# Placebos. Shuffle trigger status by day among non-big films; shift signs independently.
i,j,q=edges; m=(q>=.3-1e-9)&G[i]; i,j=i[m],j[m]
M=B|R; e=M[j]; u,v=i[e],j[e]
e=(A[j]>=a[i])&(A[j]<=a[i]+2)&~M[j]; p,r=i[e],j[e]
days=[(np.where(~M&(A==d))[0],sum(M&(A==d))) for d in np.unique(A)]
def stat(f):
 f=f&G; b=G&~f; l=count(f); t=count(b); ok=(l*t)>0
 return np.exp(np.mean(count(f,y)[ok]/l[ok]-count(b,y)[ok]/t[ok])),h[f].mean()-h[b].mean()
def flag(idx):return np.bincount(idx,minlength=len(I))>0
sh=[]; tp=[]
for _ in range(500):
 dates=A+rng.choice([-1,1],N)*rng.integers(8,21,N)
 d=dates[v]-a[u];sh.append(stat(flag(u[(d>=0)&(d<=2)])))
 fake=np.zeros(N,bool)
 for pool,k in days:fake[rng.choice(pool,k,replace=False)]=True
 tp.append(stat(flag(p[fake[r]])))
for sims0 in [sh,tp]:print('placebo',np.round(np.percentile(sims0,[2.5,50,97.5],axis=0),3),np.mean(np.array(sims0)>=stat(F),axis=0))
# Simultaneous bands: maximum standardized bootstrap deviation, 36 comparisons x 2 outcomes
vals=[]
for mask in [B,R,B|R]:
 for threshold in [.2,.3,.4,.5]:
  z=lag(mask,threshold)
  for end in [1,2,3]:
   f=G&(z<=end); b=G&~f;l=count(f);t=count(b);ok=l*t>0
   d=count(f,y)[ok]/l[ok]-count(b,y)[ok]/t[ok]
   vals.extend([W[:,ok]@d/W[:,ok].sum(1)-d.mean(),W@count(f,h)/(W@l)-W@count(b,h)/(W@t)-h[f].mean()+h[b].mean()])
   if mask is not B and mask is not R and threshold==.3 and end==2:base=len(vals)-2
sd=np.std(vals,axis=1);crit=np.percentile(np.max(abs(vals/sd[:,None]),axis=0),95)
x,z=stat(F);print('simultaneous',crit,np.exp(np.log(x)+np.array([-1,1])*sd[base]*crit),z+np.array([-1,1])*sd[base+1]*crit)
# Restrict comparisons to titles that match at least one big film regardless of date.
show('topic matched',F,G&(lag(B|R,lo=-30)<99))
jit=[]
for _ in range(500):
 dates=A+rng.random(N)*np.where((A==14)|(A==21),7,1)
 d=dates[v]-dates[I[u]]
 jit.append(stat(flag(u[(d>=0)&(d<3)])))
print('jitter',np.percentile(jit,[2.5,50,97.5],axis=0))
