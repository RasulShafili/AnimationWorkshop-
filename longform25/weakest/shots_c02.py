"""Pink morning. The truth, a door in the hall, half a cat and one very exact note."""
from we_kit import *
from la_hands import grasp,ball
G=globals()
HOME='we_home:sunrise'
FALLEN='we_home:sunrise'
HALL='we_home:day+hall'
SQUARE='we_square:day'
BENX=1190
def low(d=1):return {'l':(-.14,-.36),'r':(.14,-.36)}
def neighbours(f,emo='happy',row=1,cheer=False,gap=None):
    """The town on Ben's mat, seen from behind, nearer people lower."""
    spots=[(120,1190),(420,1205),(705,1190),(1640,1190),(1950,1205),(2260,1190)]
    if row>1:spots+=[(110,1285),(300,1312),(570,1314),(860,1312),(1500,1314),(1790,1310),(2070,1314),(2300,1285)]
    f.town(spots,seed=2,view='back',emo=emo,move=['cheer','clap','cheer'] if cheer else ['idle','talk','idle'])

# ---- the truth
def outside(f):
    neighbours(f,row=2)
    f.on('BEN',(BENX,1000),emo='surprise' if f.p<.6 else 'sad',look=(.6*sin(5*f.p),.35),reach=low())
def breath(f):
    neighbours(f)
    u=f.u(.1,.55)
    f.on('BEN',(BENX,1000),emo='focused',look=(.1,.1),mouth=.0,shrug=-.05*sin(pi*u),root_y=-.012*sin(pi*u),lean=0,reach={'l':(-.17,-.36-.03*u),'r':(.17,-.36-.03*u)})
def photo(c,x,y,h):
    """The phone with the picture of the crane, facing us."""
    box(c,x-.42*h,y-.62*h,.84*h,1.02*h,'2d3048',.08*h,max(3,.03*h))
    box(c,x-.35*h,y-.54*h,.70*h,.86*h,'8ed4ee',.03*h,1)
    c.save();c.rectangle(x-.35*h,y-.54*h,.70*h,.86*h);c.clip();c.translate(x,y);c.scale(h/400,h/400)
    oval(c,-70,150,190,90,'f08a2a',0);rect(c,-150,112,300,60,'e0a477')
    stroke(c,[(60,40),(-78,-128)],'2f2b45',34);stroke(c,[(60,40),(-78,-128)],'ffc23e',24)
    stroke(c,[(-78,-128),(-78,-60)],'2f2b45',5);box(c,-126,-60,96,46,'e8622c',8,4)
    box(c,20,20,92,66,'ffc23e',10,4);box(c,34,30,38,34,'8edbe8',5,3)
    box(c,0,84,130,22,'ffc23e',5,4)
    for i in (20,64,108):oval(c,i,112,15,15,'2f2b45',0)
    c.restore()
def show(f,u=1):
    def after(c,r):
        x,y=r['hands']['r'][:2];photo(c,x+4,y-30,100);grasp(c,'BEN',r,'r')
    f.on('BEN',(BENX,1000),emo='sad',look=(.3,.15),face_yaw=.2,reach={'l':(-.14,-.36),'r':(.22+.03*u,-.38-.22*u)},arms_front=True,after=after)
def truth(f):
    neighbours(f);show(f,f.u(.05,.5))
def says(f):neighbours(f);show(f)
line(G,'c02_n1',S(HOME,V(1200,800,2350),outside,pan=(-10,60,1.35),transition='in'),
     S(HOME,V(BENX,820,760),breath,push=1.10),
     S(HOME,V(BENX+20,830,1080),truth,push=1.08),cues=['so you do','you tell'])
line(G,'c02_b1',S(HOME,V(BENX+90,790,900),says,push=1.32))

# ---- modest
def mayor(f):
    f.town([(700,1010),(1475,1015),(1700,1060),(470,1070)],seed=6,move=['cheer','clap'],emo='happy',d=lambda i:1 if i in (0,3) else -1)
    b=abs(sin(f.t*7))*.02
    f.on('MAYOR',(1010,1120),k=1.04,emo='happy',root_y=-b,arms_front=True,
         reach={'l':(-.33,-.47-.10*f.u(.1,.4)),'r':(.33,-.47-.10*f.u(.1,.4))})
line(G,'c02_y1',S(HOME,V(1130,760,1000),mayor,push=1.12))
def bunch(c,x,y,s,i):
    """a bunch of flowers in paper"""
    c.save();c.translate(x,y);c.rotate((-.5,.32,-.12,.55,-.3,.1)[i%6]);c.scale(s,s)
    poly(c,[(-46,-6),(46,-6),(12,112),(-12,112)],('fff1d6','ffd9e4','d8f0ef')[i%3],4)
    for j in range(9):
        a=j*2.4;r=17*sqrt_(j)
        X,Y=r*cos(a),-34+.8*r*sin(a)
        for m in range(5):oval(c,X+13*cos(m*1.257),Y+13*sin(m*1.257),11,11,('f0506e','ffb52e','ffffff','b06ad6')[(i+j)%4],1)
        oval(c,X,Y,8,8,'ffdf6b',0)
    c.restore()
