"""Red Marble, a small railway town in a red desert. Plate 2400 x 1350, horizon 470. Call live once per scene frame.
be_street  main street: bakery, cinema, water tower behind; the Marble on its stone neck above the town (tod gold / dusk / night)
be_square  the square with the bell frame, banner, cake table                       (+party)
be_home    kitchen: fridge, table, window to the Marble
be_garage  garage with the chalk list on the wall
be_station platform and the train                                                   live train = x of its front
be_hill    up on the table mountain, right beside the Marble                        live off = metres it has moved
be_road    the only road down; the rock comes from the left                         live rock=(x, angle)
be_lake    the dry lake with the Marble in it, shade, the town behind"""
from math import sin,cos,pi,exp
from random import Random
from filmkit.lib import SL,K,M,A,OB,FX
import la_nature as N
from la_core import box,rect,line,poly,halo,oval,grad,label,tree_round,floor_lines,string_lights,hedge
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,gold,coral,teal,white='33283e','fff3da','ffc94a','e8663f','3f9f92','fffdf6'
sets,views,actions={},{},{}
cam=R.Cam(470,2.5,1200)
DARK=('night','storm')
def ppm(y):return (y-470)/2.5
def state(tod,v):
    prefix,_,part=(v or '').partition('_')
    return (prefix,part) if prefix in('gold','dusk') else (tod,v or '')
def layout(key,extra,frames,zones,seats=None,base=1095):
    points=dict(center=(1200,base),left=(910,base),right=(1490,base),hero=(910,base));points.update(extra)
    f=dict(wide=(1200,675,2400),medium=(1200,825,1460),close=(910,765,800),low=(1200,900,1590));f.update(frames)
    views[key]=f
    floors=[[cam.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]] for a,b,d,e in zones]
    chairs={k:(*cam.world(x,y),face,h) for k,(x,y,face,h) in (seats or {}).items()}
    R.register(key,cam,{k:cam.world(*p) for k,p in points.items()},floors,[],chairs,framings=f,z_main=cam.yz(base))
def stage(key):
    def reg(fn):
        sets[key]=fn;R.ENGINE_SETS.add(key);R.MODULE[key]=__file__
        @S.stage(key,native=True,info='Red Marble '+key)
        def draw(L,o):
            c=L.ctx['mid'];tod,v=state(o['tod'],o['variant']);fn(c,tod,v);light(c,tod)
        return fn
    return reg
def live(s,t=None,**o):
    key,tod,v=SL.parse(s.stage)[:3]
    tod,v=state(tod,v)
    if key in actions:actions[key](s.put,s.u if t is None else t,tod,v,**o)
def patch(c,p,col,a=1):poly(c,p,col,0,a,False)
def dot(c,x,y,r,col,a=1):oval(c,x,y,r,r,col,0,a,False)
def light(c,tod):
    tint=dict(gold=('ffa43a',.13),dusk=('d2488a',.17),night=('0b1450',.24))
    if tod in tint:rect(c,0,0,2400,1350,*tint[tod])
SKY=dict(day=('4fb8dc','fdeccb'),gold=('7fb0d0','ffcf8a'),dusk=('6a4a8c','ff8f6a'),night=('131a4a','4a4a92'))
SEA=dict(day=('22b8c4','0d8ba6'),gold=('49b3b4','1d7f98'),dusk=('8a6fb0','3a4a86'),night=('223a86','0f1f55'))
def sky(c,tod,hz=470,sun=(1850,170)):
    grad(c,0,0,2400,hz+4,*SKY[tod])
    if tod=='night':
        r=Random(4)
        for i in range(120):dot(c,r.randrange(2400),r.randrange(0,hz-60),r.uniform(1.2,3.4),'fff6d8',.8)
        halo(c,430,150,230,230,'fff3c4',.5);dot(c,430,150,62,'fff7d6')
        for x,y,q in((-20,-14,12),(22,10,16),(4,30,8)):dot(c,430+x,150+y,q,'eadfb4')
    else:
        halo(c,*sun,420,420,'fff2ac',.7 if tod=='day' else .95);dot(c,*sun,66,'fffbe0')
        r=Random(9)
        for i in range(6):
            x,y=r.randrange(-60,2300),r.randrange(60,300);k=.6+.5*r.random()
            for a,b,w in((0,0,120),(80,-24,100),(165,0,120),(80,18,190)):oval(c,x+a*k,y+b*k,w*k,40*k,white if tod=='day' else 'ffe6cf',0,.88,False)
