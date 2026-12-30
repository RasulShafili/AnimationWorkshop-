import json,glob,re,datetime
D={}
for f in glob.glob('chn/*.json')+glob.glob('ch/*.json'):
    try: r=json.load(open(f))
    except Exception: continue
    for x in r.get('v',[]): D.setdefault(re.sub(r'\W+','',x['t'].lower()),[]).append((x['v'],x['ts'],r.get('n') or r.get('name') or r.get('title') or f,x['d'],x['id'],x['t'],r.get('subs')))
try:
    for x in json.load(open('disc.json'))if isinstance(json.load(open('disc.json')),list) else []: pass
except Exception: pass
P="""hidden|11.7|What If Your Body Adapted to Everything That Tried to Kill You?
hidden|6.0|What If You Were Reborn 1,000x Stronger?
hidden|1.3|What If You Were as Strong as Everyone on Earth Combined?
language|19.2|What If You Were Born With Gills and Lungs?
language|17.4|What If You Couldn't Breathe Air?
language|7.2|What If You Could Understand ANY Language?
nevermiss|6.2|What If You Had Infinite Luck in a MrBeast Video?
nevermiss|4.7|What If You Could Upgrade Anything to the Million-Dollar Version?
loser|5.1|What If You Grew Up in 1 Quadrillion Times Gravity?
heavier|2.2|What If You Were a MAFIA BOSS and Your MOM Was the COP?
sister|1.8|What If You Were GODZILLA Pretending to Be a Normal Student?
lastplace|1.6|What If You Played Tag With a Cheetah for 10 Years?
heavyhouse|4.8|What If You Became the Teacher at a Bully School?""".split('\n')
for p in P:
    a,b,t=p.split('|'); q=D.get(re.sub(r'\W+','',t.lower()),[])
    print(a,b+'%',t,'->',[(v,datetime.date.fromtimestamp(ts).isoformat(),str(n)[-30:],round(d/60,1)) for v,ts,n,d,*_ in sorted(q,reverse=True)[:3]] or 'not in our data')
