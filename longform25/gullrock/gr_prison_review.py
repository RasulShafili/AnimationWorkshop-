"""Run from gullrock with PYTHONPATH=../pipeline python3 gr_prison_review.py cell"""
import sys
from PIL import Image
import gr_prison as P
import gr_people
from gr_prison import M,A,SL
def review(name,cases):
    sheet=Image.new('RGB',(1600,450*((len(cases)+1)//2)))
    for i,(suffix,opts) in enumerate(cases):
        key='gr_'+name+':'+suffix
        layers=[]
        def put(y,fn): layers.append((y,A.layer(fn)))
        P.actions['gr_'+name](put,1.3,*SL.parse(key)[1:3],**opts)
        for x,d,who in [(901,1,'BEN'),(1499,-1,'OMAR')]:
            if opts.get("mood"): continue
            if '+breakfast' in key or suffix=='day+reverse':
                seat=('bench_l' if d==1 else 'bench_r') if name=='hall' else ('ben' if d==1 else 'arthur')
                who='BEN' if d==1 else 'ARTHUR'
                place=A.on_seat(SL,key,seat,who)
                put(A.seat_y(who,place),lambda c,who=who,place=place:M.draw(c,'sofa',who,**place))
                continue
            f=1280 if '+window' in key else 1100
            put(f,lambda c,x=x,d=d,who=who:M.draw(c,'idle',who,d=d,**A.on_floor(SL,key,x,f)) if f==1100 else M.draw(c,'idle',who,x=x,floor=1640,d=d,scale=3))
        im=SL.paint(key,cast=layers)
        sheet.paste(im.resize((800,450),Image.Resampling.LANCZOS),(800*(i%2),450*(i//2)))
    sheet.save('assets/placesA_'+name+'.jpg',quality=92)
cases={'cell':[('sunrise',{}),('day+reverse',dict(suitcase=False)),('night+bed',{}),('storm+side',dict(lamp_on=False)),('sunrise+outside',dict(open=1)),('night+window',dict(open=.7))]}
cases["hall"]=[("sunrise",dict(mood="line")),("day",dict(mood="read",days=4)),("day",dict(mood="hostile",days=3,hide=[211])),("day",dict(mood="listen",days=None,scarf=True)),("day",dict(mood="look_left",days=365)),("day+stairs",dict(door_open=.5)),("day+breakfast",dict(wipe=1)),("day+board",dict(days=9,minute=56,hour=6))]
cases["yard"]=[("storm",dict(fall=u)) for u in (0,.5,.64,.71,.81,1)]+[("storm+hole",dict(beam=True)),("sunrise+fog",dict(hour=6,minute=45)),("sunrise+hole",dict(mood="line",hide=[2])),("day+hole",dict(gate=1,state="dry"))]
cases["corridor"]=[("night+gallery",{}),("day",dict(open=.6)),("storm",dict(removed=[0,1,2])),("day+bare",{})]
cases["rock"]=[("night",{}),("sunrise+cliff",dict(open=1,gulls=120)),("storm",{}),("storm+landing",dict(beam=True)),("sunrise+fog",{}),("day",dict(cover=False))]

def collapse():
    sheet=Image.new('RGB',(1599,900))
    for i,p in enumerate((0,.36,.56,.66,.72,.78,.84,.92,1)):
        layers=[]
        P.yard_live(lambda y,f:layers.append((y,A.layer(f))),5*p,'storm',(),fall=p)
        im=SL.paint('gr_yard:storm',cast=layers)
        sheet.paste(im.resize((533,300),Image.Resampling.LANCZOS),(533*(i%3),300*(i//3)))
    sheet.save('assets/grfixA_fall.jpg',quality=95)
if __name__=="__main__":
    name=sys.argv[1]
    review(name,cases[name])
    if name=="yard": collapse()
