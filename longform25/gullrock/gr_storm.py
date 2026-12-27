"""Gull Rock coast. See PLACES_C.md. All motion uses seconds."""
from math import sin, cos, atan2, pi
import random
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,rect,oval,line,poly,grad,halo,hexmix,tree_round,plant,floor_lines
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,foam,gold,wood='152636','ecfffa','ffd27c','92583c'
cam=R.Cam(510,1.85,1080)
places={}
def zone(x,y,w,h):
    return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
def place(name,default,points,zones,views,seats=None):
    def register(fn):
        key='gr_'+name
        places[key]=(default,fn)
        R.register(key,cam,{k:cam.world(*v) for k,v in points.items()},
                   [[cam.world(*p) for p in z] for z in zones],
                   seats={k:(*cam.world(*v),'front',.44) for k,v in (seats or {}).items()},
                   framings=views)
        R.ENGINE_SETS.add(key)
        R.MODULE[key]=__file__
        @S.stage(key,native=True,info='Gull Rock '+name)
        def plate(L,o):
            fn(L.ctx['mid'],o['variant'] or default,None,0,{})
        return fn
    return register

def live(s,**opts):
    key,_,state=SL.parse(s.stage)[:3]
    default,fn=places[key]
    state=state or default
    t=opts.pop('t',s.u)
    fn(None,state,s.put,t,opts)
    if opts.get('beam'): s.put(1450,beam(t,**opts.get('light',{})))
    if opts.get('rain',state in ('storm','long','crest','end','square','street','flood')):
        for z,layer in zip((650,970,1500),('far','middle','near')):
            s.put(z,lambda c,l=layer:rain(c,t,l,opts.get('wind',1)))
    if opts.get('flash'): s.put(1510,lambda c:rect(c,0,0,2400,1350,'edffff',opts['flash']))
    if state=='fog' or opts.get('fog'):
        s.put(1520,lambda c:mist(c,t,opts.get('fog',.42)))

def beam(t,origin=(-520,40),period=5,phase=0):
    def draw(c):
        x,y=origin
        a=.3+1.15*sin(t*2*pi/period+phase)
        for w in (.13,.09,.056):
            poly(c,[(x,y)]+[(x+4200*cos(a+k),y+4200*sin(a+k)) for k in (-w,w)],'fff4be',0,.13)
    return draw

def rain(c,t,layer='near',wind=1):
    j=['far','middle','near'].index(layer)
    r=random.Random(413+j)
    for i in range((530,300,112)[j]):
        v=(740+520*j)*r.uniform(.75,1.25)
        x=(r.random()*2700-t*v*.38*wind)%2700-150
        y=(r.random()*1500+t*v)%1500-100
        h=v*(.021+.012*j)
        line(c,[(x,y),(x-.38*h*wind,y+h)],foam,1.5+j,.23+.09*j)

def mist(c,t,a):
    rect(c,0,0,2400,1350,foam,a*.55)
    for i in range(20):
        halo(c,(i*471+t*42)%4200-900,300+i*197%1050,950,180,foam,a)

pal={
'moon':('091932','427e91','255570','0b263c','fff2bc'),
'gold':('e88e66','fff5b1','cb8866','265164','fffada'),
'storm':('071426','345964','214c59','081f31','a8dbdf'),
'fog':('dfafbb','fff0db','91acaf','406779','fffbdf'),
'dawn':('937eaa','ffc3ae','66869a','284759','fff4ce'),
'sun':('52bde3','ffefd0','40b6bd','196482','fff5b4')}
def coast(c,state,h=525):
    a,b,d,e,l=pal.get(state,pal['storm'])
    grad(c,0,0,2400,h,a,b)
    r=random.Random(43)
    if state=='moon':
        for i in range(120): oval(c,r.randrange(2400),r.randrange(h),r.uniform(1,3),2,foam,0,.65)
    if state in pal and state!='storm':
        y=203 if state=='moon' else h-52
        halo(c,1700,y,550,510,l,.53)
        oval(c,1700,y,102,102,l,0)
    for i in range(31):
        x=r.randrange(2600)-100
        y=r.randrange(20,h-40)
        for j in range(4):
            oval(c,x+j*54,y,165-j*20,12+j*4,a if state not in ('sun','gold') else foam,0,.15)
    for j in range(2):
        pts=[(x,h-8-(.5+.5*cos(x*.003+j))*(80-32*j)-r.randrange(14)) for x in range(0,2440,40)]
        poly(c,pts+[(2400,h),(0,h)],hexmix(b,e,.42+j*.24),0)
    for x in range(0,2400,28):
        y=h-r.randrange(9,37)
        rect(c,x,y,26,h-y,e)
        poly(c,[(x-2,y),(x+13,y-11),(x+28,y)],e,0)
        if state=='moon' and r.random()<.42: rect(c,x+6,y+4,6,5,gold)
    grad(c,0,h,2400,1350-h,d,e)