def sqrt_(q):return q**.5
PILE=[(-120,-105),(118,-110),(0,-150),(-64,-215),(66,-222),(-6,-290),(-128,-300),(122,-306),(0,-372)]
def loved(f):
    neighbours(f,cheer=True)
    x,y=BENX,1000
    f.on('BEN',(x,y),emo='surprise',look=(0,.2),reach={'l':(-.15,-.50),'r':(.15,-.50)},arms_front=True)
    def pile(c):
        for i,(dx,dy) in enumerate(PILE):
            u=f.u(.03+.085*i,.20+.085*i)
            if u<=0:continue
            sx=(-1 if i%2 else 1)*760
            bunch(c,x+dx+(1-u)*sx,y+dy-430*(1-u)*u*2+(1-u)*220,1.15,i)
    f.put(1001,pile)
line(G,'c02_n2',S(HOME,V(BENX,800,1180),loved,push=1.14))

# ---- the door
def back(f):
    neighbours(f,cheer=True)
    f.walk('BEN',1010,1236,968,emo='sad',look=(.7,.2),d=1)
def held(f):return ramp(f.word('door',0),.05,.85) if False else f.u(.30,.92)
def hall_panel(c,fall):
    import cairo
    from math import cos,pi
    from la_core import poly,label,rect,box
    from we_things import ink,cream,gold,door
    c.save()
    c.translate(1478,950)
    c.rectangle(-129,-544,258,550)
    c.clip()
    rect(c,-125,-540,250,540,'79464a')
    rect(c,-125,-540,250,243,'995b52')
    rect(c,-125,-312,250,13,'f6be87')
    for i in range(8):
        y=-299+299*(i/8)**1.6
        h=299*((i+1)/8)**1.6-299*(i/8)**1.6
        rect(c,-125,y,250,h-3,('bf7953','d69260')[i%2])
        rect(c,(-68,31,-24,76)[i%4],y,3,h,'814734')
    a=pi*.5*fall**2
    depth=sin(a)
    height=cos(a)+.34*depth
    def project(x,y):
        scale=1/(1+.69*depth*y/540)
        return x*scale,-height*y*scale
    def panel(x,y,w,h,color,stroke):
        poly(c,[project(X,Y) for X,Y in ((x,y),(x+w,y),(x+w,y+h),(x,y+h))],color,stroke)
    if a<.001:
        door(c,0,0,home=True)
    else:
        poly(c,[(-125,3),(128,3),(88,-124*depth),(-81,-124*depth)],'361d28',0,.52,False)
        rect(c,-125,-2,250,8*depth,'562933')
        panel(-125,0,250,540,'ad5232',6)
        panel(-103,241,206,270,'77c7c7',4)
        poly(c,[project(*p) for p in ((-98,503),(-8,503),(-98,331))],cream,0,.49,False)
        panel(-103,30,206,166,'883826',4)
        panel(-108,392,216,95,cream,4)
        c.save()
        c.translate(*project(0,416))
        k=project(1,440)[0]
        c.scale(k,height*k*k)
        label(c,'PULL',0,0,67,ink)
        c.restore()
        panel(-104,177,28,130,ink,3)
        panel(-98,186,16,116,gold,1)
    c.restore()
    for y in (478,833):box(c,1599,y,14,58,'ffbd48',4,2)

def collapse(f):return f.u(.04,.38)**1.6
def down(f):
    f.put(942,lambda c:hall_panel(c,collapse(f)))
    def dust(c):
        u=f.u(.38,.78)
        if u>0:
            for i in range(12):oval(c,1240+45*i,1150-60*u*(1+i%3*.5),60*u+20,34*u+10,'ffe9d2',0,.5*(1-u))
    f.put(1200,dust)
line(G,'c02_n3',S(HOME,V(1190,770,1420),back,pan=(120,0,1.08)),
     S(HOME,V(1478,560,470),lambda f:None,push=1.18),
     DOOR(home=True,push=1.10),
     DOOR(home=True,fall=collapse,live=dict(door=False),shake=.38,paint=down),cues=['the door says','you push','and the whole'])

# ---- Omar
def scream(f):
    j=.012*sin(f.t*46)
    for w,x,d,n in [(P.TOWN[3],1020,1,'A'),(P.TOWN[8],1380,-1,'B')]:
        f.on(w,(x,1120),d=d,name=n,k=1.04,emo='scared',mouth=0,look=(.8*d,0),lean=.13*d+j,face_yaw=.55*d,after=wide,
             reach={'l':(-.26,-.86+j),'r':(.26,-.86-j)})