def bird(c,x,y,k=1,d=1,t=0,fly=False,biscuit=False):
    c.save();c.translate(x,y);c.scale(d*k,k)
    if fly:
        q=sin(t*7)
        for s,col in((-1,'dfe7ea'),(1,white)):
            poly(c,[(-22,-30),(18,-32),(s*30-10,-62-58*q),(s*50-60,-52-70*q)],col,4)
    else:
        for x0 in(-8,9):line(c,[(x0,-26),(x0,0),(x0+13,0)],'f29d38',5)
    oval(c,-4,-44,46,26,white,5);poly(c,[(-46,-52),(-78,-46),(-44,-34)],'59687a',4)
    if not fly:oval(c,-14,-48,33,17,'aebac4',4)
    oval(c,36,-78,22,21,white,5);oval(c,43,-82,4,5,ink,0)
    line(c,[(35,-91),(49,-88)],ink,3)
    poly(c,[(54,-80),(82,-73),(55,-67)],'ffab2e',4)
    if biscuit:oval(c,86,-68,17,17,'d9a058',4);[dot(c,86+a,-68+b,2.4,'8e5a2c') for a,b in((-6,-4),(5,-6),(0,6),(8,4))]
    c.restore()

def roof(c,x,y,w,h,col=coral,over=34):
    poly(c,[(x-over,y),(x+w*.12,y-h),(x+w*.88,y-h),(x+w+over,y)],col,6)
    for j in range(1,5):
        yy=y-h*j/5
        line(c,[(x-over+(w*.12+over)*j/5,yy),(x+w+over-(w*.12+over)*j/5,yy)],'c9493a' if col==coral else 'c98f2c',4,.6)
def window(c,x,y,w,h,shut=teal,lit=False,box_=True):
    for d in(-1,1):
        bx=x-w*.44 if d<0 else x+w
        box(c,bx,y-4,w*.44,h+8,shut,5,4)
        for j in range(5):line(c,[(bx+9,y+12+j*(h-10)/5),(bx+w*.44-9,y+12+j*(h-10)/5)],ink,3,.35)
    box(c,x,y,w,h,white,6,5);grad(c,x+10,y+10,w-20,h-20,'ffe08a' if lit else '6fc4dd','ffd15c' if lit else 'c8f0f0')
    line(c,[(x+w/2,y+6),(x+w/2,y+h-6)],white,8);line(c,[(x+6,y+h*.5),(x+w-6,y+h*.5)],white,8)
    if box_:
        box(c,x-14,y+h,w+28,28,'b5654a',5,4)
        for i in range(int(w/20)+1):dot(c,x-6+i*20,y+h-6-6*(i%2),13,('ff5f7e','ffd24a','ff8fb0')[i%3]);dot(c,x+4+i*20,y+h+4,9,'3f9f5c')

SAND=dict(day=('f3c98a','e2a062'),gold=('f5bf78','d98d50'),dusk=('d9907a','a85f58'),night=('5a4a7a','3a3160'))
ROCK=dict(day=('cf6a44','e08a5c','a84c34'),gold=('d9703f','f09a5c','a84a30'),dusk=('a85058','c96c62','7a3a4c'),night=('4a3a68','5f4c82','33284e'))
def tone(tod):return ROCK[tod if tod in ROCK else 'day']
def mesa(c,tod,x,w,h,base=474,seed=1):
    a,b,d=tone(tod);r=Random(seed);top=base-h
    pts=[(x-w*.62,base),(x-w*.44,base-h*.42),(x-w*.38,top+8),(x-w*.30,top),(x+w*.32,top),(x+w*.38,top+10),(x+w*.45,base-h*.4),(x+w*.64,base)]
    poly(c,pts,a,4)
    c.save();c.new_path();[c.line_to(*q) for q in pts];c.close_path();c.clip()
    for i in range(5):
        y=top+h*(.10+.19*i);line(c,[(x-w,y+6*sin(i)),(x-w*.2,y+7),(x+w*.3,y-3),(x+w,y+5)],b if i%2 else d,h*.045,.55)
    for i in range(7):xx=x-w*.36+i*w*.115+r.uniform(-6,6);line(c,[(xx,top+4),(xx+r.uniform(-8,8),top+h*.55)],d,4,.5)
    c.restore()
