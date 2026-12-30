"""What separates new channels that broke out? random sample chn/, oldest film <=35 d, >=8 long films"""
import statistics as st,re,collections
from ages2 import R,now
q=lambda L,p:sorted(L)[min(len(L)-1,int(len(L)*p))]
Y=[r for r in R if r['age']<=35 and r['k']>=8]; HI=[r for r in Y if r['mx']>=1e5]; MI=[r for r in Y if 1e4<=r['mx']<1e5]; LO=[r for r in Y if r['mx']<1e4]
print("young channels, 8+ films:",len(Y),"| >=100k:",len(HI),"| 10-100k:",len(MI),"| below 10k:",len(LO))
def f(name,fn):
    print(f"{name:44}"+"  ".join(f"{n} {st.median(map(fn,G)):8.2f}" for n,G in (("HIT",HI),("MID",MI),("NONE",LO))))
f("films so far",lambda r:r['k']); f("films per day",lambda r:r['k']/max(1,r['age']+3)); f("median length (min)",lambda r:st.median(x['d'] for x in r['v'])/60)
f("title length (chars)",lambda r:st.median(len(x['t']) for x in r['v'])); f("share of titles with ALLCAPS word",lambda r:st.mean(bool(re.search(r'\b[A-Z]{4,}\b',x['t'])) for x in r['v']))
f("share starting 'What If You(r)'",lambda r:st.mean(bool(re.match(r'what if you',x['t'],re.I)) for x in r['v'])); f("share with a number",lambda r:st.mean(bool(re.search(r'\d',x['t'])) for x in r['v']))
f("share crush/girl/bully/romance",lambda r:st.mean(bool(re.search(r'crush|girl|bully|kiss|date|love',x['t'],re.I)) for x in r['v']))
f("top film / all views",lambda r:r['mx']/max(1,r['tot'])); f("films under 1000 views, share",lambda r:st.mean(x['v']<1000 for x in r['v']))
# which film (in upload order) was the first to pass
for th in (1e4,1e5):
    I=[]
    for r in Y:
        v=sorted(r['v'],key=lambda x:(x['ts'],-r['v'].index(x)))   # oldest first
        for i,x in enumerate(v,1):
            if x['v']>=th: I.append(i); break
    print(f"first film >= {int(th):,} was number (q10/25/50/75/90): {[q(I,p) for p in (.1,.25,.5,.75,.9)]}  n {len(I)}; still none after film 21 -> later success: {sum(i>21 for i in I)} of {sum(1 for r in Y if r['k']>21 and not any(x['v']>=th for x in sorted(r['v'],key=lambda x:x['ts'])[:21]))}")
# hazard: per film chance for a channel without a hit yet
haz=collections.defaultdict(lambda:[0,0])
for r in Y:
    v=sorted(r['v'],key=lambda x:(x['ts'],-r['v'].index(x)))
    for i,x in enumerate(v,1):
        b=(i-1)//5; haz[b][0]+=1
        if x['v']>=1e4: haz[b][1]+=1; break
print("chance that the NEXT film is the first >=10k, by film number:",{f"{b*5+1}-{b*5+5}":f"{100*h/n:.1f}% (n {n})" for b,(n,h) in sorted(haz.items()) if n>60})
# what were the first hits
print("\nfirst >=100k film of young random channels:")
for r in sorted(HI,key=lambda r:-r['mx'])[:60]:
    v=sorted(r['v'],key=lambda x:(x['ts'],-r['v'].index(x))); i,x=next((i,x) for i,x in enumerate(v,1) if x['v']>=1e5); print(f"  {x['v']/1e3:6.0f}k film#{i:3} of {r['k']:3} {x['d']/60:4.0f}m | {x['t'][:90]} | {r['n'][:20]}")
