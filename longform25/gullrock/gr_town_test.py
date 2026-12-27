"""Run with PYTHONPATH=../pipeline python3 gr_town_test.py home"""
import sys
from types import SimpleNamespace
from PIL import Image,ImageDraw
from gr_town import *
import cairo
cases={'home':[('',dict(lamp=0)),('',dict(lift=210,table=False)),('+ben',{}),('+rosie',dict(toast=1)),
 ('+door',dict(sun=.45)),(':sunrise+door',dict(sun=1)),(':day+window',{}),(':day+open',{}),
 ('+front',dict(gutter=1)),('+garden',dict(step=1))]}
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
        sit=name=='home' and v not in ('front','garden') and opts.get('table',True)
        if sit:
            kw=A.on_seat(SL,key,who.lower(),who,d=d)
            y=A.seat_y(who,kw)
        else:
            x,y=marks(key)['stand'][('left','right')[i]]
            kw=dict(A.on_floor(SL,key,x,y),d=d)
        put(y,lambda c,k=kw,w=who:M.draw(c,'sofa' if sit else 'idle',w,t=.2,**k))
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
