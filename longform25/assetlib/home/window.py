"""Floor-referenced sash window, painted timber sill and sliding drapes."""
import cairo
from ..core import _save, _box, _line, _shape, _oval, _grad

meta=dict(name="window",size_m=(2.06,2.26),views=("side",),
          contacts={"sill":(0,.78),"latch":(0,1.44),"rail":(0,2.23)},
          animatable={"time":("day","night"),"curtains":(0.,1.)})

def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    s=state or {}
    night=s.get("time")=="night" or s.get("night",False)
    opening=max(0,min(1,s.get("curtains",1)))
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        trim="ae8469"
        _box(c,-81,-216,162,139,.8,_grad(-216,-77,"fff5dc","e3ba92"),trim,.65)
        _box(c,-77,-212,154,131,.5,"fff6db",trim,.5)
        with _save(c):
            c.rectangle(-73,-208,146,124)
            c.clip()
            _box(c,-73,-208,146,124,0,_grad(-208,-95,*("273461","817db4") if night else ("66b8e7","e1ffff")))
            if night:
                for i in range(28):
                    _oval(c,i*31%143-71,-207+i*47%56,.44,.5,"fffae4")
                _oval(c,31,-182,12,12,"fff5ba")
                _oval(c,36,-186,10,10,_grad(-208,-95,"273461","817db4"))
            else:
                for a,b in ((-42,-179),(49,-159)):
                    for u,v,r in ((-14,0,8),(-3,-5,12),(10,-1,9),(18,1,6)):
                        _oval(c,a+u,b+v,r,r*.74,"fffaf0")
                    _box(c,a-16,b,35,6,3,"fffaf0")
            for i,(a,h) in enumerate(((-74,41),(-49,53),(-24,36),(1,45),(26,32),(51,51))):
                _box(c,a,-84-h,25,h,0,("414572","505680")[i%2] if night else ("91bbc9","a8cdd4")[i%2])
                for j in range(3):
                    for k in range(3):
                        _box(c,a+4+j*6,-80-h+k*9,3.4,5,0,
                             ("ffcf79" if (i+k+j)%3 else "333961") if night else "7399b3")
            for i in range(12):
                _oval(c,-76+i*14,-87-i*7%14,17,15,("264460","325570")[i%2] if night else ("62ae86","8bc889")[i%2])
            for a,w in ((-29,12),(-11,4),(68,18)):
                _shape(c,[(a,-208),(a+w,-208),(a+w-62,-84),(a-62,-84)],"fffefe21")
        _box(c,-73,-208,146,124,0,"ffffff00",trim,.7)
        _box(c,-2,-209,4,126,.25,"fff3da",trim,.48)
        _box(c,-74,-147,148,6,.4,_grad(-147,-141,"fffdf0","f2cc9f"),trim,.55)
        _box(c,-6,-146,12,4,.65,"ba7849","895336",.35)
        _box(c,-1,-146,6,2,.7,"ffdc82","a66134",.32)
        _box(c,-86,-79,172,5,1,_grad(-79,-74,"ffefd3","dea276"),trim,.5)
        _box(c,-83,-74,166,3,.4,"cc956f",trim,.35)
        _box(c,-100,-224,200,2.5,1,"ad6844","714332",.48)
        for d in (-1,1):
            with _save(c):
                c.scale(d,1)
                _oval(c,100,-223,3,3,"ecad60","925138",.45)
                start=72*opening-1
                w=(94-start)/5
                for i in reversed(range(5)):
                    a=start+i*w
                    _box(c,a+w*.5-1,-225,2,8,1,"f3ad63","984935",.36)
                    _shape(c,[(a,-219),(a+w,-219),(a+w+1,-133),(a+w+1,-56),
                              (a+w*.72,-52,a+w*.25,-58,a,-54),(a-1,-111,a+.8,-177,a,-219)],
                           _grad(-219,-55,"b34950","ea7661","cd5050"),"933949",.46)
                    _shape(c,[(a+w*.5,-218),(a+w,-218),(a+w+.7,-56),(a+w*.61,-55),
                              (a+w*.78,-120,a+w*.45,-155,a+w*.5,-218)],"91334354")
                    _line(c,[(a+w*.23,-216),(a+w*.39,-166,a+w*.1,-100,a+w*.22,-61)],"ffb18b88",.65)
                    _line(c,[(a,-58),(a+w,-59)],"9b3d48",.4)
                _box(c,start,-220,94-start,5,.65,"e9745d","993d43",.4)
