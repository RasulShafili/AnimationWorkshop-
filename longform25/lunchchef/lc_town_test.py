"""Run PYTHONPATH=../pipeline python3 lc_town_test.py omar from lunchchef."""
import sys,tempfile
from pathlib import Path
from types import SimpleNamespace
import cairo
from PIL import Image
import lc_town as P
from filmkit.lib import Scene,_surface,plates
cases={}
def check(name):
    key='lc_'+name
    bad=P.SL.check([key])
    assert not bad,bad
    states=cases[name]
    w,h=1120,630
    sheet=Image.new('RGB',(w,h*len(states)))
    for i,(tod,left,right,opts) in enumerate(states):
        stage=key+':'+tod
        for view in ('wide','medium','close','low'):
            P.camera(stage,view)
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h)
        c=cairo.Context(sf)
        c.scale(w/2400,w/2400)
        c.set_source_surface(*_surface(P.bake(stage).convert('RGBA')))
        c.paint()
        s=Scene(c,SimpleNamespace(stage=stage,duration=3.,line={},dialogue=False),.5,.5,{})
        for who,m,d in [('BEN',left,1),('OMAR',right,-1)]:
            if opts.get("reflect")==who:
                s.put(1105,lambda c:P.K.draw(c,"BEN",1420,1105,scale=s.scale(1105),view="back"))
                continue
            if m in P.marks(stage)['seats']:
                s.seat(who,'sofa',m,d=d)
            else: s.on(who,'idle',m,d=d)
        P.live(s,**opts)
        s.flush()
        sf.flush()
        sheet.paste(Image.frombytes('RGB',(w,h),bytes(sf.get_data()),'raw','BGRX'),(0,h*i))
    sheet.save('assets/placesB_'+name+'.jpg',quality=91)
    print(name,'ok',len(states))
cases['omar']=[('night','center','omar',dict(party=True,prints=1)),
               ('night','guest','step',dict(party=True,prints=6,opening=.8)),
               ('night','bell','omar',dict(tracks=12))]
def run():
    with tempfile.TemporaryDirectory() as tmp:
        P.R.CACHE=Path(tmp)
        from filmkit import film
        film.load(Path.cwd(),out=P.R.CACHE)
        for name in sys.argv[1:] or cases:
            check(name)
            plates.cache_clear()
            P.SL._bake.cache_clear()
            P.R._stack.cache_clear()
cases['home']=[('day','center','fridge',{}),('day','hall','end',dict(openings=(1,.7,.5,.2))),('night','left','right',dict(table=True))]
cases['home'].append(('day','left','right',dict(table=True)))
cases['town']=[(tod,'center','right',dict(days=n,hour=12 if n==3 else 19)) for tod,n in [('dusk',28),('night',9),('day',3),('night',1),('night',0)]]
cases['town'].append(('day','center','right',dict(week=6,posters=0,winter=True)))
cases['bridge']=[('day','center','right',dict(jam=False,bus=980)),('dusk','west','east',{})]
cases['church']=[('day','center','pew',{}),('dusk','guest','ring',dict(ring=True))]
cases['hill']=[('day','center','right',dict(state=k)) for k in ('hedge','gone')]+[('day','left','neighbour',dict(state='bench'))]
cases['bath']=[('day','entry','side',{}),('day','center','side',dict(reflect='BEN'))]
cases['door']=[('night','center','omar',dict(opening=.8)),('night','center','omar',{}),('night','center','exit',dict(tape=1))]
cases['stairs']=[('day','top','watch',{}),('day','last','watch',dict(flakes=0))]
if __name__=='__main__': run()
