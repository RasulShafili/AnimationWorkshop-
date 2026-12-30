import json,glob,statistics as st
from ages2 import now
import re
D={}
for f in glob.glob('chn/*.json')+glob.glob('ch/*.json'):
    r=json.load(open(f)); v=[x for x in r['v'] if x.get('ts') and x.get('d') and x['d']>=240]; a=[x for x in v if 3<=(now-x['ts'])/86400<=40]
    if len(a)>=4 and st.median(x['v'] or 0 for x in a)>=1e5 and any((now-x['ts'])/86400<9 for x in v) and sum(bool(re.search(r'\bif\b',x['t'],re.I)) for x in a)/len(a)>=.4: 
        i=r.get('id') or f.split('/')[-1][:-5]; D[i]=dict(id=i,name=r.get('name') or r.get('n') or i,median=int(st.median(x['v'] or 0 for x in a)))
D=sorted(D.values(),key=lambda x:-x['median']); json.dump(D,open('../../tools/wave_channels.json','w'),indent=0,ensure_ascii=False); print(len(D),[(x['name'],x['median']) for x in D[:60]])
