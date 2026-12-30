"""Snowford indoors (plB): wk_kitchen, wk_stairs + the photos, wk_living, wk_school, wk_tv. Guide: PLACES_B.md.
Import before stage lookup. Queue live(scene, **options) once per frame. All points are 2400 x 1350 plate pixels."""
from math import sin,cos,pi
from random import Random
import cairo
from filmkit.lib import SL,K,M,A
import la_props as P
from la_core import box,rect,line,poly,halo,oval,grad,plant,dk,lt
from la_core import label as _label
from la_hands import ball
try:import wk_people                                                    # real looks for the people in photos and on screens
except ImportError:pass
R,S=SL.R,SL.S
marks,walk,camera,bake=SL.marks,SL.walk,SL.camera,SL.bake
ink,cream,gold,red,wood='3a2b33','fff3d5','ffc553','c8453f','b9774a'
actions={}
TOD=dict(night=('101743',.46),red=('3a0f22',.40),storm=('48476a',.27),dusk=('f0703a',.15),sunrise=('bfe0ff',.10))

def stage(name,points,zones,views,seats=None,cam=None,blocks=(),glow=None):
    """name 'school+corridor' = a variant with its own lens. seats {name: (x, floor y, face, seat height m)}"""
    key='wk_'+name;cam=cam or R.Cam(405,2.3,1120)
    def register(fn):
        floors=[[cam.world(x,y) for x,y in [(a,b),(d,b),(d,e),(a,e)]] for a,b,d,e in zones]
        R.register(key,cam,{k:cam.world(*v) for k,v in points.items()},floors,[],
                   {k:(*cam.world(v[0],v[1]),v[2],v[3]) for k,v in (seats or {}).items()},framings=views)
        base=key.split('+')[0]
        R.ENGINE_SETS.add(base);R.MODULE[base]=__file__
        PAINT[key]=(fn,glow)
        if base not in S.DRAW:
            @S.stage(base,native=True,info='Snowford '+name)
            def draw(L,o):
                c=L.ctx['mid'];tod,v=o['tod'],o['variant']
                f,g=PAINT.get(f'{base}+{v}') or PAINT[base]
                with R.theme(1):                                            # 1 = the only theme that leaves our colours alone
                    f(c,tod,v)
                    if tod in TOD:rect(c,0,0,2400,1350,*TOD[tod])
                    if g:g(c,tod,v)
        return fn
    return register
PAINT={}

def live(s,t=None,**opts):
    key,tod,v=SL.parse(s.stage)[:3]
    fn=actions.get(f'{key}+{v}') or actions.get(key)
    if fn:fn(s.put,s.u if t is None else t,tod,v,**opts)

def label(c,text,x,y,size=32,col='3a2b33',**kw):_label(c,text,x,y+.35*size,size,col,**kw)      # y = middle of the letters
def patch(c,p,col,a=1):poly(c,p,col,0,a,False)
def dot(c,x,y,r,col,a=1):oval(c,x,y,r,r,col,0,a,False)
def clamp(x,a=0,b=1):return max(a,min(b,x))
def smooth(x):x=clamp(x);return x*x*(3-2*x)
def shade(put,tod,z=2050,k=1):
    """soft common light over people and set, so that nobody looks pasted into a dark room"""
    if tod in ('night','red','dusk'):
        col,a=dict(night=('16205a',.17),red=('5a1030',.13),dusk=('ff8a3c',.07))[tod]
        put(z,lambda c:rect(c,0,0,2400,1350,col,a*k))

# ---------------------------------------------------------------- shared things
SKY=dict(day=('5fb4ee','d9f1fb'),dusk=('3d4f96','f0a58a'),night=('0d1540','3a4c8c'),sunrise=('4fb0f2','e6f6ff'),storm=('6f7f98','b4c0cc'),red=('0d1540','3a4c8c'))
def window(c,x,y,w,h,tod='day',t=0,snow=1,frame='fffaf0',panes=2,sill=True):
    """window with snowy Snowford behind it; everything moves with t"""
    late=tod in ('night','red')
    box(c,x-16,y-16,w+32,h+32,frame,8,4)
    c.save();c.rectangle(x,y,w,h);c.clip()
    grad(c,x,y,w,h,*SKY.get(tod,SKY['day']))
    if late:dot(c,x+w*.8,y+h*.2,h*.08,'fff4d0')
    patch(c,[(x,y+h*.62),(x+w*.3,y+h*.44),(x+w*.62,y+h*.58),(x+w,y+h*.4),(x+w,y+h),(x,y+h)],'8f9fd0' if late else 'bcd6f2')
    for i in range(5):
        a=x+w*(.02+.21*i);b=y+h*(.62+.05*(i%2));q=w*.15
        rect(c,a,b,q,h*.4,'4a3f63' if late else ('d8725e','e8b45e','8fb59a','c98a78','d9a07a')[i])
        patch(c,[(a-q*.12,b+3),(a+q*.5,b-q*.5),(a+q*1.12,b+3)],'e6eeff' if not late else 'aab6e6')
        for j in (0,1):rect(c,a+q*(.18+.4*j),b+h*.1,q*.24,h*.09,'ffd45e' if late or tod=='dusk' else '50688c')
    patch(c,[(x,y+h*.9),(x+w*.5,y+h*.84),(x+w,y+h*.92),(x+w,y+h),(x,y+h)],'f6fbff' if not late else 'b9c6ee')
    for i in range(int(46*snow)):
        s=.5+.5*((i*37)%10)/10
        a=x+(i*97.3+20*sin(t*.9+i)+t*9)%w;b=y+(i*61.7+t*(38+46*s))%h
        dot(c,a,b,2.2+3.2*s,'ffffff',.9)
    c.restore()
    for i in range(1,panes):line(c,[(x+w*i/panes,y),(x+w*i/panes,y+h)],frame,11)
    line(c,[(x,y+h*.45),(x+w,y+h*.45)],frame,9)
    if sill:
        box(c,x-34,y+h+12,w+68,24,frame,5,3)
        patch(c,[(x,y+h),(x+w*.2,y+h-11),(x+w*.5,y+h-5),(x+w*.8,y+h-13),(x+w,y+h)],'ffffff')

def clock(c,x,y,r=70,h=16,m=0,s=None,rim=red):
    """wall clock; h, m may be fractions, s = second hand"""
    oval(c,x,y,r,r,rim,4);oval(c,x,y,r*.84,r*.84,'fffaf0',3)
    for i in range(12):
        a=i*pi/6;q=.62 if i%3==0 else .7
        line(c,[(x+r*q*sin(a),y-r*q*cos(a)),(x+r*.77*sin(a),y-r*.77*cos(a))],ink,r*.06 if i%3==0 else r*.03)
    for a,l,w,col in ((((h%12)+m/60)*pi/6,.42,.09,ink),(m*pi/30,.64,.06,ink))+(((s*pi/30,.68,.025,red),) if s is not None else ()):
        line(c,[(x-r*.1*sin(a),y+r*.1*cos(a)),(x+r*l*sin(a),y-r*l*cos(a))],col,r*w)
    dot(c,x,y,r*.07,red)

def anvil(c,x,y,w=230):
    """resting anvil, y = underside"""
    k=w/230
    c.save();c.translate(x,y);c.scale(k,k)
    poly(c,[(-62,0),(62,0),(50,-24),(26,-36),(26,-62),(74,-78),(74,-116),(-70,-116),(-126,-104),(-70,-78),(-26,-62),(-26,-36),(-50,-24)],'565b6c',5)
    rect(c,-68,-114,139,13,'9aa3b8');line(c,[(-112,-104),(-70,-111)],'9aa3b8',6)
    line(c,[(-34,-12),(34,-12)],'7d8498',5);box(c,38,-114,14,9,'343847',1,1)
    c.restore()
def paper(c,x,y,w=300):
    """homework sheet lying on a table, seen flat"""
    k=w/300
    c.save();c.translate(x,y);c.scale(k,k)
    poly(c,[(-150,14),(-120,-24),(136,-24),(158,14)],'fffdf6',3)
    for i in range(4):line(c,[(-116+i*2,-14+i*7),(100+i*8,-14+i*7)],'8fa3c8',2.4)
    c.restore()
def cake(c,x,y,w=230,t=0,flames=1,cut=0):
    k=w/230
    c.save();c.translate(x,y);c.scale(k,k)
    oval(c,0,0,142,20,'ffffff',4)
    box(c,-104,-92,208,92,'f3a9b8',16,5);rect(c,-101,-48,202,12,'fff3d5')
    for i in range(8):oval(c,-91+i*26,-88,17,17,'fffaf2',2)
    rect(c,-100,-103,200,16,'fffaf2')
    if cut:patch(c,[(40,-104),(104,-104),(104,0),(40,0)],'c98a55')
    label(c,'17',0,-24,40,'c8453f')
    for i in range(7):
        a=-78+i*26
        box(c,a-4,-138,8,36,('6fae4a','ffc553','c8453f')[i%3],2,1.5)
        if flames:
            f=1+.16*sin(t*13+i*2)
            halo(c,a,-150,30,34,'ffd05a',.5*flames);oval(c,a+1.5*sin(t*9+i),-149,5,12*f,'ff9b2e',0,1,False);oval(c,a,-146,2.6,6*f,'fff3b0',0,1,False)
    c.restore()
def bunting(c,x0,y0,x1,y1,sag=70,n=12,cols=('d8573f','ffc553','6fae8a','f28db0'),text=None):
    pts=[(x0+(x1-x0)*i/n,y0+(y1-y0)*i/n+sag*4*(i/n)*(1-i/n)) for i in range(n+1)]
    line(c,pts,'7a5a4a',5)
    q=(x1-x0)/n
    for i in range(n):
        a,b=(pts[i][0]+pts[i+1][0])/2,(pts[i][1]+pts[i+1][1])/2
        poly(c,[(a-q*.4,b-2),(a+q*.4,b-2),(a,b+q*.86)],cols[i%len(cols)],3)
        if text and i<len(text) and text[i]!=' ':label(c,text[i],a,b+q*.27,q*.44,'fffaf0')
def balloon(c,x,y,r,col,t=0,i=0,foot=None):
    x+=8*sin(t*.8+i);y+=6*sin(t*1.1+i*2)
    fx,fy=foot or (x+10,y+r*4)
    line(c,[(x,y+r),(x+10*sin(t+i),y+r*2),(fx,fy)],'8a6a5a',3)
    poly(c,[(x-9,y+r*1.3),(x+9,y+r*1.3),(x,y+r*1.08)],dk(col,.1),2)
    oval(c,x,y,r,r*1.2,col,4);oval(c,x-r*.35,y-r*.45,r*.16,r*.28,'ffffff',0,.6,False)

