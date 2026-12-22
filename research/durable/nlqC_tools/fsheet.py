"""Contact sheets from RENDERED frames (out/frames): 9 pictures per page, first / 1/3 / 2/3 / last frame of every shot, spoken words below.
   run in the film folder:  python3 fsheet.py OUTPREFIX c05 | SHOTIDS...        (list file: /tmp/nlc/list.txt not needed)
   python3 fsheet.py --at OUT.jpg f1 f2 ...      chosen frame numbers, 9 per page"""
import sys, os
from PIL import Image, ImageDraw, ImageFont
W=533; H=300; F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf',12)
def page(items,dst):
    rows=-(-len(items)//3); im=Image.new('RGB',(W*3,(H+34)*rows),'#17181d'); d=ImageDraw.Draw(im)
    for i,(n,t1,t2) in enumerate(items):
        x,y=i%3*W,i//3*(H+34)
        p=f'out/frames/{n:05d}.jpg'
        im.paste(Image.open(p).convert('RGB').resize((W-3,H)),(x,y)); d.text((x+4,y+H+2),t1,fill='yellow',font=F); d.text((x+4,y+H+17),t2[:78],fill='white',font=F)
    im.save(dst,quality=87); print(dst,flush=True)
a=sys.argv[1:]
if a[0]=='--at':
    f=[(int(n),n,'') for n in a[2:]]
    for i in range(0,len(f),9): page(f[i:i+9],a[1].replace('.jpg',f'_{i//9}.jpg') if len(f)>9 else a[1])
else:
    sys.path.insert(0,'../pipeline')
    from filmkit import film,core,sheet
    film.load('.','out'); it=[]
    for s in core.registry().shots:
        if any(s.id.startswith(p) for p in a[1:]):
            n=s.stop-s.start-1
            for k in range(4):
                f=s.start+round(n*k/3); it.append((f,f'{s.id} f{f} +{(f-s.start)/30:.1f}/{s.duration:.1f}s {s.action}',(s.line["who"] or "N")+': '+sheet.spoken(s,30)))
    for i in range(0,len(it),9): page(it[i:i+9],f'{a[0]}_{i//9:02d}.jpg')
