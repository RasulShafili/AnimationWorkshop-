"""wordsheet.py FILM /ABS/OUT.jpg c01 c02 … : 2 frames per shot (30 %, 85 %) from the rendered frames, 4 shots a row, text under it"""
import sys,os,textwrap   # word against picture: look at every shot next to its sentence before packaging
P=os.path.expanduser('~/Desktop/Animations/longform25');f=sys.argv[1];sys.path[:0]=[P+'/pipeline'];os.chdir(P)
from filmkit import film
film.load(P+'/'+f)
from filmkit import core
from PIL import Image,ImageDraw
S=[s for s in core.registry().shots if s.action.startswith(tuple(sys.argv[3:]))]
W,H=300,169;C=4;R=(len(S)+C-1)//C;o=Image.new('RGB',(C*2*W+C*8,R*(H+44)),'white');d=ImageDraw.Draw(o);last=None
for i,s in enumerate(S):
    x=i%C*(2*W+8);y=i//C*(H+44)
    for j,k in enumerate((.3,.85)):
        p=f'{f}/out/frames/{int(s.start+k*s.duration*30):05d}.jpg'
        if os.path.exists(p):o.paste(Image.open(p).convert('RGB').resize((W,H)),(x+j*W,y))
    d.text((x+2,y+H+1),s.action+' '+f'{s.duration:.1f}s','red')
    if s.line['id']!=last:
        for q,t in enumerate(textwrap.wrap(s.line['text'],98)[:3]):d.text((x+(90 if q==0 else 2),y+H+1+13*q),t,'black')
    last=s.line['id']
o.save(sys.argv[2],quality=84);print(o.size,len(S))
