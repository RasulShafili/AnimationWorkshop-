"""Sound contacts next to their pictures: syncsheet.py FILM contacts.txt OUTPREFIX  (each contact: 4 frames before | on the sound)"""
import sys
from PIL import Image,ImageDraw
film,txt,out=sys.argv[1:4]
rows=[l.split() for l in open(txt) if l.strip()]
W,H,C,R=232,131,4,12
for s in range(0,len(rows),C*R):
    im=Image.new('RGB',(C*(2*W+8),R*(H+14)),'white');d=ImageDraw.Draw(im)
    for i,r in enumerate(rows[s:s+C*R]):
        t=float(r[2]);x=i%C*(2*W+8);y=i//C*(H+14)
        d.text((x+2,y+1),f"{r[0]} {t:.2f} {' '.join(r[3:])}",fill='black')
        for k,df in enumerate((-4,1)):
            n=max(0,round(t*30)+df)
            try:im.paste(Image.open(f'{film}/out/frames/{n:05d}.jpg').resize((W,H)),(x+k*W,y+13))
            except FileNotFoundError:pass
    im.save(f'{out}{s//(C*R)+1}.jpg',quality=88)
print(-(-len(rows)//(C*R)),'sheets')
