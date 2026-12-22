from pathlib import Path
import sys
root=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(root))
from rz_fx import *
from rz_core import Cam

def strip(name,w,h,n,draw):
    assert w*n<=1600
    a=cairo.ImageSurface(cairo.FORMAT_ARGB32,w*n,h)
    for i in range(n):
        def render():
            b=cairo.ImageSurface(cairo.FORMAT_ARGB32,w,h)
            c=cairo.Context(b)
            draw(c,i,i*.29,i/(n-1))
            return b
        b=render()
        assert bytes(b.get_data())==bytes(render().get_data())
        c=cairo.Context(a)
        c.translate(w*i,0)
        c.rectangle(0,0,w,h)
        c.clip()
        c.set_source_rgb(.145,.115,.23)
        c.paint()
        c.set_source_surface(b,0,0)
        c.paint()
        line(c,[(0,0),(0,h)],INK,2)
    a.write_to_png(str(root/'out/fx'/(name+'.png')))

def field(c,i,t,u):
    f=Field.camera(176+69*u,137,Cam(27,2.2,450,210))
    f.ring(c,t,u)
    ground_fire(c,0,137,420,t,50,f)
    trail(c,[(j*5,92) for j in range(54)],t,50,f)
    berries(c,327,100,t,100,f)
    ice(c,418,301,t,43,1,Field(190,301,43))
    ear(c,77,213,t,167)
    ear(c,111,213,t,167,Field(190,213,43))
    flame(c,185,292,t,21)
    smoke(c,243,295,t,127)
strip('field',420,310,3,field)

def fire(c,i,t,u):
    fireball(c,(39,98),(210,98),t,88,u,u)
    fireball(c,(64,212),None,t,155,u,result='puff')
    fireball(c,(173,208),None,t,223,u,result='spark')
    flame(c,135,365,t,49+74*u,u)
strip('fire',268,374,5,fire)

def twister(c,i,t,u):
    for l in ['back','front']:
        tornado(c,117,409,t,8.4 if i!=3 else 4.2,l,.51 if i==0 else 1,1 if i==3 else 0,.87 if i==4 else 0,.67 if i==5 else 0)
        if l=='back':
            lit(c,lambda cc:phone(cc,117,241,110))
strip('vortex',234,432,6,twister)

def wind(c,i,t,u):
    water(c,(26,129),(302,110),t,51)
    window(c,264,264,102,u)
    sneeze(c,20,268,t,86,u)
    sneeze(c,35,391,t,260,u,True)
    berries(c,282,420,t,185)
    if i==3:speed_lines(c,380,450,211,255,.7,109,seed=1,n=24)
strip('wind',380,450,4,wind)

def kit_test(c,i,t,u):
    kit(c,115,360,186,i,i*12,i==0)
    castle(c,143,565,34,u,.86 if i==3 else 0)
    if i==0:contents(c,155,186,482)
    if i==1:kit(c,127,190,284)
    tape(c,26,607,80)
strip('kit',290,620,4,kit_test)

def laundry(c,i,t,u):
    vending(c,104,332,146,u)
    cart(c,293,332,174,10*i)
    cape(c,(270,105),(375,105),t,87,u)
    capes(c,289,207,182)
strip('laundry',394,358,4,laundry)

def heart(c,i,t,u):
    shoebox(c,185,345,882,i>0,i==2)
    note(c,182,360,1440,u)
    band(c,187,600,t,1072,i==2)
strip('heart',370,667,3,heart)

def devices(c,i,t,u):
    scanner(c,91,85,t,562,u,1)
    phone(c,280,85,870)
    pin(c,354,82,684)
    row(c,192,208,210,'BLAZE',1,40,u)
    row(c,192,266,210,'BEN','RANK 0','HAZARD',u)
    sign(c,140,341,273)
    sign(c,323,342,284,True)
    def scene(cc,x,y,w,h):
        box(cc,x,y,w,h,'6c4062',0,0)
        tornado(cc,x+w*.55,y+h,t,h/43)
    tv(c,131,478,149,scene)
    photo(c,330,452,461,lambda cc,x,y,w,h:kit(cc,x+w*.49,y+h,26,1),.12)
strip('devices',394,596,4,devices)

cam=Cam(120,2,850,960)
f=Field.camera(652,390,cam)
for i in range(120):
    a=i*tau/120
    x,y=cam.pt((652-960)/135+3*cos(a),0,850/135-3*sin(a))
    assert abs(abs(x-f.centre(y))-f.ground(y))<.0001
print('projection and repeat renders OK')
f=Field(200,100,40)
assert f.entry((0,100),(400,100))==.2
assert f.entry((200,100),(400,100))==0
assert f.entry((0,221),(400,221)) is None
for fn in (lambda c:trail(c,[(0,100),(400,100)],0,40,f),
           lambda c:fireball(c,(0,100),(400,100),0,40,1,field=f)):
    b=cairo.ImageSurface(cairo.FORMAT_ARGB32,400,200)
    fn(cairo.Context(b))
    data=bytes(b.get_data())
    assert not any(data[4*(i*400+330):4*(i*400+400)].strip(b'\0') for i in range(200))
print('fast crossings OK')
