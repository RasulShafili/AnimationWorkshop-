"""Can AI learn the viewers' taste? train examples and held-out pairs from different channels. hit >=30k vs miss <300 views, no borrowed characters"""
import json,re,random,os,subprocess
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw,ImageFont
from ages2 import R,now
import b6
random.seed(99); H=os.path.expanduser('~/blindlab/'); W=b6.W
ch=[r for r in R if r['age']<=62]; random.shuffle(ch); cut=len(ch)//2; A,B=ch[:cut],ch[cut:]
def pool(L):
    h=[];m=[]
    for r in L:
        v=[x for x in r['v'] if 5<=(now-x['ts'])/86400<=33 and x['t'].isascii() and not W.search(x['t']) and not re.search('hours|sleep|breast|sex|part \d|/',x['t'],re.I) and 300<=x['d']<=1800]
        a=[x for x in v if x['v']>=3e4]; b=[x for x in v if x['v']<300]
        if a: h.append(random.choice(a)); 
        if b and not a: m.append(random.choice(b))
    return h,m
ha,ma=pool(A);hb,mb=pool(B); n=min(100,len(hb),len(mb)); print("train",len(ha),len(ma),"test",len(hb),len(mb)); hb,mb=random.sample(hb,n),random.sample(mb,n)
tr=[("HIT",x['t'],x['v']) for x in ha]+[("MISS",x['t'],x['v']) for x in random.sample(ma,min(len(ma),len(ha)+20))]; random.shuffle(tr)
open(H+'examples.txt','w').write('\n'.join(f"{k:4} {v:8} views | {t}" for k,t,v in tr)); key={};T=[]
def g(x):
    f=f"th/{x['id']}.jpg"
    if not os.path.exists(f): subprocess.run(["curl","-sf","-m","20","-o",f,f"https://i.ytimg.com/vi/{x['id']}/mqdefault.jpg"])
with ThreadPoolExecutor(8) as p: list(p.map(g,hb+mb+ha[:60]+ma[:60]))
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); os.makedirs(H+'pairs',exist_ok=True)
for i,(h,m) in enumerate(zip(hb,mb),1):
    s=random.random()<.5; a,b=(h,m) if s else (m,h); key[f"Q{i:03}"]=dict(ans='A' if s else 'B',hit=h,miss=m); T.append(f"Q{i:03}\n  A) {a['t']}\n  B) {b['t']}")
open(H+'pairs.txt','w').write('\n'.join(T)); json.dump(key,open('lead_only/pairs_key.json','w'))
def sheet(rows,fn):
    im=Image.new('RGB',(1420,len(rows)//2*200),(15,15,15)); d=ImageDraw.Draw(im)
    for k,(lab,a,b) in enumerate(rows):
        x=(k%2)*710; y=(k//2)*200
        for j,z in enumerate((a,b)):
            f=f"th/{z['id']}.jpg"
            if os.path.exists(f): im.paste(Image.open(f).convert('RGB').resize((320,180)),(x+42+j*328,y+8))
        d.text((x+2,y+80),lab,font=F,fill='yellow')
    im.save(H+'pairs/'+fn,quality=88)
Q=[(q[1:],)+((v['hit'],v['miss']) if v['ans']=='A' else (v['miss'],v['hit'])) for q,v in key.items()]
for i in range(0,n,10): sheet(Q[i:i+10],f"Q{i+1:03}-{i+10:03}.jpg")
ex=list(zip(ha[:60],ma[:60])); 
for i in range(0,60,10): sheet([("H M",a,b) for a,b in ex[i:i+10]],f"EXAMPLES_{i//10+1}.jpg")
print(n,"pairs ready, examples",len(tr))
