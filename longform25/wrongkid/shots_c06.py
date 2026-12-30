"""The person outside the frame."""
from wk_kit import *
G=globals()
def stairs(v,p=lambda f:None,glow=0,**kw):
    return S('wk_stairs:night',v,p,live=dict(plate=None,glow=glow),**kw)

def lock(f):
    def draw(c):
        x=2168+190*f.u(.55,.93)
        c.save();c.rectangle(x,180,2358-x,540);c.clip()
        grad(c,2168,180,190,540,'503758','91617b')
        P.person(c,'ROSIE',2190+155*f.u(0,.77),720,f.p,1,f.k(720),'walk',cape=True,view='back')
        c.restore()
        if x<2358:rect(c,x-4,180,5,540,'733951')
    f.put(900,draw)

def pack(f):
    def draw(c):
        x,y=1200+70*f.u(),926-116*f.u(.26,.84)
        T.lunchbox(c,x,y,122)
        arm(c,1610,522,x+14,y-89,'2774dd',48)
        ball(c,x,y-84,24,'BEN')
    f.put(1140,draw)

def seated(f,climb=False):
    q=f.u(.2,.82)
    def plate(c,r):
        x,y=r['hands']['l']
        T.knitting(c,1030,998,112)
        if f.id=='c06_g3' and f.g.dlg==False:
            box(c,x-12,y-11,85,28,'f5c063',4,2)
            label(c,'BEN',x+34,y+3,19,'66382e')
        grasp(c,'GRANDMA',r,'l')
    f.sit('GRANDMA','sit4','sit',d=-1,after=plate,over=dict(
        emo='sad' if f.id!='c06_g1' else 'focused',look=(-.9+q*1.5,-.8) if f.id=='c06_g1' else (-.85,.12),
        reach={'l':(-.12,-.33-.12*q if f.g.dlg==False else -.33)}))
    if climb:
        a=-1+f.u(0,.74)
        f.on('BEN',(665+a*90,1160-a*40),'walk' if a<0 else 'idle',t=a*.28,after=T.held)
    else:
        f.on('BEN','step0',emo='shock' if f.id=='c06_b1' else 'sad',look=(.8,.7-1.5*q if f.id=='c06_b1' else -.65),after=T.held)

line(G,'c06_n1',stairs(V(2020,427,765),lock,pan=(22,0,1.04)),
 S('wk_kitchen:dusk',V(1220,840,526),pack,live=dict(on=None,homework=False,h=18),tilt=-85),
 stairs(V(699,961,979),lambda f:seated(f,True),pan=(245,-222,1.05)),
 stairs(V(874,795,878),seated,tilt=-128),cues=['on sunday','and you','the one'])
line(G,'c06_g1',stairs(V(1000,782,525),seated))
def reflection(f):
    def glass(c):
        c.save();c.rectangle(936,431,248,186);c.clip();c.push_group()
        P.person(c,'BEN',1066,778,f.t,1,.62,emo='sad',look=(1,.2))
        c.pop_group_to_source();c.paint_with_alpha(.24*f.u());c.restore()
    f.put(888,glass)
line(G,'c06_n2',stairs(V(960,594,710),seated,pan=(100,-60,1.7)),
 stairs(V(1050,540,240),glow=lambda f:f.u()*.45,pan=(85,30,1.26)),
 stairs(V(1142,570,151),reflection,.35,pan=(8,0,1.11)),cues=['there','you can'])
line(G,'c06_g2',stairs(V(872,816,787),seated))
def sea(f,c):
    import la_nature as N
    grad(c,0,0,1920,1080,'799cbe','f8dfb0')
    N.sea(c,514,1200,'day')
    poly(c,[(0,410),(560,410),(461,660),(0,660)],'713c37',8)
    box(c,16,215,330,196,'fff1ca',12,7)
    for x in range(55,340,80):oval(c,x,311,27,27,'305064')
    for y in (523,733):stroke(c,[(335,y),(1610,y+202)],'754337',23)
    for x in range(335,1600,135):stroke(c,[(x,523+.158*(x-335)),(x,733+.158*(x-335))],'754337',12)
    x=1280-430*f.p;y=733+.158*(x-335)
    r=T.carry(c,'WK_YWALT',x,y,f.p*1.3,-1,1.46,'walk',item='lunch')
    X,Y=r['hands']['l'];box(c,X-82,Y,165,121,'955338',11,7);grasp(c,'WK_YWALT',r,'l')
    x+=410;y-=390
    stroke(c,[(x-75,y-26*sin(12*f.p)),(x,y),(x+71,y-38*sin(12*f.p))],'fff8dc',15)