def sandwich(c,x,y,k=1,rot=0,kind='cheese'):
    """k = 1: 150 px wide"""
    c.save();c.translate(x,y);c.rotate(rot);c.scale(k,k)
    box(c,-75,-4,150,28,'e8b06a',10,4)
    poly(c,[(-78,-4),(-52,9),(-30,-2),(-4,11),(20,-2),(46,9),(78,-4),(70,-16),(-70,-16)],'7fbf4e',3)
    poly(c,[(-74,-16),(74,-16),(54,-4),(38,-16)] if kind=='cheese' else [(-74,-16),(74,-16),(74,-4),(-74,-4)],'ffcf3f' if kind=='cheese' else 'f08f8f',3)
    box(c,-75,-52,150,37,'f0bd78',18,4);line(c,[(-54,-42),(30,-42)],'ffe0ac',6)
    c.restore()

# ---------------------------------------------------------------- the photos: each one a function on a 1200 x 900 sheet
SKIN=dict(dad='f2c9a4',walter='f2c9a4',mom='ce936b')
def _who(name,base,**kw):
    if name=='WK_YGRAN' and 'YGRANDMA' in K.CAST:return 'YGRANDMA'
    if name not in K.CAST:
        K.add(name,base);K.CAST[name].update(dict(hat=None,scarf=None,pack=None,glasses=False),**kw);K._spec.cache_clear()
    return name
def fig(c,who,x,y,px,l=None,r=None,d=1,emo='happy',move='idle',t=0,**kw):
    s=px/K.height(who,1)                                                    # px = height in the picture, whatever the cast table says
    p=M.pose(move,t,d,who);hands={k:v for k,v in dict(l=l,r=r).items() if v}
    if hands:p=A.touch(p,who,x,y,s,**hands)
    p.update(emo=emo,**kw);return K.draw(c,who,x,y,p,t,s)
def edge_arm(c,y,col,skin,reach=250,side=1,flour=0,k=1.,cuff=None,rise=-46):
    """THE ARM: a sleeve that comes in from the edge of the photo and holds a sandwich. side 1 = right edge"""
    c.save()
    if side<0:c.translate(1200,0);c.scale(-1,1)
    x0,x1=1240,1200-reach
    for q,cc in ((92*k,dk(col,.45)),(80*k,col)):line(c,[(x0,y),(x1+30,y+rise)],cc,q)
    line(c,[(x1+44,y+rise+2),(x1+26,y+rise)],cuff or lt(col,.4),88*k)
    sandwich(c,x1-26*k,y+rise-34*k,1.05*k,-.06)
    ball(c,x1-6*k,y+rise+4*k,40*k,skin,3)
    if flour:
        r=Random(5)
        for i in range(26):dot(c,x1+r.uniform(-30,190)*k,y+rise*(1-i/40)+r.uniform(-30,34)*k,r.uniform(3,9),'ffffff',.85)
        for i in range(5):oval(c,x1+(60+i*24)*k,y+rise+6-20*k*(i%2),15*k,9*k,'fffaf2',0,.8,False)
    c.restore()
def _ground(c,a,b,g0,g1,y=640):
    grad(c,0,0,1200,y+4,a,b);grad(c,0,y,1200,900-y,g0,g1)
def tractor(c,x,y,k=1):
    """y = underside of the wheels"""
    c.save();c.translate(x,y);c.scale(k,k)
    box(c,30,-238,14,70,'4a4650',3,3)
    poly(c,[(-190,-120),(-190,-190),(-60,-196),(-40,-160),(220,-160),(232,-60),(-120,-60)],'cf4a35',6)
    for i in range(4):line(c,[(100+i*26,-140),(100+i*26,-84)],'8c2b22',7)
    poly(c,[(-176,-190),(-162,-318),(-26,-318),(-40,-192)],'cfe7ee',6);box(c,-190,-338,184,24,'cf4a35',8,5)
    for a,b,r in ((-120,-92,92),(172,-56,56)):
        oval(c,a,b,r,r,'35303a',5)
        for j in range(12):
            q=j*pi/6;line(c,[(a+cos(q)*r*.84,b+sin(q)*r*.84),(a+cos(q)*r*1.03,b+sin(q)*r*1.03)],'56505e',9)
        oval(c,a,b,r*.52,r*.52,gold,4);dot(c,a,b,r*.16,ink)
    c.restore()
def loco(c,x,y,k=1,cars=1,smoke=1):
    c.save();c.translate(x,y);c.scale(k,k)
    if smoke:
        for i in range(6):oval(c,236-i*56,-330-26*sin(i*1.7)-i*7,34+i*9,28+i*6,'f3ead8',0,.9,False)
    for n in range(cars):
        a=-560-n*420
        box(c,a,-196,390,160,'9a4a3c',10,6);box(c,a-10,-214,410,26,'5a3a3a',8,5)
        for j in range(4):box(c,a+28+j*88,-166,62,60,'ffe6a4',6,4)
        for j in (60,150,250,330):oval(c,a+j,-28,30,30,'35303a',5);dot(c,a+j,-28,10,gold)
        line(c,[(a+390,-60),(a+430,-60)],'35303a',16)
    box(c,-150,-250,150,210,'2f6b52',8,6);box(c,-170,-272,190,26,'35303a',8,5);box(c,-126,-222,100,78,'ffe6a4',8,5)
    box(c,-10,-190,290,130,'2f6b52',40,6)
    for a in (60,140,214):rect(c,a,-187,12,124,gold)
    poly(c,[(196,-188),(204,-262),(184,-284),(258,-284),(240,-262),(248,-188)],'35303a',5)
    oval(c,98,-196,30,26,gold,4);dot(c,286,-126,20,'ffe9a0')
    box(c,-160,-62,440,26,'35303a',5,4);poly(c,[(270,-60),(338,0),(262,0)],red,5)
    for a,r in ((-96,46),(20,46),(132,46),(228,28)):
        oval(c,a,-r,r,r,red,6)
        for j in range(6):line(c,[(a,-r),(a+cos(j*pi/3)*r*.8,-r+sin(j*pi/3)*r*.8)],'fff3d5',4)
        dot(c,a,-r,9,ink)
    line(c,[(-96,-34),(20,-34),(132,-34)],'d8d4cc',11)
    c.restore()
def fishing_boat(c,x,y,k=1):
    c.save();c.translate(x,y);c.scale(k,k)
    line(c,[(40,-120),(40,-430)],'6a4636',14);line(c,[(40,-420),(-250,-130)],'6a4636',5);line(c,[(40,-420),(270,-130)],'6a4636',5)
    poly(c,[(52,-404),(130,-376),(52,-350)],red,4)
    box(c,-130,-250,170,140,'fff3d5',8,6);box(c,-146,-270,200,26,red,7,5);oval(c,-72,-186,30,30,'8fc0cc',6)
    poly(c,[(-330,-140),(330,-160),(236,0),(-226,0)],'3f7f74',7);poly(c,[(-330,-140),(330,-160),(316,-126),(-314,-108)],'fff3d5',4)
    line(c,[(-256,-56),(276,-66)],gold,9);label(c,'ROSALIND',10,-32,42,cream)
    c.restore()
def plough(c,x,y,k=1):
    """orange snow plough truck, blade on the right"""
    c.save();c.translate(x,y);c.scale(k,k)
    box(c,-270,-190,300,140,'e87a2c',8,6)
    for i in range(6):poly(c,[(-262+i*48,-58),(-238+i*48,-58),(-262+i*48+50,-88),(-286+i*48+50,-88)],'fff3d5',0)
    box(c,30,-280,170,230,'e87a2c',22,6);poly(c,[(74,-256),(176,-256),(190,-168),(74,-168)],'cfe7ee',5)
    box(c,84,-308,60,28,gold,12,4);dot(c,188,-94,16,'fff3b8')
    box(c,-280,-62,500,26,'4a4650',5,4)
    poly(c,[(238,-150),(292,-168),(262,-84),(312,0),(250,6),(214,-70)],gold,6);line(c,[(196,-60),(240,-70)],'4a4650',20)
    for a in (-200,-100,130):oval(c,a,-42,46,46,'35303a',6);oval(c,a,-42,20,20,'cfd3dc',4)
    c.restore()
def _old(c,a=.17):rect(c,0,0,1200,900,'c98a3c',a);rect(c,0,0,1200,900,'fff0c8',.10)

def pic_tractor(c,arm=1):
    m=_who('WK_YMOM','MOM',skin=SKIN['mom'],top='f0b93a',costume='tee')
    _ground(c,'a8d4dc','f6ecc8','e2b85c','c9923f',600)
    for i in range(7):dot(c,80+i*180,600,46+20*(i%3),'7fa560')
    box(c,60,430,210,180,'b5523f',3,5);poly(c,[(36,436),(165,340),(294,436)],'7a3a34',5);box(c,130,500,70,110,'fff3d5',2,4)
    for i in range(70):line(c,[((i*173)%1200,660+(i*67)%240),((i*173)%1200+9,632+(i*67)%240)],'f2d585',4)
    tractor(c,560,392,1.08)
    fig(c,m,560,866,510,l=(440,388),r=(680,388),emo='laugh')
    if arm:edge_arm(c,690,'7a5134',SKIN['dad'],flour=1,cuff='fffaf2')
    _old(c)
def pic_train(c,arm=1):
    g=_who('WK_YGRAN','X24:adult:f',skin='f0caa8',hair='granny',hair_col='7a4a2c',top='b79ad8',costume='dress',skirt='8a6ab0')
    _ground(c,'9ccfd8','fbe6bd','9fae72','7c8f58',640)
    patch(c,[(0,640),(0,520),(260,400),(520,520),(820,380),(1200,540),(1200,640)],'86a894')
    for y in (764,824):line(c,[(0,y),(1200,y)],'6f625c',13)
    for i in range(14):line(c,[(i*96-20,744),(i*96+14,846)],'8b6242',19)
    loco(c,640,372,.98,2)
    fig(c,g,600,862,500,l=(480,366),r=(720,366),emo='laugh')
    if arm:edge_arm(c,700,'44604f',SKIN['walter'],cuff='fff3d5')
    _old(c,.23)
