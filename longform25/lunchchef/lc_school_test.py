import sys,cairo
from pathlib import Path
from PIL import Image
from types import SimpleNamespace
from filmkit.lib import Scene,_surface,plates
import lc_school as P
cases={'kitchen':[('',{}),('+sink+withsnow',dict(water=True)),('+stove',{}),('+hatch',{}),('+door',{}),('+table',{}),('+steam',{}),(':night',{}),('+cold',{}),('+c13',{}),('+sack+withsnow',{}),('+snow',dict(shutter=.55)),('',dict(shutter=1)),('',dict(mood='dance'))]}
cases["cafeteria"]=[("+"+v,dict(count=[600,900,2000,6000][i%4])) for i,v in enumerate(P.moods)]+[("+grey+withsnow",{}),("+c13",dict(crowd=False,cook="SAD. AND ALSO FINE.")),("+snow",dict(crowd=False))]
cases["gate"]=[("",{}),("+line",{}),("+broken",{}),(":dusk+fixed",{}),("+snow",{}),(":dusk",dict(broken=1))]
cases["field"]=[("+mud",{}),("+fog",{}),("+snow",dict(drifts=["left","right"],flakes=110)),("+aerial",{})]
cases["cafeteria"][0][1]["server"]=lambda c,t: P.M.draw(c,"idle",P.K.extra(12,"teen"),1200,716,t=t,scale=295/P.K.PPM)
cases["views"]=[("+low",{}),("+gallery",{}),("+gallery",dict(crowd=False))]+[("+six",dict(mood=m)) for m in P.moods]
def check(name):
    base='lc_'+('cafeteria' if name=='views' else name)
    assert not P.SL.check([base]),P.SL.check([base])
    sheet=Image.new('RGB',(1440,405*((len(cases[name])+1)//2)))
    for i,(suffix,opts) in enumerate(cases[name]):
        key=base+suffix
        assert P.walk(key) and P.marks(key)['stand']
        for v in P.SL.framings(key): assert P.camera(key,v)[2]>0
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1440,810)
        c=cairo.Context(sf); c.scale(.6,.6)
        c.set_source_surface(*_surface(P.bake(key).convert('RGBA'))); c.paint()
        scene=Scene(c,SimpleNamespace(stage=key,duration=3.,line={},dialogue=False),.57,.57,{})
        for who,m,d in [(P.K.extra(77,'teen'),'left',1),(P.K.extra(31,'adult'),'right',-1)]:
            if name=="views" or key=="lc_cafeteria+snow" or '+aerial' in key: continue
            if '+stove' in key and m=='left': continue
            if '+sack' in key and m=='left':
                scene.seat(P.K.extra(102,'elder','f'),'sit','sack',over=dict(blink=1,face_roll=.24))
                continue
            if m in P.marks(key)['seats']: scene.seat(who,'table',m,d=d,eat=False)
            else: scene.on(who,'idle',m,d=d)
        P.live(scene,**opts); scene.flush(); sf.flush()
        im=Image.frombytes('RGB',(1440,810),bytes(sf.get_data()),'raw','BGRX')
        sheet.paste(im.resize((720,405)),(720*(i%2),405*(i//2)))
        plates.cache_clear()
    sheet.save(Path(__file__).parent/'assets'/('placesA_'+name+'.jpg'),quality=93)
    print(name,len(cases[name]),'ok')
if __name__=='__main__':
    from filmkit import film
    film._FILM=SimpleNamespace(cfg={"render":{}})
    for name in sys.argv[1:]: check(name)