def ball(c,x,y,r,a=0,tod='day',lw=None):
    """the Marble: a giant round red rock with pale bands; a = how far it has turned"""
    q,b,d=tone(tod);c.save();c.translate(x,y);oval(c,0,0,r,r,q,lw or max(4,.022*r))
    c.new_path();c.arc(0,0,r*.985,0,2*pi);c.clip()
    patch(c,[(r*cos(t),r*sin(t)) for t in [-.5+i*.2 for i in range(16)]]+[(.86*r*cos(t)-.12*r,.86*r*sin(t)-.10*r) for t in [2.5-i*.2 for i in range(16)]],d,.55)
    c.rotate(a)
    for i,yy in enumerate((-.62,-.30,.04,.36,.66)):line(c,[(-1.1*r+.2*r*j,r*(yy+.05*sin(j*1.1+i*2))) for j in range(12)],b if i%2 else 'f3b98a' if tod!='night' else '7a6aa0',r*(.07,.045,.09,.05,.06)[i],.62)
    rr=Random(5)
    for i in range(9):
        an,ra=rr.random()*6.28,rr.uniform(.2,.8)*r;x0,y0=ra*cos(an),ra*sin(an);line(c,[(x0,y0),(x0+.11*r,y0+.05*r),(x0+.15*r,y0+.15*r)],d,max(2,.014*r),.7)
    c.restore()
    oval(c,x-.36*r,y-.48*r,.24*r,.13*r,'ffe2b8' if tod!='night' else '8a7ab8',0,.28)
def perch(c,tod,x,y,r,lean=0,gone=False,a=0):
    """neck of stone with the Marble on it; y = foot of the neck"""
    q,b,d=tone(tod);h=.85*r
    if gone:poly(c,[(x-.34*r,y),(x-.16*r,y-.45*h),(x-.05*r,y-.38*h),(x+.04*r,y-.5*h),(x+.14*r,y-.42*h),(x+.32*r,y)],q,4);return
    poly(c,[(x-.40*r,y),(x-.16*r,y-h*.55),(x-.24*r,y-h),(x+.24*r,y-h),(x+.15*r,y-h*.5),(x+.38*r,y)],q,4)
    line(c,[(x-.13*r,y-h*.6),(x+.12*r,y-h*.66)],d,max(3,.03*r),.7)
    ball(c,x+lean*r,y-h-.90*r,r,a+lean,tod)
def cactus(c,x,y,k=1,tod='day'):
    col,ed=('4f9a5a','35704a') if tod!='night' else ('3a5a6a','2a4452')
    def arm_(pts):line(c,pts,'33283e',54*k);line(c,pts,col,42*k);line(c,pts,ed,5*k,.6)
    arm_([(x,y),(x,y-230*k)]);arm_([(x,y-90*k),(x-70*k,y-96*k),(x-74*k,y-165*k)]);arm_([(x,y-130*k),(x+64*k,y-136*k),(x+68*k,y-205*k)])
    dot(c,x,y-256*k,12*k,'ff7fa0');dot(c,x+68*k,y-230*k,9*k,'ff7fa0')
def ground(c,tod,y=470,x0=0,x1=2400):
    grad(c,x0,y,x1-x0,1350-y,*SAND[tod]);r=Random(8)
    for i in range(80):
        yy=y+10+(1340-y)*r.random()**1.3;w=10+(yy-y)*.10;xx=r.randrange(x0,x1);line(c,[(xx-w,yy),(xx,yy-3),(xx+w,yy)],'b8713f' if tod!='night' else '2c2450',2+(yy-y)*.004,.30)
def desert(c,tod,marble=True,lean=0,gone=False):
    sky(c,tod)
    for x,w,h,s in((260,520,150,2),(1000,380,96,3),(2230,560,170,4)):mesa(c,tod,x,w,h,474,s)
    mesa(c,tod,1560,760,210,474,6)
    if marble:perch(c,tod,1560,268,92,lean,gone)
def dust(c,x,y,m,t,n=6,col='f0c08a'):
    for i in range(n):
        q=(t*.9+i/n)%1;oval(c,x+m*(.9*q*(1 if i%2 else -1))*(.4+.2*i/n*2),y-.35*m*q,.22*m*(.5+q),.16*m*(.5+q),col,0,.55*(1-q))
def house(c,x,y,w,h,col,door=None,name=None,sign='c94f3a',rim=cream):
    box(c,x,y,w,h,col,4,6);box(c,x-14,y-18,w+28,34,rim,6,5)
    for i in range(int(w/70)):oval(c,x+40+i*70,y+34,9,9,'7a4a34',4)
    if name:box(c,x+w/2-len(name)*21-24,y+52,len(name)*42+48,74,sign,12,6);label(c,name,x+w/2,y+107,56,white)
    if door is not None:
        q=2.05*ppm(y+h);b=q*.52;X=x+door;box(c,X,y+h-q,b,q,'7a4a34',.38*b,6);box(c,X+.14*b,y+h-.89*q,.72*b,.44*q,'a9dfe0',.27*b,4);dot(c,X+.86*b,y+h-.42*q,8,gold)
