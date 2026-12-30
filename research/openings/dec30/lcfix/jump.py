"""largest frame-to-frame move of every stroke/ball point of worm_man, travel 0 and 70"""
import sys,os
R='/home/rasul/Desktop/Animations/longform25';sys.path[:0]=[R+'/pipeline'];os.chdir(R)
from filmkit import film,core
film.load(R+'/lunchchef');core.registry()
import lc_kit as q,cairo,la_hands
c=cairo.Context(cairo.ImageSurface(1,50,50));rec=[]
os_=q.stroke;ob=la_hands.ball
import types
P=types.SimpleNamespace(draw=lambda *a,**k:None,_rgb=q.K._rgb);q.K=P
q.stroke=lambda c,p,col,w:rec.append((col,p))
la_hands.ball=lambda c,x,y,*a:rec.append(('ball',[(x,y)]))
for tr in (0,70):
    prev=None;best={};lowest=0;n=set()
    for f in range(0,121):
        rec.clear();q.worm_man(c,f/30,tr);n.add(len(rec))
        cur=[(k,[(x+tr*f/30,y) for x,y in p]) for k,p in rec]
        lowest=max(lowest,max(y for k,p in cur for x,y in p))
        if prev:
            for i,((k,p),(_,o)) in enumerate(zip(cur,prev)):
                for j,(a,b) in enumerate(zip(p,o)):
                    d=((a[0]-b[0])**2+(a[1]-b[1])**2)**.5
                    if d>best.get((i,k,j),(0,))[0]:best[i,k,j]=(round(d,1),f)
        prev=cur
    print(tr,'parts',n,'lowest centre',round(lowest,1),sorted(best.items(),key=lambda a:-a[1][0])[:7])
