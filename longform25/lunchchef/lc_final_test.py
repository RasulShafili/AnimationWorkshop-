"""Run with PYTHONPATH=../pipeline python3 lc_final_test.py stadium"""
import sys
from types import SimpleNamespace
from PIL import Image
import cairo
import lc_final as F
from filmkit.lib import Scene,_surface

cases={'stadium':[('pitch',{}),('high',dict(blue=1)),('mic',dict(screen=lambda c:F.M.draw(c,'idle','BEN',1200,870,scale=2.1))),('steps',dict(phones=.5)),
 ('row9',dict(spoons=.23)),('row30',dict(cry=1)),('mic',dict(phones=.005)),('mic',dict(phones=1)),
 ('door',{}),('pitch',dict(spoons=.45,cry=.6))]}
cases["station"]=[("stairs",{}),("wide",dict(depart=.26)),("wide",dict(depart=.50)),("wide",dict(depart=.83,clock="20:00")),("bench",dict(parked=True,depart=1,clock="20:00")),("bench",dict(parked=True,depart=1,clock="07:12",sunrise=True))]
cases["train"]=[("wide",{}),("seated",dict(speed=680)),("seated",dict(stop=True)),("seated",dict(stop=True,sunrise=True))]
cases["bus"]=[(view,dict(state=state,**(dict(riders=("GUS","BELL" if state=="wedding" else "BEN")) if view=="outside" else {}))) for state in ("normal","racing","wedding") for view in ("inside","outside")]
cases["bus"] += [("inside",dict(state="racing",door=d)) for d in (1,.45)]
for place in ("station","train","bus"):
    cases[place] += [("high",dict(state="racing") if place=="bus" else {}),("high",dict(state="normal") if place=="bus" else dict(sunrise=True))]
def check(name):
    from filmkit import film
    film.current=lambda:SimpleNamespace(cfg={"render":{}})
    key='lc_'+name
    assert not F.SL.check([key]),F.SL.check([key])
    assert F.walk(key) and F.marks(key)['stand']
    for v in F.SL.framings(key): assert F.camera(key,v)[2]>0
    import lc_people
    sheet=Image.new('RGB',(1600,450*((len(cases[name])+1)//2)))
    base=_surface(F.bake(key).convert('RGBA'))
    for i,(view,opts) in enumerate(cases[name]):
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,800,450)
        c=cairo.Context(sf)
        c.scale(1/3,1/3)
        c.set_source_surface(*base); c.paint()
        s=Scene(c,SimpleNamespace(stage=key,duration=3.,line={},dialogue=False),.4,.4,{})
        F.live(s,view=view,**opts)
        pair={'seated':'omar walter','bench':'bench end','stairs':'first last','row9':'s2 s4','row30':'s2 s4','mic':'mic right','steps':'top foot','high':'deck ladder'}.get(view,'left right')
        people=('BEN',F.K.extra(717,'teen'))
        if name=='train':
            people=('OMAR','WALTER')
        if name=='bus':
            people=('GUS','BELL' if opts['state']=='wedding' else 'BEN')
            pair='' if view=='outside' else 'left right' if opts['state']=='wedding' else 'driver passenger'
        if view=="high" and name!="stadium": pair="near_l near_r"
        for who,m in zip(people,pair.split()):
            if m in F.marks(key)['seats']: s.seat(who,'sofa',m,over={'reach':{'l':(-.195,-.42),'r':(.195,-.42)}} if m=='driver' else {})
            else: s.on(who,'idle',m,over=lc_people.wardrobe(who,'wedding') if opts.get('state')=='wedding' else {})
        s.flush(); sf.flush()
        sheet.paste(Image.frombytes('RGB',(800,450),bytes(sf.get_data()),'raw','BGRX'),(800*(i%2),450*(i//2)))
    sheet.save('assets/placesC_'+name+'.jpg',quality=93)
    print(name,'ok')
if __name__=='__main__': check(sys.argv[1])
