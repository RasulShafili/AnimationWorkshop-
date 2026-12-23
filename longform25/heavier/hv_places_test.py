"""PYTHONPATH=../pipeline python3 hv_places_test.py kitchen"""
import sys
from pathlib import Path
import cairo
from PIL import Image
import hv_places as P
from filmkit.lib import Scene, _surface, plates
from filmkit import film
from types import SimpleNamespace

cases={}
def check(name):
    base="hallway+lockers" if name=="lockers" else "hv_"+name
    bad=P.SL.check([base]) if name!="lockers" else []
    assert not bad,bad
    for view in P.SL.framings(base):
        assert P.camera(base,view)[2]>0
    states=cases[name]
    sheet=Image.new('RGB',(960,270*((len(states)+1)//2)), '#25334a')
    for i,(tod,opts) in enumerate(states):
        key=base if name=='lockers' else base+':'+tod
        assert P.walk(key) and P.marks(key)['stand']
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,960,540)
        c=cairo.Context(sf)
        c.scale(.4,.4)
        def blit(q):
            if q:
                c.set_source_surface(*q)
                c.paint()
        blit(_surface(P.bake(key).convert('RGBA')))
        opts=opts.copy()
        t=opts.pop('t',.5)
        shot=SimpleNamespace(stage=key,duration=3.,line={},dialogue=False)
        scene=Scene(c,shot,t,t,{})
        for mark in opts.pop('actors',[]):
            who={"table_r":P.K.extra(717,"teen"),"end_l":P.K.extra(710,"adult","m"),"end_r":P.K.extra(713,"adult","f")}.get(mark,"BEN")
            if mark in P.marks(key)['seats']:
                scene.seat(who,'table' if mark in ('end_l','end_r','low') else 'sofa',mark)
            else:
                if mark=="ben" and opts.get("rope"): scene.on(who,"pull",mark,d=-1)
                else: scene.on(who,"idle",mark)
        P.live(scene,**opts)
        scene.flush()
        sf.flush()
        im=Image.frombytes('RGB',(960,540),bytes(sf.get_data()),'raw','BGRX')
        sheet.paste(im.resize((480,270)),(480*(i%2),270*(i//2)))
    sheet.save(Path(__file__).parent/'assets'/('places_'+name+'.jpg'),quality=91)
    print(name,len(states),'ok')
cases['yard']=[(tod,dict(value=v,tap=int(v==700),jump=int(v==2800),actors=['scale'])) for v,tod in zip([140,280,700,2800,7000,14000],['day']*4+['dusk','night'])]
cases['buses']=[(tod,dict(actors=['mat'])) for tod in ('day','dusk','night')]
times=["day","dusk","night"]
cases["kitchen"]=[(tod,dict(plates=n,note=n==1,actors=[] if n==1 else ["table_l","table_r","end_l","end_r"])) for n,tod in zip([1,4,3,0,2],times*2)]
cases["bedroom"]=[(v,dict(envelope_on=v!="day",actors=["right"])) for v in times]
cases["hall"]=[(v,dict(state=k,post=k=="whole",actors=["watch"])) for k,v in zip(["whole","broken","hole","cello"],times*2)]
cases["cellar"]=[(v,dict(crack=i/2,actors=["below"])) for i,v in enumerate(times)]
cases["field"]=[("day",dict(sink=i/2,rope=i!=0,actors=["ben"])) for i in range(3)]
cases["hill"]=[(v,dict(actors=["stop"],alarm=i==1,shake=i==1,t=.45)) for i,v in enumerate(["day","day","storm"])]
cases["pool"]=[("day",dict(state=k,actors=[m])) for k,m in zip(["full","wave","empty"],["edge","water","deck"])]
cases["zoo"]=[("day",dict(mode=m,actors=["approach" if m=="idle" else "low"])) for m in ("idle","sit","panic")]
cases["scale"]=[("day",dict(state=v)) for v in ("0","280","Err","dead")]
cases["park"]=[("day",dict(prints=n,actors=["end"])) for n in (0,4,8)]
cases["ambulance"]=[("day",dict(opening=v,flash=1,actors=["out" if v<1 else "bench"])) for v in (0,.42,1)]
cases["lockers"]=[("day",dict(dent=v,actors=["door"])) for v in (0,1)]
if __name__=='__main__':
    import tempfile
    with tempfile.TemporaryDirectory() as tmp:
        P.R.CACHE=Path(tmp)
        film.load(Path(__file__).parent,out=P.R.CACHE)
        import gc
        for name in sys.argv[1:] or cases:
            check(name)
            plates.cache_clear()
            P.SL._bake.cache_clear()
            P.R._stack.cache_clear()
            gc.collect()
