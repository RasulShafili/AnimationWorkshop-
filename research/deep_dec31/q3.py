import json,os,statistics as st,random
K=json.load(open('lead_only/text_key.json')); H=os.path.expanduser('~/blindlab/out/'); J=[json.load(open(H+f'X{j}.json')) for j in (1,2,3)]
S={K[q]['t']:{m:st.mean(d[q][m] for d in J) for m in ('clear','feeling','funny','stakes','pull','guess')} for q in K if K[q]['kind']=='ours'}
# still watching at 0:30 (Studio), average seconds from Suggested, film length s
R30=dict(lastplace=68.7,hidden=62,language=71,youtuber=72,heavier=58.8,sister=60.2,sayno=59.8,nolook=47.3,heavyhouse=78,nevermiss=54.3,loser=60.1,rankzero=62.6)
AV=dict(hidden=(167,559),nevermiss=(104,522),lastplace=(165,581),language=(135,449),sayno=(114,581),loser=(148,577),heavier=(97,597),youtuber=(141,380),sister=(125,540),rankzero=(164,570),giants=(115,537),nolook=(127,568))
def rk(v): s=sorted(v); return [s.index(x)+(s.count(x)-1)/2 for x in v]
def pv(a,b):
    r=st.correlation(rk(a),rk(b)); random.seed(0); b=list(b); c=0
    for _ in range(5000): random.shuffle(b); c+=abs(st.correlation(rk(a),rk(b)))>=abs(r)-1e-9
    return f"{r:+.2f} (p {c/5000:.2f}, n {len(a)})"
for n,D in (("still watching at 0:30",R30),("same without heavyhouse (viewers came from hidden)",{k:v for k,v in R30.items() if k!="heavyhouse"}),("average seconds",{k:v[0] for k,v in AV.items()}),("average % of film",{k:v[0]/v[1] for k,v in AV.items()})):
    k=[x for x in D if x in S]; print(n); [print("   judges'",m,pv([S[x][m] for x in k],[D[x] for x in k])) for m in ('pull','feeling','stakes','funny','clear')]
