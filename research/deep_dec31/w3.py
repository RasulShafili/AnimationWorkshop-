import json,statistics as st,math
from ages2 import R,now
C={r['id']:r for r in R}; P=json.load(open('twins.json')); a1=[];n=0; first=0; L=[]
for h,m in P:
    v=sorted(C[h['ch']]['v'],key=lambda x:(x['ts'],-C[h['ch']]['v'].index(x))); i=[x['id'] for x in v].index(h['id'])
    fh=next(j for j,x in enumerate(v) if x['v']>=1e4); before=[x['v'] for x in v[:fh]]
    w=sorted(C[m['ch']]['v'],key=lambda x:(x['ts'],-C[m['ch']]['v'].index(x))); same=[x['v'] for x in w[:max(1,fh)]]
    if len(before)>=2: L.append((st.median(before),st.median(same),fh))
    first+=fh==0
print("pairs",len(P),"| the channel's very FIRST film already passed 10k:",first,"| channels with 2+ films before the first hit:",len(L))
print("median views of films made BEFORE the first hit: hit channels %.0f, same number of first films in miss channels %.0f; hit channel higher in %d of %d"%(st.median(x[0] for x in L),st.median(x[1] for x in L),sum(x[0]>x[1] for x in L),len(L)))
# all young channels: does the early median (films 2-6) predict a hit later (film 7+)?
B={}
for r in R:
    v=sorted(r['v'],key=lambda x:(x['ts'],-r['v'].index(x)))
    if len(v)<10 or r['age']>62 or max(x['v'] for x in v[:6])>=1e4: continue
    e=st.median(x['v'] for x in v[:6]); k='<30' if e<30 else '30-100' if e<100 else '100-300' if e<300 else '300-1000' if e<1000 else '1000+'
    B.setdefault(k,[]).append(any(x['v']>=1e4 for x in v[6:]))
print("early level (median of films 1-6, no hit yet) -> later film over 10k:",{k:f"{100*st.mean(B[k]):.0f}% (n {len(B[k])})" for k in ('<30','30-100','100-300','300-1000','1000+') if k in B})
# length inside vs between channels
D=[st.median(x['d'] for x in r['v'])/60 for r in R]; 
