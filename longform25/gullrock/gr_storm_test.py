import sys,cairo
from PIL import Image
import gr_storm as P
from types import SimpleNamespace
cases={'sea':[('moon',dict(boat='swan',ride=dict(crew=['BEN','OMAR']))),('gold',dict(boat='swan',ride=dict(crew=[None,'OMAR'],pedals=False,lift=216),swimmer=dict(x=754))),('storm',dict(boat='ferry',x=1990,ride=dict(scale=.47,tail=12),light=dict(phase=-1.6),beam=True,height=26)),('fog',dict(boat='row',ride=dict(crew=['BEN','OMAR'])))]}
def test(name):
    key='gr_'+name
    print(P.SL.check([key]))
    for v in P.SL.framings(key): assert P.camera(key,v)[2]>0
    sheet=Image.new('RGB',(1440,405*((len(cases[name])+1)//2)))
    for i,(state,opt) in enumerate(cases[name]):
        k=key+'+'+state
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1440,810)
        c=cairo.Context(sf); c.scale(.6,.6)
        bg=P.bake(k)
        sf0=cairo.ImageSurface.create_for_data(bytearray(bg.tobytes('raw','BGRX')),cairo.FORMAT_RGB24,2400,1350)
        c.set_source_surface(sf0); c.paint()
        q=[]
        s=SimpleNamespace(stage=k,u=1.34,put=lambda z,f:q.append((z,f)))
        P.live(s,**opt)
        for z,f in sorted(q,key=lambda a:a[0]): f(c)
        im=Image.frombytes('RGB',(1440,810),bytes(sf.get_data()),'raw','BGRX')
        sheet.paste(im.resize((720,405)),(i%2*720,i//2*405))
    sheet.save('assets/placesC_'+name+'.jpg',quality=93)
test(sys.argv[1])
