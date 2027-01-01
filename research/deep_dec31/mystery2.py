import re
src=open('mystery.py').read().split("G={")[0]; exec(src)
IP=re.compile(r"roblox|rainbow friends|poppy|scp|resident evil|dimitrescu|minecraft|fnaf|freddy|sonic|naruto|godzilla|obby|mod\b|garry|granny|huggy|backroom|pennywise|jason|gojo|harry potter|squid|anime|dad\b.*\|\s*scp|tails|goku|batman|marvel|one piece|siren head|granny",re.I)
W=[f for f in small if re.match(r"\W*(what if|pov|you |you're|your|in this|every|everyone)",f['t'],re.I) and not IP.search(f['t'])]
b=sum(f['v']>=10000 for f in W)/len(W); print('story films',len(W),'base %.1f%%'%(100*b))
SUP=re.compile(r"demon|ghost|haunt|curse|vampire|werewol|witch|devil|reaper|legend|god\b|zombie|monster|ju-on|slit|onna|spirit|magic",re.I)
T={'horror supernatural':lambda t:bool(SUP.search(t)),
'horror/mystery WITHOUT supernatural':lambda t:bool(re.search(r"horror|scary|creepy|nightmare|terrif|killer|stalk|kidnap|watching|missing|strange|weird|secret room|basement|3 ?am|at night|every night|rules|survive|trapped|locked|abandoned|don't (open|look|leave)|never (open|look|leave)",t,re.I)) and not SUP.search(t),
'locked / trapped / one place':lambda t:bool(re.search(r"locked|trapped|stuck (in|inside|on)|couldn't leave|can't leave",t,re.I)),
'  same, without crush':lambda t:bool(re.search(r"locked|trapped|stuck (in|inside|on)|couldn't leave|can't leave",t,re.I)) and not re.search('crush|girl|women',t,re.I),
'survive a night/place':lambda t:bool(re.search(r"surviv|last night|until (sunrise|morning)|overnight|abandoned",t,re.I)),
'someone is not who they say':lambda t:bool(re.search(r"pretend|disguis|secretly (a|an|the)\b|wasn't (really|your)|aren't|weren't|imposter|impostor|replaced|clone",t,re.I)),
'woke up / nobody remembers / vanished':lambda t:bool(re.search(r"woke up|remember|forgot|disappear|vanish|erased|nobody (knew|remember)",t,re.I)),
'banned / city law / strange town':lambda t:bool(re.search(r"banned|illegal|forbidden|(a|this) (city|town|village|school) (where|that|with)|only (human|person|kid|one)",t,re.I)),
'scariest/strangest person':lambda t:bool(re.search(r"scariest|creepiest|strangest|quiet(est)?|coldest",t,re.I)),
'last one left / alone':lambda t:bool(re.search(r"last (human|person|kid)|only (human|person|one) (left|awake)|alone",t,re.I))}
for k,fn in T.items():
    s=[f for f in W if fn(f['t'])]
    if not s: continue
    rel=[f['v']/f['m'] for f in s if f['m']>=50]
    print(f"\n{100*sum(f['v']>=10000 for f in s)/len(s):4.1f}% >10k | n={len(s):4} | channels {len({f['ch'] for f in s})} | 3x+ own level {100*sum(x>=3 for x in rel)/max(1,len(rel)):.0f}% | {k}")
    o=set()
    for f in sorted(s,key=lambda f:-f['v']):
        if f['ch'] in o: continue
        o.add(f['ch']); print(f"     {f['v']:>8} (usual {int(f['m'])}) {f['t'][:100]}")
        if len(o)==9: break