def pic_boat(c,arm=1):
    g=_who('WK_GGPA','X45:elder:m',skin='e9b98e',hair_col='5a3a2a',top='b5523f',costume='stripe',hat='cap')
    _ground(c,'b4cfc8','f8e3b4','4f8f92','3a7078',560)
    for i in range(26):line(c,[((i*211)%1200,590+(i*47)%180),((i*211)%1200+70,590+(i*47)%180)],'d8ecdf',5,.7)
    box(c,-20,770,1300,170,'a8744a',2,6)
    for i in range(9):line(c,[(i*150+30,772),(i*150-10,900)],'7a4f33',5)
    fishing_boat(c,560,430,.93)
    fig(c,g,560,868,452,l=(430,424),r=(690,424),emo='happy')
    if arm:edge_arm(c,700,'8a5a6a','dba273',cuff='fffaf2')
    _old(c,.32)
def pic_chair(c,arm=0,strain=0,t=0):
    """NOT on the wall: young Grandma cannot lift a chair any more (c06_n4). No arm: that is the point."""
    g=_who('WK_YGRAN','X24:adult:f',skin='f0caa8',hair='granny',hair_col='7a4a2c',top='b79ad8',costume='dress',skirt='8a6ab0')
    grad(c,0,0,1200,900,'e6cf9e','cfa670');grad(c,0,690,1200,210,'a9744a','86573a')
    for i in range(12):rect(c,i*104,0,40,690,'dcbf88',.6)
    box(c,790,120,240,300,'fffaf0',4,6);grad(c,806,136,208,268,'9cc4d0','f4e3bd');line(c,[(910,136),(910,404)],'fffaf0',10)
    x=690+3*sin(t*30)*strain
    fig(c,g,520,840,590,l=(x-64,610),r=(x-26,640),emo='sad',move='idle',d=1)
    for a,b,q,h in ((x-86,600,24,240),(x+96,600,24,240)):box(c,a,b,q,h,'8a4f30',4,5)
    box(c,x-96,640,226,36,'b9774a',8,5)
    for a in (x+92,):box(c,a,400,28,250,'8a4f30',6,5)
    box(c,x-86,404,24,240,'8a4f30',6,5)
    for i in range(3):box(c,x-70,420+i*66,168,26,'b9774a',6,4)
    for q in (x-74,x-36):ball(c,q,612 if q<x-50 else 640,34,'f0caa8',3)
    if arm:edge_arm(c,620,'44604f',SKIN['walter'])
    _old(c,.26)
def pic_new(c,arm=0):
    """the last frame (c08): Rosie with the snow plough and Ben in the middle of the picture, all of him"""
    b,r='BEN','ROSIE'
    _ground(c,'55aeea','dff3fc','ffffff','d6e8f8',620)
    patch(c,[(0,622),(230,470),(470,600),(780,450),(1200,622)],'c3dcf2')
    for i in range(6):
        a=30+i*220;rect(c,a,540,130,90,('d8725e','e8b45e','8fb59a')[i%3]);patch(c,[(a-16,544),(a+65,480),(a+146,544)],'ffffff')
    plough(c,370,398,1.12)
    fig(c,r,350,850,400,l=(235,402),r=(465,402),emo='laugh',cape='d9302c')
    p=fig(c,b,655,864,446,r=(815,600),emo='happy',d=1)
    x,y=p['hands']['r'][:2];sandwich(c,x+8,y-30,.92,-.05);ball(c,x,y,24,'BEN',3)
    for i in range(40):dot(c,(i*331)%1200,(i*197)%880,4+i%4,'ffffff',.9)
def pic_empty(c,arm=0):
    grad(c,0,0,1200,900,'efe2c6','dcc7a0')
    line(c,[(60,840),(1140,60)],'fff8e6',26,.35);line(c,[(160,880),(1160,170)],'fff8e6',10,.3)
PICS=dict(tractor=pic_tractor,train=pic_train,boat=pic_boat,chair=pic_chair,new=pic_new,empty=pic_empty)
WHOARM=dict(tractor=('DAD','7a5134'),train=('WK_YWALT','44604f'))

def photo(c,kind,x,y,w=300,name=None,glow=0,beyond=0,tilt=0,frame='8a5530',**kw):
    """A framed photo with its centre at x, y; w = picture width, height .75 w.
    name = brass plate below ('BEN'); glow 0..1 = warm light on the arm; beyond 0..1 = the frame gives way and the whole
    person of the arm appears outside it (tractor: Dad, train: Walter)."""
    h=.75*w;b=w*.055
    c.save();c.translate(x,y);c.rotate(tilt)
    box(c,-w/2-b+w*.02,-h/2-b+w*.03,w+2*b,h+2*b,'2b1a1a',b*.4,0,.28)
    box(c,-w/2-b,-h/2-b,w+2*b,h+2*b,frame,b*.4,max(2,w*.008));box(c,-w/2-b*.35,-h/2-b*.35,w+.7*b,h+.7*b,gold,b*.2,max(1.2,w*.004))
    k=w/1200
    c.save();c.rectangle(-w/2,-h/2,w,h);c.clip();c.translate(-w/2,-h/2);c.scale(k,k);PICS[kind](c,**kw)
    if glow:halo(c,1010,650,330,250,'ffd36a',.75*glow)
    c.restore()
    if name is not None:
        q=w*max(.36,.062*len(name)+.1)
        box(c,-q/2,h/2+b*.15,q,w*.105,'e0b04a',w*.012,max(1.5,w*.006))
        if name:label(c,name,0,h/2+b*.15+w*.055,w*.078,'4a2f22')
        else:
            for i in (-1,1):dot(c,i*q*.4,h/2+b*.15+w*.052,w*.008,'4a2f22')
    if beyond and kind in WHOARM:
        who,col=WHOARM[kind]
        if who=='WK_YWALT':_who(who,'X18:adult:m',hair='crew',skin=SKIN['walter'],hair_col='6a4a34',top=col,costume='sweater')
        else:who=_who('WK_YDAD','DAD',skin=SKIN['dad'])
        c.save();c.translate(-w/2,-h/2);c.scale(k,k)
        c.rectangle(1200+b/k,-600,1200,2400);c.clip();c.push_group()
        halo(c,1390,560,420,640,'ffe2a0',.8)
        fig(c,who,1375,880,600,l=(1190,690),emo='smile',d=-1)
        c.pop_group_to_source();c.paint_with_alpha(clamp(beyond));c.restore()
    c.restore()

# ---------------------------------------------------------------- wk_stairs
X0,RUN,RISE,Y0,N=620,90,40,1200,12
STAIRS=[(X0+RUN*(i+.5),Y0-RISE*(i+1)) for i in range(N)]              # sole points, step0 .. step11
LAND=Y0-RISE*N                                                        # 720
WALL=[('tractor',700,684),('train',1060,524),('boat',1420,365),('empty',1850,262)]
SC=R.Cam(-20000,75,1120)
SCONCE=(1240,452)
@stage('stairs',dict(hero=(420,1200),left=(150,1200),friend=(540,1200),landing=(1730,LAND),frame=(2060,LAND),rosie_door=(2262,LAND),right=(2340,LAND),
        under=(1900,1200),arch=(2060,1200),**{f'step{i}':p for i,p in enumerate(STAIRS)}),
       [(10,1190,2390,1340),(1690,LAND-10,2390,LAND+10)]+[(x-45,y-7,x+45,y+7) for x,y in STAIRS],
       dict(medium=(980,760,1500),low=(760,850,1180),foot=(470,880,960),photos=(1240,480,1500),p_tractor=(700,684,560),p_train=(1060,524,560),
            p_boat=(1420,365,560),p_empty=(1850,300,620),grandma=(1010,690,1120),landing=(1970,480,1140),sit=(990,900,800),door=(330,890,980)),
       seats={f'sit{i}':(X0+RUN*i+26,Y0-RISE*(i-1),'left',2*RISE/SC.ppm(1100)) for i in range(2,N)},cam=SC,
       glow=lambda c,tod,v:halo(c,*SCONCE,760,640,'ffb452',.34) if tod in ('night','dusk') else None)
