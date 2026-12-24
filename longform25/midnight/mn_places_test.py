"""Run from midnight with PYTHONPATH=../pipeline."""
import sys
from types import SimpleNamespace
import cairo
from PIL import Image
from filmkit.lib import Scene,_surface,plates
import mn_places as P
cases={}
def check(name):
    base='mn_'+name
    assert not P.SL.check([base]),P.SL.check([base])
    sheet=Image.new('RGB',(1440,405*((len(cases[name])+1)//2)),'#271e35')
    for i,(suffix,actors,options) in enumerate(cases[name]):
        key=base+suffix
        assert P.walk(key)
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,2400,1350)
        c=cairo.Context(sf)
        c.set_source_surface(*_surface(P.bake(key).convert('RGBA')))
        c.paint()
        s=Scene(c,SimpleNamespace(stage=key,duration=3.,line={},dialogue=False),.6,.6,{})
        for j,mark in enumerate(actors.split()):
            who=P.K.extra(173+j,'teen','m') if j else 'BEN'
            if name=='park':who=P.K.extra(45+j,'elder','m') if mark in ('west','middle','lee') else ('BEN' if mark=='ben' else who)
            if mark in P.marks(key)['seats']:s.seat(who,'sofa',mark)
            else:s.on(who,'idle',mark,d=-1 if j else 1)
        opts=options.copy()
        view=opts.pop('crop',None)
        P.live(s,**opts)
        s.flush()
        im=Image.frombytes('RGB',(2400,1350),bytes(sf.get_data()),'raw','BGRX')
        if view:
            x,y,z=P.camera(key,view)
            im=im.crop((x-960/z,y-540/z,x+960/z,y+540/z))
        sheet.paste(im.resize((720,405)),(720*(i%2),405*(i//2)))
        plates.cache_clear()
        P.SL._bake.cache_clear()
    sheet.save('assets/places_'+name+'.jpg',quality=91)
    print(name,len(cases[name]))
cases['hall']=[
(':dusk+stage','ben omar',{}),(':night+stage','left right',dict(rain=True)),
(':night+audience','front',{}),(':night+face','left right',dict(crop='face',time='23:59:59')),
(':dusk+poster','',dict(crop='poster',ben_crossed=True)),(':day','',{}),
(':day+audience','',{}),(':dusk+audience','',dict(reaction='clap'))]
cases['stairs']=[(':night','step landing',{}),(':night','step next',dict(crop='pair'))]
cases['kitchen']=[(':day','l r mom',{}),(':dusk','ben omar garden',{})]
cases['porch']=[('+out1','visitor',{}),('+out14','window visitor',{}),('+out20+withclosed','visitor',{}),('+out31','host bell',{}),('+in3','visitor',{}),('+in20+withclosed','visitor',{})]
cases['park']=[('','west middle lee ben omar',{}),('','lee',dict(crop='lee'))]
cases['bedroom']=[(':day','bed',dict(phone=False)),(':day','ben',{}),(':night','bed',dict(ring=True)),(':night','bed',dict(crop='call')),(':night','',dict(crop='phone',ring=True)),(':night','ben',dict(phone=False))]
cases['street']=[('','ben omar one two three four',{}),('','',dict(crop='hits'))]
cases['checkout']=[('','customer cashier center',{}),('','customer cashier',dict(crop='checkout'))]
cases['phone']=[('+towel','',{}),('+whisper','',{}),('+list','',{}),('+roof','',{})]
cases['watch']=[('','',dict(time='08:12')),('','',dict(time='23:59:59')),('','',dict(time='00:00:00')),('','',{})]
cases['list']=[('','',{})]
cases['hall'] += [(':day+face','left right',dict(crop='face')),(':day+poster','',dict(crop='poster')),
                  (':dusk+face','left right',dict(crop='face')),(':night+poster','',dict(crop='poster'))]

def calendar():
    # Reduced direct draws avoid caching 124 full-size variants in shared storage.
    sheet=Image.new('RGB',(1536,16*108))
    for i in range(124):
        key=P.door(1+i//4,bool(i%2),bool(i%4>=2))
        _,tod,v,flags,*_=P.SL.parse(key)
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,192,108)
        c=cairo.Context(sf)
        c.scale(.08,.08)
        P.porch(SimpleNamespace(ctx={'mid':c},front=lambda y:c),dict(flags,tod=tod,variant=v))
        sheet.paste(Image.frombytes('RGB',(192,108),bytes(sf.get_data()),'raw','BGRX'),(192*(i%8),108*(i//8)))
    sheet.save('assets/places_calendar.jpg',quality=91)
    print('calendar',124)

if __name__=='__main__':
    from filmkit import film
    from tempfile import TemporaryDirectory
    from pathlib import Path
    with TemporaryDirectory() as tmp:
        P.R.CACHE=Path(tmp)
        film.load(Path.cwd(),out=Path(tmp))
        for name in sys.argv[1:] or [*cases,'calendar']:
            if name=='calendar':calendar()
            else:check(name)
