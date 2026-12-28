import sys,tempfile,gc,cairo
from pathlib import Path
from types import SimpleNamespace
from PIL import Image
import he_outside as P
from filmkit.lib import Scene,_surface,plates
from filmkit import film

cases={'bank':[('day',dict(join=0,layout=1)),('day',dict(join=.65)),('dusk',dict(wave=.56)),('dusk',dict(wave=1,glow=0,yawn=1))]}
cases["valley"]=[("day",dict(fall=f)) for f in (0,.49,.77,1)]
cases["out"]=[(k,{}) for k in ("day","dusk","storm","roof")]
cases["street"]=[(k,{}) for k in ("day","night+withdoor_open")]
def grips():
    from unittest.mock import patch
    from math import dist
    c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,1,1))
    race=P.race
    def trace(c,i,*args):
        rig=race(c,i,*args)
        hands[i]=rig["hands"]
        return rig
    with patch.object(P,"race",trace):
        for t in (0,.5,1,2):
            hands={}
            P.crowd(c,t,.2,0,1,True,0,1)
            assert all(dist(hands[j]["r"],hands[j+1]["l"])<.01 for j in range(9))

def check(name):
    if name=="bank": grips()
    assert len(set(P.CHAIN))==300 and max(__import__("math").dist(a,b) for a,b in zip(P.CHAIN,P.CHAIN[1:]))<270
    for i,(a,b) in enumerate(zip(P.CHAIN,P.CHAIN[1:])):
        assert P.clasp((*a,59),(*b,65),.6,i)==P.clasp((*b,65),(*a,59),.6,i)
    key='he_'+name
    assert not P.SL.check([key]),P.SL.check([key])
    sheet=Image.new('RGB',(1600,450*((len(cases[name])+1)//2)))
    for i,(suffix,opts) in enumerate(cases[name]):
        stage=key+':'+suffix
        if suffix=="roof": stage="he_out_roof:dusk"
        assert P.walk(stage) and P.marks(stage)['stand']
        for v in P.SL.framings(stage): assert P.camera(stage,v)[2]>0
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1600,900)
        c=cairo.Context(sf)
        c.scale(2/3,2/3)
        c.set_source_surface(*_surface(P.bake(stage).convert('RGBA')))
        c.paint()
        s=Scene(c,SimpleNamespace(stage=stage,duration=3,line={},dialogue=False),.6,.6,{})
        if name!='bank': s.on('BEN','idle','center')
        if name!='bank': s.on(P.K.extra(710,'adult','m'),'idle','right',d=-1)
        P.live(s,**opts)
        s.flush()
        im=Image.frombytes('RGB',(1600,900),bytes(sf.get_data()),'raw','BGRX')
        sheet.paste(im.resize((800,450)),(800*(i%2),450*(i//2)))
        plates.cache_clear()
        P.SL._bake.cache_clear()
        P.R._stack.cache_clear()
        gc.collect()
        if name=="bank" and i>=2:
            if i==2:
                big=Image.new("RGB",(1600,1350))
                big.paste(sheet)
                sheet=big
            sheet.paste(im.crop((740,630,1140,855)).resize((800,450)),((i-2)*800,900))
    sheet.save('assets/placesB_'+name+'.jpg',quality=94)
    print(name,'ok')
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        P.R.CACHE=Path(tmp)
        film.load(Path.cwd(),out=P.R.CACHE)
        for name in sys.argv[1:] or cases: check(name)
