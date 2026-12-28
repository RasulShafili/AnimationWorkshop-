import sys,cairo,gc
from PIL import Image
from types import SimpleNamespace
from pathlib import Path
from tempfile import TemporaryDirectory
import si_town as P
from filmkit.lib import Scene,plates,_surface
from filmkit import film
cases={'steps':[(k,{"pair":("step7","step2")} if "side" in k else {"pair":("hero","chair")} if k=="dusk" else {}) for k in ('sunrise','day','dusk','storm+high','night','day+side')]}
cases["town"]=[(k,dict(pair=("lamp","statue") if "roofs" in k else ("roof","bus")) if "lava" in k or "roofs" in k else {}) for k in ("day","dusk+party","night","sunrise+party","day+roofs","red+lava")]
cases["tower"]=[("day",{}),("sunrise",dict(level=.25)),("red+lake",{}),("red+lake",dict(pair=("land","back"),swing=.4,t=2))]
cases["gladys"]=[(k,{"burn":.72} if k=="sunrise+mouth" else {}) for k in ("day","dusk","night+breath","sunrise+rumble","storm+smoke","sunrise+mouth","red+sparks","red+river")]
def run(name):
    base='si_'+name
    bad=P.SL.check([base])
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
        if b=='chair': s.seat('ROSIE','table',b)
        else: s.on('ROSIE',at=b,d=-1)
        P.live(s,**opts)
        s.flush()
        sf.flush()
        sheet.paste(Image.frombytes('RGB',(800,450),bytes(sf.get_data()),'raw','BGRX'),(800*(i%2),450*(i//2)))
        plates.cache_clear()
        P.SL._bake.cache_clear()
        P.R._stack.cache_clear()
        gc.collect()
    sheet.save(Path(__file__).parent/'assets'/('placesA_'+name+'.jpg'),quality=93)
def strip(name,v,tod='day',opts=lambda t:{},wide=800):
    sheet=Image.new('RGB',(wide,wide*9//16*3))
    for i,t in enumerate((0,1,2)):
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,wide,wide*9//16)
        c=cairo.Context(sf)
        c.scale(wide/2400,wide/2400)
        if v=="strip":
            z=wide/(530-12*t)
            c.set_matrix(cairo.Matrix(z,0,0,z,wide/2-1000*z,wide*9/32-1010*z))
        getattr(P,name)(c,tod,v)
        if v in ("strip","side"):
            s=Scene(c,SimpleNamespace(stage="si_steps:day+side" if v=="side" else "si_steps:day",duration=3,line={},dialogue=False),t,t,{})
            s.on("BEN",at=("step"+str(1+10*i)) if v=="side" else "hero")
            s.flush()
        layers=[]
        P.actions['si_'+name](lambda z,f:layers.append((z,f)),t,tod,v,**opts(t))
        for _,fn in sorted(layers,key=lambda a:a[0]):fn(c)
        if v=="front":
            s=Scene(c,SimpleNamespace(stage="si_town:day",duration=3,line={},dialogue=False),t,t,{})
            s.on("BEN",at="safe",d=-1)
            s.on("ROSIE",at="wrong")
            s.flush()
        sf.flush()
        sheet.paste(Image.frombytes('RGB',(wide,wide*9//16),bytes(sf.get_data()),'raw','BGRX'),(0,i*wide*9//16))
    sheet.save(Path(__file__).parent/'assets'/('placesA_motion_'+name+v+'.jpg'),quality=91)

def motion():
    strip('tower','')
    strip('town','party')
    for v in ('','side','high','strip'):strip('steps',v)
    strip('town','front','sunrise',lambda t:dict(party=True,front_x=560+400*t),960)

if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        P.R.CACHE=Path(tmp)
        film.load(Path(__file__).parent,out=P.R.CACHE)
        for name in sys.argv[1:]:
            if name=="motion":motion()
            else:run(name)

