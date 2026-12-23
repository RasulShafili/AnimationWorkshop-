from rvT_an import *
import numpy as np, itertools
def fit(names,fs):
    b=np.zeros(len(fs));G=[]
    for l in mix.values():
        X=np.array([[float(f(r)) for f in fs] for r in l]);h=sum(r['hit'] for r in l)
        G.append((X[[r['hit']==1 for r in l]].sum(0),np.array([X[list(c)].sum(0) for c in itertools.combinations(range(len(l)),h)])))
    for _ in range(30):
        g=np.zeros(len(b));H=np.zeros((len(b),)*2)
        for o,A in G:
            e=A@b;p=np.exp(e-e.max());p/=p.sum();m=p@A;g+=o-m;H+=(A*p[:,None]).T@A-np.outer(m,m)
        b=b+np.linalg.solve(H,g)
    se=np.sqrt(np.diag(np.linalg.inv(H)))
    for n,x,s in zip(names,b,se):print('  %-16s OR %.2f  p %.3f'%(n,math.exp(x),math.erfc(abs(x/s)/2**.5)))
late=lambda r:r['k']/10
N=['contrast','other_reaction','hero_emotion=calm','text_role=number','setting=other','style=flat']
print('all + age rank');fit(N+['k/10'],[F[n] for n in N]+[late])
for n in N+['want>=4']:print(n,'+ age only');fit([n,'k/10'],[F[n],late])
print('only fairly settled videos (k>=8)')
R2=[r for r in R if r['k']>=8];print(len(R2))
for n in N:
    a=[r['hit'] for r in R2 if F[n](r)];b=[r['hit'] for r in R2 if not F[n](r)];print('  ',n,len(a),round(100*sum(a)/len(a)),round(100*sum(b)/len(b)))
