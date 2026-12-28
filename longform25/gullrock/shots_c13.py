"""Open doors, and the breakfast window."""
from math import sin,cos,pi
import gr_kit as q
from gr_kit import Frame,T,C,K,M,S,ramp,box,line,oval,poly
from la_core import label
import gr_town as town
CUTS=[]
N=0
def sequence(lid,cues,*views):
    global N
    beats=[]
    for stage,view in views:
        N+=1
        name='c13_'+str(N)
        globals()[name]=lambda s,i=N:play_row(s,i)
        if view in q.VIEWS:b=q.reprise(stage,name,view)
        else:b=q.cut(stage,name,view,dlg=lid[0]!='n')
        beats.append(b)
    assert len(cues)==len(views)-1
    CUTS.append(('c13_'+lid,beats,[(w,(j+1)/len(views)) for j,w in enumerate(cues)]))
F='gr_sea+gold'
R='gr_rock:day+landing'
D='gr_elsie+evening'
B='gr_tram+repaired'
L='gr_station+light'
H='gr_home:day+open'
G='gr_home:day+garden'
wide=(1200,675,.81)
sequence('n1',['the judge','but'],('gr_sea+sun',wide),('gr_sea+sun',(1270,733,1.53)),(R,(1300,800,1.05)))
sequence('e1',[],(R,(1435,597,2.52)))
sequence('a1',[],(R,(1435,597,2.52)))
sequence('n2',['he stops','and then','there are'],(D,'DOOR'),(D,(1380,682,2.65)),(D,(1522,673,2.21)),('gr_elsie+both','CUPS'))
sequence('n4',['he looked',"he's been",'they mostly'],(B,(1180,850,1.67)),('gr_tram+aisle',(940,642,1.55)),(B,(1210,755,1.19)),(B,wide))
sequence('n5',['tina','boris','finch'],('gr_station',wide),('gr_station+helm',(1200,739,1.32)),('gr_station+radio',(1190,731,1.7)),('gr_station+lost',wide))
sequence('n7',['she counts','she counts','and if','she goes'],(L,wide),(L,(1660,684,1.26)),('gr_station:dusk+light',wide),('gr_station:dusk+light',(922,733,2.89)),(F,wide))
sequence('n8',["it's","you don't",'so you'],('gr_hill+road',wide),(H,(1210,442,1.42)),(G,(697,713,1.25)),(H,(992,475,1.73)))
sequence('n9',["rosie's","she doesn't"],(H,(911,861,2.05)),(H,'TOAST'),(H,(1200,650,1.12)))
sequence('r1',[],(H,(1490,779,2.26)))
sequence('n10',['who'],(H,wide),(H,(989,794,1.04)))
PAN={'c13_17':(0,-120),'c13_19':(180,0)}
def move(camera,shot,u):
    if shot.action=="c13_24":return dict(camera,cx=1230,z=1.34+.022*u)
    if shot.action=="c13_8":return dict(camera,cx=1640-167*ramp(u/shot.duration,.28,.91))
    # Keep the centre clear for both speech tails throughout the reverse.
    if shot.action in ('c13_4','c13_5'):
        return dict(camera,cx=1435,cy=625,z=shot.camera[2]*(1+.021*u))
    if shot.action=="c13_32":return dict(camera,cx=989,z=1.04+.069*ramp(u/shot.duration,0,.82))
    return camera
def crown(c,x,y,k):
    T.place(c,x,y,k)
    poly(c,[(-18,0),(-22,-23),(-8,-12),(0,-28),(9,-12),(22,-23),(18,0)],'ffca58',3)
    oval(c,0,-9,3,3,'bd6945',1)
    c.restore()

