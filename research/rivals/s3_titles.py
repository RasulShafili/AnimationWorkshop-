import json,re,statistics as st,collections,math
C=json.load(open("channels.json")); A=[]
skip=re.compile(r"aumsum|peekaboo|^what if$|science|toi|slot studio",re.I)
for c in C:
    if skip.search(c["name"] or "") or c["med"]<50 or c["n"]<10: continue
    for v in c["videos"]:
        if v["k"]>=2: A.append(dict(v,x=v["v"]/c["med"],ch=c["name"],m=c["med"]))
print(len(A),"videos",len({a["ch"] for a in A}),"channels; hit = 4x own channel median; base",round(100*sum(a["x"]>=4 for a in A)/len(A),1),"%")
def row(n,f):
    B=[a for a in A if f(a)]
    if len(B)<25: return None
    h=100*sum(a["x"]>=4 for a in B)/len(B); fl=100*sum(a["x"]<=.25 for a in B)/len(B); return (h,n,len(B),len({b["ch"] for b in B}),round(st.median(b["x"] for b in B),2),fl)
R=lambda p:(lambda a:re.search(p,a["t"],re.I))
T={"infinite IQ/genius":r"infinite iq|genius|smartest","pretended/secretly/hid":r"pretend|secretly|\bsecret|hiding|\bhid\b|undercover","weak/zero/last/worst":r"weakest|ranked|\bzero\b|\blast\b|worst|useless","raised by":r"raised by|grew up|adopted","reborn/reincarn":r"reborn|reincarn|born (with|as|in)","strongest/stronger":r"strong","gravity":r"gravity","every day/time/night":r"every (day|night|time|hour|year|second)","number (digits)":r"\d","years/days span":r"\d+[, ]*\d* (years|days|hours)","school/class":r"school|class|kindergarten|teacher","family":r"mom|dad|sister|brother|grandma|parents|family|grand","crush/girl/romance":r"crush|girl|marr|love|wife","billionaire/money":r"billionaire|rich|money|millionaire","prison":r"prison|jail","island/stranded":r"island|stranded|trapped","god/gods":r"\bgods?\b","animal/monster":r"monster|dragon|wolves|animal|zombie|shark","time/past/future":r"time (stop|travel|loop)|past|future|woke up","invisible":r"invisib","fly/flying":r"\bfl(y|ying)\b","powers":r"power","only you/except":r"only (one|you|human|person|kid)|except","but twist":r"\bbut\b","ellipsis":r"…|\.\.\.","CAPS word":None,"starts What If":r"^what if","In this world/town":r"in this (world|town)","first person I":r"^(i|my)\b","copy/steal":r"copy|steal","luck":r"luck","never":r"\bnever\b","pain/hurt/death":r"pain|die|death|kill|immortal","body size":r"giant|tiny|shrink|size|taller","sleep":r"sleep","everyone":r"every(one|body)|nobody|no one"}
L=[]
for n,p in T.items(): L.append(row(n,R(p) if p else (lambda a:re.search(r"\b[A-Z]{4,}\b",a["t"]))))
for lo,hi in ((0,30),(30,45),(45,60),(60,75),(75,101)): L.append(row(f"title length {lo}-{hi}",lambda a:lo<=len(a["t"])<hi))
for lo,hi in ((3.3,6),(6,8),(8,10),(10,13),(13,18),(18,25),(25,60)): L.append(row(f"film {lo}-{hi} min",lambda a:lo*60<=a["d"]<hi*60))
print("hit% | feature | videos | channels | median x | flop%")
for r in sorted([l for l in L if l],reverse=True): print(f"{r[0]:5.1f} | {r[1]:26} | {r[2]:5} | {r[3]:4} | {r[4]} | {r[5]:.0f}")
print("\nTOP 45 by x (>=100k)")
for a in sorted([a for a in A if a["v"]>=100000],key=lambda a:-a["x"])[:45]: print(f'{a["x"]:6.0f}x {a["v"]/1e3:6.0f}k {a["d"]//60:3}m #{a["k"]:2} {a["ch"][:16]:16} | {a["t"][:90]}')