def wave(x,t,height=23,phase=0,wind=1):
    u=x*.0105+phase-t*wind*1.86
    return height*(sin(u)+.33*sin(2*u+.75)+.21*sin(x*.021+phase+t*1.7))

def water(c,t,state,y,sw,front=False):
    a,b,d,e,l=pal.get(state,pal['storm'])
    h=sw['height']
    start=y if front else 526
    for j in range(9):
        base=start+(1350-start)*(j/9)**1.6
        if not front and base>y+120: break
        f=1 if front else min(1,(base-520)/410)
        pts=[(x,base+f*wave(x,t,**sw)) for x in range(-20,2440,20)]
        col=hexmix(d,e,min(1,(base-500)/950))
        poly(c,pts+[(2420,1520),(-20,1520)],col,0)
        for k in range((j*7)%11,114,11):
            x,v=pts[k]
            line(c,pts[k:k+2+(k+j)%6],l if abs(x-1700)<160*f+54 else '85d9d7',2+4*f,.36+.27*sin(k+j))
            if v<base-h*.8 and h>35:
                line(c,pts[k:k+6],foam,8,.74)
                spray(c,x,v,t,k,.6)
        for k in range(19):
            x=(k*333+j*95+t*57*sw['wind'])%2600-100
            v=base+f*wave(x,t,**sw)+12+13*(k%3)
            oval(c,x,v,12+k%6*10,1+f*2,l if abs(x-1700)<180 else d,0,.44)

def spray(c,x,y,t,seed=0,s=1):
    for i in range(19):
        u=(t*1.7+i*.371+seed*.18)%1
        oval(c,x+s*(i-12)*12*u,y-s*(70+i*8)*4*u*(1-u),s*(3+i%6),s*(4+i%9),foam,0,.8*(1-u))

def afloat(x,y,t,sw,span=150):
    a,b=[wave(x+k,t,**sw) for k in (-span,span)]
    return x,y+wave(x,t,**sw),atan2(b-a,span*2)*.62

def extra(c,i,x,y,s,t,move='idle',d=1):
    M.draw(c,move,K.extra(340+i,'elder' if i%9==0 else 'adult','f' if i%3==0 else 'm'),
           x,y,t+i*.16,d,s,outfit='stripe',wear=dict(top='666260',pants='454347'),travel=False)

def rider(c,who,x,y,t,s=1):
    if callable(who): who(c,x,y,t,s)
    elif who: M.draw(c,'sit',who,x,y+110*s,t,1,s,seat=(x,y))

def swan(c,t,crew=(),pedals=True,rate=8,**kw):
    poly(c,[(-346,-140),(-428,-290),(-280,-232),(220,-197),(300,-60),(-301,-48)],'b2ced3',7)
    for i,x in enumerate((-146,81)):
        box(c,x-76,-219,42,147,'49747a',18,6)
        box(c,x-70,-114,150,35,'487579',15,5)
        if i<len(crew): rider(c,crew[i],x,-114,t,.94)
    poly(c,[(-408,-202),(-245,-162),(223,-161),(325,-218),(315,-97),(249,-8),(126,44),(-210,42),(-324,-58)],'fffdf0',8)
    line(c,[(-309,-60),(-213,-12),(126,-8),(245,-41)],'76b5b8',19)
    for w,col in [(102,ink),(89,'fffdf0')]:
        c.move_to(229,-112); c.curve_to(451,-250,181,-462,348,-502)
        c.set_line_width(w); c.set_source_rgb(*(int(col[i:i+2],16)/255 for i in (0,2,4))); c.stroke()
    oval(c,367,-508,95,74,'fffdf0',7)
    poly(c,[(429,-529),(539,-490),(516,-486),(522,-471),(430,-477)],'f6a039',6)
    oval(c,391,-517,12,19,ink,0); oval(c,395,-524,4,6,foam,0)
    line(c,[(365,-548),(401,-541)],ink,7)
    for i in range(3):
        line(c,[(-260+i*18,-137+i*23),(-129,-89+i*20),(-44,-114+i*20)],'aacacc',10)
    if pedals:
        oval(c,127,-95,55,55,'426275',6)
        for k in (-1,1):
            x,y=127+k*51*cos(rate*t),-95+k*51*sin(rate*t)
            line(c,[(127,-95),(x,y)],foam,9); box(c,x-24,y-8,48,16,'e8aa4d',5)