def relief(c,x,y,t,k):
    M.draw(c,'sit','MOM',x,y+110*k,t,1,k,seat=(x,y))
    T.place(c,x+77*k,y-32*k,k)
    for j,col in enumerate(('94719a','e7c47a','7bad86')):
        box(c,-150,-22-32*j,196,39,col,14,4)
        line(c,[(-135,-10-32*j),(29,-10-32*j)],'ffefcd',5)
    box(c,49,-79,103,85,'8c9893',12,5)
    oval(c,100,-76,52,12,'f5a642',5)
    for j in range(2):
        line(c,[(85+j*32+7*sin(t*4+n*.49),-91-n*6) for n in range(10)],'fff8e1',6,.77)
    c.restore()

def brace_glass(c,u,t):
    c.save()
    c.rectangle(842,359,716,335);c.clip()
    shift=131*(1-ramp(u,.02,.38))+4*sin(39*u)*(1-ramp(u,.45,.8))
    pose=C.pose('BEN',t,1,'worried')
    pose.update(face_yaw=0,motion_yaw=0,arms_front=True,no_shadow=True,
                reach={'l':(-.245,-.66),'r':(.245,-.66)},
                ankles={'l':(-.2,-.04),'r':(.2,-.04)},look=(0,.2))
    r=K.draw(c,'BEN',1190,677+shift,pose,t,.72)
    for d,(x,y) in zip((-1,1),r['hands'].values()):
        oval(c,x,y,15,18,T.BEN,2)
        for j in range(4):
            a=d*(j-1.5)*6
            T.finger(c,[(x+a,y-7),(x+a*1.45,y-27+(j-1)**2)],6)
        T.finger(c,[(x-d*10,y),(x-d*21,y-8)],8)
    line(c,[(905,686),(1105,362)],'fffcef',28,.19)
    c.restore()
def piano(c,x,y,k):
    T.place(c,x,y,k)
    for a in (-170,170):oval(c,a,-14,13,13,'483233',4)
    box(c,-202,-321,404,292,'85462e',9,6)
    box(c,-184,-298,368,118,'ac6344',6,5)
    box(c,-208,-168,416,56,'f9e6c9',4,5)
    for a in range(30):
        b=-196+a*13
        line(c,[(b,-163),(b,-113)],'31292a',2)
        if a%7 not in (2,6):box(c,b-4,-163,8,31,'372c2a')
    c.restore()

def sash(f,u):
    def draw(c):
        c.save();c.rectangle(645,189,665,445);c.clip()
        pose=f.pose('BEN',1,'soft smile')
        h=K.height('BEN',1.06)
        lift=ramp(u,0,.58)
        climb=ramp(u,.52,1)
        floor=862-144*climb
        grip=591-160*lift+183*climb
        reach=.21+.044*climb
        pose.update(face_yaw=.05,motion_yaw=0,reach={a:(d*reach,(grip-floor)/h) for a,d in zip('lr',(-1,1))},
                    ankles={'l':(-.11,-.04-.184*climb),'r':(.075,-.04)},
                    knees={'r':(.075+.089*climb,-.2),'l':(-.086-.07*climb,-.21-.151*climb)},arms_front=True,no_shadow=True)
        r=K.draw(c,'BEN',975,floor,pose,f.t,1.06)
        f.s.rigs['BEN']=r
        T.prop(c,'jam',930,floor-191,1.27)
        box(c,902,floor-187,56,21,'2879dc',7,3)
        c.restore()
        box(c,622,636,717,25,'ebba79',5,4)
        for x in (817,1081):
            box(c,x,613,61,25,'cf8f53',5,3)
        rail=grip-48-412*ramp(u,.50,.85)
        box(c,634,rail,688,38,'aa6236',5,5)
        line(c,[(646,rail+9),(1312,rail+9)],'ffc672',6)
        for d,side in zip((-1,1),'lr'):
            x,y=r['hands'][side]
            T.finger(c,[(x-d*6,y),(x-d*12,y-14),(x-d*10,y-22)],13)
            for j in range(3):
                a=x+d*(j*7-3)
                T.finger(c,[(a,y),(a+d*2,y-11)],8)
        line(c,[(985,682),(985,592),(1060,592),(1060,627)],town.ink,22)
        line(c,[(985,682),(985,592),(1060,592),(1060,627)],town.cream,14)
    f.put(935,draw)
