"""sh.py OUT mode ids... : modes four (4 frames/shot, 9 px tall tiles) | cuts | near id@frac | full id@frac"""
import sys
sys.path.insert(0,'../pipeline')
from pathlib import Path
from filmkit import film; film.load(Path('.').resolve())
from filmkit import core
from PIL import Image, ImageDraw, ImageFont
S=core.registry().shots; by={s.id:s for s in S}
D=Path('out/frames') if not __import__('os').environ.get('FR') else Path(__import__('os').environ['FR'])
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',14)
def im(n,w):
    p=D/f'{n:05d}.jpg'
    if not p.exists(): p=Path('out/frames')/f'{n:05d}.jpg'
    return Image.open(p).convert('RGB').resize((w,w*9//16),Image.LANCZOS)
out,mode,*ids=sys.argv[1:]
rows=[]
if mode=='list':
    for s in S:
        if s.id.startswith(('c07','c08')): print(s.id,s.action,s.start,s.stop,round(s.duration,2),s.stage,s.camera)
    sys.exit()
for a in ids:
    i,_,fr=a.partition('@')
    for s in [s for s in S if s.id.startswith(i)]:
        n=s.stop-s.start
        if mode=='four': f=[s.start+int(n*x) for x in (.04,.34,.66,.97)]
        elif mode=='cuts': f=[s.start-1,s.start,s.start+3,s.stop-1]
        elif mode=='near': b=s.start+round(float(fr)*30); f=[b+3*k for k in range(-4,4)]
        elif mode=='seq': f=[s.start+int((n-1)*k/7) for k in range(8)]
        else: f=[s.start+round(float(fr)*30)]
        rows.append((s,f))
cols=len(rows[0][1]) if mode!='full' else 1
per=4 if cols==8 else cols
W=1600//per if mode!='full' else (800 if len(rows)>1 else 1600)
if mode=='full':
    H=W*9//16+18; r=-(-len(rows)//2); pg=Image.new('RGB',(1600,r*H))
    d=ImageDraw.Draw(pg)
    for k,(s,f) in enumerate(rows):
        x,y=(k%2)*W,(k//2)*H; pg.paste(im(f[0],W),(x,y+18)); d.text((x+4,y+1),f'{s.id} {f[0]} u={(f[0]-s.start)/30:.2f}',font=F,fill='yellow')
else:
    h=W*9//16; sub=cols//per; H=h*sub+20; pg=Image.new('RGB',(1600,H*len(rows))); d=ImageDraw.Draw(pg)
    for k,(s,f) in enumerate(rows):
        y=k*H
        txt=' '.join(w[2] for w in s.line['words'] if s.start/30-.1<=w[0]<s.stop/30)
        d.text((4,y+1),f'{s.id} {s.start}-{s.stop} {s.duration:.1f}s [{s.line["who"]}] {txt}',font=F,fill='yellow')
        for j,n in enumerate(f): pg.paste(im(n,W),((j%per)*W,y+20+(j//per)*h))
pg.save(out,quality=88)
