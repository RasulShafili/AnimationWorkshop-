"""Stress tests of the topic result: drop the films through which a channel was found; one vote per channel; within-channel; split known-world vs family; views/day"""
import re,json,statistics as st,collections,random
from ages2 import R,now
seen={(c['id'],t[0]) for c in json.load(open('disc.json')) for t in c['vid']}
W=re.compile(r"\bSCP|naruto|pok[eé]mon|gojo|saitama|sharingan|attack on titan|\bgoku|dragon ball|jujutsu|one piece|minecraft|roblox|marvel|batman|spider|sukuna|mahito|rock lee|backrooms|squid game|godzilla|superman|demon slayer|luffy|urban legend|teke|kunekune|siren head|huggy|hogwarts|harry potter|solo leveling",re.I)
P=re.compile(r"(was|were|is|became) your (mom|dad|mother|father|grand\w+|brother|sister|parents?)\b",re.I)
G={"known world":lambda t:W.search(t),"X is your parent, NOT known world":lambda t:P.search(t) and not W.search(t),"known world + parent":lambda t:P.search(t) and W.search(t),
"crush/romance":lambda t:re.search(r"crush|girlfriend|boyfriend|\bkiss|married|marry|yandere|coldest girl|meanest girl|popular girl",t,re.I),"bully":lambda t:re.search(r"\bbull(y|ies)",t,re.I),"school/teacher (no crush/bully)":lambda t:re.search(r"school|teacher|class|student",t,re.I) and not re.search(r"crush|bull",t,re.I),
"raised by":lambda t:re.search(r"raised by",t,re.I),"stronger/training":lambda t:re.search(r"strong|train|weights|gravity|muscle",t,re.I),"IQ/genius":lambda t:re.search(r"\bIQ\b|genius|smartest",t),"secret trainer":lambda t:re.search(r"secretly.{0,12}train",t,re.I),"reborn":lambda t:re.search(r"reborn",t,re.I),"body change":lambda t:re.search(r"size|height|tall|shrink|shrunk|turned into|\bgrew\b|heavier|body",t,re.I),"every X you/it":lambda t:re.search(r"every (time|day|second|hour|night|morning|minute)|doubled",t,re.I)}
F=[(r,x) for r in R if r['age']<=62 for x in r['v'] if 3<=(now-x['ts'])/86400<=33]; U=[(r,x) for r,x in F if (r['id'],x['t']) not in seen]
print("all films",len(F),f"{100*st.mean(x['v']>=1e4 for _,x in F):.1f}%  | not seen in the search",len(U),f"{100*st.mean(x['v']>=1e4 for _,x in U):.1f}%")
print(f"{'topic':36}{'unseen n':>9}{'>=10k':>7}{'chan':>6}{'chan-mean':>10}{'within-ch log2 lift':>21}{'n ch':>5}{'median v':>9}")
import math
for g,f in G.items():
    a=[(r,x) for r,x in U if f(x['t'])]
    if len(a)<12: print(g,len(a)); continue
    c=collections.defaultdict(list); [c[r['id']].append(x['v']>=1e4) for r,x in a]
    L=[]
    for r in R:
        v=[x for x in r['v'] if 3<=(now-x['ts'])/86400<=33]; i=[math.log2(1+x['v']) for x in v if f(x['t'])]; o=[math.log2(1+x['v']) for x in v if not f(x['t'])]
        if i and len(o)>=3: L.append(st.mean(i)-st.median(o))
    print(f"{g:36}{len(a):9}{100*st.mean(x['v']>=1e4 for _,x in a):6.1f}%{len(c):6}{100*st.mean(st.mean(z) for z in c.values()):9.1f}%{st.mean(L) if L else 0:21.2f}{len(L):5}{st.median(x['v'] for _,x in a):9.0f}")
print("\nX is your parent (not known world), best:"); [print(f"  {x['v']/1e3:6.0f}k {x['t'][:80]} | {r['n'][:18]}") for r,x in sorted([(r,x) for r,x in F if G["X is your parent, NOT known world"](x['t'])],key=lambda z:-z[1]['v'])[:22]]