# ------------------------------------------------------------------ main street
layout('be_street',dict(kerb=(1200,1120)),dict(rock=(1560,240,900),two=(1200,800,1100),bake=(420,720,1100)),[(20,965,2380,1335)])
@stage('be_street')
def street(c,tod,v):
    desert(c,tod,True,0,v=='gone');n=tod in DARK
    ground(c,tod,470)
    # far houses and the water tower
    for i,(x,w,h,col) in enumerate(((1010,120,96,'e8b48a'),(1160,150,120,'cfe0cc'),(1840,140,104,'f0d0a0'))):box(c,x,560-h,w,h+40,col,3,4);box(c,x-6,554-h,w+12,14,cream,3,3);box(c,x+w*.4,560-h*.55,26,34,gold if n else '7fb9b8',4,3)
    for d in(-1,1):line(c,[(1400+d*34,440),(1400+d*56,610)],'7a4a34',12)
    line(c,[(1354,560),(1440,500)],'7a4a34',7);box(c,1346,330,108,112,'b8895a',8,5);poly(c,[(1336,332),(1400,284),(1464,332)],'8a4a34',5)
    # bakery (left), cinema (right)
    house(c,40,330,580,610,'f7dfb4',345,'BAKERY','d8553d');box(c,90,560,240,220,white,8,6);grad(c,102,572,216,196,'8fd6e0','e4f7f0');box(c,102,700,216,12,'b8895a',2,2)
    for i in range(3):oval(c,146+i*64,684,29,21,('e0a050','c9803a','f0c070')[i],4)
    house(c,660,400,310,540,'c9dcc4',56,None)
    house(c,1960,310,470,630,'c97a5c',225,'CINEMA','3f6f6a');box(c,1990,570,170,220,cream,6,6);label(c,'TODAY',2075,620,34,'c94f3a');label(c,'GIANT',2075,670,38,ink);label(c,'PAPER',2075,712,38,ink);label(c,'ROCK',2075,754,38,ink)
    # wooden walk and road
    grad(c,0,936,2400,70,'c98f5c','a86f42')
    for x in range(-900,3400,120):line(c,[(1200+(x-1200)*.9,936),(x,1006)],'7a4a34',4,.6)
    line(c,[(0,1008),(2400,1008)],'7a4a34',8);cactus(c,1790,960,.72,tod)
# ------------------------------------------------------------------ the square
layout('be_square',dict(bell=(1200,1010)),dict(bell=(1200,760,1200)),[(20,965,2380,1335)])
@stage('be_square')
def square(c,tod,v):
    desert(c,tod,True,.0);ground(c,tod,470)
    for i,(x,w,h,col) in enumerate(((-40,420,600,'e8b48a'),(400,320,520,'cfe0cc'),(1690,330,530,'f7dfb4'),(2040,420,610,'c9a0a8'))):
        house(c,x,940-h,w,h,col,(110,60,64,120)[i]);
        for d in(.10,.70):box(c,x+w*d,940-h+66,66,84,gold if tod in DARK else '9fdce0',6,5)
    grad(c,0,936,2400,414,'f0d2a0' if tod!='night' else '4c4274','d9a468' if tod!='night' else '332a58')
    for y in(985,1050,1140,1250):line(c,[(0,y),(2400,y)],'c08a54',4,.5)
    for x in range(-1200,3700,190):line(c,[(1200+(x-1200)*.62,940),(x,1350)],'c08a54',4,.5)
def bell(c,x,y,m,ang=0,lift=0):
    """the town bell in its low frame; y = ground, about 2 m wide"""
    for d in(-1,1):box(c,x+d*1.35*m-.09*m,y-2.55*m,.18*m,2.55*m,'8a5636',5,5)
    box(c,x-1.6*m,y-2.72*m,3.2*m,.22*m,'a86f42',6,5)
    c.save();c.translate(x,y-.18*m-lift);c.rotate(ang)
    poly(c,[(-.98*m,0),(-.86*m,-.18*m),(-.66*m,-.62*m),(-.58*m,-1.25*m),(-.34*m,-1.62*m),(.34*m,-1.62*m),(.58*m,-1.25*m),(.66*m,-.62*m),(.86*m,-.18*m),(.98*m,0)],'d9a23a',6)
    box(c,-1.02*m,-.10*m,2.04*m,.16*m,'c98a2c',8,5);line(c,[(-.62*m,-.80*m),(.62*m,-.80*m)],'f3cf72',.07*m);line(c,[(-.42*m,-1.3*m),(-.52*m,-.5*m)],'ffe9a8',.09*m,.7)
    box(c,-.14*m,-1.82*m,.28*m,.24*m,'8a5636',5,4);c.restore()
