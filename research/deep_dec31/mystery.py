import json,glob,re,statistics as st
F=[];seen=set()
for p in glob.glob('ch/*.json')+glob.glob('chn/*.json'):
    try:d=json.load(open(p))
    except Exception: continue
    vs=[v for v in d.get('v',[]) if v.get('v') is not None and (v.get('d') or 0)>=240]
    if len(vs)<3: continue
    m=st.median(v['v'] for v in vs)
    for v in vs:
        if v['id'] in seen: continue
        seen.add(v['id']); F.append(dict(ch=d['name'],m=m,**v))
print('films',len(F)); small=[f for f in F if f['m']<20000]
base=sum(f['v']>=10000 for f in small)/len(small); print('small-channel films',len(small),'over 10k %.1f%%'%(100*base))
G={
'horror words':r"\b(horror|scary|creepy|haunted|nightmare|terrif\w+|cursed|curse|monster|killer|ghost)\b",
'secret of parents/family':r"\b(parents|mom|dad|mother|father|family|brother|sister|grand\w+)\b.*\b(hid|hiding|hidden|secret\w*|lied|lying|not your|weren't|replaced|fake|imposter|impostor)\b",
'replaced / copy / not real':r"\b(replaced|clone|imposter|impostor|look ?alike|double|twin|copy of you|not real|wasn't real|fake)\b",
'rules / never':r"\b(rules?|never (open|look|leave|go)|don't (open|look|leave)|forbidden|not allowed)\b",
'door / room / basement':r"\b(door|basement|attic|room|hallway|elevator|stairs|floor)\b",
'mirror / reflection / shadow':r"\b(mirror|reflection|shadow)\b",
'missing / vanished / erased':r"\b(missing|vanish\w*|disappear\w*|erased|gone|forgot you|remembered you)\b",
'town / village mystery':r"\b(town|village|neighbou?rhood|island)\b",
'everyone knows / secret':r"\b(everyone|everybody|whole (town|school|class|world))\b.*\b(secret\w*|knew|know|hiding|lied|lying|pretend\w*|except you)\b",
'stuck / trapped / loop':r"\b(stuck|trapped|escape\w*|locked|loop|reliv\w+|survive[d]?)\b",
'kidnapped / stalker / hunted':r"\b(kidnap\w*|stalk\w*|hunt(ed|ing)|followed|watching you|chased)\b",
'serial killer/murder':r"\b(murder\w*|serial|killer|assassin|crime)\b",
'after death/asylum/prison':r"\b(asylum|prison\w*|orphan\w*|hospital|cult)\b",
'night / midnight / 3am':r"\b(night|midnight|3 ?am|dark|sleep\w*|dream\w*)\b"}
R=[]
for k,r in G.items():
    r=re.compile(r,re.I); s=[f for f in small if r.search(f['t'])]; a=[f for f in F if r.search(f['t'])]
    if len(s)<8: continue
    rel=[f['v']/max(f['m'],1) for f in s if f['m']>=50]
    R.append((sum(f['v']>=10000 for f in s)/len(s),len(s),k,st.median(rel) if rel else 0,sum(x>=3 for x in rel)/max(1,len(rel)),a))
for h,n,k,med,r3,a in sorted(R,reverse=True,key=lambda x:x[0]):
    print(f"\n{100*h:4.1f}% >10k | n={n:4} | own-level x{med:.2f}, 3x+ {100*r3:.0f}% | {k}")
    for f in sorted([f for f in a if f['m']<100000],key=lambda f:-f['v']/max(f['m'],300))[:5]: print(f"     {f['v']:>8} (usual {int(f['m'])}) {f['t'][:95]}")