def wide(c,r):
    x,y,R=r['head'][:3];s=1 if r['pose'].get('look',(1,0))[0]>0 else -1
    X,Y=x+s*.36*R,y+.52*R
    oval(c,X,Y,.20*R,.30*R,'5b1f2b',4);oval(c,X,Y+.15*R,.12*R,.09*R,'d9606e',0)
def helper(f):
    def omar(c):f.s.rigs['OMAR']=T.omar(c,1820,1010,f.t,-1,.96,emo='shock' if f.p<.5 else 'sad',look=(-.7,.35) if f.p<.5 else (0,.8),lean=-.12)
    f.put(1010,omar)
    def screw(c):
        u=f.u(.05,.95);x=1700-330*u
        c.save();c.translate(x,1075);c.rotate(-u*330/11);oval(c,0,0,11,11,'c9ced3',3);stroke(c,[(-7,0),(7,0)],'4a4a58',3);c.restore()
    f.put(1076,screw)
line(G,'c02_n4',S(HOME,V(1200,780,900),scream,shake=.12,live=dict(fall=1)),
     REVEAL('omar'),
     S(HOME,V(1800,725,620),helper,push=1.10,live=dict(fall=1)),cues=['nobody','he was'])
def over(f):
    def omar(c):f.s.rigs['OMAR']=T.omar(c,1800,1010,f.t,-1,.96,**{**f.face('OMAR','OMAR'),**dict(emo='focused',lean=-.14,look=(-.8,.1),face_yaw=-.55)})
    f.put(1010,omar)
    f.walk('BEN',1150,1440,1040,speed=.8,emo='surprise',look=(.8,.1))
line(G,'c02_o1',S(HOME,V(1560,760,1220),over,live=dict(fall=1)))

# ---- what he can lift
def bag(f):
    u=f.u(.30,.62)
    def draw(c):
        f.s.rigs['BEN']=T.schoolbag(c,1050,1110,f.t,1,1.05,lean=.10+.02*sin(20*f.t),emo='focused',face_yaw=.3,
            reach=T.arms(1,(.25,-.30-.19*u+.006*sin(31*f.t)),(-.14,-.347)))
        x,y,r=f.s.rigs['BEN']['head'][:3]
        for i in range(3):
            q=(f.t*1.2+i*.33)%1;oval(c,x-(.95+.5*q)*r,y-.5*r+.9*r*q*q,.07*r,.10*r,'a5e6fb',2,(1-q)*u)
    f.put(1110,draw)
def cat(f):
    f.put(1110,lambda c:f.s.rigs.__setitem__('BEN',T.half_cat(c,1010,1110,f.t,1,1.05,lift=f.u(.08,.55))))
MARK=[(210,'DRUM'),(390,'TRUMPET1'),(560,'TRUMPET2'),(910,'TUBA')]
def beat(f):
    """clock of the song: hits on the word 'note' when it is spoken, else twice a second"""
    b=BEATS.get('c02_n6',())
    return (f.T-(b[0] if b else 0))/1.12
def group(f,solo=False):
    y=852;k=f.k(y);q=beat(f)%1
    for x,w in MARK:
        def m(c,x=x,w=w):f.s.rigs[w]=T.band(c,w,x,y,f.t,1,k,beat=q,**(dict(reach=T.arms(1,(.235,-.525-.03*sin(2*pi*q)),(-.10,-.515+.03*sin(2*pi*q)))) if w=='DRUM' else {}))
        f.put(y-2,m)
    def lead(c):f.s.rigs['TEACHER']=T.band(c,'TEACHER',1140,y+145,f.t,-1,f.k(y+145),beat=q)
    f.put(y+145,lead)
    def ben(c):f.s.rigs['BEN']=T.ting(c,735,y,f.t,1,k,beat=q,**({'emo':'smile'}))
    f.put(y,ben)
def choice(f,c):
    blur(c,'7a4a5c','ffb871')
    rect(c,0,850,1920,300,'a9603f');rect(c,0,850,1920,16,'7a3c2c')
    T.tuba(c,330,500,2.5,1);T.drum(c,960,610,2.5)
    u=f.u(.45,.92)
    x,y=1520,430-190*u
    T.triangle(c,x,y,2.6)
    arm(c,2010,y-240,x+8,y-6,'2776da',120);ball(c,x,y,62,'BEN',6)
line(G,'c02_n5',S(HALL,V(1120,800,1060),bag,push=1.08),
     S(HALL,V(1120,860,1080),cat,pan=(20,0,1.05)),
     S(SQUARE,V(640,700,1180),group,pan=(60,0,1.05)),
     ins(choice,pan=(90,0,1.05)),cues=['half','in the school','they let'])

