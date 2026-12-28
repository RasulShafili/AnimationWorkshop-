"""PYTHONPATH=../pipeline python3 he_inside_test.py ward"""
import sys,cairo
from types import SimpleNamespace
from PIL import Image
import he_inside as P
from filmkit import film
film.load(".")
from filmkit.lib import Scene,_surface
cases={'ward':[
('',{}),(':day+grey',dict(patients=6)),(':night',dict(patients=1)),(':dusk',{}),
(':day+rain',dict(patients=6,curtain=.92)),(':night+show',dict(patients=4,puppets=True)),
('_left:day',dict(patients=2)),('_right:night',dict(patients=6)),
('_high:day+curtain',dict(curtain=.56,patients=4)),('_low:night',dict(patients=3))]}
cases["corridor"]=[("",dict(cart=1027,parrot=True)),(":night",dict(lift=1,actors=("lift","right"))),("_low:day",dict(cupboard=1,actors=("left","shelf"))),("_stairs:day",dict(actors=("step2","step6"))),("_desk:day",dict(actors=("left","reception"))),(":dusk",dict(lift=.55,cupboard=.4))]
cases["room"]=[(":day",dict(actors=("nurse","chair"),patient=P.K.extra(13,"elder","m"),awake=True)),(":night",dict(actors=("nurse","chair"),patient="BEN")),(":dusk",dict(actors=("visitor","chair2"))),("_high:day",dict(patient="BEN",actors=("left","chair")))]
cases["canteen"]=[("",dict(actors=("diner","cook"),peek=True)),(":day+prize",{}),(":day",dict(pot=False,prize=False)),("_low:dusk+prize",dict(actors=("diner","cook"),peek=True))]
def run(name):
    rows=cases[name]
    out=Image.new('RGB',(1600,450*((len(rows)+1)//2)))
    for i,(suffix,opt) in enumerate(rows):
        key='he_'+name+suffix
        bad=P.SL.check([key.split(':')[0]])
        assert not bad,bad
        assert P.walk(key)
        for v in P.SL.framings(key): assert P.camera(key,v)[2]>0
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,800,450)
        c=cairo.Context(sf); c.scale(1/3,1/3)
        c.set_source_surface(*_surface(P.bake(key).convert('RGBA'))); c.paint()
        s=Scene(c,SimpleNamespace(stage=key,duration=3.,line={},dialogue=False),.7,.7,{})
        opt=opt.copy()
        for j,m in enumerate(opt.pop('actors',('left','right'))):
            who=P.K.extra(711,'adult','f') if j else (P.K.extra(97,'teen') if opt.get('patient')=='BEN' else 'BEN')
            if m in P.marks(key)['seats']: s.seat(who,'sofa' if m in ('chair2','shelf') else 'table',m,d=1 if m=="diner" else -1)
            else: s.on(who,'idle',m,d=1-2*j)
        P.live(s,**opt); s.flush(); sf.flush()
        out.paste(Image.frombytes('RGB',(800,450),bytes(sf.get_data()),'raw','BGRX'),(800*(i%2),450*(i//2)))
    out.save('assets/placesA_'+name+'.jpg',quality=91)
    print(name,len(rows),'ok')
if __name__=='__main__': run(sys.argv[1])
