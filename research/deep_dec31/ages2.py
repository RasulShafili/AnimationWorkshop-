"""Base rate from the RANDOM sample (chn/): channels that uploaded in the last month, found by search but regardless of views"""
import json,glob,time,statistics as st,re
now=time.time();k=re.compile(r"\bwhat if\b|\bif you\b",re.I)
R=[]
for f in glob.glob('chn/*.json'):
    c=json.load(open(f)); A=[x for x in c['v'] if (x['d'] or 0)>=200 and x['v'] is not None and x['ts']]
    if not A: continue
    w=sum(bool(k.search(x['t'])) for x in A)/len(A)
    if w<.5: continue
    old=max((now-x['ts'])/86400 for x in A); vs=sorted(x['v'] for x in A)
    R.append(dict(n=c['name'],id=c['id'],age=old,k=len(A),med=st.median(vs),mx=vs[-1],tot=sum(vs),v=A))
if __name__=="__main__":
    print("random what-if channels",len(R)); q=lambda L,p:sorted(L)[int(len(L)*p)]
    for lo,hi in ((0,8),(8,15),(15,32),(32,65),(65,9999)):
        B=[r for r in R if lo<=r['age']<hi]
        if len(B)<5: print(lo,hi,len(B)); continue
        print(f"oldest film {lo}-{hi} d: n {len(B)}, films {st.median(r['k'] for r in B):.0f}, median of medians {st.median(r['med'] for r in B):.0f}, best film q25/50/75/90 {[q([r['mx'] for r in B],p) for p in (.25,.5,.75,.9)]}, >=10k {100*sum(r['mx']>=1e4 for r in B)/len(B):.0f}% >=100k {100*sum(r['mx']>=1e5 for r in B)/len(B):.0f}%")
    B=[r for r in R if r['age']<32 and r['k']>=10]
    print("young (<32 d) and 10+ films: n",len(B),"best film >=10k",sum(r['mx']>=1e4 for r in B),">=100k",sum(r['mx']>=1e5 for r in B),"total views q",[q([r['tot'] for r in B],p) for p in (.1,.25,.5,.75,.9)] if B else "")
    print("share with best film above ours (3,700):",sum(r['mx']>3700 for r in B)/max(1,len(B)),"median above ours (189):",sum(r['med']>189 for r in B)/max(1,len(B)))
