"""PYTHONPATH=../pipeline python3 sn_places_test.py kitchen"""
import sys
from pathlib import Path
import cairo
from PIL import Image
import sn_places as P
from filmkit.lib import Scene, _surface
from filmkit import film
from types import SimpleNamespace

cases={}
def check(name):
    bad=P.SL.check(['sn_'+name])
    assert not bad,bad
    for view in P.SL.framings('sn_'+name):
        assert P.camera('sn_'+name,view)[2]>0
    states=cases[name]
    sheet=Image.new('RGB',(1536,432*((len(states)+1)//2)), '#25334a')
    for i,(tod,opts) in enumerate(states):
        key='sn_'+name+':'+tod
        assert P.walk(key) and P.marks(key)['stand']
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1536,864)
        c=cairo.Context(sf)
        c.scale(.64,.64)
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
            who={'camera':P.K.extra(710,"adult","m"),'left':P.K.extra(717,"teen"),
                 'right':P.K.extra(713,"teen"),'stairs':'ROSIE'}.get(mark,'BEN')
            if mark in P.marks(key)['seats']:
                scene.seat(who,'table' if mark in ('left','right') else 'sofa',mark)
            elif mark=='camera' and opts.get('smiling'):
                scene.on(who,'idle',mark,over=dict(emo='smile',face_yaw=0),
                         after=lambda c,r:P.tears(c,r,t))
            else:
                scene.on(who,'idle',mark)
        P.live(scene,**opts)
        scene.flush()
        sf.flush()
        im=Image.frombytes('RGB',(1536,864),bytes(sf.get_data()),'raw','BGRX')
        sheet.paste(im.resize((768,432)),(768*(i%2),432*(i//2)))
    sheet.save(Path(__file__).parent/'assets'/('place_'+name+'.jpg'),quality=91)
    print(name,len(states),'ok')

cases['kitchen']=[(tod,dict(boxes=n,frame=f,actors=a)) for tod,n,f,a in [
 ('day',0,False,['table_l']),('day',1,False,[]),('day',4,False,[]),('dusk',11,False,[]),
 ('dusk',26,False,[]),('night',400,False,['stairs']),('day',0,True,[]),('night',26,False,['center'])]]
cases["bakery"]=[(tod,dict(rolls=n,actors=["bell"])) for tod,n in [("day",0),("day",80),("night",250),("night",900)]]
cases["front"]=[(tod,dict(light=l,blind=b,inside=P.K.extra(552,"adult","f") if tod=="day" else None)) for tod,l,b in [("day",1,0),("day",1,.5),("day",0,1),("night",1,0),("night",0,0),("night",0,1)]]
cases["studio"]=[("day",dict(lamp_fall=u,smiling=u>0,actors=["gold","camera"])) for u in (0,.48,.83,1)]
cases["town"]=[("night",dict(people=p,fire=f,lost=l,t=t)) for p,f,l,t in [(None,0,0,0),("smile_still",0,0,0),("smile_still",1,1,.4),("shock",1,1,.5),("run",1,1,.12),("run",1,1,.55)]]
cases["gym"]=[("day",dict(actors=["mat"])),("night",dict(actors=["bleach2"]))]
cases["chess"]=[("day",dict(actors=a)) for a in (["left","right"],["left","president","right"])]
cases["zoo"]=[("day",dict(pose=p,t=t)) for p,t in [(None,0),("idle",0),("waddle",.18),("waddle",.48),("look",.4),("held",.8)]]
cases["engine"]=[("day",dict(driver=w,flash=f,t=t)) for w,f,t in [(None,False,0),("BEN",False,0),("BEN",True,.16),("BEN",True,.47)]]
if __name__=='__main__':
    P.R.CACHE=Path('/tmp/sayno-place-check')
    film.load(Path(__file__).parent,out=P.R.CACHE)
    for name in sys.argv[1:] or cases:
        check(name)
