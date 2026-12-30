import json,os,statistics as st,random
K=json.load(open('lead_only/films_key.json')); H=os.path.expanduser('~/blindlab/out/'); J=[]
for j in (1,2,3,4):
    try: J.append(json.load(open(H+f'P{j}.json')))
    except Exception as e: print('P',j,'-')
def auc(a,b): return st.mean((x>y)+.5*(x==y) for x in a for y in b)
S={k:{m:st.mean(d[k][m] for d in J) for m in ('drawing','faces','story','variety','pull','guess')} for k in K}
print("judges",len(J)); print(f"{'':10}{'hit':>7}{'miss':>7}{'ours':>7}   hit over miss   ours over miss   ours over hit (0.5 = same)")
for m in ('drawing','faces','story','variety','pull','guess'):
    g={k:[S[q][m] for q in K if K[q]['kind']==k] for k in ('hit','miss','ours')}; print(f"{m:10}"+''.join(f"{st.mean(g[k]):7.1f}" for k in g)+f"{auc(g['hit'],g['miss']):12.2f}{auc(g['ours'],g['miss']):16.2f}{auc(g['ours'],g['hit']):16.2f}")
for j,d in enumerate(J,1): print("judge",j,"hit over miss by guess %.2f"%auc([d[q]['guess'] for q in K if K[q]['kind']=='hit'],[d[q]['guess'] for q in K if K[q]['kind']=='miss']))
for q in sorted(K,key=lambda q:-S[q]['pull']):
    if K[q]['kind']=='ours': print(f"  {S[q]['pull']:.1f} {K[q]['t']:11}",' / '.join(d[q]['weak'] for d in J))
