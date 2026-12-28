import sys,cairo,gc
from PIL import Image
from types import SimpleNamespace
from pathlib import Path
from tempfile import TemporaryDirectory
import si_people
import si_placesB as P
from filmkit.lib import Scene,plates,_surface
from filmkit import film
cases={"garden":[("day",{}),("dusk",dict(squash=1))]}
cases["harbour"]=[("day",{}),("dusk",dict(pair=("deck0","deck2"))),("night",{}),("red",dict(pair=("deck1","right")))]
cases["home"]=[("dusk+kitchen",dict(pair=("center","table_r"))),("night+hall",dict(pair=("ben","rosie"))),("day+ben",dict(pair=("right","bed"))),("night+ben",dict(pair=("right","bed"))),("night+rosie",dict(pair=("ben_sit","ben_hug"))),("sunrise+rosie",dict(pair=("ben_sit","ben_hug")))]
cases["museum"]=[("day",{}),("day",dict(pair=("left","right"),shine=0))]
cases["tunnel"]=[("day",{}),("dusk",{}),("red",dict(smoke=.45)),("red+smoke",{})]
cases["fair"]=[("day",{}),("dusk",{}),("night",dict(pair=("hero","chair"))),("sunrise",dict(t=2))]
def run(name):
    base='si_'+name
    bad=P.SL.check([base]+([base+"+"+v for v in P.ROOMS] if name=="home" else []))
    assert not bad,bad
    for v in P.SL.framings(base): assert P.camera(base,v)[2]>0
    sheet=Image.new('RGB',(1600,450*((len(cases[name])+1)//2)))
    for i,(state,opts) in enumerate(cases[name]):
        key=base+':'+state
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,800,450)
        c=cairo.Context(sf)
        c.scale(1/3,1/3)
        c.set_source_surface(*_surface(P.bake(key).convert('RGBA')))
        c.paint()
        s=Scene(c,SimpleNamespace(stage=key,duration=3,line={},dialogue=False),.8,.8,{})
        opts=opts.copy()
        a,b=opts.pop('pair',('hero','friend'))
        s.on('BEN',at=a)
        if b in P.marks(key)["seats"]: s.seat('ROSIE','sit',b,d=1 if b=='chair' else -1)
        else: s.on('ROSIE',at=b,d=-1)
        P.live(s,**opts)
        s.flush()
        sf.flush()
        sheet.paste(Image.frombytes('RGB',(800,450),bytes(sf.get_data()),'raw','BGRX'),(800*(i%2),450*(i//2)))
        plates.cache_clear()
        P.SL._bake.cache_clear()
        P.R._stack.cache_clear()
        gc.collect()
    sheet.save(Path(__file__).parent/'assets'/('placesB_'+name+'.jpg'),quality=93)
if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        P.R.CACHE=Path(tmp)
        film.load(Path(__file__).parent,out=P.R.CACHE)
        for name in sys.argv[1:]:run(name)
