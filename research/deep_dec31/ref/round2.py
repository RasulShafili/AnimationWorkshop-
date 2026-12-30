from base import *
from topics import BOR
import ast
def terms(file,names):
 for line in open(H+file):
  for part in line.split('; '):
   if part.split('=')[0] in names:
    yield ast.literal_eval(ast.parse(part).body[0].value.args[0] if 're.compile' in part else ast.parse(part).body[0].value)
P,CR,POW=terms('b6.py',['P','CR','POW'])
G,=terms('b5.py',['G'])
R=[r for r in load() if r['old']<62 and not r['cap']]
def clean(x):return not (BOR.search(x['t']) or re.search('sleep|compil|marathon|full series|full movie|all parts|hours? of',x['t'],re.I))
F=[]
for j,r in enumerate(R):
 for x in r['v']:
  if 2.5<x['age']<33 and clean(x):F.append(dict(x,j=j,no=r['mx']<10000))
  if x['v']>=10000:break
c,a,d,i,s,v,no=[np.array([x[k] for x in F]) for k in ('j','age','d','i','seen','v','no')]
d=d/60;y=v>=10000;n=len(R)
W=np.vstack([np.ones(n),rng.multinomial(n,np.ones(n)/n,1500)])
def mask(p):return np.array([bool(re.search(p,x['t'],re.I)) for x in F])
p,h,q=map(mask,[P,CR,POW]);power=q&~p&~h
def fmt(z):return '%.2f[%.2f,%.2f]'%(z[0],*np.nanpercentile(z[1:],[2.5,97.5]))
def test(m,b,length=False):
 ix=m|b;u=c[ix];t=m[ix]*1.;g=np.unique(u)
 def cnt(z):return np.bincount(u,z,n)
 l,r=cnt(t),cnt(1-t);pair=(l*r)>0
 def rate(z,k):return (W@(cnt(z*y[ix])/k.clip(1)))/(W@(k>0)).clip(1)
 A,B=rate(t,l),rate(1-t,r)
 Z=np.array([np.log(a),a>29,np.log(i),i==1,s]+([] if length else [np.log(d),d>20]),float).T[ix]
 def fit(within):
  X=np.column_stack([t,Z,np.log1p(v[ix]) if within else y[ix]])
  if within:
   X-=np.stack([(cnt(z*t)/l.clip(1)+cnt(z*(1-t))/r.clip(1))[u]/2 for z in X.T],1)
  else:X=np.c_[X[:,0],np.ones(len(u)),X[:,1:]]
  w=1/np.where(t,l[u],r[u])
  if within:w*=pair[u]
  k=X.shape[1]
  S=np.stack([cnt(w*x*z)[g] for x in X.T for z in X.T],1)
  D=(W[:,g]@S).reshape(-1,k,k)
  return (np.linalg.pinv(D[:,:-1,:-1])@D[:,:-1,-1:])[:,0,0]
 return (int(m.sum()),int(y[m].sum()),int((l>0).sum()),fmt(A*100),round(B[0]*100,2),fmt(fit(False)*100),int(pair.sum()),fmt(np.exp(fit(True))) if pair.sum()>10 else "small",fit(False))
def show(name,m,b,L=False):print(name,*test(m,b,L)[:-1])
M={k:mask(z) for k,z in G.items()}
for k,m in [('person',p&~h),('pure',p&~h&~q),('mixed',p&~h&q),('love',h),('explicit',mask(r'\byour (?:\w+ ){0,2}'+P+r'|\bwith (?:a |an |the )?(?:\w+ ){0,2}'+P)&~h)]:
 show(k,m,power);show(k+' unseen',m&~s,power&~s)
for k in [9,10,11,14]:
 m=list(M.values())[k];show(k,m,~m);show(str(k)+' nr',m&~h,~m&~h)
 show(str(k)+" unseen",m&~s,~m&~s)
for z in ['locked in with|stuck (in|with)|elevator|escalator','poor (child|kid|boy|girl)|unwanted|abusive|orphan|homeless|adopted|foster']:
 m=mask(z);show('expanded',m,~m)
for lo,hi,b,e in [(12,14,9,10),(15,20,9,10),(15,20,12,14),(12,15,9,11)]:
 for ok in [i>0,no]:
  show((lo,hi,b,e,ok.all()),ok&(d>=lo)&(d<hi),ok&(d>=b)&(d<e),True)
for k,m in M.items():
 def era(z):
  o=test(m&z,~m&z);return o[0],o[3],o[5],o[-1]
 x=era(a<10.5);z=era((a>13)&(a<29))
 print(k,*x[:-1],*z[:-1],fmt(100*(x[-1]-z[-1])))
show('love vs rest',h&~s,~h&~s)
show('stranger',(p|mask('stranger|bullied|unwanted'))&~h&~s,power&~s&~mask('stranger|bullied|unwanted'))
for narrow in (False,True):
 rows=[]
 for j,r in enumerate(R):
  V=[x for x in r['v'] if x['age']>2.5]
  if len(V)<=21:continue
  prev=[x['v'] for x in V[:21]]
  if not 1000<=max(prev)<10000 or (narrow and not 150<=np.median(prev[-5:])<=800):continue
  z=[]
  for x in V[21:]:
   if not clean(x):break
   z.append(x['v']>=10000)
   if z[-1]:break
  rows.append((len(z),sum(z)))
 print(narrow,rows)
 L,Y=np.array(rows).T
 for N in (10,20,40):
  print(N,((L<=N)&(Y==1)).sum(),(L>=N).sum(),((L<N)&(Y==0)).sum())
 if narrow:continue
 at=L>=2
 rate=boot(Y[at]*(L[at]==2),np.ones(at.sum()),5000)
 print('risk set at 2',at.sum(),rate)
 for f in (1,2):
  print([__import__("base").s(tuple(1-(1-p)**(f*k/10) for p in rate)) for k in (10,20,40)])
