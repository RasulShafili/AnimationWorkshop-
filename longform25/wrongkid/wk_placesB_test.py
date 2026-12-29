"""Sheets: python3 wk_placesB_test.py stairs | photos | kitchen | tv | school | corridor | living ..."""
import os,sys,cairo,gc
sys.path[:0]=[os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","pipeline")]
from PIL import Image
from types import SimpleNamespace
from pathlib import Path
from tempfile import TemporaryDirectory
try:import wk_people
except Exception:pass
import wk_placesB as B
from filmkit.lib import Scene,plates,_surface
from filmkit import film
HERE=Path(__file__).parent
CASES=dict(
 stairs=[('wk_stairs:day',dict(who=[('ROSIE','hero',1),('BEN','step3',1)],door='gone')),('wk_stairs:dusk',dict(who=[('MOM','left',1),('BEN','landing',1)])),
         ('wk_stairs:night',dict(sit=('GRANDMA','sit4',-1),who=[('BEN','friend',1)],glow=1,plate='')),('wk_stairs:night',dict(sit=('GRANDMA','sit4',-1),view='sit',beyond=1)),
         ('wk_stairs:day',dict(view='landing',last='new',who=[('ROSIE','rosie_door',-1),('BEN','frame',-1)],plate='BEN + ROSIE')),('wk_stairs:dusk',dict(view='door',door='open',who=[('BEN','hero',-1)]))])
CASES.update(
 kitchen=[('wk_kitchen:day+birthday',dict(who=[('BEN','hero',1),('GRANDMA','left',1),('MOM','right',-1),('ROSIE','end_r',-1)])),('wk_kitchen:day+birthday',dict(view='anvil')),
          ('wk_kitchen:dusk+birthday',dict(on='cake',homework=False,h=18,m=20,sit=[('BEN','table_l',1),('ROSIE','table_r',-1),('DAD','seat_l',1)])),('wk_kitchen:day+clear',dict(who=[('BEN','far_l',1),('ROSIE','far_r',-1)])),
          ('wk_kitchen:night',dict(on=None,homework=False,who=[('BEN','end_l',1),('MOM','end_r',-1)],h=21)),('wk_kitchen:day+clear',dict(view='low',who=[('BEN','hero',1),('ROSIE','end_r',-1)]))],
 tv=[('wk_tv:day',dict(who=[('ROSIE','lift',1),('HOST','host',-1)])),('wk_tv:day',dict(screen='fail',laugh=1,applause=1,who=[('ROSIE','lift',1),('HOST','host',-1)],view='lift')),
     ('wk_tv:day+blue',dict(who=[('ROSIE','sister',1),('BEN','brother',-1),('HOST','mic',-1)])),('wk_tv:day+blue',dict(view='medium',screen='names',audience=0,who=[('ROSIE','sister',1),('BEN','brother',-1)]))],
 school=[('wk_school:day',dict(who=[('ROSIE','coin',-1),('BEN','friend',1)],sit=[('MIA','bench_l',1),('JUNE','bench_r2',-1)])),('wk_school:day',dict(lift=470,tilt=.04,who=[('ROSIE','hero',-1),('BEN','friend',1)],sit=[('PIP','bench_l2',1),('JUNE','bench_r',-1)])),
         ('wk_school:day',dict(fallen=1,dust=.4,lunch=True,who=[('ROSIE','right',-1)],view='medium')),('wk_school:storm',dict(view='door',who=[('BEN','left',-1)])),
         ('wk_school:day+corridor',dict(number=30,who=[('BEN','step30',1),('ROSIE','step0',1)])),('wk_school:day+corridor',dict(number=20,fallen=1,view='medium',who=[('BEN','step20',1)]))],
 living=[('wk_living:day',dict(sit=[('BEN','sofa_l',1),('OMAR','sofa_r',-1)],notebook=True,steve=True)),('wk_living:night',dict(tv='fail',notebook=True,steve=True,sit=[('BEN','sofa_l',1),('OMAR','sofa_r',-1)])),
         ('wk_living:night+tv',dict(tv='names',sit=[('BEN','sofa_l',1),('ROSIE','sofa_r',-1)])),('wk_living:night+tv',dict(tv='fail',view='over',sit=[('BEN','sofa_l',1)]))])
def frame(key,opt,w=800):
    o=dict(opt);who=o.pop('who',[]);sit=o.pop('sit',None);view=o.pop('view','wide');t=o.pop('t',.8);extra=o.pop('paint',None)
    cx,cy,z=B.camera(key,view);k=w/1920
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,w*9//16);c=cairo.Context(sf)
    c.scale(k,k);c.translate(960,540);c.scale(z,z);c.translate(-cx,-cy)
    c.set_source_surface(*_surface(B.bake(key).convert('RGBA')));c.paint()
    s=Scene(c,SimpleNamespace(stage=key,duration=3,line={},dialogue=False),t,t,{})
    for n,at,d in who:s.on(n,at=at,d=d)
    for q in (sit if isinstance(sit,list) else [sit] if sit else []):s.seat(q[0],'sofa' if 'living' in key else 'sit',q[1],d=q[2],**(dict(wear=dict(view='back')) if '+tv' in key else {}))
    B.live(s,**o)
    if extra:extra(s)
    s.flush();sf.flush()
    im=Image.frombytes('RGB',(w,w*9//16),bytes(sf.get_data()),'raw','BGRX')
    plates.cache_clear();B.SL._bake.cache_clear();B.R._stack.cache_clear();gc.collect()
    return im
def sheet(name,items):
    (HERE/'assets').mkdir(exist_ok=True)
    im=Image.new('RGB',(1600,450*((len(items)+1)//2)))
    for i,f in enumerate(items):im.paste(f,(800*(i%2),450*(i//2)))
    im.save(HERE/'assets'/f'placesB_{name}.jpg',quality=90)
def photos():
    out=[]
    for k in ('tractor','train','boat','chair','new','empty'):
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,800,450);c=cairo.Context(sf);B.grad(c,0,0,800,450,'d9b98a','e9cfa2')
        B.photo(c,k,400,215,500,name='BEN' if k in('empty','new') else None);sf.flush()
        out.append(Image.frombytes('RGB',(800,450),bytes(sf.get_data()),'raw','BGRX'))
    sheet('photos',out)
def inserts():
    out=[]
    def heads(c):
        for n,x,d in (('GRANDMA',330,1),('BEN',960,1),('ROSIE',1560,-1)):B.fig(c,n,x,1560,1300,d=d,emo='surprise' if n=='BEN' else 'smile')
    def wide(c):B.photo(c,'train',820,520,1150,beyond=1)
    for go in (lambda c:B.anvil_sheet(c,.8,heads),lambda c:B.anvil_sheet(c,3,tod='clear'),lambda c:B.tiles(c,20.3,20),lambda c:B.tiles(c,.4,32,'ice'),
               lambda c:B.tv_picture(c,0,0,1920,1080,'names',.5),lambda c:B.tv_picture(c,0,0,1920,1080,'fail',.5),lambda c:(B.grad(c,0,0,1920,1080,'8a6a4a','5a4030'),wide(c)),lambda c:(B.grad(c,0,0,1920,1080,'8a6a4a','5a4030'),B.photo(c,'new',960,500,1100,name='BEN + ROSIE'))):
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,800,450);c=cairo.Context(sf);c.scale(800/1920,800/1920);go(c);sf.flush()
        out.append(Image.frombytes('RGB',(800,450),bytes(sf.get_data()),'raw','BGRX'))
    sheet('inserts',out)
if __name__=='__main__':
    with TemporaryDirectory() as tmp:
        B.R.CACHE=Path(tmp);film.load(HERE,out=B.R.CACHE)
        for n in sys.argv[1:]:
            if n in('photos','inserts'):globals()[n]();continue
            n,_,pick=n.partition(':')                                       # kitchen:0,2 renders only these frames
            keys={B.SL.parse(k)[0]+'+'+B.SL.parse(k)[2] for k,_ in CASES[n]}
            bad=B.SL.check(sorted({k if k in B.R.FLOORS else k.split('+')[0] for k in keys}))
            if bad:print('\n'.join(bad))
            items=[CASES[n][int(i)] for i in pick.split(',')] if pick else CASES[n]
            sheet(n+('_part' if pick else ''),[frame(k,o) for k,o in items])
