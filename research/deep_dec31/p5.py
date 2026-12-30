import json,os,collections,statistics as st
K=json.load(open('lead_only/pairs2_key.json')); H=os.path.expanduser('~/blindlab/out/')
for g,t in (('U','THUMBNAIL'),('W','TITLE')):
    J=[json.load(open(H+f'{g}{i}.json')) for i in (1,2,3) if os.path.exists(H+f'{g}{i}.json')]
    if not J: continue
    for vs in ('hit','miss'):
        a=[d[q]['pick']==k['ours'] for d in J for q,k in K.items() if k['vs']==vs]; print(t,"judges",len(J),f"ours taken for the 30k film against a real {vs}: {100*st.mean(a):.0f}% (n {len(a)})")
    P=collections.defaultdict(list)
    for d in J:
        for q,k in K.items(): P[k['t']].append((d[q]['pick']==k['ours'])*1.)
    print("  "+"\n  ".join(f"{100*st.mean(v):3.0f}% {t}" for t,v in sorted(P.items(),key=lambda z:-st.mean(z[1]))))
