import json,os,re,statistics as st
K=json.load(open('lead_only/panels_key.json')); X=json.load(open('lead_only/open_key.json')); H=os.path.expanduser('~/blindlab/out/')
en=lambda t:bool(re.search(r"\b(if|the|your|you|with|and|was|were)\b",t,re.I)) and not re.search(r"\b(et si|tu|voce|você|e se|und|que|los|una)\b",t,re.I)
print("non-English in pool:",sum(not en(s['t']) for s in {s['id']:s for p in K.values() for s in p.values()}.values()))
for grp in (["B1","B2","B3","B4"],["K1"],["C1","C2","C3"]):
    w=t=0; c={}
    for n in grp:
        d=json.load(open(H+n+'.json'))
        for p,a in d.items():
            sc=lambda L:(L in a['click'])-(L in a['skip']); I=[(L,s) for L,s in K[p].items() if s['kind']!='ours' and en(s['t']) and not re.search('SCP|naruto|gojo|onna|pok',s['t'],re.I)]
            for i,(L,s) in enumerate(I):
                for M,u in I[i+1:]:
                    lo,hi=sorted((s['v'],u['v']))
                    if hi>=1e5 and lo<1000 and sc(L)!=sc(M): t+=1; w+=(sc(L)>sc(M))==(s['v']>u['v'])
    print(grp,f"English, no fandom: picks >=100k over <1k in {100*w/t:.0f}% of {t}")
F={x for x in X if not en(X[x]['title'])}; print("foreign openings",[(x,X[x]['kind']) for x in F])
for n in ("V1","V2","T1","T2","A1","A2","K2"):
    d=json.load(open(H+n+'.json')); r=[x for x in d['rank'] if x not in F]; r={x:i for i,x in enumerate(r,1)}
    m=lambda k,f:st.mean(f(x) for x in r if X[x]['kind']==k); fk=[k for k,v in d['scores']['X01'].items() if isinstance(v,(int,float)) and k!='lost_at']
    print(n,"of",len(r),"ours %.1f hit %.1f flop %.1f |"%tuple(m(k,lambda x:r[x]) for k in ('ours','hit','flop'))," ".join(f"{k} "+"/".join(f"{m(g,lambda x:d['scores'][x][k]):.1f}" for g in ('ours','hit','flop')) for k in fk))
