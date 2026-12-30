"""Topic groups without borrowed characters. Films 3-60 d, not yet-hit channel first hit AND all films; empirical-Bayes shrink; split-half check."""
from base import *
from topics import *
import pickle
d=pickle.load(open(H+'ref/f.pkl','rb'));T,y,cid,F,pre,seen=d['T'],d['y'],d['cid'],d['F'],d['pre'],d['seen'];n=len(T)
bor=np.array([bool(BOR.search(t)) for t in T]); ly=np.array([np.log2(1+x['v']) for x in F]); nc=cid.max()+1
print('borrowed',bor.sum(),'10k',s(boot(np.bincount(cid[bor],y[bor],nc),np.bincount(cid[bor],minlength=nc))),'| rest',(~bor).sum(),'10k',s(boot(np.bincount(cid[~bor],y[~bor],nc),np.bincount(cid[~bor],minlength=nc))))
EX={"parent/sibling IS something (not trainer)":lambda t:FAMH(t) and not re.search(r"secretly.{0,12}train|train(ed|ing) you",t,I),
"family member secretly trains you":lambda t:re.search(FAM,t,I) and re.search(r"secretly.{0,12}train|train(ed|ing) you",t,I),
"raised by animals":lambda t:re.search(r"raised by.{0,12}(lion|tiger|wol|bear|leopard|gorilla|shark|snake|crocod|buffalo|dinosaur|elephant|penguin|dog|cat|ape|monkey|eagle|animal|bee|ant|spider|octopus)",t,I),
"raised by people / crowds / criminals":lambda t:re.search(r"raised by",t,I) and not re.search(r"lion|tiger|wol|bear|leopard|gorilla|shark|snake|crocod|buffalo|dinosaur|elephant|penguin|dog|cat|ape\b|monkey|eagle|animal",t,I),
"grew up in extreme place":lambda t:re.search(r"grew up (in|on|inside)|born (in|on|inside) ",t,I),
"marriage / wife / husband / roommate girl":lambda t:re.search(r"married|marry|wife|husband|roommate|pregnan",t,I),
"cold / mean / popular girl":lambda t:re.search(r"(cold|mean|popular|prett|quiet|scar|delinquent|rich)\w*( \w+)? girl|tsundere|yandere|ice queen",t,I),
"your crush":lambda t:re.search(r"crush",t,I),"best friend / homeboy":lambda t:re.search(r"best friend|homeboy|your friend",t,I),
"you become a girl / born a girl":lambda t:re.search(r"(turned|became|become|woke up|born|reborn|were).{0,12} (a )?(girl|woman)\b",t,I) and not re.search("popular|prett|crush",t,I),
"only / N days challenge (ate, slept, never left)":lambda t:re.search(r"for \d+ (days|years|hours)|only (ate|slept|drank)|\d+ days",t,I),
"dimension / size of world":lambda t:re.search(r"\d(\.\d)?D\b|dimension",t),"dinosaur / wild animal":lambda t:re.search(r"dinosaur|t-?rex|lion|tiger|shark|gorilla|wolf|wolves|bear\b",t,I),
"cop / mafia / assassin / hacker":lambda t:re.search(r"mafia|assassin|hacker|\bspy|gang|criminal|heist|\bcop\b|police|FBI|cartel",t,I),
"villain / hero school, no brand":lambda t:re.search(r"villain|superhero|hero\b|heroes",t,I),
"dragon / demon / god":lambda t:re.search(r"dragon|demon|\bgods?\b|devil",t,I),"gravity":lambda t:re.search(r"gravity",t,I),
"pretended weak / hidden power":lambda t:re.search(r"pretend|hid(ing|den)?\b.{0,20}(power|strength)|secretly (the )?(strong|best|power)",t,I)}
L={g:(lambda t,p=p:p.search(t)) for g,p in G.items() if g not in("any family word","raised by","family member is the hero (X is/was your mom...)","sleep / hours compilation","gender swap / turned girl/boy")}; L.update(EX)
half=np.array([hash_%2 for hash_ in np.random.default_rng(3).permutation(nc)])
C=lambda m,v:np.bincount(cid[m],v[m],nc)
O=[]
for g,f in L.items():
    m=np.array([bool(f(t)) for t in T])&~bor; q=m&pre
    if len(set(cid[m]))<15: print('too few channels',g,m.sum(),len(set(cid[m]))); continue
    k=[C(m,y),C(m,np.ones(n))]; a=boot(*k); b=boot(C(q,y),C(q,np.ones(n))); one=np.array([h/c for h,c in zip(*k) if c]); o=boot(one,np.ones(len(one)))
    hc=(k[0]>0).sum(); h=[k[0][half==i].sum()/max(1,k[1][half==i].sum()) for i in(0,1)]; top=k[0].max()/max(1,k[0].sum())
    O.append((o[0],o[1],o[2],g,m.sum(),len(one),hc,a,b,q.sum(),h,top,np.median([x['v'] for x,z in zip(F,m) if z])))
al=~bor;k=[C(al,y),C(al,np.ones(n))];one=np.array([h/c for h,c in zip(*k) if c]);print('ALL non-borrowed: one-vote-per-channel',s(boot(one,np.ones(len(one)))),'pre-hit',s(boot(C(al&pre,y),C(al&pre,np.ones(n)))))
print('topic | films ch hit-ch | 10k per film | one vote per channel | channel without a hit yet (n) | halves | biggest ch share | median')
for o in sorted(O,key=lambda o:-o[0]): print(f"{o[3][:52]:52} {o[4]:4} {o[5]:3} {o[6]:3} | {s(o[7])} | {s(o[:3])} | {s(o[8])} ({o[9]}) | {100*o[10][0]:.0f}/{100*o[10][1]:.0f} | {o[11]:.2f} | {o[12]:.0f}")
r=[(o[10][0],o[10][1]) for o in O]; from scipy.stats import spearmanr; print('split-half rank correlation of topics',spearmanr(*zip(*r)))
