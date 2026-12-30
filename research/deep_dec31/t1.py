"""download thumbnails: ours (all 20 films) + random recent niche films, for the blind choice test"""
import json,glob,os,random,re,subprocess,time
from concurrent.futures import ThreadPoolExecutor
random.seed(31); now=time.time(); os.makedirs('th',exist_ok=True)
k=re.compile(r"\bwhat if\b.*\b(you|your|everyone|nobody)\b|\bif you (were|had|could)\b",re.I)
cut=re.compile(r"hours|sleep|compilation|full movie|#short",re.I)
ours=[dict(id=x['id'],t=x['t'],v=x['v'],kind='ours') for x in json.load(open('ch/UC_xu2znsq6bMu4XTtijAuuw.json'))['v'] if not cut.search(x['t'])]
P=[]
for f in glob.glob('chn/*.json')+glob.glob('ch/*.json'):
    c=json.load(open(f)); 
    if c['id']=='UC_xu2znsq6bMu4XTtijAuuw': continue
    v=[x for x in c['v'] if x['v'] is not None and x['ts'] and 2<=(now-x['ts'])/86400<=31 and 240<=(x['d'] or 0)<=1800 and k.search(x['t']) and not cut.search(x['t']) and x['t'].isascii()]
    random.shuffle(v); P+=[dict(id=x['id'],t=x['t'],v=x['v'],ch=c['name'],kind='rival') for x in v[:2]]
lo=[p for p in P if p['v']<1000]; mid=[p for p in P if 1000<=p['v']<50000]; hi=[p for p in P if p['v']>=100000]
print(len(P),"low",len(lo),"mid",len(mid),"high",len(hi))
n=130; S=random.sample(lo,min(n,len(lo)))+random.sample(mid,min(60,len(mid)))+random.sample(hi,min(n,len(hi)))+ours
def g(s): 
    f=f"th/{s['id']}.jpg"
    if not os.path.exists(f): subprocess.run(["curl","-sf","-m","20","-o",f,f"https://i.ytimg.com/vi/{s['id']}/mqdefault.jpg"])
with ThreadPoolExecutor(8) as p: list(p.map(g,S))
S=[s for s in S if os.path.exists(f"th/{s['id']}.jpg")]; json.dump(S,open('t1_pool.json','w'),indent=0); print(len(S),"thumbs ok; ours",sum(s['kind']=='ours' for s in S))
