import json,os,statistics as st
K=json.load(open('lead_only/twins_key.json')); H=os.path.expanduser('~/blindlab/out/'); V={}
for j in (1,2,3):
    try: d=json.load(open(H+f'N{j}.json'))
    except Exception: continue
    ok=[d[q]['pick']==K[q]['ans'] for q in K]; s=[d[q]['pick']==K[q]['ans'] for q in K if d[q]['sure']>=4]; print(j,f"right {100*st.mean(ok):.0f}% of {len(ok)}; when sure {100*st.mean(s) if s else 0:.0f}% of {len(s)}")
    for q in K: V[q]=V.get(q,0)+(1 if d[q]['pick']==K[q]['ans'] else -1)
print("vote",st.mean(v>0 for v in V.values()))
