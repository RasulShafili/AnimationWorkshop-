"""Run from drawn with PYTHONPATH=../pipeline."""
import sys,tempfile,cairo
from pathlib import Path
from types import SimpleNamespace
from PIL import Image
import dr_town as P
from filmkit.lib import Scene,_surface,plates
from filmkit import film
cases={}
cases['cafe']=[(tod,actors,dict(state=k,t=t,cat=k=="good")) for tod,k,t,actors in [
 ('day','dry',0,'bell guest'),('night','floating',1,'bell guest'),
 ('day','wet',2,'chair2 chair3'),('day','good',3,'chair4 chair5')]]

cases["street"]=[(tod,"left center",dict(state=k,drift=d)) for tod,k,d in [("day","dry",0),("night","flooding",.28),("night","flooded",.55),("storm","flooded",.85)]]
cases["art"]=[("day","ben omar",{}),("day","center teacher",dict(clay=1,opening=.9))]
cases["studio"]=[("day","left_guest middle",dict(on_air=False,opening=0)),("day","right_guest host",{})]
cases["kitchen"]=[("dusk","table_l table_r",{}),("night","sink center",{})]
cases["mayor"]=[("day","host_chair armchair",{}),("night","left front",{}),("storm","host friend",{}),("day","host friend",dict(page=False))]
cases["cinema"]=[("night","side omar",{}),("night","ben omar",dict(light=.35))]
cases["room"]=[("night","desk right",{}),("day","bed center",dict(lamp=0))]
cases["garden"]=[("dusk","lawn left",dict(arrival=.5)),("night","lawn left",{})]
cases["school"]=[("day","ben omar",{}),("day","omar approach",dict(ticket=1))]
cases["beach"]=[("sunrise","left center",dict(roll=.2)),("day","center right",{})]
cases["roof"]=[("night","left right",{}),("night","sofa_l sofa_r",dict(moon=1))]
def check(name):
    assert not P.SL.check(["dr_"+name]),P.SL.check(["dr_"+name])
    rows=cases[name]
    sheet=Image.new('RGB',(1280,360*((len(rows)+1)//2)))
    for i,(tod,actors,opt) in enumerate(rows):
        key='dr_'+name+':'+tod
        assert P.walk(key) and all(P.camera(key,v)[2]>0 for v in ('wide','medium','close','high'))
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1280,720)
        c=cairo.Context(sf); c.scale(1280/2400,1280/2400)
        c.set_source_surface(*_surface(P.bake(key).convert('RGBA'))); c.paint()
        kw=opt.copy(); t=kw.pop('t',.5)
        s=Scene(c,SimpleNamespace(stage=key,duration=3.,line={},dialogue=False),t,t,{})
        for who,mark,d in zip(('BEN','OMAR'),actors.split(),(1,-1)):
            if mark in P.marks(key)['seats']:
                s.seat(who,'sofa',mark,d=d)
            else:s.on(who,'idle',mark,d=d)
        P.live(s,**kw); s.flush(); sf.flush()
        im=Image.frombytes('RGB',(1280,720),bytes(sf.get_data()),'raw','BGRX')
        if "--high" in sys.argv:im=P.high_view(im,key)
        sheet.paste(im.resize((640,360)),(640*(i%2),360*(i//2)))
        if i+1<len(rows) and rows[i+1][0]==tod:continue
        plates.cache_clear(); P.SL._bake.cache_clear(); P.R._stack.cache_clear()
    sheet.save('assets/placesB_'+name+("_high" if "--high" in sys.argv else "")+".jpg",quality=94)
    print(name,'ok')
if __name__=='__main__':
    with tempfile.TemporaryDirectory() as tmp:
        P.R.CACHE=Path(tmp)
        film.load(Path(__file__).parent,out=P.R.CACHE)
        for name in [v for v in sys.argv[1:] if v!="--high"] or cases:check(name)
