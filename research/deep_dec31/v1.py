"""WAVE test: does a small-channel film do better when a BIG film of the same topic came out just BEFORE it?
placebo: the big same-topic film came out just AFTER. dates are day-exact only below ~28 days."""
import json,glob,re,math,random,statistics as st,collections
from ages2 import R,now
random.seed(4); S=set("what if you were was a the an of and in to your with for is it that on but at had could yourself did everyone every became become got have only".split())
def tk(t): return frozenset(w[:6] for w in re.sub(r"[^a-z0-9 ]"," ",re.split(r"\||#",t.lower())[0]).split() if w not in S and len(w)>2)
A={}
for r in R:
    for x in r['v']:
        a=(now-x['ts'])/86400
        if a<=30 and x['d']>=240: A[x['id']]=dict(v=x['v'] or 0,a=a,k=tk(x['t']),c=r['id'],t=x['t'],small=r['age']<=62)
for f in glob.glob('ch/*.json'):
    d=json.load(open(f))
    for x in d.get('v',[]):
        a=(now-x['ts'])/86400
        if a<=30 and x['d']>=240: A.setdefault(x['id'],dict(v=x['v'] or 0,a=a,k=tk(x['t']),c=f,t=x['t'],small=False))
A=list(A.values()); df=collections.Counter(w for x in A for w in x['k']); N=len(A); w=lambda k:sum(math.log(N/df[z]) for z in k)
BIG=[x for x in A if x['v']>=2e5]; inv=collections.defaultdict(list)
for i,b in enumerate(BIG):
    for z in b['k']: inv[z].append(i)
print("films",N,"big",len(BIG)); F=[x for x in A if x['small'] and 4<=x['a']<=24 and len(x['k'])>=2]
for x in F:
    x['g']=[]; 
    for i in {i for z in x['k'] for i in inv[z]}:
        b=BIG[i]
        if b['c']==x['c']: continue
        s=w(x['k']&b['k'])/w(x['k']|b['k'])
        if s>=.3: x['g'].append((b['a']-x['a'],s))      # >0 : big film is OLDER
def rep(n,q):
    h=[x['v']>=1e4 for x in q]; c=collections.defaultdict(list); [c[x['c']].append(x['v']>=1e4) for x in q]
    m=st.mean(st.mean(v) for v in c.values()) if c else 0; print(f"{n:52} films {len(q):5} >=10k {100*st.mean(h) if h else 0:5.1f}% | per channel {100*m:5.1f}% (ch {len(c)}) | median views {st.median(x['v'] for x in q) if q else 0:.0f}")
has=lambda x,lo,hi,s=.3:any(lo<=d<=hi and q>=s for d,q in x['g'])
for s in (.3,.5):
    print("similarity >=",s)
    rep(" big same-topic film 0-3 days before",[x for x in F if has(x,-.6,3.5,s)]); rep(" big 4-10 days before (none closer)",[x for x in F if has(x,3.5,10.5,s) and not has(x,-.6,3.5,s)])
    rep(" big 11-24 days before (none closer)",[x for x in F if has(x,10.5,25,s) and not has(x,-.6,10.5,s)]); rep(" PLACEBO: big came only 1-10 days AFTER",[x for x in F if has(x,-10.5,-.6,s) and not has(x,-.6,25,s)])
rep(" no big same-topic film at all",[x for x in F if not x['g']])
# inside channel: with wave (0-10 d before) vs without
C=collections.defaultdict(lambda:([],[]))
for x in F: C[x['c']][0 if has(x,-.6,10.5) else 1].append(math.log2(1+x['v']))
L=[st.mean(a)-st.mean(b) for a,b in C.values() if a and b]; print(f"inside channel: wave film vs own other films x{2**st.mean(L):.2f} (n {len(L)}, se {st.stdev(L)/len(L)**.5:.2f} log2)")
O=[x for x in A if 'UC_xu2znsq6bMu4XTtijAuuw' in x['c']]
for x in sorted(O,key=lambda x:-x['v']):
    g=sorted(((round(b['a']-x['a'],1),b['v'],b['t'][:44],round(w(x['k']&b['k'])/w(x['k']|b['k']),2)) for b in BIG if x['k']&b['k'] and w(x['k']&b['k'])/w(x['k']|b['k'])>=.3),key=lambda z:-z[3])[:2]; print(x['v'],x['t'][:48],g)
