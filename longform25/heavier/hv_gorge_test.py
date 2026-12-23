import hv_gorge as g

def crossing():
    g.sheet("crossing",[("gorge:day+wide",{}),("cabin",dict(wave=True)),("wide",dict(fall=1,cable="loose",sag=.12)),("above",{}),("wide",dict(fall=1,cable="ben",sag=.12)),("cabin",dict(fall=1,swing=.09,emo='scared'))])

def station():
    g.sheet('shaft',[("gorge:day+station" if w in ("hanging","new") else "station",dict(weight=w,drop=.59 if w=='falling' else 0,u=.4)) for w in ('hanging','groaning','break','falling','gone','new')])
    g.sheet('deck',[('ben',dict(damage=d,doors=n)) for d,n in [(0,0),(.23,0),(.5,1),(.75,2),(.90,2),(1,2)]]+[('station',dict(cable='ben')),('land',dict(door=1,bridge=1,rosie=None))])

def crowd():
    g.sheet('line',[('line',dict(count=n,step=s)) for n,s in [(1,0),(15,0),(99,0),(100,.25)]])

def details():
    for key in ('hands','shoes'):
        g.sheet(key,[(key,dict(slide=i)) for i in (0,1)])
    g.sheet('face',[('face',{}),('face',dict(face=dict(emo='sad',mouth=.85)))])

def arrival():
    g.sheet('arrival',[('land',dict(t=.32)),('land',{}),('land',dict(door=.5,bridge=.65)),('land',dict(door=1,bridge=1,rosie=None)),('station',dict(cable='line',damage=.81,doors=2)),('cabin',dict(wave=True,u=.1))])

def verify():
    import time
    slots=[slot for row in g.ranks() for slot in row]
    assert sorted(i for i,*_ in slots)==list(range(100))
    for i,x,y,h,d in slots:
        _,H,hands=g.puller(i,h,d,True,0)
        assert sum(abs(Y)<.04*H for X,Y in hands.values())==(1 if i in (99,) else 2), (i,hands)
    surf=g.cairo.ImageSurface(g.cairo.FORMAT_RGB24,800,450)
    c=g.cairo.Context(surf)
    c.scale(1/3,1/3)
    for j in range(12):
        r=g.ben(c,j/12,damage=j/12,doors=j//5)
        assert abs(r['hands']['r'][1]-r['hands']['l'][1])<1
    start=time.perf_counter()
    for i in range(12):
        g.line(c,i/24,slide=i/12)
    print('cached ms/frame at 800',round((time.perf_counter()-start)*1000/12))
    from filmkit.lib import Scene
    from types import SimpleNamespace
    for v in g.VIEWS:
        assert g.bake(v).size==(2400,1350)
        scene=Scene(c,SimpleNamespace(stage=g.resolve(v),duration=3),.5,.5,{})
        g.live(scene)
        scene.flush()
        assert g.resolve(g.resolve(v))==g.resolve(v)
        assert g.marks(v)['stand'] and 'floor' in g.walk(v)

if __name__=='__main__':
    import sys
    for name in sys.argv[1:] or ['crossing','station','arrival','crowd','details','verify']:
        dict(details=details,crossing=crossing,station=station,arrival=arrival,crowd=crowd,verify=verify)[name]()
