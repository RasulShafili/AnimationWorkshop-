# lead QA: 2 frames per shot (25 % / 80 %), 12 cells per sheet at 480 px
import json,sys,os
from concurrent.futures import ThreadPoolExecutor
from PIL import Image,ImageDraw
d=json.load(open('out/d/shots.json')); L=list(d.values()) if isinstance(d,dict) else d
def g(s):
    if isinstance(s,dict):
        i=s.get('id') or s.get('name') or s.get('key'); a=s.get('f0',s.get('start',s.get('a'))); b=s.get('f1',s.get('stop'))
    else: i,a,b=s[:3]
    return i,a,b
S=[g(s) for s in L]; print(len(S),S[:2],S[-1])
N=10
def mk(k):
    im=Image.new('RGB',(4*480,5*290),'white'); dr=ImageDraw.Draw(im)
    for j,(i,a,b) in enumerate(S[k*N:k*N+N]):
        for m,q in enumerate((.25,.85)):
            f=int(a+(b-a)*q); p='out/frames/%05d.jpg'%f
            t=Image.open(p); t.draft('RGB',(960,540)); t=t.resize((478,269)); c=(j%2)*2+m
            im.paste(t,(c*480,j//2*290+18)); dr.text((c*480+4,j//2*290+3),f'{i} f{f}',fill='black')
    im.save('out/lead2/s%02d.jpg'%k,quality=88)
with ThreadPoolExecutor(3) as ex: list(ex.map(mk,range((len(S)+N-1)//N)))
