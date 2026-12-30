import json,os,collections,statistics as st,random
K=json.load(open('lead_only/fair_key.json')); H=os.path.expanduser('~/blindlab/out/'); random.seed(1)
for g,t in (('F','THUMBNAIL'),('G','TITLE')):
    A=[];n=0; P=collections.defaultdict(list)
    for j in K:
        try: d=json.load(open(H+f'{g}{j}.json'))
        except Exception: continue
        n+=1
        for q,k in K[j].items():
            ok=d[q]['pick']==k['a']; A.append((k['type'],k['vs'],ok))
            if k['type']=='ours': P[k['t'],k['img'] if g=='F' and 'thumb' in k['img'] else ''].append((k['vs'],ok,d[q].get('why','')))
    f=lambda ty,vs:[o for a,b,o in A if a==ty and b==vs]
    print(f"\n{t}: judges {n} | control: real hit beats real miss {100*st.mean(f('ref','miss')):.0f}% (n {len(f('ref','miss'))}) | OURS chosen against a miss {100*st.mean(f('ours','miss')):.0f}% (n {len(f('ours','miss'))}), against a hit {100*st.mean(f('ours','hit')):.0f}% (n {len(f('ours','hit'))})  [a true hit would be ~{100*st.mean(f('ref','miss')):.0f}/50, a true miss 50/~{100-100*st.mean(f('ref','miss')):.0f}]")
    for (ti,im),v in sorted(P.items(),key=lambda z:-st.mean((1 if o else 0)+(.5 if vs=='hit' else 0) for vs,o,_ in z[1])): print("  "+" ".join(('W' if o else 'L')+('h' if vs=='hit' else 'm') for vs,o,_ in v),'|',ti[:70],im,'|',v[0][2],'/',v[-1][2])