# ---- exactly on time
def solo(f):group(f)
line(G,'c02_n6',S(SQUARE,V(735,700,560),solo,push=1.08),TING(),
     S(SQUARE,V(690,740,1120),group,pan=(-40,0,1.10)),cues=["it's only",'but'])

# ---- one week
def rosie(f):
    u=f.u(.12,.40)
    f.on('ROSIE',(960,1110),emo='focused',mouth=.25+.25*sin(f.t*15),look=(.8,-.15),face_yaw=.5,arms_front=True,lean=.06*u,
         reach={'l':(-.13+.02*u,-.36-.22*u),'r':(.17,-.36-.30*u)})
    f.on('BEN',(1330,1110),d=-1,emo='sad',mouth=0,look=(-.7,.25),reach=low())
def pizza(f,c):
    wood(c,'b5673f','e9b071')
    u=f.u(.10,.42)
    box(c,330,250,1260,790,'d69a5c',26,8)
    box(c,372,292,1176,706,'f0c48c',18,4)
    if u>.02:
        oval(c,960,648,470,318,'c8743a',7);oval(c,960,640,424,280,'ffcf57',4)
        for i in range(9):
            a=i*.7;oval(c,960+265*cos(a)*(1 if i%2 else .55),640+172*sin(a)*(1 if i%2 else .55),52,38,'d8452f',4)
        for i in range(8):stroke(c,[(960,640),(960+424*cos(i*pi/4+.2),640+280*sin(i*pi/4+.2))],'c9812f',4,.6)
    h=790*(1-u)-190*u
    c.save()
    if h>=0:
        c.rectangle(0,0,1920,1080);c.clip();box(c,330,250,1260,max(30,h),'e3aa6b',26,8)
        if h>330:label(c,'FREE',960,250+h/2+60,170,'c0392b')
    else:
        box(c,330,250+h,1260,-h,'e3aa6b',26,8);label(c,'FREE',960,250+h/2+44,120,'c0392b')
    c.restore()
    for i in range(3):
        q=(f.t*.5+i*.33)%1
        if u>.7:stroke(c,[(760+200*i+16*sin(6*q+j*1.3),560-90*j-120*q) for j in range(4)],'fff6e4',15,.5*sin(pi*q))
    for d in (-1,1):arm(c,960+d*1080,900,960+d*690,770,'d9503f',150);palm(c,960+d*655,760,6.0,skin='b9794e')
def deal(f):
    u=f.u(.05,.35)
    def slice_(c,r):
        x,y=r['hands']['l'][:2]
        c.save();c.translate(x-10,y-14);c.rotate(-.35)
        poly(c,[(-54,-26),(48,-50),(18,58)],'c8743a',4);poly(c,[(-40,-20),(38,-38),(16,46)],'ffcf57',2)
        for a,b in ((-8,-14),(16,-8),(10,20)):oval(c,a,b,9,8,'d8452f',1)
        c.restore();grasp(c,'BEN',r,'l')
    f.on('ROSIE',(985,1110),emo='sad' if f.p<.7 else 'neutral',mouth=0,look=(.8,-.1+.35*sin(pi*f.u(.55,.95))),face_yaw=.5,arms_front=True,reach={'l':(-.05,-.47),'r':(.10,-.44)})
    f.on('BEN',(1300,1110),d=-1,emo='smile',mouth=.10+.16*abs(sin(f.t*9)),look=(-.8,-.05),face_yaw=-.45,lean=-.07*u,arms_front=True,
         reach={'l':(-.20,-.42-.08*u),'r':(.10+.06*sin(f.t*4),-.52)},after=slice_)
line(G,'c02_n7',S(HOME,V(1130,790,960),rosie,push=1.06,live=dict(fall=1)),ins(pizza,push=1.08),
     S(HOME,V(1150,730,760),deal,push=1.12,transition='out',live=dict(fall=1)),cues=['but then','so you'])
# Looked at both: the reveal swings from Ben to Omar, so Omar's head comes in from the edge;
# the mayor stands frontal and opens both arms to the town, one of them must point the other way.
WAIVE={'HEAD_EDGE':{'c02_n4_02'},'ARM_DIR':{'c02_y1_01'}}
# After the full check, looked at in large pictures: heads touch the edge for 1-3 frames of a whip, a run or a shake; short bubble tails;
# everybody pulls or falls together, so arms and places change at the cut; 14 frames of one far helper twice in a moving crowd.
for _r,_s in {'TAIL_BEHIND': ['c02_o1_01']}.items():WAIVE[_r]=set(WAIVE.get(_r,()))|set(_s)
