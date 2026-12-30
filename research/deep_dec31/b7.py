"""'but' clauses, title length in words, brackets... no borrowed characters; no-hit-yet films + channel vote + inside channel"""
import re,random,statistics as st,collections,math
from ages2 import R,now
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import b6
random.seed(8); W=b6.W
F=[(r['id'],x) for r in R if r['age']<=62 for x in r['v'] if 3<=(now-x['ts'])/86400<=33 and not W.search(x['t']) and not re.search('hours|sleep',x['t'],re.I)]
nh=set()
for r in R:
    for x in sorted(r['v'],key=lambda x:(x['ts'],-r['v'].index(x))):
        if x['v']>=1e4: break
        nh.add(x['id'])
    else: continue
    nh.add(x['id'])
nw=lambda t:len(re.sub(r'[^\w\s\']','',re.split(r'\||#|\(|\[',t)[0]).split())
G={"has ', but' / 'but only/you' twist":lambda t:re.search(r"\bbut\b",t,re.I),"only when / only for / except":lambda t:re.search(r"only (when|for|if)|except",t,re.I),"no but":lambda t:not re.search(r"\bbut\b",t,re.I),"5-8 words":lambda t:5<=nw(t)<=8,"9-11 words":lambda t:9<=nw(t)<=11,"12-14 words":lambda t:12<=nw(t)<=14,"15+ words":lambda t:nw(t)>=15,"brackets ( )":lambda t:'(' in t,"digit or 10x":lambda t:re.search(r"\d",t),"one CAPS word+":lambda t:re.search(r"\b[A-Z]{4,}\b",t)}
C=collections.defaultdict(list);[C[c].append(x) for c,x in F]; ids=list(C); BS=[[random.choice(ids) for _ in ids] for _ in range(200)]
print("base >=10k %.1f%%, no hit yet %.1f%%"%(100*st.mean(x['v']>=1e4 for _,x in F),100*st.mean(x['v']>=1e4 for _,x in F if x['id'] in nh)))
for g,f in G.items():
    D={c:(sum(bool(f(x['t'])) for x in v),sum(bool(f(x['t'])) and x['v']>=1e4 for x in v)) for c,v in C.items()}; n=sum(a for a,_ in D.values());h=sum(b for _,b in D.values()); b=sorted(sum(D[c][1] for c in s)/max(1,sum(D[c][0] for c in s)) for s in BS)
    q=[x for _,x in F if f(x['t']) and x['id'] in nh]; L=[]
    for c,v in C.items():
        i=[math.log2(1+x['v']) for x in v if f(x['t'])];o=[math.log2(1+x['v']) for x in v if not f(x['t'])]
        if i and len(o)>=3:L.append(st.mean(i)-st.mean(o))
    print(f"{g:34} n {n:5} >=10k {100*h/n:4.1f}% [{100*b[5]:.0f}-{100*b[194]:.0f}]  no-hit-yet {100*st.mean(x['v']>=1e4 for x in q):4.1f}% (n {len(q)})  inside channel x{2**st.mean(L):.2f} (n {len(L)}, se {st.stdev(L)/len(L)**.5:.2f} log2)")
import json
o=[x['t'] for x in json.load(open('ch/UC_xu2znsq6bMu4XTtijAuuw.json'))['v']]; print("ours: 'but' in",sum(bool(re.search(r'\bbut\b',t)) for t in o),"of",len(o),"median words",st.median(map(nw,o)))
