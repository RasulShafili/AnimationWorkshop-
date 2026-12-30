"""our thumbs / titles against random hits and random misses, same question as the calibrated test"""
import json,random,os,re,subprocess
from PIL import Image,ImageDraw,ImageFont
from ages2 import R,now
import b6; random.seed(12); H=os.path.expanduser('~/blindlab/'); W=b6.W
h=[];m=[]
for r in R:
    if r['age']>62: continue
    v=[x for x in r['v'] if 5<=(now-x['ts'])/86400<=33 and x['t'].isascii() and not W.search(x['t']) and not re.search('hours|sleep|breast|sex|part \d|/',x['t'],re.I) and 300<=x['d']<=1800]
    a=[x for x in v if x['v']>=3e4]; b=[x for x in v if x['v']<300]
    if a: h.append(random.choice(a))
    elif b: m.append(random.choice(b))
O=[dict(id=x['id'],t=x['t'],v=x['v'],f=f"th/{x['id']}.jpg") for x in json.load(open('ch/UC_xu2znsq6bMu4XTtijAuuw.json'))['v'] if 'Hours' not in x['t']]
for f in ('gullrock','lunchchef','tensec','weakest','lend','wrongkid','believe'):
    p=os.path.expanduser(f'~/Desktop/YouTube_uzun_videolar/{f}/'); q=[z for z in ('thumbnail.png','thumbnail.jpg') if os.path.exists(p+z)]
    if q: O.append(dict(id=f,t=open(p+'title.txt').read().strip().split('\n')[0],v=None,f=p+q[0]))
P=[]
for o in O:
    for k,L in (('hit',h),('miss',m)): P+=[(o,k,x) for x in random.sample(L,3)]
random.shuffle(P); 
def g(x):
    f=f"th/{x['id']}.jpg"
    if not os.path.exists(f): subprocess.run(["curl","-sf","-m","20","-o",f,f"https://i.ytimg.com/vi/{x['id']}/mqdefault.jpg"])
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(8) as p: list(p.map(g,[x for _,_,x in P]))
P=[z for z in P if os.path.exists(f"th/{z[2]['id']}.jpg")]; key={};T=[]; os.makedirs(H+'pairs2',exist_ok=True); F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',18); rows=[]
for i,(o,k,x) in enumerate(P,1):
    s=random.random()<.5; q=f"Z{i:03}"; key[q]=dict(ours='A' if s else 'B',vs=k,film=o['id'],t=o['t'],opp=x['t']); a,b=(o['t'],x['t']) if s else (x['t'],o['t']); T.append(f"{q}\n  A) {a}\n  B) {b}")
    fa,fb=(o['f'],f"th/{x['id']}.jpg") if s else (f"th/{x['id']}.jpg",o['f']); rows.append((q[1:],fa,fb))
open(H+'pairs2.txt','w').write('\n'.join(T)); json.dump(key,open('lead_only/pairs2_key.json','w'))
for i in range(0,len(rows),10):
    im=Image.new('RGB',(1420,1000),(15,15,15)); d=ImageDraw.Draw(im)
    for k,(lab,a,b) in enumerate(rows[i:i+10]):
        x=(k%2)*710; y=(k//2)*200
        for j,z in enumerate((a,b)): im.paste(Image.open(z).convert('RGB').resize((320,180)),(x+42+j*328,y+8))
        d.text((x+2,y+80),lab,font=F,fill='yellow')
    im.save(H+f'pairs2/Z{i+1:03}-{i+10:03}.jpg',quality=88)
print(len(rows),"pairs, films",len(O))