def stairs(c,tod,v):
    grad(c,0,0,2400,1350,'d9b98a','e9cfa2')
    for x in range(0,2400,84):
        rect(c,x,0,34,1350,'cda878',.55)
        for y in range(30,1350,120):dot(c,x+59,y+60*(x//84%2),7,'b98a5c',.8)
    rect(c,0,0,2400,46,'8a5a3a');rect(c,0,46,2400,10,'f0d8a8')
    # hall: panelling, floor, coats, the front door frame
    box(c,-10,940,X0+20,264,'9c6540',0,4)
    for x in (430,526):box(c,x,966,80,206,'ad744a',6,4)
    box(c,-10,926,X0+20,22,'7a4a30',4,3)
    grad(c,0,1200,2400,150,'a8703f','7c4c2c')
    for y in (1226,1262,1310):line(c,[(0,y),(2400,y)],'6a3f26',4,.6)
    for i in range(18):line(c,[(i*150+(i%3)*40,1202),(i*150+(i%3)*40-26,1350)],'6a3f26',3,.4)
    box(c,430,690,176,20,'7a4a30',5,3)
    for i,col in enumerate((gold,'d8573f','6f9a6a')):
        x=454+i*58;line(c,[(x,706),(x,730)],'4a3a3a',8)
        poly(c,[(x-14,728),(x+14,728),(x+32,900),(x-32,900)],col,4);line(c,[(x,740),(x,892)],dk(col,.2),3)
    # under the landing: arch to the kitchen
    rect(c,1700,LAND+38,700,1200-LAND-38,'c79a68')
    box(c,1700,940,700,264,'9c6540',0,4)
    c.save();c.rectangle(1700,760,700,440);c.clip();box(c,1826,800,480,520,'7a4a30',150,6);box(c,1850,824,432,500,'ffdc92',130,4);c.restore()
    c.save();c.rectangle(1850,824,432,376);c.clip()
    rect(c,1850,1010,432,190,'d8875a');box(c,1850,990,432,24,'fff3d5',2,3)
    for x in (1866,1970,2074,2178):box(c,x,1030,92,150,'c8744a',5,3)
    window(c,1990,880,150,90,tod if tod!='red' else 'night',0,.4,sill=False);c.restore()
    rect(c,1700,1190,700,12,'6a3f26')
    # stairs from the side
    for i,(x,y) in enumerate(STAIRS):
        a=x-RUN/2
        rect(c,a,y,RUN+1,1200-y,'b57a4c')
        line(c,[(a,y),(a,y+RISE)],'6a3f26',4)
        rect(c,a,y+14,RUN+1,10,'8a5636',.6)
    pts=[(X0,1200)]
    for x,y in STAIRS:pts+=[(x-RUN/2,y+62),(x+RUN/2,y+62-RISE)]
    for i in range(4):
        a=X0+250+i*205;y=1200-(a-X0)*RISE/RUN+100
        if 1180-y>60:box(c,a,y,176,1178-y,'a56a40',6,4);box(c,a+18,y+20,140,1138-y,'ad744a',4,3)
    box(c,1500,930,176,270,'8a5636',6,5);box(c,1516,948,144,236,'a56a40',4,3);dot(c,1642,1074,9,gold)      # cupboard under the stairs
    for x,y in STAIRS:
        box(c,x-RUN/2-9,y,RUN+12,17,'e0a868',5,3);rect(c,x-RUN/2+2,y+2,RUN-6,6,'c8453f')
    box(c,1688,LAND,720,22,'e0a868',4,3);rect(c,1700,LAND+2,700,7,'c8453f');box(c,1688,LAND+22,720,20,'8a5636',2,3)
    for i in range(0,11):                                                   # rail on the wall side
        x,y=STAIRS[i];line(c,[(x,y),(x,y-196)],'7a4a30',7,.55)
    line(c,[(X0-10,1200-RISE-176),(1690,LAND-190)],'6a3f26',20);line(c,[(X0-10,1200-RISE-181),(1690,LAND-195)],'a8703f',9)
    box(c,X0-36,1200-250,34,250,'7a4a30',6,4);oval(c,X0-19,936,25,25,'a8703f',4)
    # landing: Rosie's door, small window
    box(c,2150,LAND-558,226,558,'fff3e6',6,5);box(c,2168,LAND-540,190,540,'f29bbd',4,4)
    for y in (-508,-250):box(c,2188,LAND+y,150,200,'f7b4cd',6,3)
    box(c,2198,LAND-440,130,52,'fff8ea',8,3);label(c,'ROSIE',2263,LAND-413,34,'c0497c');dot(c,2336,LAND-262,12,gold)
    window(c,130,130,330,330,tod,0)
    box(c,86,612,300,590,'fff3e6',6,5)
    for kind,x,y in WALL[:3]:photo(c,kind,x,y,250)
    photo(c,'empty',*WALL[3][1:],250)
    box(c,SCONCE[0]-9,SCONCE[1]-6,18,64,'c08a3a',5,3);poly(c,[(SCONCE[0]-34,SCONCE[1]+4),(SCONCE[0]+34,SCONCE[1]+4),(SCONCE[0]+22,SCONCE[1]-54),(SCONCE[0]-22,SCONCE[1]-54)],'fff0c0',4)

DOOR=(104,630,264,570)                                                     # leaf x, y, w, h
def front_door(c,x,y,w,h,hole=0):
    """the leaf alone; hole = the lock is torn out"""
    box(c,x,y,w,h,'3f7a5c',5,5)
    for a,b in ((.1,.44),(.1,.93)):box(c,x+w*a,y+h*(b-.38),w*.8,h*.35,'4f8f6e',6,4)
    box(c,x+w*.24,y+h*.1,w*.52,h*.27,'cfe7f2',8,4);line(c,[(x+w*.5,y+h*.1),(x+w*.5,y+h*.37)],'3f7a5c',7)
    if hole:poly(c,[(x+w*.8,y+h*.5),(x+w*.97,y+h*.47),(x+w*.94,y+h*.6),(x+w*.78,y+h*.57)],'2b1a1a',3)
    else:oval(c,x+w*.88,y+h*.53,13,13,gold,4)
def stairs_live(put,t,tod,v,door='shut',plate='BEN',last='empty',lamp=None,glow=0,beyond=0,who='train',tilt=0,snow=1,frames=None):
    """door shut | open | gone; last = picture in the 4th frame: empty | new; plate = its name plate: 'BEN', 'BE', '' (Grandma took it) or None;
    glow / beyond 0..1 act on the photo `who`, or glow=dict(train=1, boat=.5). lamp 0..1."""
    lamp=(1 if tod in ('night','dusk') else .35) if lamp is None else lamp
    def back(c):
        window(c,130,130,330,330,tod,t,snow)
        x,y,w,h=DOOR
        if door!='shut':
            c.save();c.rectangle(x,y,w,h);c.clip();grad(c,x,y,w,h,*SKY.get(tod,SKY['day']))
            late=tod in('night','red')
            for i in range(3):
                a=x-20+i*110;rect(c,a,y+240,86,200,'4a3f63' if late else ('d8725e','e8b45e','8fb59a')[i]);patch(c,[(a-12,y+244),(a+43,y+180),(a+98,y+244)],'e6eeff')
                rect(c,a+28,y+290,28,34,'ffd45e' if late else '50688c')
            grad(c,x,y+400,w,h-400,'ffffff' if not late else 'aebbe8','cfe3f6' if not late else '7f90cc')
            for i in range(int(30*snow)):dot(c,x+(i*83+20*sin(t+i))%w,y+(i*59+t*70)%h,3+i%4,'ffffff')
            c.restore()
        if door=='shut':front_door(c,x,y,w,h)
        elif door=='open':
            poly(c,[(x,y),(x-62,y-26),(x-62,y+h+34),(x,y+h)],'3f7a5c',5);line(c,[(x-52,y+h*.53),(x-34,y+h*.53)],gold,12)
        else:
            for a in (.16,.8):poly(c,[(x-6,y+h*a),(x+20,y+h*a+10),(x-6,y+h*a+44)],'c9a27a',3)
        if door!='shut' and snow:patch(c,[(x,y+h),(x+w*.3,y+h-16),(x+w*.8,y+h-9),(x+w+60,y+h+4)],'ffffff')
    put(5,back)
    def wall(c):
        g=glow if isinstance(glow,dict) else ({who:glow} if glow else {})
        for kind,x,y in WALL[:3]:
            if g.get(kind) or (beyond and kind==who):photo(c,kind,x,y,250,glow=g.get(kind,0),beyond=beyond if kind==who else 0)
        photo(c,last,*WALL[3][1:],250,name=plate,tilt=tilt)
        if lamp:
            f=1+.02*sin(t*7);halo(c,SCONCE[0],SCONCE[1]-20,120,110,'fff0b0',.8*lamp)
            halo(c,SCONCE[0],SCONCE[1],560*f,470*f,'ffb452',.20*lamp)
        for j in range(22):dot(c,SCONCE[0]+430*sin(j*27+t*.12),SCONCE[1]+80+300*cos(j*7+t*.16),2.6,'ffeec0',lamp*.5)
    put(6,wall)
    if tod=='night':
        def dim(c):
            q=cairo.RadialGradient(1060,640,330,1060,640,1350)
            q.add_color_stop_rgba(0,.10,.05,.04,0);q.add_color_stop_rgba(1,.07,.04,.09,.44);c.rectangle(-50,-50,2500,1450);c.set_source(q);c.fill()
        put(2040,dim)
    else:shade(put,tod)
actions['wk_stairs']=stairs_live

# ---------------------------------------------------------------- wk_kitchen
KC=R.Cam(405,2.3,1120)
TABLE=(740,1660,940,1130)                                                  # table: x0, x1, y of the top's front edge, y of the feet line
TOP=(1200,926)                                                             # the anvil stands here (underside)
@stage('kitchen',dict(center=(1200,1010),hero=(1200,1010),left=(960,1010),right=(1440,1010),far_l=(760,1000),far_r=(1640,1000),end_l=(560,1130),end_r=(1845,1130),
        front=(420,1250),door=(2235,1000),fridge=(1880,990),sink=(1190,945)),
       [(10,925,2390,1340)],dict(medium=(1200,800,1360),close=(1200,650,760),anvil=(1200,850,680),low=(1200,850,1500),clock=(690,350,620),table=(1200,900,1220),
        face=(1200,700,820),cake=(1200,870,760)),
       seats=dict(table_l=(1010,1030,'front',.30),table_r=(1390,1030,'front',.30),seat_l=(660,1090,'right',.30),seat_r=(1740,1090,'left',.30)),cam=KC,
       glow=lambda c,tod,v:halo(c,1200,560,900,620,'ffc460',.30) if tod in('night','dusk') else None)
def kitchen(c,tod,v):
    clear=v=='clear'
    grad(c,0,0,2400,880,*(('f4efdc','fff9ea') if clear else ('f6c878','ffe3a6')))
    for j in range(9):
        for i in range(30):
            x,y=i*84+(j%2)*42,34+j*72;dot(c,x,y,7,'f0b45a' if not clear else 'e6d8a8',.75);dot(c,x+8,y-7,4,'9fbf6a',.75)
    rect(c,0,0,2400,40,'a8663c');rect(c,0,40,2400,9,'fff3d5')
    for x in range(120,2400,430):box(c,x,-10,60,64,'8a5030',3,4)
    grad(c,0,880,2400,470,'c98a5e','a5663f')
    for i in range(-14,30):line(c,[(1200+(i*170-1200)*.62,880),(1200+(i*170-1200)*1.5,1350)],'8a5030',3,.45)
    for y in (918,976,1060,1180):line(c,[(0,y),(2400,y)],'8a5030',3,.45)
    # tiles and counter run
    rect(c,0,560,2010,112,'fffaf0')
    for x in range(0,2010,56):line(c,[(x,560),(x,672)],'e2d2b8',3)
    line(c,[(0,616),(2010,616)],'e2d2b8',3)
    box(c,-10,692,2010,196,'c65f43',0,5)
    for i in range(12):
        x=8+i*166;box(c,x,722,150,142,'d8745a',6,4);box(c,x+58,738,34,9,gold,4,2)
    box(c,-10,668,2030,30,'fff3d5',4,5);rect(c,0,874,2000,14,'7a3a2a')
    # stove and hood
    box(c,250,694,250,190,'e9e4da',6,5);box(c,274,748,202,112,'3a3540',8,4);rect(c,292,764,166,76,'ffb04a' if v=='birthday' else '54505e')
    for i in range(4):dot(c,292+i*54,720,10,ink)
    poly(c,[(250,300),(500,300),(560,430),(190,430)],'d5dae2',5);box(c,300,46,150,256,'e6eaf0',2,4);rect(c,196,414,358,14,'aab2bf')
    box(c,318,622,120,46,red,10,4);box(c,308,612,140,14,dk(red,.2),6,3);dot(c,378,608,7,gold)
    # shelf left of the window: jars and the family's cups
    for y in (330,480):
        if y<400:continue
        box(c,590,y,250,16,'a8663c',3,4)
        for i,col in enumerate(('8fb59a','ffc553','e98b7a','c9a0d8')):box(c,604+i*58,y-54,42,54,col,8,4);box(c,601+i*58,y-62,48,12,'fff3d5',4,3)
    window(c,960,170,480,350,tod,0)
    for d in (-1,1):                                                       # curtains
        a=1200+d*318
        poly(c,[(a-54,120),(a+54,120),(a+(66 if d>0 else 38),400),(a-(38 if d>0 else 66),400)],'e98b6a',4)
        for q in (-24,4,30):line(c,[(a+q,128),(a+q+d*6,392)],'c96a4c',4)
    line(c,[(850,120),(1550,120)],'8a5030',13)
    box(c,1110,650,180,22,'b9c2cc',4,4);line(c,[(1200,650),(1200,592),(1244,592),(1244,612)],'8d98a6',12)
    # right of the window: cupboards, bread, plant
    for i in range(2):
        x=1590+i*190;box(c,x,190,184,270,'d8745a',6,5);box(c,x+18,210,148,230,'e58a70',6,4);dot(c,x+(150 if i==0 else 34),410,9,gold)
    box(c,1590,460,374,12,'a8663c',2,3)
    box(c,1590,606,150,62,'e0a45f',26,4)
    for i in range(4):line(c,[(1614+i*32,616),(1626+i*32,634)],'a8663c',5)
    plant(c,1850,668,.62)
    for i,col in enumerate(('ffc553','8fb59a','e98b7a')):box(c,40+i*62,600,50,68,col,8,4);box(c,36+i*62,592,58,14,'fff3d5',4,3)
    # fridge with the family list, door to the hall
    box(c,1996,300,196,596,'f3efe4',16,5);line(c,[(1998,520),(2190,520)],'b9b2a4',5)
    for y in (420,560):box(c,2016,y,14,78,'a9a294',5,3)
    box(c,2058,350,92,70,'fffdf6',3,3);dot(c,2104,354,7,red);line(c,[(2070,378),(2136,378)],'8fa3c8',4);line(c,[(2070,396),(2120,396)],'8fa3c8',4)
    box(c,2050,556,104,84,'ffe9a8',3,3);dot(c,2100,560,7,'6fae4a');dot(c,2086,606,16,'ee7fb0');dot(c,2122,602,20,'2879dc')
    box(c,2232,200,190,690,'fff6e6',4,5);grad(c,2256,226,170,664,'8a5a3a','6d4430');photo(c,'tractor',2350,400,96)
    line(c,[(2256,890),(2256,226)],'b08a60',5)

def anvil_sheet(c,t=0,behind=None,lift=0,tod='day',homework=True,thing=None):
    """ANVIL, the returning picture (1920 x 1080), seen from table height: c01 and c08_n7, same framing.
    behind(c) paints the family between window and table (eyes at y 330..480); thing(c) replaces the anvil; lift in px."""
    grad(c,0,0,1920,1080,*(('f7c878','f0a868') if tod!='clear' else ('fbf6e6','f3e2c0')))
    window(c,560,60,800,560,'day' if tod=='clear' else tod,t,.8,panes=2)
    for d in (-1,1):poly(c,[(960+d*420,-10),(960+d*640,-10),(960+d*600,640),(960+d*470,640)],'e98b6a',5)
    box(c,-20,640,1960,30,'fff3d5',4,5);rect(c,0,670,1920,200,'c65f43')
    for i in range(7):box(c,i*290-40,694,270,200,'d8745a',10,5);box(c,i*290+50,716,90,14,gold,6,3)
    if tod!='clear':
        for i in range(9):halo(c,(i*311+90)%1920,90+(i*137)%360,90,90,'fff0b0',.28)
    clock(c,280,250,120,16,t/60,t%60)
    if behind:behind(c)
    grad(c,0,846,1920,60,'e9b06e','d99a5e');line(c,[(0,846),(1920,846)],'8a4f2e',5)
    grad(c,0,906,1920,174,'c07a45','8a4f2e');line(c,[(0,908),(1920,908)],'f3c891',6)
    for y in (950,1010):line(c,[(0,y),(1920,y+14)],'7a4327',4,.5)
    if homework:paper(c,980,894,800)
    if thing:thing(c)
    else:
        halo(c,960,888,320,24,'2b1a1a',.5*(1-clamp(lift/400)));anvil(c,960,888-lift,660)

def table(c,cloth=True):
    x0,x1,y,fy=TABLE
    halo(c,1200,fy+10,560,60,'3a2018',.34)
    for a in (x0+34,x1-34):box(c,a-20,y+20,40,fy-y-20,'8a4f2e',5,5)
    for a in (x0+120,x1-120):box(c,a-14,y+20,28,fy-y-70,'6f3f26',4,4)
    poly(c,[(x0+70,y-62),(x1-70,y-62),(x1,y),(x0,y)],'d99a5e',5)
    if cloth:poly(c,[(x0+260,y-62),(x1-260,y-62),(x1-226,y),(x0+226,y)],'fff3d5',3);line(c,[(x0+246,y-10),(x1-246,y-10)],red,6)
    box(c,x0,y,x1-x0,28,'b9743f',6,5);line(c,[(x0+10,y+7),(x1-10,y+7)],'e9b57c',4)
def kitchen_live(put,t,tod,v,h=16,m=0,snow=1,on='anvil',homework=True,chairs=None,candles=1,cut=0,party=None,anvil_at=None,steam=0,cloth=True):
    """on: 'anvil' | 'cake' | None = what stands on the table; homework = sheet under it (stays when the anvil goes);
    h, m = clock (the second hand runs); party = bunting and balloons (default in +birthday); anvil_at=(x, y) moves the anvil."""
    party=v=='birthday' if party is None else party
    chairs=on=='cake' if chairs is None else chairs
    def back(c):
        window(c,960,170,480,350,tod,t,snow)
        if tod in ('day','sunrise'):
            c.save();c.set_operator(cairo.OPERATOR_SCREEN);patch(c,[(960,170),(1440,170),(1840,900),(1130,900)],'fff0c0',.13 if v!='clear' else .2);c.restore()
        clock(c,690,330,66,h,m+t/60,t%60)
        if party:
            bunting(c,20,86,930,96,46,13,text='HAPPY 17  BEN')
            bunting(c,1470,96,2220,76,40,9)
        if steam:
            for i in range(9):
                q=(t*.35+i/9)%1;oval(c,378+26*sin(i*2+t*2),606-200*q,18+34*q,16+28*q,'ffffff',0,.34*(1-q)*steam,False)
        if tod in ('night','dusk'):halo(c,1200,86,300,130,'ffe7a0',.6)
    put(5,back)
    if party:put(930,lambda c:[balloon(c,x,y,r,col,t,i,(x+(12 if x<1000 else -12),700)) for i,(x,y,r,col) in enumerate(((560,300,50,'d8573f'),(480,372,46,'ffc553'),(1960,230,46,'6fae8a'),(2030,170,50,'f28db0')))] and None)
    if chairs:
        def ch(c):
            with KC.on():
                for x in (1010,1390):P.chair(c,*KC.world(x,1000),col='4f8f7a',wd=.5)
        put(1001,ch)
        def side(c):
            with KC.on():
                P.chair(c,*KC.world(660,1072),col='4f8f7a',face='right',wd=.46);P.chair(c,*KC.world(1740,1072),col='4f8f7a',face='left',wd=.46)
        put(1070,side)
    def front(c):
        table(c,cloth)
        if homework:paper(c,TOP[0]+16,TOP[1]-4,300)
        if on=='anvil':
            x,y=anvil_at or TOP
            if y>TOP[1]-8:halo(c,x,y-2,120,16,'2b1a1a',.4)
            anvil(c,x,y,250)
        elif on=='cake':
            cake(c,TOP[0],TOP[1],250,t,candles,cut)
            for x in (900,1500,1050,1350):oval(c,x,902 if x in(1050,1350) else 922,62,12,'fffdf6',3)
    put(TABLE[3],front)
    if tod in ('night','dusk'):put(2030,lambda c:halo(c,1200,700,900,560,'ffb452',.10))
    shade(put,tod,k=.6)
actions['wk_kitchen']=kitchen_live

# ---------------------------------------------------------------- wk_tv
TC=R.Cam(405,2.5,1120)
CAR=(1230,1090)
@stage('tv',dict(hero=(430,1120),host=(1945,1120),center=(1200,1190),left=(170,1130),right=(2230,1130),lift=(560,1090),behind=(1230,1000),sister=(930,1170),brother=(1330,1170),mic=(1690,1170)),
       [(10,980,2390,1240)],dict(medium=(1200,840,1500),close=(1200,740,800),lift=(700,820,1100),low=(1160,960,1400),stage=(1200,690,2100),screen=(1200,330,1150),host=(1860,800,900),face=(560,800,820)),
       cam=TC)
def tvstage(c,tod,v):
    blue=v=='blue'
    a,b=('16205c','6a2a8c') if blue else ('5a0f1e','b3202e')
    grad(c,0,0,2400,980,a,b)
    for i in range(34):                                                    # curtain
        x=i*72;poly(c,[(x,0),(x+36,0),(x+44,960),(x-8,960)],'2b3aa6' if blue else '96182a',0,.85,False);rect(c,x+40,0,10,960,'0b1038' if blue else '3c0814',.5)
    for i in range(12):                                                    # swags above
        x=i*210;oval(c,x+60,40,150,96,'3a47b8' if blue else 'c92b3a',5);line(c,[(x-70,92),(x+60,136),(x+190,92)],gold,9)
    box(c,560,110,1280,500,'14122a',20,8);box(c,584,134,1232,452,'1c2a6a' if blue else '3a1030',12,4)
    for x in (300,2100):                                                   # light towers
        for k in range(8):line(c,[(x-40,120+k*106),(x+40,226+k*106)],'5a5670',7);line(c,[(x+40,120+k*106),(x-40,226+k*106)],'5a5670',7)
        box(c,x-50,96,16,870,'77738f',2,3);box(c,x+34,96,16,870,'77738f',2,3)
    grad(c,0,950,2400,400,'3b3f86' if blue else '7c1a2a','1d1b4a' if blue else '3a0c1a')
    for i in range(-10,24):line(c,[(1200+(i*180-1200)*.7,950),(1200+(i*180-1200)*1.4,1350)],'ffffff',3,.10)
    oval(c,1200,1100,1090,150,'4a55b8' if blue else 'a02436',6);oval(c,1200,1088,1060,136,'5a68d0' if blue else 'c8323f',4)
    for i in range(44):
        q=i*2*pi/44
        if sin(q)>-.3:dot(c,1200+1080*cos(q),1104+146*sin(q),9,'fff0b0')

def red_car(c,x,y,k=1,shine=0):
    """side view, front to the right, y = wheels on the floor, 1100 px long at k = 1"""
    c.save();c.translate(x,y);c.scale(k,k)
    halo(c,0,2,640,46,'14060a',.6)
    poly(c,[(-540,-90),(-548,-190),(-500,-232),(-330,-250),(-210,-372),(70,-376),(210,-252),(450,-222),(536,-170),(546,-84)],'e0303a',7)
    poly(c,[(-296,-250),(-196,-350),(-76,-352),(-76,-250)],'bfe3f2',5);poly(c,[(-50,-352),(60,-354),(168,-250),(-50,-250)],'bfe3f2',5)
    line(c,[(-250,-262),(-176,-338)],'ffffff',9,.7);line(c,[(20,-262),(-20,-338)],'ffffff',9,.7)
    line(c,[(-536,-176),(536,-160)],'ff7a78',9);line(c,[(-62,-244),(-62,-92)],'8c1822',5)
    box(c,-40,-214,62,14,'ffd8c8',5,3);box(c,-556,-112,1112,34,'c9ccd6',14,5)
    box(c,470,-206,62,44,'fff3b8',14,5);box(c,-548,-208,36,48,'ff9b4a',8,4)
    for a in (-330,330):
        c.new_path();c.arc(a,-78,104,pi,2*pi);c.set_source_rgb(.12,.07,.1);c.fill()
        oval(c,a,-78,80,80,'2b2833',6);oval(c,a,-78,46,46,'d8dbe4',4)
        for j in range(5):line(c,[(a,-78),(a+40*cos(j*pi*.4),-78+40*sin(j*pi*.4))],'8d92a2',8)
    if shine:
        q=-540+1080*shine;c.save();c.rectangle(-500,-240,1000,150);c.clip();patch(c,[(q,-250),(q+60,-250),(q+10,-80),(q-50,-80)],'ffffff',.4);c.restore()
    c.restore()

def tv_camera(c,x,y,d=1,k=1,t=0):
    """studio camera, lens to d, y = floor"""
    c.save();c.translate(x,y);c.scale(k*d,k)
    for a in (-90,90,10):line(c,[(0,-230),(a,0)],'2b2a3a',18);dot(c,a,-4,14,'14131f')
    box(c,-24,-300,48,90,'3a394d',6,5);box(c,-130,-450,250,156,'34334a',14,6);box(c,112,-424,84,100,'1f1e2e',8,5);box(c,190,-438,26,128,'4a4964',5,4)
    box(c,-190,-428,64,56,'1f1e2e',6,4);rect(c,-184,-420,44,40,'8fd0ff');box(c,-60,-500,130,44,'4a4964',12,5)
    dot(c,-104,-430,12,'ff3b3b',.55+.45*(sin(t*6)>0))
    c.restore()

def tv_picture(c,x,y,w,h,kind='names',t=0,mouth=None):
    """What a television shows (also on the wall of wk_tv and full screen). kind:
    names = Rosie with ROSIE, Ben with BAG | show = Rosie beside the red car | fail = she pulls, nothing | title = the show's logo | off"""
    c.save();c.rectangle(x,y,w,h);c.clip();c.translate(x,y);c.scale(w/1600,h/900)
    if kind=='off':
        grad(c,0,0,1600,900,'1c1d2c','2e3044');patch(c,[(900,0),(1160,0),(600,900),(340,900)],'ffffff',.06);c.restore();return
    blue=kind in ('names','title')
    grad(c,0,0,1600,900,*(('2a2f9a','c23a9a') if blue else ('6a1020','d8323f')))
    for i in range(9):patch(c,[(800,-200),(200*i-160+60*sin(t*.5+i),900),(200*i-40+60*sin(t*.5+i),900)],'ffffff',.08)
    if kind=='title':
        for i in range(24):dot(c,800+640*cos(i*pi/12+t*.3),430+330*sin(i*pi/12+t*.3),16,gold)
        label(c,'THE STRONGEST GIRL',800,350,112,'fffaf0');label(c,'IN THE WORLD',800,490,112,gold);box(c,690,590,220,84,'e0303a',14,5);label(c,'LIVE',800,632,58,'ffffff')
    elif kind=='names':
        oval(c,800,930,900,160,'5a68d0',5)
        fig(c,'ROSIE',470,1010,760,emo='shy' if 0 else 'smile',t=t,cape='d9302c');fig(c,'BEN',1130,1040,860,emo='sad',d=-1,t=t)
        for a,q,n in ((470,340,'ROSIE'),(1130,260,'BAG')):
            box(c,a-q/2-14,716,q+28,122,'fffaf0',10,6);rect(c,a-q/2-8,722,22,110,'e0303a');label(c,n,a+8,778,88,'2b2550')
        box(c,40,40,190,78,'e0303a',12,5);label(c,'LIVE',135,79,52,'ffffff')
    else:
        oval(c,800,900,960,210,'e8505a',5)
        red_car(c,930,800,.96)
        q=kind=='fail'
        fig(c,'ROSIE',340,860,560,l=(420+4*sin(t*31)*q,690),r=(446+4*sin(t*31)*q,712),emo='shock' if q else 'confident',d=1,t=t,cape='d9302c')
        box(c,40,40,190,78,'e0303a',12,5);label(c,'LIVE',135,79,52,'ffffff')
        rect(c,0,836,1600,64,'2b2550');label(c,'THE STRONGEST GIRL IN THE WORLD',800,868,44,'fffaf0')
    c.restore()

def heads(c,y,t,n=17,laugh=0,col='150a18',arms=0,seed=1):
    """front rows of the studio from behind: silhouettes"""
    for row in (0,1):
        for i in range(n):
            x=(i+.5*row)*2400/n+20*sin(i*7+seed);yy=y+row*76+10*sin(i*3+seed)-(abs(sin(t*9+i*1.7))*16*laugh)
            q=dk('4a2436',.18+.4*row) if col=='150a18' else col
            oval(c,x,yy,48,54,q,0,1,False);box(c,x-76,yy+44,152,300,q,50,0)
            if arms and (i*3+row)%4==0:line(c,[(x+50,yy+90),(x+72,yy-60)],q,28);dot(c,x+72,yy-70,20,q)
def tv_live(put,t,tod,v,car=True,screen=None,beams=1,audience=1,laugh=0,arms=0,cameras=True,car_at=None,car_lift=0,applause=0):
    """screen = a tv_picture kind or fn(c, x, y, w, h); laugh 0..1 shakes the front rows; car_lift = px the car leaves the floor;
    applause 0..1 lights the sign. +blue has no car by default."""
    blue=v=='blue'
    if blue:car=car if car not in (True,) else False
    screen=screen or ('title' if blue else 'title')
    def back(c):
        c.save();c.rectangle(584,134,1232,452);c.clip()
        if callable(screen):screen(c,584,134,1232,452)
        else:
            tv_picture(c,584,360-346.5 if screen=='title' else 586-693,1232,693,screen,t)
        c.restore();box(c,584,134,1232,452,'000000',12,4,0)
        for i in range(30):
            on=.4+.6*(sin(t*5-i*.7)>0);dot(c,580+i*43,122,8,'ffe9a0',on);dot(c,580+i*43,600,8,'ffe9a0',on)
        for x in (1950,2170):box(c,x-4,300,8,170,'2b2a3a',2,2)
        box(c,1910,460,300,84,'fff0b0' if applause>.5 else '4a3040',12,6);label(c,'APPLAUSE',2060,502,48,red if applause>.5 else '7d5a6a')
        for i in range(6):                                                 # moving lamps
            x=350+i*340;a=.5*sin(t*.8+i*1.3)*beams
            box(c,x-26,0,52,52,'2b2a3a',6,4);dot(c,x,58,20,'fffbe0')
            c.save();c.set_operator(cairo.OPERATOR_SCREEN)
            q=cairo.LinearGradient(x,60,x,1080);k=((.5,.75,1) if i%2 else (1,.45,.9)) if blue else ((1,.86,.6) if i%2 else (1,.5,.45))
            q.add_color_stop_rgba(0,*k,.42);q.add_color_stop_rgba(1,*k,0)
            c.move_to(x-14,60);c.line_to(x+14,60);c.line_to(x+a*900+150,1080);c.line_to(x+a*900-150,1080);c.close_path();c.set_source(q);c.fill();c.restore()
    put(5,back)
    if car:
        x,y=car_at or CAR
        put(y,lambda c:red_car(c,x,y-car_lift,1,(t*.35)%1.6 if (t*.35)%1.6<1 else 0))
    if cameras:put(1262,lambda c:(tv_camera(c,96,1330,1,1.05,t),tv_camera(c,2330,1330,-1,1.05,t+.4)) and None)
    if audience:put(1300,lambda c:heads(c,1262,t,15,laugh,arms=arms))
actions['wk_tv']=tv_live

# ---------------------------------------------------------------- wk_school: canteen
KS=R.Cam(405,2.4,1120)
MACHINE=(1500,985)                                                         # middle of the drinks machine, floor
@stage('school',dict(center=(1150,1130),hero=(1500,1060),left=(420,1200),right=(2080,1130),friend=(1010,1090),door=(175,960),machine=(1500,1040),coin=(1720,1070),front=(1200,1270),aisle=(820,1180)),
       [(10,930,2390,1340)],dict(medium=(1330,760,1460),close=(1500,690,800),low=(1400,960,1500),machine=(1500,720,1060),door=(430,800,1100),tables=(1930,940,1000),floor=(1150,1190,640)),
       seats=dict(bench_l=(420,1040,'front',.30),bench_l2=(640,1040,'front',.30),bench_r=(1960,1040,'front',.30),bench_r2=(2180,1040,'front',.30)),cam=KS)
def canteen(c,tod,v):
    grad(c,0,0,2400,900,'c3cad0','dfe3e2')
    rect(c,0,620,2400,280,'9fb0b4');rect(c,0,612,2400,12,'7d9094')
    for x in range(0,2400,110):line(c,[(x,626),(x,900)],'8ea0a5',3)
    rect(c,0,0,2400,58,'aeb6bc')
    for i in range(5):box(c,120+i*480,58,280,20,'f7fbff',3,3);halo(c,260+i*480,80,220,90,'ffffff',.4)
    grad(c,0,900,2400,450,'b9bfc0','8f999d')
    for i in range(-14,34):line(c,[(1200+(i*150-1200)*.6,900),(1200+(i*150-1200)*1.55,1350)],'7d888d',3,.6)
    for y in (936,985,1050,1136,1246):line(c,[(0,y),(2400,y)],'7d888d',3,.6)
    # swing doors to the corridor
    box(c,20,280,316,630,'7d9094',6,6)
    for i in (0,1):
        box(c,36+i*144,300,138,606,'d98b4a',4,5);box(c,66+i*144,360,78,170,'dcebf0',30,5);box(c,(150 if i==0 else 190),610,14,90,'e9e4da',5,3)
    box(c,86,212,180,50,'5a8f6a',6,4);label(c,'CORRIDOR',176,237,30,'fffaf0')
    for i in range(2):window(c,410+i*330,150,270,290,tod,0,.5)
    # serving hatch
    box(c,1090,180,280,60,'3f5a50',6,5);label(c,'SOUP. AGAIN.',1230,211,38,'fff3d5')
    box(c,1070,300,320,300,'5f7076',6,6);rect(c,1084,316,292,190,'ffe7b0');box(c,1060,500,340,38,'cfd6da',5,5)
    for x in (1130,1230,1330):box(c,x-36,462,72,40,'9aa6ac',8,4);oval(c,x,462,36,9,'d8a24a',3)
    for i in range(3):line(c,[(1120+i*108,320),(1120+i*108,360)],'5a666c',7);oval(c,1120+i*108,370,22,16,'5a666c',2)
    # right wall
    window(c,1740,150,270,290,tod,0,.5)
    box(c,2090,170,230,300,'fffaf0',4,5);label(c,'LOST:',2205,212,40,'c8453f');label(c,'1 COIN',2205,262,46,ink);label(c,'1 DOOR',2205,322,46,ink);label(c,'HANDLE',2205,372,46,ink);dot(c,2205,182,8,red)
    line(c,[(2190,440),(2222,440)],gold,14);dot(c,2186,440,14,gold)
    box(c,1330,960,340,14,'6d787d',3,0,.7)                                 # pale mark where the machine stands
    for x,w in ((1720,64),(1800,64)):
        box(c,x,790,w,130,'5a8f6a' if x<1790 else 'd98b4a',8,5);oval(c,x+w/2,792,w/2,11,ink,3)
def drinks_machine(c,x,y,k=1,tilt=0,fallen=0):
    """y = underside; 300 x 600 px at k = 1; fallen 0..1 = it tips over to the left and lies there, 600 wide, 300 high"""
    c.save();c.translate(x,y);c.scale(k,k);c.rotate(tilt)
    if fallen:c.translate(-150,0);c.rotate(-pi/2*fallen**2);c.translate(150,0)          # tips over to the left and lies on its side
    box(c,-150,-600,300,600,'3f8f82',16,7);box(c,-132,-582,264,96,'fff3d5',10,5);label(c,'FIZZ',0,-534,74,'c8453f')
    box(c,-126,-466,176,330,'1f3a44',8,5)
    for j in range(4):
        rect(c,-120,-398+j*80,164,7,'8fb0b4')
        for i in range(5):box(c,-116+i*32,-452+j*80,24,54,('e0563f','ffc553','8fd06a','f28db0','f2efe4')[(i+j*2)%5],6,2.5)
    line(c,[(-104,-160),(-40,-450)],'ffffff',12,.18)
    box(c,68,-440,62,90,'d5dce2',6,4)
    for i in range(6):dot(c,84+(i%2)*28,-424+(i//2)*26,7,ink)
    box(c,84,-330,30,10,ink,3,0);box(c,-112,-112,200,66,'14242b',8,5);rect(c,-150,-24,300,24,'2a5f57')
    c.restore()
def long_table(c,x,y,w=520,col='e0a45f'):
    """canteen table; people of bench_* sit behind it. y = its feet line"""
    for a in (-w/2+50,w/2-50):line(c,[(x+a,y-150),(x+a,y)],'5a666c',18);line(c,[(x+a-40,y),(x+a+40,y)],'5a666c',14)
    poly(c,[(x-w/2+34,y-206),(x+w/2-34,y-206),(x+w/2,y-166),(x-w/2,y-166)],lt(col,.25),5);box(c,x-w/2,y-168,w,22,col,5,5)
def tray(c,x,y,i=0):
    poly(c,[(x-56,y),(x-46,y-20),(x+46,y-20),(x+56,y)],('d8573f','6fae8a','ffc553')[i%3],3);oval(c,x-10,y-14,26,8,'fffaf0',2);oval(c,x-10,y-15,18,5,'d8a24a',0,1,False);box(c,x+22,y-40,18,28,'dcebf0',4,2)
def bench_seat(c,x,y,w=500):
    for a in (-w/2+40,w/2-40):line(c,[(x+a,y-80),(x+a,y)],'5a666c',14)
    box(c,x-w/2,y-94,w,22,'c9854a',5,4)
def canteen_live(put,t,tod,v,machine=True,lift=0,tilt=0,fallen=0,at=None,dust=0,shake=0,lunch=False):
    """machine False = wk_things draws it. lift = px above the floor, fallen 0..1, dust 0..1 = cloud after the fall, lunch = the lunch box alone on the floor."""
    def back(c):
        for x in (410,740,1740):window(c,x,150,270,290,tod,t,.6)
        for i in range(3):
            for j in range(3):
                q=(t*.3+i/3+j*.2)%1;oval(c,1130+i*100+10*sin(t*2+j),456-110*q,12+16*q,10+14*q,'ffffff',0,.32*(1-q),False)
    put(5,back)
    x,y=at or MACHINE
    if machine:
        def m(c):
            halo(c,x,y+4,190*(1-.25*clamp(lift/500)),24,'20282c',.5*(1-.5*clamp(lift/500)))
            drinks_machine(c,x+shake*7*sin(t*50),y-lift,1,tilt,fallen)
        put(y if not lift else 1055,m)
    def seats(c):bench_seat(c,530,1052);bench_seat(c,2070,1052)
    put(1030,seats)
    def tables(c):
        for x0 in (530,2070):
            long_table(c,x0,1130)
            for i,a in enumerate((-150,10,150)):tray(c,x0+a,940,i+(x0>1000))
    put(1130,tables)
    if dust:
        def d(c):
            c.push_group();q=dust
            for i in range(22):
                u=i/21;X=x-900+960*u+(u-.5)*260*q;r0=(34+30*abs(sin(i*2.3)))*(.7+.8*q)
                dot(c,X,y+22-r0*.5-26*q*abs(sin(i*1.7)),r0,'f2f4f1' if i%3 else 'dfe4e2')
            c.pop_group_to_source();c.paint_with_alpha(clamp(1.3*(1-q))*.92)
        put(1120,d)
    if lunch:
        def b(c):
            halo(c,1010,1196,90,14,'20282c',.45);line(c,[(976,1118),(976,1096),(1044,1096),(1044,1118)],'8c2b22',11);box(c,944,1116,132,80,'e0563f',12,6);rect(c,948,1144,124,9,'fff3d5');box(c,1000,1138,20,22,gold,4,3)
        put(1190,b)
    put(2050,lambda c:rect(c,0,0,2400,1350,'8fa0b0',.08))
actions['wk_school']=canteen_live

# ---------------------------------------------------------------- wk_school+corridor: thirty steps, one point
CC=R.Cam(470,1.75,900)
CW,CH,CZ=2.6,3.2,24.6
def step_mark(n,x=-.8):
    """floor point after n steps away from the canteen (0..30); he walks towards us, left of the middle so that the canteen stays visible"""
    x,y=CC.pt(x,0,24-.7*n);return x,y
@stage('school+corridor',dict(hero=step_mark(28),center=step_mark(27),step0=step_mark(0),step10=step_mark(10),step20=step_mark(20),step30=step_mark(30),left=CC.pt(-1.1,0,4.4),right=CC.pt(1.1,0,4.4)),
       [(420,900,1980,1330),(850,640,1550,900),(1100,532,1300,650)],dict(medium=(1130,700,1300),close=(960,600,760),low=(1150,900,1500),end=(1200,500,420),floor=(1200,1080,900)),cam=CC)
def corridor(c,tod,v):
    q=lambda x,h,z:CC.pt(x,h,z)
    patch(c,[q(-CW,CH,1),q(CW,CH,1),q(CW,CH,CZ),q(-CW,CH,CZ)],'dfe3e2')
    patch(c,[q(-CW,0,1),q(CW,0,1),q(CW,0,CZ),q(-CW,0,CZ)],'a9b2b4')
    for i in range(35):                                                    # one floor tile = one step
        z=24-.7*i
        if z<1:break
        line(c,[q(-CW,0,z),q(CW,0,z)],'7d888d',max(1.2,9/z))
        if i%2:patch(c,[q(-CW,0,z),q(CW,0,z),q(CW,0,min(CZ,z+.7)),q(-CW,0,min(CZ,z+.7))],'98a3a6',.7)
    for x in (-1.3,0,1.3):line(c,[q(x,0,1),q(x,0,CZ)],'7d888d',3,.6)
    for s in (-1,1):
        patch(c,[q(s*CW,0,1),q(s*CW,CH,1),q(s*CW,CH,CZ),q(s*CW,0,CZ)],'cfd6d8' if s<0 else 'c4cccf')
        patch(c,[q(s*CW,2.02,1),q(s*CW,2.14,1),q(s*CW,2.14,CZ),q(s*CW,2.02,CZ)],'d98b4a')
        for i in range(44):
            z=1.2+i*.52
            if z>CZ-1 or 9.2<z<10.8 or 17<z<18.4:continue
            col=('5f9a8a','6fa898')[i%2]
            poly(c,[q(s*CW,.1,z),q(s*CW,2,z),q(s*CW,2,z+.5),q(s*CW,.1,z+.5)],col,max(1,7/z))
            for h in (1.72,1.8,1.88):line(c,[q(s*CW,h,z+.12),q(s*CW,h,z+.38)],'3f6f62',max(1,7/z))
            line(c,[q(s*CW,1.0,z+.4),q(s*CW,1.18,z+.4)],'e9e4da',max(1.4,14/z))
        for z in (9.3,17.05):
            poly(c,[q(s*CW,0,z),q(s*CW,2.3,z),q(s*CW,2.3,z+1.4),q(s*CW,0,z+1.4)],'fffaf0',2);poly(c,[q(s*CW,0,z+.12),q(s*CW,2.18,z+.12),q(s*CW,2.18,z+1.28),q(s*CW,0,z+1.28)],'d98b4a',2)
        for k,z in enumerate((3.2,6.2,12.6)):
            poly(c,[q(s*CW,2.3,z),q(s*CW,3.0,z),q(s*CW,3.0,z+1.2),q(s*CW,2.3,z+1.2)],('fff3d5','f2c1a0','cfe0c4')[(k+(s>0))%3],2.5)
            for j in range(2):line(c,[q(s*CW,2.5+j*.2,z+.2),q(s*CW,2.5+j*.2,z+1.0)],'b56a4a',max(2,12/z))
    for z in (3,6.5,10,13.5,17,20.5):
        poly(c,[q(-.7,CH,z),q(.7,CH,z),q(.7,CH,z+1.5),q(-.7,CH,z+1.5)],'ffffff',2);x,y=q(0,CH,z+.7);halo(c,x,y,900/z,260/z,'ffffff',.5)
    x0,y0=q(-CW,CH,CZ);x1,y1=q(CW,0,CZ)
    box(c,x0,y0,x1-x0,y1-y0,'b9c2c4',0,3)
def corridor_live(put,t,tod,v,machine=True,fallen=0,lift=0,number=None,doors=True,dust=0):
    """At the far end the open canteen with the drinks machine and the place of Rosie (mark step0). number = steps, painted small on the floor tile."""
    def end(c):
        x,y=CC.pt(0,0,CZ);p=CC.pz(CZ)
        rect(c,x-1.15*p,y-2.25*p,2.3*p,2.25*p,'e8edec');rect(c,x-1.15*p,y-.75*p,2.3*p,.75*p,'aab4b6');rect(c,x-1.0*p,y-1.9*p,.7*p,.8*p,'9fd0ee')
        if machine:drinks_machine(c,x+.35*p,y-2-lift*p/250,p/300,0,fallen)
        if dust:oval(c,x+.35*p,y-6,60*dust+14,20*dust+6,'ffffff',0,.8*(1-dust),False)
        for s in (-1,1):
            if doors:poly(c,[(x+s*1.15*p,y),(x+s*1.15*p,y-2.25*p),(x+s*1.75*p,y-2.45*p),(x+s*1.75*p,y+.12*p)],'d98b4a',2.5)
        box(c,x-1.2*p,y-2.85*p,2.4*p,.42*p,'5a8f6a',3,2);label(c,'CANTEEN',x,y-2.64*p,.3*p,'fffaf0')
    put(5,end)
    if number is not None:
        def n(c):
            x,y=step_mark(number);k=CC.ppm(y);c.save();c.translate(x+.95*k,y+.06*k);c.scale(1,.34);label(c,str(number),0,0,.62*k,'fffdf6');c.restore()
        put(6,n)
    put(2050,lambda c:rect(c,0,0,2400,1350,'8fa0b0',.08))
actions['wk_school+corridor']=corridor_live

def tiles(c,scroll=0,number=None,kind='school',y=700):
    """insert ground for STEPS (1920 x 1080): floor from the side for the walking shoes. One tile = one step = 420 px; scroll in steps.
    kind 'school' | 'ice': same framing for c04_n7 and c07_n7. y = the line of the soles; number = quiet number on the tile."""
    ice=kind=='ice'
    grad(c,0,0,1920,y-60,*(('9cc4e8','dff0fb') if ice else ('9fb0b4','cfd6d8')))
    q=(scroll*420)%840
    for i in range(-1,4):                                                  # wall / boards behind, slower
        a=i*640-(scroll*210)%640
        if ice:rect(c,a,y-250,630,180,'ffffff');rect(c,a,y-116,630,20,'e0563f')
        else:box(c,a+30,-20,300,y-90,'5f9a8a',6,5);box(c,a+336,-20,290,y-90,'6fa898',6,5);box(c,a+290,220,14,90,'e9e4da',5,3)
    rect(c,0,y-86,1920,26,'c8d8e6' if ice else '6d787d')
    grad(c,0,y-60,1920,1140-y,*(('d6ecfa','f6fcff') if ice else ('b4bdbf','98a3a6')))
    for i in range(-2,7):
        a=i*420-q
        if not ice and (i%2==0):patch(c,[(a+100,y-60),(a+520,y-60),(a+420,1080),(a-60,1080)],'8c989c',.55)
        line(c,[(a+100,y-60),(a-60,1080)],'a8cbe4' if ice else '7d888d',5)
        if ice:line(c,[(a+190,y+70),(a+330,y+34)],'ffffff',7,.9);line(c,[(a+20,y+190),(a+260,y+250)],'b8d8ee',4)
    if number is not None:
        c.save();c.translate(1420,y+190);c.scale(1,.5);label(c,str(number),0,0,210,'8fb6d6' if ice else 'f4f6f4');c.restore()

# ---------------------------------------------------------------- wk_living (library rooms, own light and life)
for suffix in ('','+tv'):
    for T in (S.MARKS,S.WALK,R.CAMS,R.FLOORS,R.BLOCKS):T['wk_living'+suffix]=T['living_room'+suffix]
    R.FRAMES['wk_living'+suffix]=dict(R.FRAMES['living_room'+suffix])
R.FRAMES['wk_living'].update(sofa=(1200,800,1300),low=(1200,960,1350),two=(1130,760,960),face=(1000,700,720))
R.FRAMES['wk_living+tv'].update(screen=(1200,560,900),low=(1200,820,1500),over=(1200,690,1500))
R.MODULE['wk_living']=__file__;R.ENGINE_SETS.add('wk_living')
@S.stage('wk_living',native=True,info='living room of the family, sofa and TV')
def living(L,o):S.DRAW['living_room'](L,o)
TVR=SL.marks('living_room+tv')['rects']['tv']
def living_live(put,t,tod,v,tv='off',flicker=1,snow=1,lamp=None,steve=False,notebook=False):
    """tv = tv_picture kind or fn(c, x, y, w, h). In the front view the set stands behind the camera: its light plays over the people.
    lamp 0..1 (default: on in the evening without TV); steve / notebook = on the coffee table."""
    on=tv not in ('off',None);warm=tv in ('show','fail');late=tod in('night','dusk')
    f=(.82+.10*sin(t*7.3)+.08*sin(t*17+1))*flicker if on else 0
    lamp=(late and not on) if lamp is None else lamp
    col='ff5a62' if warm else '7f9cff'
    if v=='tv':
        x,y,w,h=TVR
        def scr(c):
            window(c,446,416,134,260,tod,t,snow,panes=1,sill=False)
            if tod=='night':rect(c,0,0,2400,1350,'0b1040',.30)
            if on:halo(c,x+w/2,y+h/2,w*1.25,h*1.5,col,.50*f)
            box(c,x-14,y-14,w+28,h+28,'1b1826',10,5)
            tv(c,x,y,w,h) if callable(tv) else tv_picture(c,x,y,w,h,tv or 'off',t)
            if on:halo(c,x+w/2,y+h+260,900,230,col,.24*f)
        put(5,scr)
        if tod=='night':put(2040,lambda c:rect(c,0,0,2400,1350,'0d1034',.14))
        return
    def back(c):
        window(c,566,462,240,250,tod,t,snow,sill=False)
        photo(c,'boat',1060,585,134)
        if tod=='night':rect(c,0,0,2400,1350,'0a1246',.42 if on else .12)
        X,Y=730,624                                                         # the floor lamp again: it stands in front of the window
        line(c,[(X,1006),(X,Y+50)],'5a4650',9);oval(c,X,1010,34,8,'5a4650',3)
        poly(c,[(X-34,Y-34),(X+34,Y-34),(X+52,Y+46),(X-52,Y+46)],'fff0c0' if lamp else 'c9b79c',4)
        if lamp:halo(c,X,Y+20,560,470,'ffb452',.42*lamp)
        if on:halo(c,1200,980,1150,560,col,.34*f)
    put(5,back)
    def things(c):
        if notebook:
            poly(c,[(1110,1146),(1130,1106),(1290,1106),(1312,1146)],'fffdf6',4);line(c,[(1210,1106),(1211,1146)],'b9b2a4',4)
            for i in range(3):line(c,[(1134,1115+i*10),(1198,1115+i*10)],'8fa3c8',2.6);line(c,[(1222,1115+i*10),(1290,1115+i*10)],'8fa3c8',2.6)
        if steve:egg(c,1084,1134,.62)
    put(1330,things)
    if on:
        def lightplay(c):
            c.save();c.set_operator(cairo.OPERATOR_SCREEN);halo(c,1200,1000,900,520,col,.13*f);c.restore()
        put(2040,lightplay)
    shade(put,tod,k=.5)
def egg(c,x,y,k=1):
    """Steve in his cup: y = foot of the cup, 150 px high at k = 1"""
    c.save();c.translate(x,y);c.scale(k,k)
    oval(c,0,-86,44,56,'fff0d8',4);dot(c,-14,-88,5,ink);dot(c,14,-88,5,ink)
    poly(c,[(-44,-104),(-34,-138),(0,-154),(34,-138),(44,-104)],'d8573f',4);line(c,[(-46,-104),(46,-104)],'fff3d5',13);dot(c,0,-160,13,'fff3d5')
    poly(c,[(-40,-58),(40,-58),(22,-22),(-22,-22)],'8fb59a',4);poly(c,[(-10,-24),(10,-24),(30,0),(-30,0)],'8fb59a',4)
    c.restore()
actions['wk_living']=living_live

KEYS={k:sorted(SL.framings(k)) for k in ('wk_kitchen','wk_stairs','wk_living','wk_living+tv','wk_school','wk_school+corridor','wk_tv')}
