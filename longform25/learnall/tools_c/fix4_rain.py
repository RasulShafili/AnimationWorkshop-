"""Verify the distant streaks at their expected screen positions in consecutive final JPEGs."""
import random
from pathlib import Path
from PIL import Image
root=Path(__file__).resolve().parents[1]
D=root.parents[1]/'research/cx_cp4'
for row in (D/'newindex').read_text().splitlines():
    sid,stage,action,n=row.split()
    if ':storm' not in stage or sid.startswith('c01') or action in ('live_counter','news_breaking'):
        continue
    n=int(n)
    scores=[]
    for f in [n,n+1]:
        im=Image.open(root/'out/frames'/f'{f:05}.jpg').convert('L')
        def contrast(t):
            rng=random.Random(91)
            vals=[]
            for i in range(315):
                speed=rng.uniform(850,1230)
                y=(rng.uniform(0,1160)+t*speed)%1160-55
                x=rng.uniform(-400,1940)+y*.32
                for q in [.006,.013,.02]:
                    u,v=int(x+speed*q*.32),int(y+speed*q)
                    if 10<u<1910 and 0<v<1080:
                        vals.append(im.getpixel((u,v))-(im.getpixel((u-5,v))+im.getpixel((u+5,v)))/2)
            return sum(vals)/len(vals)
        scores.append(round(contrast(f/30)-contrast((2*n+1-f)/30),2))
    print(sid,*scores,'OK' if min(scores)>2 else 'inspect')