def departure(f,c):
    B.photo(c,'train',-1300,540,200,beyond=1)
    sea(f,c)
line(G,'c06_n3',S('wk_stairs:night',V(1131,559,174),lambda f:None,live=dict(plate=None,glow=.04,beyond=lambda f:f.u(.26,.79)),pan=(-40,-30,.45)),
 stairs(V(1045,524,402),pan=(360,-159,1)),
 ins(departure,mem=True,pan=(-80,-30,1.04)),cues=['nobody','one day'])
def chair(f,c):
    note=f.g.mem==False
    c.save();c.translate(-580 if note else -110,-461 if note else -275);c.scale(2.54 if note else 1.78,2.54 if note else 1.78)
    B.pic_chair(c,strain=0 if note else sin(pi*f.p),t=f.t)
    if note:
        y=404-43*(1-f.u(0,.45))
        box(c,598,y,213,98,'fff6db',3,4);label(c,'RETIRED',705,y+52,36,'913933')
        oval(c,702,y+11,6,6,'ee4444')
    c.restore()
line(G,'c06_n4',ins(chair,mem=True),ins(chair),cues=['she told'])
line(G,'c06_g3',stairs(V(861,816,745),seated,pan=(24,0,1.08)),stairs(V(979,960,280),seated,dlg=False,tilt=-45),cues=['and then'])
def family(f):
    q=f.u() if f.g.view[0]==1200 else 0
    def dust(c,r):
        x,y=r['hands']['r']
        for i in range(12):oval(c,x-18-i*2,y+5*sin(i)+q*i*4,3,3,'fff5df',0,1-q*.75)
    f.on('DAD',(1010,1010),after=dust,arms_front=True,reach={'r':(.19,-.49)},emo='smile')
    f.on('MOM',(1375,1010),d=-1,arms_front=True,reach={'l':(-.09-.12*q,-.29),'r':(.15-.12*q,-.29)},emo='smile')
    def table(c):
        c.save();c.translate(-65*q,0);B.table(c)
        for x in (865,1030,1195):
            oval(c,x,918,77,13,'fffaea',2)
            for h in range(3):T.sandwich(c,x,914-26*h,104)
        c.restore()
    f.put(1130,table)
    def layer(z,fn):
        if z!=1130:f.put(z,fn)
    B.kitchen_live(layer,f.t,'dusk','clear',on=None,homework=False,h=18)
line(G,'c06_n5',stairs(V(984,609,690),seated,pan=(420,-230,1.74)),
 stairs(V(1490,404,180),glow=dict(boat=.3)),
 stairs(V(699,684,315),glow=dict(tractor=.3),pan=(76,43,1.75)),
 S('wk_kitchen:dusk',V(1160,718,875),family,flat=True),
 S('wk_kitchen:dusk',V(1200,830,1440),family,flat=True,pan=(-42,0,1.05)),cues=["great-grandpa's","mom's","that's dad","he's never"])
line(G,'c06_b1',stairs(V(742,802,465),seated,push=1.12))
def rink(f):
    for j in range(2):f.town([(493+124*i+j*52,590+80*j) for i in range(12)],move=['clap','cheer'],k=.39+.045*j,seed=j*3,emo='happy')
    f.put(990,lambda c:T.plough(c,1470,997,798))
    f.on('ROSIE','hero',cape=True,emo='sad',look=(-.9,.3))
line(G,'c06_n6',S('wk_rinkout:night+boots','wide',lambda f:None,live=dict(flakes=1),push=1.18),
 S('wk_rink:night+side',V(1190,741,1460),rink,pan=(120,0,1.1)),
 S('wk_rinkout:night',V(1200,663,1574),lambda f:None,tilt=-250,live=dict(flakes=1)),cues=['to cheer',"and it's"])
# Looked at every one: people inside the framed photos and on the seat rows have no floor of the set under them;
# the camera leaves Ben and Grandma for the photo above them; the small crowd in the stand repeats faces far away.
WAIVE={'FEET_OFF_FLOOR':{'c06_n2_02','c06_n3_01','c06_n5_02','c06_n5_03','c06_n6_02'},
 'HEAD_EDGE':{'c06_b1_01','c06_g3_02','c06_n2_01','c06_n2_03','c06_n5_01'},
 'EDGE_CUT':{'c06_b1_01','c06_n1_01','c06_n2_03'},'EXTRA_TWICE':{'c06_n6_02'}}
