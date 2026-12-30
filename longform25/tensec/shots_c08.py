"""The following morning and the second Saturday."""
from ts_kit import *
import tensec_shots_c05 as show
G=globals()
KITCHEN='ts_home:day+kitchen'
LAKE='ts_lake:day'
HALL='ts_stage:dusk+final'
def morning(f):
    def shoe(c,r):
        x,y=r['hands']['l']
        box(c,x-41,y-24,79,36,'fff7e9',16)
        box(c,x-43,y+4,85,11,'f7dfcf')
    f.on('BEN',(1000,1095),emo='smile',reach={'r':(.25,-.5)})
    f.on('BELL',(1250,1095),d=-1,emo='smile',reach={'l':(-.25,-.49)},after=shoe,arms_front=True)
    f.town([(438,1080),(700,1170),(1656,1055),(1872,1160)],seed=8,emo='smile')
    f.put(1200,lambda c:(T.cap(c,520,1185,.61,.13),T.cap(c,1730,1215,.63,-.2)))
def slow(f):
    f.on('SPANNER',(1482,1095),d=-1,look=(-.8,-.45),after=lambda c,r:T.spanner(c,*r['hands']['r'],.85,.97))
    f.put(1400,lambda c:T.watch(c,723,1440-404*f.u(0,.42),'08:00',2.03,True))
line(G,'c08_n1',S('ts_street:sunrise+run',V(1140,856,2080),morning,transition='in',pan=(92,0,1.04)),
     S('ts_tower:day+clock',V(1020,653,2100),slow,live=dict(hour=8,minute=-2)),cues=['the clock'])
def breakfast(f):
    a=f.s.shot.action[-1]
    b=f.u(.52,.93)
    f.on('BEN',(910,1100),k=1,emo='sad',mouth=.25+.19*sin(f.p*49) if a!='3' else 0,
         look=(.6,.9 if a=='2' else .2),arms_front=True,reach={'r':(.25-.18*b,-.47+.05*b)})
    f.on('ROSIE',(1430,1100),k=1,d=-1,emo='smile' if a=='3' and b>.67 else 'sad',
         look=(-.6,-.27+b),arms_front=True,reach={'l':(-.13-.24*b,-.56)})
    def table(c):
        box(c,576,964,1200,380,'ad6048')
        box(c,546,924,1260,52,'fac482')
        T.jar(c,1270,875,.51)
        if a=='1':
            x=1170+8*sin(38*f.p);y=850-65*(1-f.u(.16,.38))
            oval(c,x-6,y-4,12,6,'ecfffd',1)
            oval(c,x,y,6,9,'352542')
    f.put(1050,lambda c:T.bear(c,1170,1100,1))   # as big as a sofa: he sits behind the table
    f.put(1200,table)
def jam(f,c):
    wood(c)
    u=f.u(.25,.76)
    T.jar(c,936,672,2.85,opened=u)
    for x,y,x0 in [(730,798,-90),(1114,453-299*u,2020)]:
        arm(c,x0,y+155,x,y,'ee7fb0',175)
        palm(c,x,y)
line(G,'c08_n2',S(KITCHEN,V(1164,840,1280),breakfast),S(KITCHEN,V(948,793,644),breakfast),
     S(KITCHEN,V(1390,825,672),breakfast),ins(jam),cues=['and you say',"she's quiet",'then she opens'])
def tow(f):
    phase=f.s.shot.action[-1]
    u=f.u() if phase=='1' else 1
    x=1670-700*u;y=1032+256*(1-u)
    def van(c):
        T.van(c,x,y,.72,-1,roll=700*u/(88*.72),wet=1-.7*u)
        if phase!='3':T.cap(c,x+204,y-389,.63)
        n=10-round(4*u) if phase=='1' else 6 if phase=='2' else 6-round(6*f.u(0,.83))
        c.push_group()
        T.count(c,x-276,y-145,n,.75)
        c.pop_group_to_source();c.paint_with_alpha(1-f.u(.89,1) if phase=='3' else 1)
    f.put(1031,van)
    if phase=='2':                                           # the ropes stay tight to his hands, out of the picture
        H=K.height('BEN',1);f.put(1032,lambda c:[stroke(c,[(398+a*H,1110-b*H),(x-418,y-89)],q,w) for a,b in((.16,.52),(.02,.46)) for q,w in(('773f2e',9),('ffce83',4))])
    if phase=='1':
        def rope(c,r):
            for hand in r['hands'].values():
                stroke(c,[hand,(x-418,y-89)],'773f2e',9)
                stroke(c,[hand,(x-418,y-89)],'ffce83',4)
        f.on('BEN',(398,1110),k=1,lean=-.23*u,emo='focused',arms_front=True,reach={'r':(.29-.13*u,-.52),'l':(.15-.13*u,-.46)},after=rope)
    if phase=='3':
        f.on('BEN',(377,1110),k=1,emo='sad',lean=.28*sin(f.p*pi),look=(.48,.62))
        f.on('BELL',(583,1150),k=1,d=-1,emo='smile')
