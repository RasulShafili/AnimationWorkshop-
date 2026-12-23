"""Run with PYTHONPATH=../pipeline from sayno."""
import sys
from pathlib import Path
from types import SimpleNamespace
import cairo
from PIL import Image
import sn_extra as E
from filmkit.lib import Scene,_surface
from filmkit import film

def review(name):
    stage=E.ROUTES[name+(':night' if name=='cinema' else ':day')]
    bad=E.SL.check([stage.split(':')[0]])
    assert not bad,bad
    assert E.SL.walk(stage)
    for view in E.SL.framings(stage):
        assert E.SL.camera(stage,view)[2]>0
    base=_surface(E.SL.bake(stage).convert('RGBA'))
    sheet=Image.new('RGB',(1536,864))
    for i in range(4):
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1536,864)
        c=cairo.Context(sf)
        c.scale(.64,.64)
        if name=='bus' and i==1:
            c.scale(2,2)
            c.translate(-1200,-350)
        c.set_source_surface(*base)
        c.paint()
        t=i*.42
        s=Scene(c,SimpleNamespace(stage=stage,duration=3.,line={},dialogue=False),t,t,{})
        globals()[name](s,i)
        s.flush()
        sf.flush()
        im=Image.frombytes('RGB',(1536,864),bytes(sf.get_data()),'raw','BGRX')
        sheet.paste(im.resize((768,432)),(768*(i%2),432*(i//2)))
    sheet.save(Path(__file__).parent/'assets'/('extra_'+name+'.jpg'),quality=91)

def bus(s,i):
    boy=E.K.extra(714,'teen')
    E.live(s,pedal=float(i>0),speed=650 if i else 0,face=dict(face_yaw=-.6 if not i else .95,look=(.5,float(i==1))))
    if i<2:
        s.on('BEN','idle','hero')
    elif i==2:
        s.seat(boy,'sit','front')
    else:
        s.seat('BEN','sit','front')
        s.on(boy,'idle','boy')

def field(s,i):
    E.live(s,score=(0,9) if i==3 else None)
    if i in (0,3):
        for j,mark in enumerate(E.TEAM):
            s.on(E.K.extra(122+j,'teen'),'idle',mark,d=-1)
        s.on('BEN','idle','hero')
    elif i==1:
        s.on('BEN','idle','left')
        s.on('OMAR','idle','right',d=-1)
    else:
        s.seat('BEN','sofa','bench2')

def cinema(s,i):
    from sn_places import kevin
    E.live(s)
    s.seat('BEN','sofa','ben',wear=E.BACK)
    s.seat('OMAR','sofa','omar',wear=E.BACK,over=E.SNACK,hold=('popcorn','r'))
    q=E.SL.seat(s.stage,'kevin')
    s.put(q['floor'],lambda c:kevin(c,q['x'],q['y'],q['ppm']*.96,s.u,'look',-1))

def moves(name):
    import sn_extra_moves as X
    from la_core import grad,rect,line
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1536,864)
    c=cairo.Context(sf)
    for i in range(4):
        c.save()
        c.translate(i%2*768,i//2*432)
        c.rectangle(0,0,768,432)
        c.clip()
        grad(c,0,0,768,432,'263151','6093a1')
        if name=='water':
            from sn_harbour import armbands
            t=i*.35
            r=E.M.draw(c,'sn_tread','OMAR',198,532,t,-1,1.36)
            armbands(c,r,E.K.PPM*1.36,1)
            rect(c,0,263,396,170,'163049',.94)
            line(c,[(0,264),(106,258),(215,270),(395,261)],'99c7cc',6)
            rect(c,396,0,372,432,'f9ddb1')
            E.M.draw(c,'sn_band','OMAR',580,400,t,1,1,props=True)
        else:
            globals()[name](c,i,X)
        c.restore()
    sf.flush()
    Image.frombytes('RGB',(1536,864),bytes(sf.get_data()),'raw','BGRX').save(
        Path(__file__).parent/'assets'/('extra_'+name+'.jpg'),quality=92)

def push(c,i,X):
    import cast
    from la_core import rect,box
    rect(c,0,0,768,432,'ead8af')
    box(c,30,316,710,65,'659997')
    E.M.draw(c,'sn_pushup','PIKE',341,351,i*.30,1,1.30,props=True)

def pole(c,i,X):
    from la_core import rect,line
    r=E.M.draw(c,'sn_pole','OMAR',310,726,i*.25,1,1.89,props=True,bands=2 if i<2 else 1)
    y=(410,371,325,400)[i]
    rect(c,0,y,768,432-y,'163049',.89)
    line(c,[(0,y),(260,y-8),(434,y+7),(768,y-2)],'89a9b7',7)

def planted():
    from math import dist
    for d in (-1,1):
        for i in range(61):
            t=i/50
            r=E.M.probe('PIKE',0,0,E.M.pose('sn_pushup',t,d,'PIKE'),t,1)
            if not i:
                first=r
            for part in ('hands','ankles'):
                for side in 'lr':
                    assert dist(r[part][side],first[part][side])<1e-6

if __name__=='__main__':
    film.load(Path(__file__).parent)
    name=sys.argv[1]
    if name=='push':
        planted()
    (moves if name in ('water','push','pole') else review)(name)