def cake(c,x,y,m):
    box(c,x-.9*m,y-.75*m,1.8*m,.10*m,white,4,4)
    for d in(-1,1):box(c,x+d*.75*m-.04*m,y-.66*m,.08*m,.66*m,'a86f42',3,3)
    box(c,x-.42*m,y-1.12*m,.84*m,.38*m,'ffd9e0',8,5);box(c,x-.44*m,y-1.14*m,.88*m,.10*m,white,8,4)
    oval(c,x,y-1.38*m,.24*m,.24*m,'f2c9a4',4);oval(c,x,y-1.55*m,.24*m,.12*m,'5a3524',3)
    for d in(-1,1):dot(c,x+d*.09*m,y-1.37*m,.03*m,ink)
    line(c,[(x-.08*m,y-1.26*m),(x+.10*m,y-1.28*m)],ink,.02*m);box(c,x-.20*m,y-1.19*m,.40*m,.09*m,'2879dc',4,3)
def square_live(put,t,tod,v,bellx=1200,ang=0,banner=None,thecake=None,frame=True,**kw):
    ban=(v=='party') if banner is None else banner
    def back(c):
        if ban:
            for x in(620,1780):box(c,x-9,250,18,700,'a86f42',4,4)
            w=9*sin(1.6*t);poly(c,[(630,262),(1200,294+w),(1770,262),(1770,382),(1200,414+w),(630,382)],white,6);label(c,'WE BELIEVE IN YOU',1200,370+w*.8,92,'d8553d')
            string_lights(c,0,300,620,340,60,12,('ff7657','ffc94a','4fa08f','e7598b'));string_lights(c,1780,340,2400,300,60,12,('ff7657','ffc94a','4fa08f','e7598b'))
    put(50,back)
    if frame:put(1008,lambda c:bell(c,bellx,1008,ppm(1008),ang(t) if callable(ang) else ang))
    if thecake if thecake is not None else ban:put(1060,lambda c:cake(c,1760,1060,ppm(1060)))
actions['be_square']=square_live
# ------------------------------------------------------------------ kitchen
layout('be_home',dict(fridge=(1500,1010)),dict(fridge=(1480,720,1000)),[(60,955,2340,1335)],base=1080)
@stage('be_home')
def home(c,tod,v):
    grad(c,0,0,2400,930,'bfe0d2','dff0e0')
    for x in range(0,2400,96):line(c,[(x,0),(x,930)],'a5ccbb',5,.6)
    # window to the desert
    box(c,240,270,560,380,white,10,8);c.save();c.rectangle(258,288,524,344);c.clip();c.translate(-430,190);c.scale(.62,.62)
    sky(c,tod);mesa(c,tod,1560,760,160,560,6);perch(c,tod,1500,404,74);grad(c,0,556,2400,500,*SAND[tod]);c.restore()
    line(c,[(520,280),(520,650)],white,14);box(c,214,652,612,26,cream,6,5)
    for d in(-1,1):poly(c,[(520+d*300,240),(520+d*300,630),(520+d*210,600),(520+d*190,240)],'e8663f',6)
    # counter, shelf, stove
    box(c,120,740,900,200,'d99a5c',6,6);box(c,100,716,940,34,cream,8,6)
    for x in range(150,1000,220):box(c,x,775,190,140,'e8b074',8,5);dot(c,x+165,842,8,ink)
    box(c,900,420,380,20,'a86f42',4,4)
    for i,(h,col) in enumerate(((70,'e8663f'),(96,'f3cf72'),(60,'4fa08f'),(84,'d98aa0'))):box(c,926+i*86,420-h,58,h,col,12,5);box(c,922+i*86,414-h,66,16,cream,5,4)
    box(c,1960,520,220,420,'c98f5c',8,7);box(c,1988,548,164,180,'a9dfe0',8,5);dot(c,2152,756,10,gold);box(c,1560,250,330,210,cream,8,6);[dot(c,1610+58*i,330+34*(i%2),22,('e8663f','4fa08f','ffc94a','e7598b','8fb04e')[i]) for i in range(5)];label(c,'HOME',1725,432,40,ink)
    grad(c,0,936,2400,414,'e0a870','c08550');floor_lines(c,936,1350,'8a5636',w=4,a=.5)
    oval(c,1200,1190,620,84,'4fa08f',0,.85,False);oval(c,1200,1190,540,64,'8fcfbf',0,1,False)
    light(c,tod)
