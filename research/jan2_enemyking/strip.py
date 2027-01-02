"""Rows of frames: strip.py OUT t0:t1:step ..."""
import sys
from PIL import Image,ImageDraw
W,H=232,131;R=[]
for a in sys.argv[2:]:
    t0,t1,s=map(float,a.split(':'));R.append([t0+i*s for i in range(int((t1-t0)/s+1.001))][:8])
im=Image.new('RGB',(8*W,len(R)*(H+13)),'white');d=ImageDraw.Draw(im)
for y,r in enumerate(R):
    for x,t in enumerate(r):
        d.text((x*W+2,y*(H+13)+1),f'{t:.2f}',fill='black')
        im.paste(Image.open(f'longform25/enemyking/out/frames/{round(t*30):05d}.jpg').resize((W-2,H)),(x*W,y*(H+13)+12))
im.save(sys.argv[1],quality=88)
