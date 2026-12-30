import json,os,math,re,statistics as st
K=json.load(open('lead_only/pairs_key.json')); H=os.path.expanduser('~/blindlab/out/'); P={}
N={"L01":"titles, no examples (Codex)","L02":"titles, no examples (Codex)","L11":"titles + 160 examples (Codex)","L12":"titles + 160 examples (Codex)","K11":"titles + 160 examples (Claude)","L21":"thumbs, no examples (Codex)","L22":"thumbs, no examples (Codex)","L31":"thumbs + 60 examples (Codex)","L32":"thumbs + 60 examples (Codex)","K31":"thumbs + 60 examples (Claude)"}
for n,t in N.items():
    try: d=json.load(open(H+n+'.json'))
    except Exception: print(n,'-'); continue
    P[n]=d; ok=[d[q]['pick']==K[q]['ans'] for q in K]; s=[d[q]['pick']==K[q]['ans'] for q in K if d[q]['sure']>=4]; e=1.96*math.sqrt(.25/len(ok))
    print(f"{n} {t:36} right {100*st.mean(ok):.0f}% (+-{100*e:.0f})   when sure {100*st.mean(s) if s else 0:.0f}% of {len(s)}")
for g in (("L11","L12","K11"),("L31","L32","K31"),("L11","L12","K11","L31","L32","K31")):
    if all(x in P for x in g):
        v=[sum((1 if P[x][q]['pick']=='A' else -1)*P[x][q]['sure'] for x in g) for q in K]; ok=[(a>0)==(K[q]['ans']=='A') for a,q in zip(v,K) if a]; print("vote",g,f"{100*st.mean(ok):.0f}% of {len(ok)}")
