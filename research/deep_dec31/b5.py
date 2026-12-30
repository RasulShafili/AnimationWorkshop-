"""supply vs demand by topic: how many films were made (random sample, 31 d), median views, share under 100 views"""
import re,statistics as st
from ages2 import R,now
G={"infinite/high IQ":r"\bIQ\b","stronger / strongest / weights":r"strong|weights|gravity|muscle","secretly trained":r"secretly.{0,12}train|train.{0,12}secret","reborn":r"reborn","every day / every time":r"every (time|day)","crush":r"crush","raised by":r"raised by","bully":r"bull(y|ies)","school":r"school|teacher","pretending / secretly a":r"pretend|secretly a\b","turned into / became a":r"turned into|became a\b|become a\b","elevator / stuck":r"elevator|escalator|stuck in","mafia":r"mafia","animals":r"animal|\bdog\b|\bcat\b|wolf|wolves|lion","unwanted / abusive / poor child":r"unwanted|abusive|orphan|homeless|adopted|foster","parents / siblings":r"your (mom|dad|parents|brother|sister|twin)","billionaire":r"billionaire|rich"}
F=[(r['id'],x) for r in R for x in r['v'] if 3<=(now-x['ts'])/86400<=33 and not re.search(r"SCP|onna|naruto|gojo|pok|jujutsu|urban legend",x['t'],re.I)]
print("films",len(F)); O=[]
for g,p in G.items():
    a=[(c,x['v']) for c,x in F if re.search(p,x['t'],re.I)]; v=[y for _,y in a]
    O.append((sum(y>=1e4 for y in v)/len(v),g,len(v),len({c for c,_ in a}),st.median(v),sum(y<100 for y in v)/len(v),sum(y>=1e5 for y in v)/len(v)))
for o in sorted(O,reverse=True): print(f"{o[1]:34} films {o[2]:5} channels {o[3]:4} median {o[4]:6.0f}  <100 views {100*o[5]:3.0f}%  >=10k {100*o[0]:4.1f}%  >=100k {100*o[6]:4.1f}%")
