import pickle,re,collections,random
from topics import *
import os;d=pickle.load(open(os.path.dirname(os.path.abspath(__file__))+'/f.pkl','rb'));T,y,bor,cid,F,N=d['T'],d['y'],d['bor'],d['cid'],d['F'],d['names']
I_=[i for i in range(len(T)) if y[i] and not bor[i]]; print(len(I_),'non-borrowed hits of',y.sum())
w=collections.Counter(a for i in I_ for a in set(re.findall(r"(?<!^)\b[A-Z][a-z]{2,}|[A-Z]{3,}\b",T[i]))); lo=collections.Counter(a for t in T for a in set(re.findall(r"\b[a-z]{3,}\b",t)))
print('capital words rarely lowercase:',[(a,n) for a,n in w.most_common(600) if n>=2 and lo[a.lower()]<=0][:130])
for g in list(G)[3:4]+['gender swap / turned girl/boy','raised by']:
    L=[i for i in I_ if G[g].search(T[i])]; print('\n##',g,len(L),'top channels',collections.Counter(N[cid[i]] for i in L).most_common(5)); random.seed(3)
    for i in sorted(random.sample(L,min(28,len(L))),key=lambda i:-F[i]['v']): print(F[i]['v'],N[cid[i]][:16],'|',T[i][:95])
nb=[i for i in I_ if not any(p.search(T[i]) for p in G.values())]; print('\nno group',len(nb)); [print(F[i]['v'],T[i][:95]) for i in random.sample(nb,min(35,len(nb)))]