def breakfast(f,i):
    f.opts.update(jam=False,toast=None,sun=1,lamp=1,minutes=410)
    def doorway(c):
        box(c,68,306,383,651,town.oak,6,6)
        c.save();c.rectangle(88,326,343,626);c.clip()
        town.sky(c,88,326,343,540,'day',False)
        town.house_row(c,753,town.Random(24),x0=10,x1=490)
        box(c,88,748,345,215,'87aa6b')
        poly(c,[(180,748),(231,748),(448,953),(121,953)],'e0b38b',2)
        poly(c,[(88,326),(145,374),(145,897),(88,952)],town.pine,5)
        oval(c,132,661,9,9,'efbe65',2)
        c.restore()
    f.put(920,doorway)
    f.put(922,lambda c:town.halo(c,1110,740,979,623,'ffee8a',.38))
    f.put(921,lambda c:town.chairs(c,(1200,1090)))
    f.seat('MOM','ben','table',d=1,emo='soft smile',
           over=dict(reach={'r':(.21,-.51+.023*sin(f.t*2)),'l':(.15,-.34)}))
    def coffee(c):
        x,y=f.s.rigs['MOM']['hands']['r']
        c.save();c.translate(x,y);c.scale(-1,1);T.cup(c,-22,0,1.65);c.restore()
        for j in (-1,1):
            line(c,[(x+24+9*j+5*sin(f.t*4+n*.54),y-26-n*6) for n in range(12)],'fffef4',4,.85)
        oval(c,1200,955,105,18,town.cream,3)
        oval(c,1200,955,77,11,'e4be88',2)
    f.put(1165,coffee)
    def fingers(c):
        for who in ('MOM','ROSIE'):
            for side,(x,y) in f.s.rigs[who]['hands'].items():
                if side=='r' and who=='MOM':
                    for j in range(3):
                        T.finger(c,[(x-6,y-7+6*j),(x+6,y-8+6*j)],6,K.CAST[who]['skin'])
    f.put(1166,fingers)
    if i>=29:
        def bread(c):
            x=1460 if i<31 else 1200
            T.place(c,x,949)
            c.scale(1,.32)
            T.toast(c,0,0,1.31)
            c.restore()
        f.put(1163,bread)
    f.seat('ROSIE','rosie','table',d=1 if i<31 else -1,emo='soft smile' if i<31 else 'laugh',
           over=dict(reach={'l':(.17,-.34),'r':(.24,-.36)} if i<31 else {'l':(-.22,-.35),'r':(-.16,-.34)}))
    if i in (29,30):
        def knife(c):
            x,y=f.s.rigs['ROSIE']['hands']['r']
            line(c,[(x,y),(1470+29*sin(f.t*4),941)],'493835',14)
            line(c,[(x-29,y+6),(1470+29*sin(f.t*4),941)],'f4e3c3',9)
            T.finger(c,[(x-8,y-6),(x+7,y+3)],11,K.CAST['ROSIE']['skin'])
        f.put(1167,knife)
    if i<31:sash(f,1)
    else:
        f.actor('BEN',1120,lambda c:M.draw(c,'table','BEN',t=f.t,**dict(town.A.on_seat(town.SL,f.s.stage,'ben','BEN'),seat=(1165,996)),
            over=dict(C.wardrobe('BEN',None,'dry'),**dict(C.face('smile',f.t),face_yaw=.12,mouth=0),
                      reach={'l':(.13,-.34),'r':(.22,-.34)})))
