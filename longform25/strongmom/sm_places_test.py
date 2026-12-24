"""Run from film folder with PYTHONPATH=../pipeline."""
from types import SimpleNamespace
from pathlib import Path
import sys, cairo
from PIL import Image
from filmkit.lib import Scene,_surface
import sm_places as P
from filmkit import film
film.load(Path(__file__).parent)
P.K.add('TESTMOM','MOM',outfit='sweater',top='f7e5c1')

cases=dict(square=[('+wide',dict(state=k,phones_down=i/4,time=(9,7+i*9))) for i,k in enumerate(['before','moved','open','cranes','repaired'])]+[('+under',dict(lean=k,actors=['mom','ben'])) for k in (0,1)]+[('+face',dict(actors=['mom'])),('+back',dict(hole=.35)),('+back',{})])

def check(name):
    rows=cases[name]
    bad=P.SL.check([k for k in P.R.FLOORS if k.split('+')[0]=='sm_'+name]); assert not bad,bad
    sheet=Image.new('RGB',(1280,360*((len(rows)+1)//2)))
    for i,(suffix,options) in enumerate(rows):
        key='sm_'+name+suffix
        opts=options.copy()
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1280,720)
        c=cairo.Context(sf)
        c.scale(1280/2400,1280/2400)
        if name=='props':
            insert(c,**opts)
        else:
            assert P.walk(key) and P.marks(key)['stand']
            c.set_source_surface(*_surface(P.bake(key).convert('RGBA')))
            c.paint()
            scene=Scene(c,SimpleNamespace(stage=key,duration=3.,line={},dialogue=False),.5,.5,{})
            for j,mark in enumerate(opts.pop('actors',[])):
                who='TESTMOM' if mark=='mom' or j==1 and mark!='ben' else ('ROSIE' if j==2 else 'BEN')
                if mark in P.marks(key)['seats']:
                    scene.seat(who,'table' if name!='yard' else 'sofa',mark)
                elif name=='square' and mark=='mom':
                    scene.on('TESTMOM','lift_over',mark,t=2,over=dict(P.palms(opts.get('lean',1),suffix[1:]),emo='sad',mouth=0))
                else: scene.on(who,'idle',mark)
            P.live(scene,**opts)
            scene.flush()
        sf.flush()
        im=Image.frombytes('RGB',(1280,720),bytes(sf.get_data()),'raw','BGRX')
        sheet.paste(im.resize((640,360)),(640*(i%2),360*(i//2)))
    sheet.save('assets/places_'+name+'.jpg',quality=90)
cases['street']=[(':day',{}),(':dusk+window',{}),('+turned',dict(neighbor_lift=320,shed_lift=260)),('',dict(length=1)),(':dusk',dict(length=2,number=412,actors=['boss','lunch'])),('',dict(length=3,soup=True))]
cases['kitchen']=[(':dusk',dict(actors=['left','middle','right'])),(':night',dict(actors=['stairs'])),(':sunrise',dict(tickets=True,actors=['window'])),('',dict(lift=212))]
cases['beach']=[('',{}),('+side',dict(who='TESTMOM')),('+behind',dict(who='TESTMOM',y=1090)),('',dict(mode='swim',phones=True)),('+empty',dict(mode='gone')),('',dict(mode='gone',phones=True))]
cases['road']=[('',dict(actors=['blind'])),('',dict(splash=1)),('',dict(lift=157,actors=['rail'])),('',dict(away=.68))]
cases['yard']=[('',{}),(':dusk',dict(actors=['ben','crate','rosie']))]
cases['harbour']=[('',{}),('',dict(lift=188)),('+bridge',{}),('+bridge',dict(lift=1,actors=['omar','mom'])),('+room',dict(actors=['guest_l','guest_r'])),('+room',dict(lift=258,slide=-258,piano_lift=230))]
cases['props']=[('',dict(i=i)) for i in range(10)]
def insert(c,i):
    P.town(c,'day',904)
    if i<5:
        P.room(c,'dusk')
        P.picture_window(c,'dusk',808,175,793,518)
        P.desk(c,1200,1420,2500,368)
    if i<3: P.jar(c,1200,1064,4.8,[0,.33,1][i])
    if i in (3,4): P.ticket(c,1200,675,1.32,409+i,stamped=i==3)
    if i==5: P.car(c,1200,1090,419)
    if i==6: P.crane(c,498,1094,(1754,122),(1754,654))
    if i in (7,8): P.flashback(c,1200,1100,1.66,210*(i-7))
    if i==9:
        P.desk(c,1200,1367,2190,295)
        P.machine(c,554,1059,4)
        P.stamp(c,1158,1059,4)
        P.pot(c,1793,1059,4)

cases['square'] += [(':night+empty',dict(state='moved',time=(2,25))),('+wide',dict(state='open',actors=['mom','ben']))]
cases['street'] += [(':sunrise',dict(neighbor=False)),(':day+window',dict(neighbor=False))]
def contacts():
    c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_RGB24,8,8))
    for view in ('wide','under','face'):
        key='sm_square+'+view
        x,y=P.marks(key)['stand']['mom']
        for i in range(21):
            lean=i/20
            if view=='wide' and lean!=1: continue
            pose=P.M.lift_over(2,1,'TESTMOM')
            pose.update(P.palms(lean,view,'TESTMOM'))
            r=P.K.draw(c,'TESTMOM',x,y,pose,scale=P.SL.ppm(key,y)/P.K.PPM)
            for a,b in r['hands'].values():
                assert abs(b-P.edge(lean,view,a))<.01,(view,lean,a,b)

if __name__=='__main__':
    contacts()
    for name in sys.argv[1:] or cases:
        check(name)
        print(name,'ok')
