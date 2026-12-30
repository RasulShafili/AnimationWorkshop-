import json,os,statistics as st
K=json.load(open('lead_only/panels_key.json')); H=os.path.expanduser('~/blindlab/out/')
for n in ("B1","B2","B3","B4","K1","C1","C2","C3"):
    try: d=json.load(open(H+n+'.json'))
    except Exception: print(n,'-'); continue
    w=t=0
    for p,a in d.items():
        sc=lambda L:(L in a['click'])-(L in a['skip']); I=[(L,s) for L,s in K[p].items() if s['kind']!='ours']
        for i,(L,s) in enumerate(I):
            for M,u in I[i+1:]:
                if min(s['v'],u['v'])*10<max(s['v'],u['v']) and sc(L)!=sc(M): t+=1; w+=(sc(L)>sc(M))==(s['v']>u['v'])
    print(n,f"AI judge picks the film with 10x more real views: {100*w/t:.0f}% of {t} pairs (50 = coin)")
