import json,random,os
from PIL import Image,ImageDraw,ImageFont
random.seed(77); H=os.path.expanduser('~/blindlab'); S=json.load(open('t1_pool.json'))
O=[s for s in S if s['kind']=='ours']; R=[s for s in S if s['kind']=='rival']
lo=[s for s in R if s['v']<1000]; mi=[s for s in R if 1000<=s['v']<50000]; hi=[s for s in R if s['v']>=100000]
def bag(L):
    while True:
        random.shuffle(L); yield from list(L)
bl,bm,bh=bag(lo),bag(mi),bag(hi); o1=O[:];random.shuffle(o1);o2=O[:];random.shuffle(o2)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',15); K={}; T=[]
def wrap(d,t,w):
    L=[];c=''
    for x in t.split():
        if d.textlength(c+' '+x,font=F)>w: L.append(c);c=x
        else: c=(c+' '+x).strip()
    return (L+[c])[:3]
for n,o in enumerate(o1+o2,1):
    I=[o]+[next(bl) for _ in range(4)]+[next(bm) for _ in range(3)]+[next(bh) for _ in range(4)]; random.shuffle(I)
    im=Image.new('RGB',(4*340+20,3*262+10),(15,15,15)); d=ImageDraw.Draw(im); c=f'P{n:02}'; K[c]={}
    T.append(f'{c}')
    for i,s in enumerate(I):
        L='ABCDEFGHIJKL'[i]; x,y=10+(i%4)*340,10+(i//4)*262; im.paste(Image.open(f"th/{s['id']}.jpg").convert('RGB').resize((320,180)),(x,y))
        for j,l in enumerate(wrap(d,L+') '+s['t'],316)): d.text((x,y+184+j*19),l,font=F,fill=(240,240,240))
        K[c][L]=s; T.append(f"  {L}) {s['t']}")
    im.save(f'{H}/panels/{c}.jpg',quality=90)
os.makedirs('lead_only',exist_ok=True); json.dump(K,open('lead_only/panels_key.json','w')); open(H+'/titles_only.txt','w').write('\n'.join(T))
# openings
import csv,shutil
It=[('ours',f[:-5],f'blind2/ours/{f}',f'blind2/ours/{f[:-5]}_sheet.jpg') for f in os.listdir('blind2/ours') if f.endswith('.json')]
kr={v['id']:v for v in json.load(open('../openings/lead_only/key.json')).values()}
It+=[(r['kind'],r['id'],f"../openings/rivals/{r['id']}.json",f"../openings/rivals/{r['id']}_sheet.jpg") for r in csv.DictReader(open('../openings/pairs.csv')) if os.path.exists(f"../openings/rivals/{r['id']}.json")]
titles={}
for x in json.load(open('ch/UC_xu2znsq6bMu4XTtijAuuw.json'))['v']: titles[x['id']]=x['t']
OT=dict(hidden='Strongest but Pretended',lastplace='Fastest Human',nevermiss='Never Missed',language='Every Language',loser='Every Time You Lost',youtuber="Famous YouTuber",rankzero='Ranked Zero',heavyhouse='100x Gravity',sayno='Said YES',nolook='Could Fly',heavier='100x Heavier',sister='Little Sister',giants='Giants',midnight='Midnight')
random.shuffle(It); key={}
for n,(k,i,j,s) in enumerate(It,1):
    c=f'X{n:02}'; w=json.load(open(j))['words']; t=kr[i]['title'] if k!='ours' else next(v for v in titles.values() if OT[i] in v)
    key[c]=dict(kind=k,id=i,title=t); im=Image.open(s).convert('RGB'); im=im.resize((2100,int(im.height*2100/im.width))); im.save(f'{H}/sheets/{c}.jpg',quality=85)
    L=[];cur=[]
    for a,b,x in w:
        if cur and (a-cur[-1][1]>.55 or cur[-1][2][-1:] in '.?!'): L.append(cur);cur=[]
        cur.append((a,b,x))
    if cur:L.append(cur)
    open(f'{H}/text/{c}.txt','w').write(f"title: {t}\n"+'\n'.join(f"{l[0][0]:6.1f} {' '.join(x[2] for x in l)}" for l in L if l[0][0]<125)+'\n')
json.dump(key,open('lead_only/open_key.json','w'),indent=0); print(len(K),'panels',len(key),'openings',{k:sum(v['kind']==k for v in key.values()) for k in ('ours','hit','flop')})
