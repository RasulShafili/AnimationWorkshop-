"""topic lift on small/new random channels: share of films (3-31 d old) that pass 10k, per topic; bootstrap over channels"""
import re,random,statistics as st,collections,json,sys
from ages2 import R,now
random.seed(5)
G={"crush / romance":r"crush|girlfriend|boyfriend|\bkiss|married|marry|\bdate\b|\blove\b|coldest girl|meanest girl|yandere|wife|popular girl",
"bully":r"\bbull(y|ies)",
"known world (anime, SCP, games, heroes)":r"\bSCP|naruto|pok[eé]mon|gojo|saitama|sharingan|attack on titan|\bgoku|dragon ball|jujutsu|one piece|minecraft|roblox|marvel|batman|spider|sukuna|mahito|\blee\b|backrooms|squid game|godzilla|\bflash\b|superman|demon slayer|luffy|urban legend|teke|kunekune|siren head|huggy|hogwarts|harry potter|solo leveling",
"secret training by family":r"(train|taught|teach|raising).{0,40}(you|YOU).*(year|know|idea)|secretly train",
"X is your mom/dad/parent":r"(was|were|is|became) your (mom|dad|mother|father|grand|brother|sister|parent)",
"reborn / baby":r"reborn|\bbaby\b","raised by":r"raised by|grew up (with|in)","infinite / high IQ":r"\bIQ\b|genius|smartest","school / teacher":r"school|teacher|class|kindergarten|student",
"stronger / training / weights":r"strong|train|weights|gravity|muscle|punch","every time / every day it grows":r"every (time|day|second|hour|night|morning|minute)|doubled|\d+%",
"body change":r"body|size|height|tall|shrink|shrunk|turned into|become a|breast|grew|heavier|hair","fastest / fly / classic power":r"fastest|speed|\bfly|invisib|teleport|stop time|pause time|superpower|\bpower",
"language / animals talk":r"language|talk to animals|animals","money / rich / job":r"billion|million|money|rich|boss|chef|job|broke|poor","never / only / can't rule":r"\bnever\b|couldn'?t|\bonly\b|no one|nobody|not allowed",
"everyone / world":r"everyone|the world|humans|earth|country","history / past":r"woke up in (1|2|the)|ancient|medieval|roman|knights","sleep / hours":r"\bsleep|hours of","time loop / day repeats":r"loop|same day|repeat"}
F=[(r['id'],x) for r in R if r['age']<=62 for x in r['v'] if 3<=(now-x['ts'])/86400<=33]
C=collections.defaultdict(list)
for c,x in F: C[c].append(x)
ids=list(C); base=st.mean(x['v']>=1e4 for _,x in F); print("films",len(F),"channels",len(ids),f"base share >=10k: {100*base:.1f}%   >=100k: {100*st.mean(x['v']>=1e5 for _,x in F):.1f}%")
out=[]
B=[[random.choice(ids) for _ in ids] for _ in range(150)]
for g,p in G.items():
    k=re.compile(p,re.I); D={c:(sum(bool(k.search(x['t'])) for x in v),sum(bool(k.search(x['t'])) and x['v']>=1e4 for x in v)) for c,v in C.items()}
    n=sum(a for a,_ in D.values()); h=sum(b for _,b in D.values()); ch=sum(a>0 for a,_ in D.values())
    if n<25: continue
    bs=sorted((sum(D[c][1] for c in b)/max(1,sum(D[c][0] for c in b))) for b in B)
    out.append((h/n,g,n,ch,bs[7],bs[142],sum(bool(k.search(x['t'])) and x['v']>=1e5 for _,x in F)/n))
for r in sorted(out,reverse=True): print(f"{100*r[0]:5.1f}%  [{100*r[4]:4.1f}-{100*r[5]:4.1f}]  >=100k {100*r[6]:4.1f}%  films {r[2]:4} channels {r[3]:4}  {r[1]}")
print("\nchannels with 15+ films whose best of the first 21 was 1k-10k (like us): later >=10k?")
a=b=0
for r in R:
    v=sorted(r['v'],key=lambda x:(x['ts'],-r['v'].index(x)))
    if len(v)>24:
        m=max(x['v'] for x in v[:21])
        if 1e3<=m<1e4: a+=1; b+=any(x['v']>=1e4 for x in v[21:])
print(b,"of",a)