def fridge(c,x,y,m,open_=0):
    """1.7 m high, y = its foot"""
    box(c,x-.42*m,y-1.72*m,.84*m,1.70*m,'f4f6f0',.10*m,6);line(c,[(x-.41*m,y-1.16*m),(x+.41*m,y-1.16*m)],'9fb0b4',5)
    box(c,x+.26*m,y-1.56*m,.06*m,.28*m,'9fb0b4',5,4);box(c,x+.26*m,y-1.04*m,.06*m,.42*m,'9fb0b4',5,4)
    for q,(dx,dy,col) in enumerate(((-.20,-.90,'ffc94a'),(-.05,-.72,'e8663f'),(-.24,-.55,'4fa08f'))):box(c,x+dx*m-.06*m,y+dy*m-.05*m,.13*m,.11*m,col,3,3)
    box(c,x-.36*m,y-.04*m,.10*m,.05*m,ink,2,2);box(c,x+.26*m,y-.04*m,.10*m,.05*m,ink,2,2)
def home_live(put,t,tod,v,fr=True,**kw):
    if fr:put(1002,lambda c:fridge(c,1500,1002,ppm(1002)))
actions['be_home']=home_live
# ------------------------------------------------------------------ garage with the list
layout('be_garage',dict(list=(760,1080)),dict(list=(760,480,1100)),[(60,955,2340,1335)],base=1080)
@stage('be_garage')
def garage(c,tod,v):
    grad(c,0,0,2400,930,'c98a6a','dba382')
    for y in range(0,930,58):
        line(c,[(0,y),(2400,y)],'a86a50',4,.6)
        for x in range((y//58%2)*70,2400,140):line(c,[(x,y),(x,y+58)],'a86a50',4,.5)
    box(c,230,120,1120,700,'2f4a44',12,14);box(c,238,128,1104,684,'365a52',8,0)
    box(c,1560,250,380,20,'8a5636',4,4)
    for i,(h,col) in enumerate(((90,'d8553d'),(64,'f3cf72'),(104,'8d98a6'))):box(c,1590+i*110,250-h,80,h,col,6,5)
    box(c,2020,200,300,740,'8a5636',6,8);[line(c,[(2020,200+92*i),(2320,200+92*i)],'6b4028',6) for i in range(1,8)]
    grad(c,0,936,2400,414,'b8a08a','94806e');floor_lines(c,936,1350,'6e5c4e',w=4,a=.4)
def chalk(c,x,y,w,h,n=0,total=412,cols=28):
    """412 short names in chalk; the first n have a line through them"""
    rows=-(-total//cols);cw,rh=w/cols,h/rows;r=Random(4)
    for i in range(total):
        cx,cy=x+(i%cols+.5)*cw,y+(i//cols+.5)*rh;l=cw*r.uniform(.26,.40)
        line(c,[(cx-l+2*l*j/5,cy+rh*.11*(1 if j%2 else -1)*r.uniform(.5,1.2)) for j in range(6)],'e8f0e4',max(1.6,rh*.07),.85)
        if i<n:line(c,[(cx-l*1.3,cy+rh*.10),(cx+l*1.3,cy-rh*.12)],'ffb04a',max(2.2,rh*.12))
def garage_live(put,t,tod,v,n=0,clean=0,**kw):
    def draw(c):
        label(c,'WHO THINKS I CAN?',790,196,56,'fff3da');chalk(c,262,220,1056,580,int(n))
    put(50,draw)
actions['be_garage']=garage_live
# ------------------------------------------------------------------ station
layout('be_station',dict(door=(420,1010)),dict(house=(480,700,1000)),[(20,1010,2380,1335)],base=1120)
@stage('be_station')
def station(c,tod,v):
    desert(c,tod,True);ground(c,tod,470)
    house(c,60,330,560,560,'cfe0cc',330,'RED MARBLE','8a4f6d',cream);box(c,130,560,170,180,gold if tod in DARK else '9fdce0',8,6)
    # rails and platform
    grad(c,0,846,2400,70,'a8764c','8a5a3a')
    for x in range(0,2400,70):box(c,x,872,40,16,'6b4028',2,2)
    line(c,[(0,868),(2400,868)],'8d98a6',9);line(c,[(0,896),(2400,896)],'8d98a6',11)
    grad(c,0,916,2400,434,'e8cfa8' if tod!='night' else '4c4274','c9a070' if tod!='night' else '332a58');box(c,-10,910,2420,24,cream,2,5)
    for x in range(-900,3400,190):line(c,[(1200+(x-1200)*.8,934),(x,1350)],'b08050',4,.5)
    for x in(760,1900):
        box(c,x-8,470,16,450,'5a4a44',4,4);box(c,x-34,440,68,50,'fff0a8',10,5)
        if tod in DARK:halo(c,x,470,260,240,'ffd37a',.45)
def train(c,x,y,m,t=0,cars=2,roll=0):
    """x = front of the engine (it looks right), y = rail"""
    def wheel(X,r):oval(c,X,y-r,r,r,'5a3a34',5);[line(c,[(X,y-r),(X+r*.8*cos(roll+a),y-r+r*.8*sin(roll+a))],'f3cf72',4) for a in(0,1.57,3.14,4.71)];dot(c,X,y-r,r*.2,ink)
    for i in range(cars):
        X=x-3.9*m-3.5*m*(i+1);box(c,X,y-2.75*m,3.3*m,2.35*m,'c94f3a',14,7);box(c,X-6,y-2.9*m,3.3*m+12,.22*m,cream,8,5);box(c,X,y-1.25*m,3.3*m,.16*m,'f3cf72',2,3)
        for j in range(3):box(c,X+.25*m+1.0*m*j,y-2.35*m,.72*m,.80*m,'fff0b0',8,5)
        for q in(.7,2.6):wheel(X+q*m,.34*m)
        box(c,X+3.25*m,y-.75*m,.35*m,.12*m,ink,2,2)
    box(c,x-3.8*m,y-3.0*m,1.3*m,2.5*m,'2f5d50',10,7);box(c,x-3.55*m,y-2.65*m,.8*m,.75*m,'fff0b0',8,5);box(c,x-3.95*m,y-3.15*m,1.6*m,.2*m,ink,6,4)
    box(c,x-2.6*m,y-2.05*m,2.35*m,1.35*m,'3f7a68',40,7);oval(c,x-.28*m,y-1.38*m,.30*m,.66*m,'2f5d50',6);oval(c,x-.10*m,y-1.38*m,.17*m,.20*m,'fff6c0',5)
    box(c,x-.95*m,y-2.85*m,.36*m,.85*m,ink,6,5);box(c,x-1.05*m,y-2.98*m,.56*m,.18*m,ink,4,4);oval(c,x-1.75*m,y-2.12*m,.26*m,.28*m,'d9a23a',5)
    poly(c,[(x-.3*m,y-.7*m),(x+.28*m,y-.06*m),(x-.5*m,y-.06*m)],'d8553d',5)
    for q,r in((-3.2,.48),(-2.1,.48),(-1.0,.34),(-.45,.30)):wheel(x+q*m,r*m)
    for i in range(6):q=(t*.6+i/6)%1;oval(c,x-.77*m-1.7*m*q,y-3.1*m-1.3*m*q,(.16+.42*q)*m,(.14+.34*q)*m,'fff6ea',0,.75*(1-q))
def station_live(put,t,tod,v,at=None,roll=0,cars=2,**kw):
    if at is not None:put(60,lambda c:train(c,at,896,ppm(896)*.92,t,cars,roll))
actions['be_station']=station_live
# ------------------------------------------------------------------ beside the Marble
layout('be_hill',dict(push=(1360,792)),dict(ball=(1500,540,1700)),[(20,740,2380,1335)],base=792)
@stage('be_hill')
def hill(c,tod,v):
    sky(c,tod)
    # the plain and the small town far below
    grad(c,0,470,2400,420,*SAND[tod]);n=tod in DARK
    for x,w,h,s in((160,420,90,2),(760,300,60,3)):mesa(c,tod,x,w,h,474,s)
    r=Random(3)
    for i in range(26):
        x=250+i*24+r.randrange(-6,6);y=610+r.randrange(-24,30);h=r.randrange(16,30);box(c,x,y-h,26,h,('5a4c82' if n else r.choice(('f7dfb4','e8b48a','cfe0cc'))),2,3);rect(c,x+9,y-h*.6,8,9,gold if n else '7fb9b8')
    a,b,d=tone(tod);poly(c,[(-20,716),(300,690),(820,706),(1300,684),(1900,700),(2420,682),(2420,1370),(-20,1370)],a,7)
    grad(c,0,730,2400,620,b,a)
    for y in(760,850,960,1090,1240):line(c,[(x,y+9*sin(x*.006+y)) for x in range(0,2401,120)],d,5,.45)
    for x,y,k in((150,800,.62),(2280,770,.55),(330,1290,1.5)):cactus(c,x,y,k,tod)
BX,BY,BR=1640,305,385
def hill_live(put,t,tod,v,off=0,tape=False,gone=False,shake=0,lean=0,**kw):
    a,b,d=tone(tod);w=shake*6*sin(43*t)
    def draw(c):
        halo(c,BX,772,330,34,'33283e',.35)
        poly(c,[(BX-150,772),(BX-62,716),(BX-84,672),(BX+84,672),(BX+60,716),(BX+150,772)],a,7);line(c,[(BX-60,722),(BX+56,712)],d,8,.7)
        if gone:return
        ball(c,BX+off+w+lean*300,BY+60*lean*lean,BR,off/BR+lean,tod)
        if tape:
            box(c,BX-300,752,12,34,'8a5636',3,4);line(c,[(BX-294,756),(BX-245+off,602)],'fffdf6',5)
    put(772,draw)
actions['be_hill']=hill_live
# ------------------------------------------------------------------ the road down
layout('be_road',dict(stop=(1300,870)),dict(rock=(900,620,1900)),[(20,850,2380,1335)],base=870)
@stage('be_road')
def road(c,tod,v):
    desert(c,tod,True,0,True);ground(c,tod,470)
    for i,(x,w,h,col) in enumerate(((-60,340,470,'f7dfb4'),(1490,310,460,'cfe0cc'),(1840,320,520,'e8b48a'),(2190,300,480,'c9a0a8'))):
        house(c,x,850-h,w,h,col,(90,74,80,70)[i])
        for q in(.10,.72):box(c,x+w*q,850-h+58,56,72,'9fdce0',6,5)
    grad(c,0,846,2400,504,'f0cf9a','d49a5e');line(c,[(0,850),(2400,850)],'b8713f',6)
    for x in range(-1200,3700,240):line(c,[(1200+(x-1200)*.7,852),(x,1350)],'c08a54',4,.35)
    for y in(960,1240):line(c,[(0,y),(2400,y+4)],'c08a54',9,.4)
def road_live(put,t,tod,v,rock=None,r=430,roll=0,windows=0,**kw):
    if rock is not None:
        def draw(c):
            halo(c,rock,866,r*.9,38,'33283e',.42);ball(c,rock,866-r,r,roll,tod)
            if kw.get('dusty',1):dust(c,rock,884,r*.9,t,8)
        put(866,draw)
actions['be_road']=road_live
# ------------------------------------------------------------------ dry lake
layout('be_lake',dict(shade=(1050,870)),dict(ball=(1500,620,1700)),[(20,760,2380,1335)],base=870)
@stage('be_lake')
def lake(c,tod,v):
    sky(c,tod)
    for x,w,h,s in((260,520,150,2),(2230,560,170,4)):mesa(c,tod,x,w,h,474,s)
    mesa(c,tod,820,560,150,474,6);perch(c,tod,820,326,70,0,True)
    r=Random(7);ground(c,tod,470)
    for i in range(14):x=380+i*52;h=r.randrange(30,66);box(c,x,560-h,44,h+10,r.choice(('f7dfb4','e8b48a','cfe0cc','c9a0a8')),3,3);box(c,x+14,560-h*.7,14,16,'7fb9b8',2,2)
    poly(c,[(-20,720),(500,680),(1300,700),(2000,672),(2420,700),(2420,1370),(-20,1370)],'e8c49a' if tod!='night' else '4c4274',6)
    for i in range(70):
        x,y=r.randrange(0,2400),r.randrange(740,1330);w=18+(y-700)*.10;line(c,[(x-w,y),(x-w*.2,y+w*.22),(x+w*.3,y-w*.1),(x+w,y+w*.18)],'b8895a',4,.6);line(c,[(x-w*.2,y+w*.22),(x,y+w*.7)],'b8895a',4,.6)
def lake_live(put,t,tod,v,rock=True,x=1620,**kw):
    if rock:put(840,lambda c:(oval(c,x-330,880,620,62,'8a5a44',0,.42,False),ball(c,x,444,420,1.9,tod),[poly(c,[(x-300+i*120,866),(x-260+i*120,826+8*(i%2)),(x-200+i*120,866)],'d9a870',5) for i in range(5)]))
actions['be_lake']=lake_live
