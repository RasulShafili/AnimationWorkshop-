"""python3 lp_places_review.py square [hill ...]"""
import sys
from pathlib import Path
from PIL import Image,ImageChops
import lp_places as P
from lp_places import LP,M
import la_cast as C

def review(n):
    key=n+':stop'
    m=LP.marks(key)
    print(n,LP.SL.check(['lp_'+n])[:4],flush=True)
    def actor(who,place,move):
        q=LP.at(key,place)
        if place=='other' and m['seats']:
            s=LP.seat(key,next(iter(m['seats'])))
            q=dict(x=s['x'],floor=s['floor'],scale=s['ppm']/C.PPM,seat=(s['x'],s['y']))
            move='sofa'
        return q['floor'],lambda c:M.draw(c,move,who,t=.21,d=1 if who=='BEN' else -1,**q)
    cast=dict(movers=[actor('BEN','hero','idle')],still=[actor('OMAR','other','idle')])
    if n=='aerial':cast={}
    out=Image.new('RGB',(1600,1350))
    for i,tod in enumerate(('night' if n=='warehouse' else 'day','stop','dusk' if n=='hill' else 'day' if n=='warehouse' else 'night')):
        sc=LP.Scene(n+':'+tod)
        a=LP.picture(sc,0,width=400,dust=0)
        b=LP.picture(sc,.73,width=400,dust=0)
        assert bool(ImageChops.difference(a,b).getbbox()) == (tod!='stop'),tod
        if n!='aerial':cast['movers']=[actor('BEN','hero','jog' if i==1 else 'idle')]
        if n=='hall' and i==1:
            def step(k,who):
                q=LP.high(key,k); q.pop('seat')
                return q['floor'],lambda c:M.draw(c,'jog' if who=='BEN' else 'idle',who,t=0,d=1,**q)
            cast=dict(movers=[step('step2','BEN')],still=[step('step5','ROSIE')])
        if n=='balcony' and i==1:
            q=LP.high(key,'girl'); q.pop('seat'); q['scale']*=.76
            cast['still'].append((q['floor'],lambda c:M.draw(c,'idle','ROSIE',t=0,d=1,**q)))
            cast['extra']=dict(bend=.6)
        im=LP.picture(sc,.3,width=800 if i else 1600,**cast)
        out.paste(im,((i==2)*800,900 if i else 0))
        del sc
    out.save(Path(__file__).parent/'assets'/('places_'+n+'.jpg'),quality=91)
    out.resize((640,540)).save('/tmp/lpplaces.jpg',quality=90)
if __name__ == "__main__":
    for n in sys.argv[1:]: review(n)
