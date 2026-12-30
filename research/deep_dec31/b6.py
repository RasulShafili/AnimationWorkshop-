"""one simple idea: is there another PERSON in the title (relation) or only a power/number? no known worlds; bootstrap over channels; also only channels without crush focus"""
import re,random,statistics as st,collections
from ages2 import R,now
random.seed(4); W=re.compile(r"\bSCP|naruto|pok|gojo|saitama|sharingan|titan|goku|dragon ball|jujutsu|one piece|minecraft|roblox|marvel|batman|spider|sukuna|mahito|rock lee|backrooms|squid game|godzilla|superman|slayer|luffy|urban legend|teke|onna|kunekune|siren ?head|huggy|hogwarts|potter|leveling|medusa|reaper|kitsune|fox|manto|hanako|mrbeast|gta",re.I)
P=re.compile(r"\b(mom|mother|dad|father|parents?|sister|brother|twins?|grand(ma|pa|mother|father)|family|crush|girl|girls|boy|bully|bullies|girlfriend|boyfriend|wife|husband|teacher|boss|friend|enemy|kidnapper|assassins?|mafia|billionaire|son|daughter|baby|neighbou?r|roommate|principal|child)\b",re.I)
CR=re.compile(r"crush|girl|boyfriend|kiss|wife|husband|love|marr",re.I); POW=re.compile(r"\bIQ\b|strong|speed|fast|power|luck|fly|invisib|train|every (day|time|second|hour)|doubled|infinite|unlimited|\d+x|weights|gravity|immortal",re.I)
if True:
  pass
F=[(r['id'],x) for r in R if r['age']<=62 for x in r['v'] if 3<=(now-x['ts'])/86400<=33 and not W.search(x['t'])]
G={"person, no crush, no power word":lambda t:P.search(t) and not CR.search(t) and not POW.search(t),"person + power word (no crush)":lambda t:P.search(t) and POW.search(t) and not CR.search(t),"crush/girl":lambda t:CR.search(t),"power/number, no person":lambda t:POW.search(t) and not P.search(t) and not CR.search(t),"neither":lambda t:not(P.search(t) or POW.search(t) or CR.search(t))}
C=collections.defaultdict(list); [C[c].append(x) for c,x in F]; ids=list(C); BS=[[random.choice(ids) for _ in ids] for _ in range(200)]
print("films",len(F),"channels",len(ids))
for g,f in G.items():
    D={c:(sum(bool(f(x['t'])) for x in v),sum(bool(f(x['t'])) and x['v']>=1e4 for x in v)) for c,v in C.items()}; n=sum(a for a,_ in D.values()); h=sum(b for _,b in D.values()); b=sorted(sum(D[c][1] for c in s)/max(1,sum(D[c][0] for c in s)) for s in BS)
    v=[x['v'] for _,x in F if f(x['t'])]; cm=st.mean(b/a for a,b in D.values() if a)
    print(f"{g:34} films {n:5} channels {sum(a>0 for a,_ in D.values()):4}  >=10k {100*h/n:4.1f}% [{100*b[5]:.0f}-{100*b[194]:.0f}]  per channel {100*cm:4.1f}%  >=100k {100*st.mean(y>=1e5 for y in v):3.1f}%  median {st.median(v):.0f}")
T=[t for t in open('t_ours.txt').read().split('\n') if t] if __import__('os').path.exists('t_ours.txt') else [x['t'] for x in __import__('json').load(open('ch/UC_xu2znsq6bMu4XTtijAuuw.json'))['v']]
print("our films:",collections.Counter(next(g for g,f in G.items() if f(t)) for t in T))
