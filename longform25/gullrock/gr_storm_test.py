import sys,cairo
from PIL import Image
import gr_storm as P
from types import SimpleNamespace
cases={'sea':[('moon',dict(boat='swan',ride=dict(crew=['BEN','OMAR']))),('gold',dict(boat='swan',ride=dict(crew=[None,'OMAR'],pedals=False,lift=216),swimmer=dict(x=754))),('storm',dict(boat='ferry',x=1990,ride=dict(scale=.47,tail=12),light=dict(phase=-1.6),beam=True,height=26)),('fog',dict(boat='row',ride=dict(crew=['FINCH','OMAR'])))]}
cases["seawall"]=[("storm",dict(crack=1)),("long",dict(last=1)),("crest",dict(last=1,braces=[])),("end",dict(beam=True,braces=[])),("after",dict(crack=.03)),("storm",dict(crack=0,slide=16))]
cases["flood"]=[("square",{}),("street",dict(beam=True,light=dict(phase=-1.7)))]
cases["elsie"]=[("window",{}),("tea",{}),("evening",dict(open=.24)),("both",{}),("flood",dict(ride=dict(crew=["ELSIE","FINCH"],scale=.73))),("flood",dict(x=780,lamp=True,ride=dict(crew=["ELSIE","FINCH"],scale=.73)))]
cases['hill']=[('road',{}),('dawn',{}),('fog',dict(fog=.28)),('dawn',dict(x=2210,ride=dict(scale=.83)))]
def test(name):
    key='gr_'+name
    bad=P.SL.check([key]); assert not bad,bad
    for v in {'wide','medium','close','high'} | set(P.SL.framings(key)): assert P.camera(key,v)[2]>0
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
        if name=="hill":
            for x,w in [(654,"BEN"),(1100,"ARTHUR")]: s.put(1040,lambda c,x=x,w=w:P.M.draw(c,"idle",w,x,1040,s.u,1,1.14))
        if name=="elsie" and state!="flood":
            if state in ("tea","both"):
                for x,w in [(964,"ELSIE"),(1436,"ARTHUR")]: s.put(1108,lambda c,x=x,w=w:P.M.draw(c,"table",w,t=s.u,**dict(P.A.on_seat(P.SL,k,"elsie" if x<1200 else "arthur",w),d=1 if x<1200 else -1)))
            else:
                s.put(920,lambda c:P.M.draw(c,"table","ELSIE",t=s.u,seat=(649,730),scale=.78))
                s.put(1030,lambda c:P.M.draw(c,"idle","BEN" if state=="window" else "ARTHUR",1610,1030,s.u,-1,1.14))
        if name=="flood":
            s.put(810,lambda c:P.M.draw(c,"idle","OMAR",1824,810,s.u,-1,.77,over=P.people.wardrobe("OMAR","rain","wet")))
            s.put(715,lambda c:P.M.draw(c,"idle","ROSIE" if state=="square" else "BEN",635 if state=="square" else 487,690 if state=="square" else 536,s.u,1,.94))
        if name=="seawall" and state!="long":
            for x,who in [(850,"BEN"),(1510,"OMAR")]: s.put(1000,lambda c,x=x,w=who:P.M.draw(c,"idle",w,x,1000,s.u,1 if x<1200 else -1,.99,over=P.people.wardrobe(w,"rain","wet")))
        for z,f in sorted(q,key=lambda a:a[0]): f(c)
        im=Image.frombytes('RGB',(1440,810),bytes(sf.get_data()),'raw','BGRX')
        sheet.paste(im.resize((720,405)),(i%2*720,i//2*405))
    sheet.save('assets/placesC_'+name+'.jpg',quality=93)
if __name__=="__main__": test(sys.argv[1])

def elevated():
    from filmkit.lib import Scene
    from filmkit import film
    film.load(".")
    sheet=Image.new('RGB',(1280,1080))
    for j,(name,i) in enumerate([('sea',0),('seawall',0),('flood',0),('elsie',3),('hill',1),('sea',2)]):
        state,opts=cases[name][i]
        key='gr_'+name+'+'+state+'+withhigh'
        bg=P.bake(key)
        surface=cairo.ImageSurface.create_for_data(bytearray(bg.tobytes('raw','BGRX')),cairo.FORMAT_RGB24,2400,1350)
        shot=SimpleNamespace(stage=key,duration=3.,line={},dialogue=False)
        frames=[]
        for t in (0.,.76,1.62):
            sf=cairo.ImageSurface(cairo.FORMAT_RGB24,640,360)
            c=cairo.Context(sf)
            cx,cy,zoom=P.camera(key,'high')
            c.translate(320,180); c.scale(zoom/3,zoom/3); c.translate(-cx,-cy)
            c.set_source_surface(surface); c.paint()
            s=Scene(c,shot,t,t,{})
            P.live(s,**opts)
            if name=='elsie':
                s.seat('ELSIE','table','elsie')
                s.seat('ARTHUR','table','arthur',d=-1)
            if name in ('seawall','flood','hill'):
                for who,at in zip(('BEN','OMAR'),dict(hill=['road','center'],flood=['rosie','step'],seawall=['left','right'])[name]):
                    s.on(who,'idle',at,over=P.people.wardrobe(who,'rain','wet'))
            s.flush()
            frames.append(bytes(sf.get_data()))
        assert len(set(frames))==3
        sheet.paste(Image.frombytes('RGB',(640,360),frames[-1],'raw','BGRX'),(640*(j%2),360*(j//2)))
    sheet.save('assets/placesC_high.jpg',quality=92)
