import io,contextlib,sys,json
src=open('i1.py').read().split('q=np.sort')[0]; exec(src); q=np.sort(m.predict_proba([x['t'] for x in F])[:,1])
L=[l.strip() for l in open('cand.txt') if l.strip()]; 
for t in L: print(f"{100*np.searchsorted(q,m.predict_proba([t])[0,1])/len(q):3.0f}  {t}")
