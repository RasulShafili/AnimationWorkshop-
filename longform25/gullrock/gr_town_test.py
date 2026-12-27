"""Run with PYTHONPATH=../pipeline python3 gr_town_test.py home"""
import sys
from types import SimpleNamespace
from PIL import Image,ImageDraw
from gr_town import *
import cairo
import gr_people
cases={'home':[('',dict(lamp=0)),('',dict(lift=210,horse=True,table=False)),('+ben',{}),('+rosie',dict(toast=1)),
 ('+door',dict(sun=.45)),(':sunrise+door',dict(sun=1)),(':day+window',{}),(':day+open',{}),
 ('+front',dict(gutter=1)),('+garden',dict(step=1))]}
cases['tram']=[('',{}),('',dict(push=.38)),('+hole',dict(dust=.86)),('+hole',dict(car=False)),('+inside',dict(dust=.25)),('+court',{})]
cases['night']=[('+garage',dict(shutter=.15)),('+bakery',{}),('+tina',dict(sleep=False)),('+tina',{}),('+bedroom',{}),('+bedroom',dict(pillow=.82)),('+piano',{}),('+clock',{})]
cases['pier']=[('',{}),('+rain',{}),('+cell',{}),('+cell',dict(rain=.14)),(':storm+cell',{}),('+storm',{})]
cases['station']=[('',{}),('+lost',{}),('+radio',{}),('+light',dict(boats=3)),(':dusk+light',{}),('+helm',dict(wheel=.5))]
cases['tram'] += [('+aisle',{}),('+repaired',{})]
cases['night'] += [(':day+bedroom',dict(reply=True,pillow=1))]
for n in cases: cases[n].append(('+high',dict(sun=.84)))
cases['home'].append(('+high',dict(sun=.12)))
cases['tram'].append(('+inside',dict(car=False)))
cases['pier'].append(('+cell',dict(dot=False,rain=.3)))
cases['station'].append(('+radio',dict(signal=0)))
def frame(name,suffix,opts):
    key='gr_'+name+suffix
    base,tod,v=SL.parse(key)[:3]
    surface=cairo.ImageSurface(cairo.FORMAT_ARGB32,1600,900)
    c=cairo.Context(surface); c.scale(2/3,2/3)
    layers=[]
    def put(y,fn): layers.append((y,fn))
    S.DRAW[base](SimpleNamespace(ctx={'mid':c}),dict(tod=tod,variant=v))
    live(SimpleNamespace(stage=key,u=.73,put=put),**opts)
    for i,(who,d) in enumerate([('BEN',1),('ROSIE',-1)]):
        if (name=="pier" and v=="cell") or v=="tina": break
        who={'lost':'FINCH','radio':'BORIS','court':'JUDGE','helm':'TINA','light':'WARDEN'}.get(v,who) if i else who
        sit=name=='home' and v not in ('front','garden','high') and opts.get('table',True)
        if v in ('court','radio','lost') and i: sit=True
        if v=='garden' and i:
            who='MOM'; sit=True
        if sit:
            kw=A.on_seat(SL,key,'judge' if v=='court' else 'desk' if v in ('radio','lost') else who.lower(),who,d=d)
            y=A.seat_y(who,kw)
        else:
            x,y=marks(key)['stand'][('left','right')[i]]
            if v=='helm' and i: x,y=1200,1090
            if v=='light' and i: x,y=2150,1080
            kw=dict(A.on_floor(SL,key,x,y),d=d)
        put(y,lambda c,k=kw,w=who,sit=sit:M.draw(c,'sofa' if sit else 'idle',w,t=.2,**k))
    for _,fn in sorted(layers,key=lambda z:z[0]):
        c.save(); fn(c); c.restore()
    surface.flush()
    return Image.frombuffer('RGB',(1600,900),surface.get_data(),'raw','BGRX',0,1).resize((800,450),Image.Resampling.LANCZOS)
if __name__=='__main__':
    name=sys.argv[1]
    assert not SL.check(['gr_'+name]),SL.check(['gr_'+name])
    items=cases[name]
    sheet=Image.new('RGB',(1600,474*((len(items)+1)//2)))
    for i,(suffix,opts) in enumerate(items):
        x,y=i%2*800,i//2*474
        sheet.paste(frame(name,suffix,opts),(x,y))
        ImageDraw.Draw(sheet).text((x+10,y+454),name+suffix+' '+str(opts))
    sheet.save('assets/placesB_'+name+'.jpg',quality=90)

def verify():
    """Build all tested variants in memory, without writing the shared cache."""
    keys=[k for k in R.FLOORS if k.split('+')[0] in actions]
    problems=SL.check(keys)
    assert not problems,problems
    tested=set()
    for name,items in cases.items():
        for suffix,_ in items:
            key='gr_'+name+suffix
            if key in tested: continue
            tested.add(key)
            assert SL.walk(key)['floor']
            for view in ('wide','medium','close','low'):
                x,y,z=SL.camera(key,view)
                assert 0<x<2400 and 0<y<1350 and z>=.8
            if suffix=='+high': SL.camera(key,'high')
            for seat in SL.marks(key)['seats']:
                assert SL.seat(key,seat)['floor']>SL.seat(key,seat)['y']
            assert dict(R._build(key)[0])['mid'].getbbox()==(0,0,2400,1350),key
    print(len(keys),'layouts,',len(tested),'plate keys,',sum(map(len,cases.values())),'panels')