def rowing(c,t,crew=(),stroke=1,**kw):
    box(c,-336,-154,672,144,'603c32',48,7)
    for i,x in enumerate((-140,105)):
        box(c,x-74,-110,155,27,'db9962',4)
        if i<len(crew): rider(c,crew[i],x,-110,t,.93)
    poly(c,[(-406,-163),(-201,-118),(209,-118),(404,-172),(300,-10),(205,47),(-277,45)],wood,8)
    line(c,[(-391,-151),(-196,-109),(209,-109),(392,-161)],'f0be80',15)
    line(c,[(-325,-68),(0,-45),(330,-77)],'543533',7)
    c.save(); c.translate(-15,-110); c.rotate(-.49+stroke*.24*sin(t*4))
    box(c,-375,-10,489,20,'daa169',5,4); box(c,-411,-32,140,64,'c88249',17,4)
    c.restore()

def ferry(c,t,crew=(),deck=18,**kw):
    box(c,-484,-350,947,245,'e6dec0',22,9)
    box(c,78,-505,306,175,'f4eaca',12,8)
    for i in range(3): box(c,96+95*i,-481,80,99,'285463',9,6)
    box(c,-249,-530,117,206,'41434a',9,8)
    rect(c,-248,-487,114,40,'daa54a')
    line(c,[(247,-502),(247,-623)],ink,10)
    halo(c,247,-615,95,95,gold,.7); oval(c,247,-615,16,19,gold,4)
    for i in range(8): box(c,-454+i*111,-317,93,108,'244653',12,4)
    for i in range(deck): extra(c,i,-454+890*i/max(deck-1,1),-166,.29,t)
    for i,who in enumerate(crew):
        if callable(who): who(c,327-i*94,-168,t,.36)
        elif who: M.draw(c,'idle',who,327-i*94,-168,t,1,.36)
    poly(c,[(-562,-183),(394,-183),(618,-254),(520,-67),(390,64),(-431,64)],'24505a',10)
    line(c,[(-546,-166),(397,-166),(600,-228)],gold,19)
    for i in range(6): oval(c,-385+i*147,-93,28,28,ink,6); oval(c,-385+i*147,-93,16,16,'90bac0',0)
    oval(c,522,-163,47,47,'ef8b43',5); oval(c,522,-163,25,25,'214451',4)

def boat(c,t,kind,x,y,sw,scale=1,lift=0,d=1,tail=0,wake=1,**kw):
    q,v,a=afloat(x,y,t,sw,180*scale)
    if tail:
        prev=(x-d*498*scale,v-110*scale)
        for i in range(tail):
            xx=x-d*(700+i*295)*scale
            _,yy,r=afloat(xx,y,t,sw,105*scale)
            line(c,[prev,(xx,yy-9*scale)],'dbb47b',max(2,9*scale))
            prev=xx,yy-9*scale
            c.save(); c.translate(xx,yy); c.rotate(r); c.scale(scale,scale)
            box(c,-118,-29,236,36,'718792',5,6)
            box(c,-103,-23,60,19,ink,3)
            for k in range(3): extra(c,i*3+k+41,-53+k*57,-22,.29,t,d=d)
            c.restore()
    c.save(); c.translate(q,v-lift); c.rotate(a-d*min(.22,lift/900)); c.scale(d*scale,scale)
    {'swan':swan,'row':rowing,'ferry':ferry}[kind](c,t,**kw)
    c.restore()
    if wake:
        for i in range(10):
            xx=x-d*(235+i*38)*scale
            yy=y+wave(xx,t,**sw)
            oval(c,xx,yy,69*scale,10*scale,foam,0,.65-i*.055)
            spray(c,xx,yy,t,i,scale*wake*.56)

def swimmer(c,t,x,y,sw,who='BEN',scale=.85,d=1):
    _,v,a=afloat(x,y,t,sw,75)
    c.save(); c.translate(x,v); c.rotate(a)
    if callable(who): who(c,0,0,t,scale)
    else: M.draw(c,'idle',who,0,223*scale,t,d,scale)
    c.restore(); spray(c,x,v,t,0,.46)

@place('sea','moon',dict(center=(1200,990),stern=(790,990),bow=(1580,990)),
       [zone(60,800,2280,485)],dict(high=(1200,500,1750),medium=(1200,730,1440),close=(1275,650,710)))
def sea(c,state,put,t,o):
    if not put: return coast(c,state)
    sw=dict(height=o.get('height',63 if state=='storm' else 16),wind=o.get('wind',1),phase=o.get('phase',0))
    y=o.get('y',982)
    put(100,lambda c:water(c,t,state,y,sw))
    if o.get('swimmer'): put(790,lambda c:swimmer(c,t,y=y,sw=sw,**o['swimmer']))
    if o.get('boat'):
        put(810,lambda c:boat(c,t,o['boat'],o.get('x',1200),y,sw,**o.get('ride',{})))
    put(1300,lambda c:water(c,t,state,y,sw,True))
