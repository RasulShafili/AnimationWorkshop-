"""gm.py film outprefix chapter|all : rendered frames, 3 per shot (12,50,92%), 6 shots per sheet, 520 px each"""
import sys,os
sys.path[:0]=[os.path.expanduser('~/Desktop/Animations/longform25/pipeline')]
from PIL import Image,ImageDraw
from concurrent.futures import ThreadPoolExecutor
film=os.path.abspath(sys.argv[1]);out=sys.argv[2]
from filmkit import film as F,core
F.load(film);R=core.registry();fr=film+'/out/frames/'
chs=sys.argv[3:]
W,H=520,292
def one(a):
    ch,n,g=a;im=Image.new('RGB',(3*W,len(g)*(H+18)));d=ImageDraw.Draw(im)
    for r,s in enumerate(g):
        f0=int(s.start);nf=round(s.duration*30)
        for k,p in enumerate((.12,.5,.92)):
            x=Image.open(fr+f'{f0+int(p*(nf-1)):05d}.jpg');x.draft('RGB',(960,540));im.paste(x.resize((W,H)),(k*W,r*(H+18)))
        d.text((4,r*(H+18)+H+2),f"{s.action} {s.line['id']} {s.start/30:.1f}s +{s.duration:.1f}  {s.line['text'][:190]}",fill='yellow')
    im.save(f'{out}{ch}_{n:02d}.jpg',quality=88)
key=lambda s:s.action.split('_')[0] if '_' in s.action else s.line['id'].split('_')[0]
J=[]
for ch in sorted({key(s) for s in R.shots}):
    if chs and ch not in chs: continue
    q=[s for s in R.shots if key(s)==ch]
    J+=[(ch,i//6,q[i:i+6]) for i in range(0,len(q),6)]
with ThreadPoolExecutor(4) as e:list(e.map(one,J))
print(len(R.shots),len(J))
