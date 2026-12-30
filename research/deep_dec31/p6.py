"""fair version: every picture/title appears ONCE per judge; ours hidden among normal hit-miss pairs"""
import json,random,os,re,subprocess,glob
from PIL import Image,ImageDraw,ImageFont
from ages2 import R,now
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): import b6
W=b6.W; H=os.path.expanduser('~/blindlab/'); random.seed(21); h=[];m=[]
for r in R:
    if r['age']>62: continue
    v=[x for x in r['v'] if 5<=(now-x['ts'])/86400<=33 and x['t'].isascii() and not W.search(x['t']) and not re.search(r'hours|sleep|breast|sex|part \d|/',x['t'],re.I) and 300<=x['d']<=1800]
    a=[x for x in v if x['v']>=3e4]; b=[x for x in v if x['v']<300]
    if a: h.append(random.choice(a))
    elif b: m.append(random.choice(b))
def g(x):
    f=f"th/{x['id']}.jpg"
    if not os.path.exists(f): subprocess.run(["curl","-sf","-m","20","-o",f,f"https://i.ytimg.com/vi/{x['id']}/mqdefault.jpg"])
from concurrent.futures import ThreadPoolExecutor
random.shuffle(m); m=m[:len(h)*2]
with ThreadPoolExecutor(10) as p: list(p.map(g,h+m))
h=[x for x in h if os.path.exists(f"th/{x['id']}.jpg")]; m=[x for x in m if os.path.exists(f"th/{x['id']}.jpg")]; print("hits",len(h),"misses",len(m))
O=[dict(id=x['id'],t=x['t'],f=[f"th/{x['id']}.jpg"]) for x in json.load(open('ch/UC_xu2znsq6bMu4XTtijAuuw.json'))['v'] if 'Hours' not in x['t']]
for f in ('gullrock','lunchchef','tensec','weakest','lend','wrongkid'):
    p=os.path.expanduser(f'~/Desktop/YouTube_uzun_videolar/{f}/'); O.append(dict(id=f,t=open(p+'title.txt').read().strip().split('\n')[0],f=[p+'thumbnail_1.png',p+'thumbnail_2.png']))
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); K={}
for j in range(1,7):
    hh,mm=random.sample(h,len(h)),random.sample(m,len(m)); P=[]
    for i,o in enumerate(O):
        k='hit' if (i+j)%2 else 'miss'; P.append(('ours',o,k,(hh if k=='hit' else mm).pop()))
    for _ in range(34): P.append(('ref',hh.pop(),'miss',mm.pop()))
    random.shuffle(P); rows=[];T=[];K[j]={}
    for i,(ty,a,k,b) in enumerate(P,1):
        q=f"{i:02}"; s=random.random()<.5; fa=a['f'][(j//2)%len(a['f'])] if ty=='ours' else f"th/{a['id']}.jpg"; fb=f"th/{b['id']}.jpg"
        K[j][q]=dict(type=ty,vs=k,a='A' if s else 'B',t=a['t'],img=os.path.basename(fa)); x,y=(a['t'],b['t']) if s else (b['t'],a['t']); T.append(f"{q}\n  A) {x}\n  B) {y}"); rows.append((q,)+((fa,fb) if s else (fb,fa)))
    d=H+f'fair{j}/'; os.makedirs(d,exist_ok=True); open(H+f'fair{j}_titles.txt','w').write('\n'.join(T))
    for i in range(0,len(rows),10):
        im=Image.new('RGB',(1420,1000),(15,15,15)); dr=ImageDraw.Draw(im)
        for n,(lab,x,y) in enumerate(rows[i:i+10]):
            X=(n%2)*710;Y=(n//2)*200
            for e,z in enumerate((x,y)): im.paste(Image.open(z).convert('RGB').resize((320,180)),(X+42+e*328,Y+8))
            dr.text((X+4,Y+80),lab,font=F,fill='yellow')
        im.save(d+f'{i+1:02}-{i+10:02}.jpg',quality=88)
json.dump(K,open('lead_only/fair_key.json','w')); print("pairs per judge",len(P),"ours",len(O))
