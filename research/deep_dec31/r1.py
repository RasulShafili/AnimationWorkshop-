import json,glob,os,statistics as st,collections
H=os.path.expanduser('~/blindlab/out/'); K=json.load(open('lead_only/panels_key.json')); X=json.load(open('lead_only/open_key.json'))
g=lambda s:'ours' if s['kind']=='ours' else 'low <1k' if s['v']<1000 else 'mid' if s['v']<50000 else 'high >100k'
for grp,names in (("thumb+title Codex",["B1","B2","B3","B4"]),("thumb+title Claude",["K1"]),("title only",["C1","C2","C3"])):
    c=collections.defaultdict(lambda:[0,0,0]); per=collections.defaultdict(lambda:[0,0,0]); J=0
    for n in names:
        try: d=json.load(open(H+n+'.json'))
        except Exception: continue
        if len(d)<40: continue
        J+=1
        for p,a in d.items():
            for L,s in K[p].items():
                for o in (c[g(s)],per[s['t']] if s['kind']=='ours' else [0,0,0]): o[0]+=1; o[1]+=L in a['click']; o[2]+=L in a['skip']
    if J: print(f"\n{grp}: judges {J}; chance = 25% click, 25% skip"); [print(f"  {k:11} n {v[0]:4} click {100*v[1]/v[0]:3.0f}%  skip {100*v[2]/v[0]:3.0f}%") for k,v in sorted(c.items())]
    if J: print("  ours best..worst:"," | ".join(f"{t[8:44]} {v[1]}/{v[0]} -{v[2]}" for t,v in sorted(per.items(),key=lambda x:x[1][2]-x[1][1])))
print()
for n in ("V1","V2","T1","T2","A1","A2","K2"):
    try: d=json.load(open(H+n+'.json'))
    except Exception: continue
    r={x:i for i,x in enumerate(d['rank'],1)}; m=lambda k,f:st.mean(f(x) for x in X if X[x]['kind']==k)
    print(n,"mean rank (1 best of 36): ours %.1f hit %.1f flop %.1f"%tuple(m(k,lambda x:r[x]) for k in ('ours','hit','flop')),"| ours in top 12:",sum(X[x]['kind']=='ours' and r[x]<=12 for x in X),"of 14, bottom 12:",sum(X[x]['kind']=='ours' and r[x]>24 for x in X))
    F=[k for k,v in d['scores']['X01'].items() if isinstance(v,(int,float)) and k!='lost_at']
    print("    "+"  ".join(f"{k}: {m('ours',lambda x:d['scores'][x][k]):.1f}/{m('hit',lambda x:d['scores'][x][k]):.1f}/{m('flop',lambda x:d['scores'][x][k]):.1f}" for k in F),"(ours/hit/flop)")
    la=lambda k:[d['scores'][x].get('lost_at') for x in X if X[x]['kind']==k]
    if n[0]!='V': print("    would leave before 2:00:",{k:f"{sum(v is not None for v in la(k))}/{len(la(k))}, median s {st.median([v for v in la(k) if v is not None] or [0])}" for k in ('ours','hit','flop')})
R=collections.defaultdict(list)
for n in ("V1","V2","T1","T2","A1","A2","K2"):
    try: d=json.load(open(H+n+'.json'))
    except Exception: continue
    for i,x in enumerate(d['rank'],1): R[x].append((n,i))
print(); [print(f"{X[x]['kind']:5} {st.mean(i for _,i in v):5.1f}",x,X[x]['title'][:55]," ".join(f"{n}:{i}" for n,i in v)) for x,v in sorted(R.items(),key=lambda z:st.mean(i for _,i in z[1]))]
