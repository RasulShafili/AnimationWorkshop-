import json,os,statistics as st,random
X=json.load(open('lead_only/open_key.json')); H=os.path.expanduser('~/blindlab/out/'); D={}
for k in (1,2,3): D.update(json.load(open(H+f'M{k}.json')))
S={x:dict(head=st.median(v['head']),big=sum(h>=40 for h in v['head'])/35,tiny=sum(h<15 for h in v['head'])/35,people=st.mean(v['people']),face=st.mean(v['face']),emo=st.mean(v['emotion']),close=v['shot'].count('close')/35,wide=v['shot'].count('wide')/35) for x,v in D.items()}
print(f"{'':8}"+"".join(f"{k:>8}" for k in S['X01']));
for g in ('ours','hit','flop'): print(f"{g:8}"+"".join(f"{st.mean(S[x][k] for x in S if X[x]['kind']==g):8.2f}" for k in S['X01']))
o=[S[x] for x in S if X[x]['kind']=='ours'];h=[S[x] for x in S if X[x]['kind']=='hit']; random.seed(1)
for k in ('head','big','tiny','people','face','emo'):
    d=st.mean(a[k] for a in o)-st.mean(a[k] for a in h); al=[a[k] for a in o+h]; c=0
    for _ in range(4000): random.shuffle(al); c+=abs(st.mean(al[:len(o)])-st.mean(al[len(o):]))>=abs(d)
    print(k,"ours-hit %.2f p=%.3f"%(d,c/4000))
print("ours:"," | ".join(f"{X[x]['title'][8:36]} head {S[x]['head']:.0f} emo {S[x]['emo']:.1f}" for x in S if X[x]['kind']=='ours'))