def bear(f):
    f.on('BELL',(548,1076),k=.9,emo='smile')
    f.put(1030,lambda c:T.van(c,970,1032,.72,-1))
    f.on('BEN',(371,1170),k=1,emo='happy',look=(.64,0))
    f.put(1171,lambda c:P.bear(c,1170,1170,f.t,-1,1,who='IDA',lean=-.16*sin(pi*f.p)))
line(G,'c08_n3',S(LAKE,V(1200,918,2280),tow,pan=(-226,-101,1.16),live=dict(waterline=lambda f:1100+297*f.u())),
     S(LAKE,V(805,902,840),tow),S(LAKE,V(659,890,1360),tow),cues=['it takes','you use'])
line(G,'c08_n4',S(LAKE,V(834,893,1620),bear,push=1.07))
def turnout(f):
    show.guests(f)
    def paper(c):
        seat=SL.seat(HALL,"front")
        c.save();c.translate(seat["x"],seat["y"]);c.scale(1,.56)
        T.ticket(c,0,0,.42,False)
        c.restore()
    f.put(1160,paper)
line(G,'c08_n5',S(HALL,V(1200,796,1370),turnout,pan=(0,-113,.42),live=dict(reserve=show.reserve+('r1c2',),crowd=37)),
     show.ticket(True),show.seat(True),show.reverse(True),cues=["there's a ticket",'this time','rosie does'])
line(G,'c08_n6',show.nine(),show.door(True),cues=['somebody'])
line(G,'c08_n7',POCKETS(out=True))
def hands(f):
    a=.031+.112*sin(pi*f.p*max(2,round(f.s.length*2)))**2
    return dict(emo='happy',arms_front=True,reach={'l':(-a,-.423),'r':(a,-.423)})
def hats(f):
    f.sit('BEN','front',over=hands(f))
    show.guests(f,True,True)
    def air(c):
        for i in range(8):
            if i in (3,4):continue
            x=227+278*i
            u=clamp((f.p-abs(i-3)*.044)*1.12)
            y=664-430*(1-(1-u)**2)
            X=x+(i-3)*76*u
            if i==5:T.cap(c,X,y+29,.84,4*u)
            else:
                T.at(c,X,y,1.4,1,(i-3)*u)
                box(c,-63,-42,126,52,('df7542','734362','f9b749')[i%3],17)
                box(c,-91,-4,182,17,'813e44')
                c.restore()
    f.put(1400,air)
def curtain(f):
    def gust(c):
        stroke(c,[(260,186),(2140,186)],'43273d',27)
        for d in (-1,1):
            c.save();c.translate(1200+d*(770-582*f.u()),194-1810*f.p*f.p)
            c.rotate(d*.55*sin(pi*f.p))
            for i in range(6):
                box(c,-257+80*i,-20,130,1000+60*sin(10*f.p+i),'9c1839',42)
                box(c,-226+80*i,-20,62,985+60*sin(10*f.p+i),'e63d4d',31,0)
            c.restore()
    f.put(1410,gust)
line(G,'c08_n8',CLAP(shake=.38),S(HALL,V(1020,708,1910),hats,pan=(275,-120,1),shake=.08,live=dict(reserve=show.reserve+('r1c2',),crowd=37,applause=1)),
     S('ts_street:dusk+down',V(1200,832,1900),curtain,tilt=-462),cues=['hats','the curtain'])
def spent(f,c):
    blur(c,'8f3938','f7a054')
    box(c,190,120,1540,1050,'88344d',180)
    box(c,240,170,1440,1000,'c45150',166)
    c.push_group();T.count(c,960,470,0,2);c.pop_group_to_source();c.paint_with_alpha(1-f.u(.14,.6))
    for d in (-1,1):
        x=960+d*(118+284*sin(7*pi*f.p)**2)
        arm(c,960+d*1150,1090,x,729,'2879dc',219)
        palm(c,x,729,6.6)
line(G,'c08_n9',ins(spent),show.seat(True,True),cues=["and you're still"])
line(G,'c08_r1',show.reverse(True,live=dict(curtain=1)))
line(G,'c08_b1',show.seat(True,True,dlg=False))
def last(f):
    f.sit('BEN','front',over=dict(hands(f),face_yaw=.43,lean=.17,look=(.65,.1)))
    f.sit('ROSIE','r0c4',d=-1,over=dict(emo='happy',face_yaw=-.5,lean=-.23,bow=True,look=(-.65,-.2)))
line(G,'c08_n10',WATCH(lambda f:'10.00' if f.p<.5 else '11.00'),S(HALL,V(1200,886,790),last,pan=(0,0,.73),live=dict(reserve=('front','r0c4'),crowd=0)),cues=['and what'])
# looked at: the short reply stands above Ben's head for 2 s, in front of one grown-up in a back row
WAIVE={'BUBBLE_OVER_HEAD':{'c08_b1_01'}}