def play_row(s,i):
    with Frame(s) as f:
        t,p=f.t,f.p
        def on(a,x,d=1,e='soft smile',y=1080,**kw):
            f.on(a,at=(x,y),d=d,emo=e,over=kw)
        def craft(x,y,k,crew,d=1):
            f.put(y,lambda c:S.boat(c,s.t,'row',x,y,dict(height=16,phase=0,wind=1),scale=k,crew=crew,d=d,stroke=0))
        if i in (1,2):
            def judge(c,x,y,t,k):
                r=M.draw(c,'sit','JUDGE',x,y+110*k,t,1,k,seat=(x,y),over=C.wardrobe('JUDGE',None,'wet'))
                a,b=r['hands']['r']
                T.place(c,a,b-23*k,k)
                for n in range(12):
                    box(c,-58+3*sin(n),-37-n*5,150,86,'fff2cb' if n==11 else 'd3daca',5,2)
                for j,a in enumerate((-60,-35,68,91)):
                    v=(t*1.35+j*.37)%1
                    y=-4+76*v*v
                    line(c,[(a,-7),(a,3+15*v)],'6cbcd2',6,.93)
                    oval(c,a,y,5,7+4*v,'8fe5f1',1)
                    oval(c,a-1,y-3,2,3,'ffffff',0)
                for j in range(3):
                    T.finger(c,[(-61,38-j*7),(-45,33-j*7)],8,'daa078')
                for j in range(3):oval(c,-42+j*52,-81+j%2*9,8,5,'a7d7da',1)
                label(c,'PARDON',16,-46,26,'623b31')
                c.restore()
            def wave(j):
                def draw(c,x,y,t,k):
                    M.draw(c,'sit',f'X{129+j}:adult:'+('f' if j%3 else 'm'),t=t,d=1,scale=k,seat=(x,y),
                           over=dict(reach={'r':(.23+.07*sin(6*t+j),-.81)},emo='laugh',_outfit=dict(top=('e04f59','db4383','f8e788','44ab64','603032','e38677','b7ed68','78214e','658438','c44321','e769a1','d2a94c')[j%12])))
                return draw
            progress=p if i==1 else 1+p
            for j in range(10):
                x=88+j*237+progress*81
                craft(x,568+28*(j%3),.24+.025*(j%3),[wave(2*j),None])
            craft(338+178*progress,812,.81,[relief,wave(24)])
            craft(1150+80*progress,705,.47,[wave(25),wave(26)])
            craft(1780+130*progress,791,.77,['BAKER','TRAM2'])
            craft(1110+85*progress,998,1.12,[judge,'ELSIE'])
        elif i in (3,4,5):
            if i==3:
                on('JUDGE',836,y=1140)
                f.walk('ELSIE',(900,1100),(1270,1100))
            else:on('ELSIE',1270,1,'holding' if i==4 else 'soft smile',1100,look=(.8,-.23),reach={"r":(.34,-.63-.044*sin(t*4))},lean=.13)
            on('ARTHUR',1600,-1,'soft smile',1100,look=(-.8,.3),lean=-.08)
            if i!=3:
                def tuck(c):
                    x,y=s.rigs['ELSIE']['hands']['r']
                    for j in range(3):
                        T.finger(c,[(x,y+j*6-7),(x+18,y+j*6-14)],9,'ffd3b4')
                    T.finger(c,[(x-4,y),(x+2,y-16)],10,'ffd3b4')
                f.put(1170,tuck)
        elif i in (6,7):q.DOOR(f,None if i==6 else .95)
        elif i==8:
            u=ramp(p,.28,.91)
            f.opts.update(open=u)
            def latch(c):
                edge=1842-378*u
                c.save();c.rectangle(edge,371,1842-edge,579);c.clip()
                town.grad(c,1464,371,378,579,'ffc460','fff1b5')
                for a in range(1470,1843,43):line(c,[(a,371),(a,950)],'df9546',3,.52)
                box(c,1492,704,361,226,'b15b37',4,4)
                box(c,1475,696,390,25,'e09c5f',5,4)
                T.lamp(c,1648,645,1.45,t=t)
                for a in (1540,1752):T.cup(c,a,668,1.65)
                c.restore()
                town.halo(c,1485,655,380,375,'ffb637',.56*u)
                a=1797-333*u
                T.place(c,a,652,1.26,-.62*ramp(p,0,.27))
                c.scale(-1,1)
                oval(c,9,7,23,21,'f5cbaa',2)
                oval(c,0,0,19,19,'edb844',2)
                oval(c,-6,-8,7,4,'fff6b8',0)
                T.grip(c,'f5cbaa',-13,0)
                T.finger(c,[(21,2),(14,-17),(-2,-20)],11,'f5cbaa')
                c.restore()
            def turn(c):
                pose=f.pose('ARTHUR',1,'soft smile')
                if 0<u<1:
                    # Play the step backwards at the speed of the opening leaf.
                    speed=M.walk(1,1,'ARTHUR')['travel']*K.height('ARTHUR',1.16)
                    pose.update(M.walk(-305*u/speed,1,'ARTHUR'))
                    pose.update(C.face('soft smile',t))
                x=1586-305*u
                pose.update(face_yaw=.76,reach={'l':(-.095,-.34),'r':((1797-333*u-x)/457,-.74)},arms_front=True)
                r=K.draw(c,'ARTHUR',x,1012,pose,t,1.16)
                T.scarf_wear(c,r)
                T.suitcase(c,*r['hands']['l'],s=1.6)
                return r
            f.actor('ARTHUR',1012,turn)
            f.put(1030,lambda c:town.halo(c,1425,648,198,231,'ffe68c',.48*u))
            f.put(1040,latch)
        elif i==9:q.CUPS(f)
        elif i==10:
            on('ROSIE',1040,look=(.7,.51))
            on('BOY',1310,-1,look=(-.84,-.7),reach={'r':(.32,-.72)})
        elif i==11:
            f.seat('BOY','witness',d=1,emo='worried',over=dict(look=(.9,-.7)))
            f.put(800,lambda c:brace_glass(c,p,t))
        elif i==12:
            on('BOY',1110,reach={'r':(.31,-.76)},look=(.8,-.7))
            on('BEN',1350,-1,reach={'l':(-.28,-.45)},look=(-.8,.55))
            on('ROSIE',824)
            on('BAKER',1620,-1)
        elif i==13:
            for j in range(3):
                x=432+j*475
                on(('TRAM3','TRAM2','ROSIE')[j],x-143,y=1010)
                f.put(1100,lambda c,x=x:piano(c,x,1100,.93))
            on('BEN',1780,-1,'worried');on('BOY',1560);on('BAKER',2010,-1)
        elif i==14:f.opts.update(boats=3)
        elif i==15:
            f.opts.update(wheel=.22*sin(t*2))
            on('TINA',1200,y=1150,reach={'l':(-.24,-.46),'r':(.24,-.46)})
            f.put(1210,lambda c:crown(c,1579,779,1.13))
        elif i in (16,17):
            if i==17:f.seat('FINCH','desk','table',d=1,emo='soft smile')
            else:
                place=town.A.on_seat(town.SL,s.stage,'desk','BORIS',1)
                place['seat']=(place['seat'][0]-94,place['seat'][1])
                f.actor('BORIS',1110,lambda c:M.draw(c,'table','BORIS',t=t,**place,
                    over=dict(mouth=.26*abs(sin(t*10)),reach={'l':(.12,-.39),'r':(.24,-.32)})))
            if i==16:
                def reading(c):
                    x,y=f.s.rigs['BORIS']['hands']['l']
                    T.page(c,x-31,y-24,1.28)
                    crown(c,x-12,y-42,.46)
                f.put(1142,reading)
        elif i in (18,19,20):
            f.opts.update(boats=3 if i!=20 else 2)
            if i!=19:f.carry('WARDEN','clicker','warden',n=2 if i==20 else 0)
            else:f.put(1390,lambda c:T.click_hand(c,1180,865,min(3,int(3.7*p)),abs(sin(3*pi*p)),4))
        elif i==21:
            f.opts.update(keyring=False)
            def key(c):
                oval(c,856,735,11,9,'442c28',3)
                line(c,[(856,734),(845,719)],'a39c89',9)
                oval(c,845,719,7,7,'ded9c9',3)
                lift=ramp(p,.16,.46)
                x=856+149*ramp(p,.38,.88)
                y=733-69*lift+29*ramp(p,.58,1)
                T.place(c,x,y,1.58,.15*sin(p*10)*lift)
                line(c,[(50,54),(194,215)],'202334',44)
                line(c,[(50,54),(194,215)],'203b32',40)
                T.palm(c,T.HOLT,'203b32')
                line(c,[(0,11),(0,76)],'362837',13)
                line(c,[(0,11),(0,76)],'eba735',9)
                for a in (55,69):box(c,2,a,15,8,'ffca49',1,2)
                for col,w in [('402938',11),('ffcc54',7)]:
                    line(c,[(16*cos(j*pi/20),16*sin(j*pi/20)) for j in range(41)],col,w)
                T.grip(c,T.HOLT,-6,7)
                T.finger(c,[(22,5),(18,-7),(9,-10)],11,T.HOLT)
                c.restore()
            f.put(1110,key)
        elif i==22:
            x=1530-315*p
            craft(x+730,906,.66,['TRAM2'],-1)
            craft(x,906,.91,['WARDEN'],-1)
            def tow(c):
                def eye(a,k,d):
                    a,y,angle=S.afloat(a,906,s.t,dict(height=16,phase=0,wind=1),180*k)
                    return (a+k*(d*342*cos(angle)+121*sin(angle)),
                            y+k*(d*342*sin(angle)-121*cos(angle)))
                ends=[eye(x,.91,1),eye(x+730,.66,-1)]
                for col,w in [('442e25',12),('ffe3a2',7)]:line(c,ends,col,w)
                for a,b in ends:oval(c,a,b,8,8,'d89654',3)
            f.put(909,tow)
        elif i==23:
            f.put(510,lambda c:q.rect(c,0,0,2400,1350,'182548',.61))
            def hull(c,r):
                (x1,y1),(x2,y2)=r['hands'].values()
                T.place(c,(x1+x2)/2,(y1+y2)/2-68,1.46)
                S.rowing(c,t,stroke=0);c.restore()
            f.walk('BEN',(387,1120),(1240,1120),after=hull,over=dict(reach={'l':(-.32,-1.08),'r':(.32,-1.08)}))
        elif i in (24,26):
            f.opts.update(minutes=410)
            sash(f,0 if i==24 else ramp(p))
        elif i==25:f.walk('BEN',(522,1080),(1020,1080),emo='holding')
        elif i==28:q.TOAST(f)
        else:breakfast(f,i)

# Ben is outside the house, projected and clipped to the kitchen sash.
AIR={'c13_24','c13_26','c13_29','c13_30'}
AIR.add('c13_11') # Witness POV projects Ben on the street beyond the windscreen.
WAIVE={
    'SEAT_MISSING': {'c13_1'}, # Local boat benches travel on S.boat's wave transform, M.draw seated at -110.
    'TAIL_BEHIND': {'c13_4'}, # Elsie's tail touches the outer ear to keep her eyes and Arthur's face clear.

    'HEAD_EDGE': {'c13_2'}, # Baker sails out to the right behind the judge during the push-in.
    'ARM_DIR': AIR-{'c13_11'}, # left and right hands spread to opposite sides of the window
    'FOOT_SLIDE': {'c13_6'}, # shared DOOR rehearsal uses an eased short final step into a pause
}
