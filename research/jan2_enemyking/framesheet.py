"""Sheet from RENDERED frames, evenly in time: framesheet.py FILM t0 t1 step OUT [cols] [w]"""
import sys
from PIL import Image,ImageDraw
f,a,b,st,out=sys.argv[1],*map(float,sys.argv[2:5]),sys.argv[5]
C=int(sys.argv[6]) if len(sys.argv)>6 else 8;W=int(sys.argv[7]) if len(sys.argv)>7 else 235;H=W*9//16
ts=[];t=a
while t<b:ts.append(t);t+=st
im=Image.new('RGB',(C*W,-(-len(ts)//C)*(H+12)),'white');d=ImageDraw.Draw(im)
for i,t in enumerate(ts):
    x,y=i%C*W,i//C*(H+12);d.text((x+2,y),f'{t:.1f}',fill='black')
    im.paste(Image.open(f'{f}/out/frames/{round(t*30):05d}.jpg').resize((W-2,H)),(x,y+12))
im.save(out,quality=88)
