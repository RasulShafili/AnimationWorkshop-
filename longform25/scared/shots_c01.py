"""Seven. The porch clock, sofa and final empty town."""
from sc_kit import *

door='sc_door:night'
living='sc_living:night'
street='sc_street:day'
ns=globals()

def porch(f):
    def beam(c):
        halo(c,722,948,143,46,'ffe194',.64)
        poly(c,[(600,920),(600,942),(835,973),(819,940)],"ffe79a",0,.19,False)
    def light(c):
        rect(c,0,0,2400,1350,'002449',.28)
        halo(c,1302,710,406,493,'ffc065',.25)
    f.put(1050,light)
    f.put(1090,beam)
    f.on('BEN',(1250,1095),'asleep',k=250/K.PPM,pj=True,emo="smile",face_yaw=.43,
         reach={'r':(.19,-.44),'l':(-.14,-.34)})

def opening(f):
    porch(f)
    def tower(c):
        x=891-354*f.u(.18,.89)
        box(c,x-119,310,238,470,'34445a',14,6)
        box(c,x-132,484,264,28,'e0a566',7,4)
        T.clock(c,x,697,168,t=f.t)
    f.put(1750,tower)

def feet(f):
    porch(f)
    def puff(c):
        u=f.u(0,.47)
        for i in range(18):
            x=1216-(40+35*sin(2.4*i)+i)*u
            y=1092-(7+21*(.5+.5*cos(3.72*i)))*sin(pi*u)
            r=8+18*u+i%4
            mist=cairo.RadialGradient(x,y,0,x,y,r)
            mist.add_color_stop_rgba(0,1,1,1,.14*sin(pi*u))
            mist.add_color_stop_rgba(1,1,1,1,0)
            c.set_source(mist)
            c.rectangle(x-r,y-r,2*r,2*r)
            c.fill()
    f.put(1150,puff)


def aerial(f,c):
    # Oblique projection. The street rises towards the lake on the right.
    c.save()
    c.transform(cairo.Matrix(1,-.18,0,1,0,173))
    grad(c,-500,-600,3000,2300,'10203a','446579')
    for y in (-190,445,840,1280):
        rect(c,-500,y-280,3000,280,'445970')
        for x in range(-500,2500,90):
            box(c,x,y-56,90,56,'73899a',2,1)
            rect(c,x,y,90,8,'b4ced1')
    halo(c,1470,570,880,355,'92edef',.25)
    for j in range(-6,7):
        x=997+j*240
        stroke(c,[(x-77,503),(x+48,503)],'bcd4cf',5,.5)
        for i in range(14):
            rect(c,x+112*sin(i*56),460+84*(1+cos(i*11+j)),3+i%7,2,'d4f6fc',.38)

    def row(y,gaps,offset):
        for j in range(6,-7,-1):
            x=997+j*240+offset
            c.save()
            c.translate(x,y)
            if j in gaps:
                A.crater(c,0,-60,97,60,f.T)
                oval(c,0,-60,99,61,'08162c',0,.55,False)
                c.save()
                c.scale(.39,.39)
                A.fence(c,-231,231,0,72)
                c.restore()
            else:
                main=y==376 and j==0
                h=158 if main else 142+17*((j+offset)%3)
                roof=('724356','355867','574464','485278')[j%4]
                poly(c,[(-102,0),(-169,-86),(-169,-86-h),(-102,-h)],'26364d',3)
                box(c,-102,-h,204,h,'9bb4bc' if main else '638094',1,3)
                rect(c,-101,-h,202,30,'0e2141',.44)
                for d in (-68,68):
                    box(c,d-22,-109,44,58,'ffca73' if main else '192c48',3,4)
                    rect(c,d-2,-109,4,58,'46536a')
                    rect(c,d-22,-84,44,4,'46536a')
                    box(c,d-27,-53,54,7,'bfd1d2',2,2)
                box(c,-34,-120,68,120,'dc3931' if main else '27384d',4,5)
                if main:
                    box(c,-19,-110,38,26,'ffe08b',4,2)
                    label(c,'7',0,-89,21)
                    oval(c,23,-54,5,5,'ffda65',1)
                # Two pitched planes, moonlit ridge, tile courses and chimney.
                c.translate(0,-h)
                poly(c,[(-105,9),(-180,-90),(-146,-129)],'334057',3)
                poly(c,[(-180,-90),(46,-90),(80,-129),(-146,-129)],'192e47',3)
                poly(c,[(-114,0),(114,0),(80,-129),(-146,-129)],roof,3)
                for i in range(1,7):
                    stroke(c,[(-113-i*5,-18*i),(112-i*5,-18*i)],'17203b',4,.46)
                stroke(c,[(-146,-129),(80,-129),(114,0)],'b6e5eb',5)
                stroke(c,[(-114,0),(114,0)],'92b9cb',6)
                box(c,30,-159,31,72,'45546a',2,3)
                box(c,25,-163,41,12,'96b3bf',2,2)
            c.restore()
    row(-35,(),120)
    row(376,(-3,-1,2),0)
    row(925,(-2,0,2),80)
    row(1320,(),0)
    halo(c,997,343,260,216,'ffae52',.42)
    poly(c,[(919,376),(1071,376),(975,620),(645,620)],'ffda85',0,.15,False)
    halo(c,970,392,137,89,'ffc85d',.55)
    c.push_group()
    for d in (-1,1):
        stroke(c,[(962+d*8,400),(899+d*10,472)],'081732',11)
        stroke(c,[(914+d*28,464),(860+d*16,506)],'081732',10)
    poly(c,[(885,456),(922,456),(873,518),(830,518)],'081732',0,1,False)
    oval(c,834,534,32,25,'081732',0,1,False)
    c.pop_group_to_source()
    c.paint_with_alpha(.86)
    P.person(c,'BEN',962,401,f.T,1,.218,'asleep',view='back',no_shadow=True,pj=True)
    halo(c,721,418,48,25,'ffe491',.8)
    c.restore()

def peephole(f):
    f.live(scroll=2110,front=False,lights=0)
    f.on('BEN',(1200,1085),'asleep',k=1,pj=True,face_yaw=0,motion_yaw=0,emo='smile')
    def lens(c):
        c.save()
        c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD)
        c.rectangle(0,0,1920,1080)
        c.new_sub_path()
        c.arc(960,540,503,0,2*pi)
        c.set_source_rgb(.055,.033,.059)
        c.fill()
        for r,w,col in [(524,22,'4e3031'),(508,9,'d49050'),(493,18,'241729')]:
            c.arc(960,540,r,0,2*pi)
            c.set_source_rgb(*K.C(col))
            c.set_line_width(w)
            c.stroke()
        g=cairo.RadialGradient(960,540,266,960,540,492)
        g.add_color_stop_rgba(0,0,0,0,0)
        g.add_color_stop_rgba(1,.02,.06,.13,.84)
        c.arc(960,540,492,0,2*pi)
        c.set_source(g)
        c.fill()
        c.arc(960,540,456,3.64,4.48)
        c.set_source_rgba(1,1,1,.36)
        c.set_line_width(15)
        c.stroke()
        c.restore()
    TOP.append(lens)

line(ns,'c01_n1',
     S(door,V(1190,772,1050),opening,pan=(118,-7,1.56)),
     ins(aerial,pan=(10,-162,2.32)),
     S(door,V(1235,1065,395),feet,pan=(86,-244,.29)),
     S('sc_street:night',V(1200,740,608),peephole,pan=(0,-8,1.75)),
     cues=['morning',"stranger's",'and'])
line(ns,'c01_n2',KNOCK(7,dict(emo='smile'),still=True,inset=78))

def empty(f):pass

def sofa(f):
    def draw(c):
        from filmkit import core
        whisper=f.id=='c01_i1'
        reveal=f.s.shot.action.endswith('_a2')
        dogbeat=f.s.shot.action.endswith('_a3')
        q=f.u(.1,.7) if reveal else 1
        c.save()
        c.rectangle(488,340,1036,459)
        c.clip()
        for who,x,y,d in [('FATHER',683,674,1),('MOTHER',948,661,1),
                          ('BABY',823,728,1),('IVY',1151,705,-1)]:
            speak=whisper and who=='IVY'
            opts=dict(holding_breath=q) if not speak else dict(mouth=core.speaking(f.s.shot,f.T))
            look=(-.64,-.48) if speak else ((.62,.43) if whisper and who=='MOTHER' else (.65,-.12))
            rise=188*(1-f.u(.015+.03*(x-683)/140,.32+.03*(x-683)/140)) if reveal else 0
            rig=P.person(c,who,x,y+rise+.84*K.height(who,1.46),f.T,d,1.46,
                         emo='sad' if speak else 'surprise',motion_yaw=.12*d,
                         face_yaw=-.34 if speak else .12,look=look,fx={'sweat'},
                         spoon=False,no_shadow=True,**opts)
            rig['d']=d
            if speak:
                import ifnlib as I
                xh,yh,r=rig['head']
                tip=c.user_to_device(xh-1.04*r,yh+.32*r)
                n=core._aligned_visible(f.s.shot.line,f.T)[0]
                if n:TOP.append(lambda c:I.bubble(c,f.s.shot.line['text'],n,1230,141,tip,6,64,930))
            else:f.s.rigs[who]=rig
        dog=0 if reveal else f.u(.1,.48) if dogbeat else 1
        P.dog(c,1358,696-14*(1-dog)+200*(1-f.u(.14,.38) if reveal else 0),1,dog)
        c.restore()
    f.put(1099,draw)

def threshold(f):
    f.live(light=0,number=False)
    def spill(c):
        rect(c,0,0,2400,1350,'070d21',.36)
        halo(c,1880,962,257,64,'ffbe60',.49)
        for a,b in [(1730,1803),(1854,1908),(1961,2030)]:
            rect(c,a,950,b-a,10,'fff3bb')
            poly(c,[(a,960),(b,960),(b+(b-2060)*.6,1080),(a+(a-2060)*.6,1080)],'ffcf69',0,.19,False)
        for x in (1803,1908):
            box(c,x,949,53,14,'141329',4,0)
    f.put(1990,spill)

def windows(f):
    f.live(scroll=1270+2310*(.62*f.p+.38*f.u(.32,.72)),eyes=True,lights=1,front=False,
           curtains={i:f.u(.035+.15*(i-1),.16+.15*(i-1)) for i in range(1,8)})

def hush(f):
    f.live(scroll=2330,lights=0,curtains=1,front=False)
    def legs(c):
        P.person(c,'BEN',1200,1420,f.T,1,7.3,'asleep',view='back',pj=True,
                 motion_yaw=0,no_shadow=True,ankles={'l':(-.137,-.04),'r':(.137,-.04)})
    f.put(1550,legs)

line(ns,'c01_n3',
     S(living,V(1210,758,2060),threshold,pan=(657,184,2.55)),
     S(living,V(1005,690,1170),sofa,pan=(0,-28,1.06)),
     S(living,V(1350,695,383),sofa,pan=(15,0,1.22)),
     S('sc_street:night',V(1210,683,1290),windows,pan=(70,0,.88)),
     S('sc_street:night',V(1200,834,1750),hush,pan=(0,-93,1.31)),
     cues=['hiding','even','they','and the whole'])
line(ns,'c01_i1',S(living,V(1056,630,563),sofa,pan=(0,0,.95)))

def pack(f):
    def car(c):
        oval(c,1480,1180,565,41,'523846',0,.3)
        OB.car(c,1480,1180,241,d=-1,colour='red')
        box(c,1270,812,440,17,'453547',5,3)
        OB.suitcase(c,1490,812,240,col='5d9c73')
    f.put(1180,car)
    f.live(scroll=3600,open={7:1-f.u(.55,.95)},front=False)
    def throw(who,x,d,delay,col):
        arm='r' if d==1 else 'l'
        lift=f.u(delay,delay+.26)
        fly=clamp((f.p-delay-.26)/.43)
        drop=f.u(delay+.34,delay+.68)
        def case(c,r):
            a,b=r['hands'][arm][:2]
            u=fly
            xx=a+(1490-133*d-a)*u
            yy=(b+146)*(1-u)+812*u-760*u*(1-u)
            OB.suitcase(c,xx,yy,240,col=col,rot=d*.32*sin(pi*u))
            if u<.06:oval(c,a,b,18,18,'93563c',3)
        f.on(who,(x,1210),k=1.1,d=d,emo='scared',look=(.72*d,-.6),
             face_yaw=.55*d,lean=d*(lift-.46)*.21,after=case,
             reach={arm:(d*(.19+.12*lift),-.45-.32*lift+.24*drop)})
    throw('FATHER',960,1,.02,'e6b738')
    throw('MOTHER',1970,-1,.23,'ba577a')

def tape(f):
    def warning(c):
        box(c,1880,904,467,23,'ffcb35',1,2)
        for i in range(13):
            x=1884+35*i
            poly(c,[(x,926),(x+15,906),(x+30,906),(x+15,926)],'41364a',0)
    f.put(1100,warning)

def dusk(f):
    f.live(number=7,fence=True,dust=1-f.u(0,.56))
    f.town([(196,999),(370,975),(2045,982),(2220,1012)],move='scared',d=lambda i:1 if i<2 else -1)
line(ns,'c01_n4',
     S('sc_street:sunrise',V(1475,858,1630),pack,pan=(26,21,1.07)),
     S(street,V(1960,790,948),tape,live=dict(scroll=3600,fences=[7],front=False)),
     S('sc_hole:dusk',V(1340,864,1190),dusk,whip=V(1200,677,2350),pan=(0,0,.91)),
     cues=['by lunch','and by dinner'])

def seven(f):
    # Keep the pavement intact. Only the seven plots drop, in order.
    f._live=True
    def plots(c):
        scroll=1450+2910*min(1,f.p*1.36)
        rect(c,0,886,2400,464,'ebdacb')
        for n in range(1,8):
            u=ramp(8.65*f.p,n-1,n-.29)
            x=A.door_x(n,scroll)
            c.save()
            c.translate(x,960)
            if u:A.crater(c,0,-60,251,91,f.T)
            if u<1:
                c.save()
                c.rectangle(-270,-1050,540,1050)
                c.clip()
                A.house(c,n,'day',f.T,dict(plate_number=(21,34,58,76,90,113,7)[n-1]),u)
                c.restore()
            A.dust(c,0,0,u,f.T,237)
            c.restore()
        box(c,0,998,2400,25,'c6bbc1',2,3)
        for i in range(30):
            x=i*96-scroll%96
            stroke(c,[(x,998),(x-3,1022)],'695969',3)
    f.put(20,plots)

def stare(f):
    def recoil(i):
        u=f.u(.055*i,.57+.055*i)
        d=1 if i<3 else -1
        opts=dict(emo='scared',lean=-d*(.035+.105*u),look=(d*.38,.2),
                  face_yaw=d*.25,reach={'r':(.165,-.46),'l':(-.15,-.34)})
        if i==2:opts['reach']['r']=(.19+.085*u,-.49-.12*u)
        return opts
    places=[(755,1010),(858,1085),(987,1160),(1392,1145),(1510,1060),(1620,990)]
    CROWD(f,places,recoil,(1200,835))

def garden(f):
    turn=f.u(.31,.6)
    wave=f.u(.48,.67)
    def flower(c):
        stroke(c,[(1370,1030),(1370,877)],'398148',9)
        for i in range(7):
            a=i*2*pi/7
            oval(c,1370+24*cos(a),882+24*sin(a),15,15,'ffb235',2)
        oval(c,1370,882,15,15,'7c4635',2)
        poly(c,[(1300,1015),(1440,1015),(1420,1130),(1320,1130)],'cb6137',4)
        box(c,1292,998,156,32,'fa8a54',8,4)
    def can(c,r):
        x,y=r['hands']['r'][:2]
        box(c,x-42,y-8,84,57,'426c56',18,5)
        poly(c,[(x+35,y+80),(x+135,y+4),(x+152,y+14),(x+49,y+104)],'579967',4)
        box(c,x-70,y+36,140,100,'6db170',17,5)
        box(c,x-49,y+54,96,12,'a1d589',6,0)
        oval(c,x,y,20,20,'ffdaae',3)
        for i in range(10):
            u=(f.p*5+i*.1)%1
            if f.p-.2*u<.33:
                oval(c,x+146+(1370-x-146)*u,y+12+(905-y)*u*u,4,8,'8de3f9')
    f.put(1130,flower)
    f.on('BEN',(1030,1130),k=1,after=can,emo='happy' if turn>.69 else 'smile',
         face_yaw=.91*(1-turn),motion_yaw=.68*(1-turn),look=(.61*(1-turn),.55*(1-turn)),
         mouth=.46*turn,lean=.12*(1-turn),
         reach={'r':(.31,-.635+.13*turn),
                'l':(-.19+wave*(-.075+.074*sin(11*pi*f.p)),-.365-.475*wave)})
line(ns,'c01_n5',
     S(street,V(1340,708,2010),seven),
     S(street,V(1180,811,1430),stare,pan=(25,0,1.02)),
     S(street,V(1150,912,1040),garden,pan=(-68,-82,1.26)),
     cues=['everybody in','everybody except'])

def wake(f):
    stage='sc_bedroom:sunrise'
    f.live(quilt=True)
    def rise(c):
        u=f.u(.49,.88)
        with P.open_collar(True):
            M.draw(c,'wake_up','BEN',t=1.3*f.u(0,.76),**B.bed_pose(stage),
               outfit=dict(costume='plain',top='9cc3ef'),
               over=dict(pj=True,pants='9cc3ef',shoes='f8d0aa',
                         reach={'r':(.02+.20*f.u(.25,.49),-.26),'l':(.08,-.415)},look=(.6,.85*u),face_roll=.15*u))
    f.put(B.cam_of(stage).zy(B.BED['z']-.5),rise)
def lift_feet(f,c):
    with T.at(c,960,540,2.09):
        c.translate(-480,-270)
        T._boards(c)
        for d in (-1,1):
            u=f.u(.045+.045*d,.35+.045*d)
            with T.at(c,480+186*d,389-299*u+7*sin(f.T*2+d),1,.11*d,d):
                T._foot(c,0,0)
                for i in range(31):
                    x=(-41,20,72,109)[i%4]+10*sin(i*4)
                    y=(50,68,92,117)[i%4]+14*cos(i*2)
                    T._grain(c,x,y,4+i%5)
                    if i%5==1:halo(c,x,y,22,22,'ffffff',.6+.4*sin(4*f.T+i))

line(ns,'c01_n6',
     S('sc_bedroom:sunrise',V(932,770,1030),wake,pan=(90,-102,1.04)),
     ins(lift_feet),cues=['why'])

def stop(f):
    f.live(number=9)  # Seven is already gone.
    u=ramp(f.word("stop")/f.s.length,0,.31) if f.s.shot.action.endswith('_a2') else 0
    f.on('BEN',(1250,1095),k=250/K.PPM,pj=True,hoodie=True,emo='sad',look=(.6,.5),
         reach={'r':(.25-.12*u,-.69+.34*u)})
def blackout(f):
    # Follow the seven elliptical streets on the hill plate, outside in.
    u=clamp((f.p-.06)/.67)
    f.live(crowd=False,bus=False,lights=1-u)
    def fade(c):
        c.save()
        c.translate(1020,522)
        c.scale(1.17,1.24*.317)
        edge=985-1080*u
        g=cairo.RadialGradient(0,0,max(0,edge-110),0,0,edge+120)
        g.add_color_stop_rgba(0,.01,.025,.09,.63*f.u(.59,.76))
        g.add_color_stop_rgba(1,.01,.025,.09,.74*f.u(.05,.29))
        c.set_source(g)
        c.paint()
        c.restore()
    f.put(2200,fade)

line(ns,'c01_n7',
     S(door,V(1340,800,872),stop,push=1.11,pan=(0,0,.99)),
     S(door,V(1298,754,496),stop,tilt=42,pan=(0,0,.93)),
     S('sc_bedroom:night','window',empty,live=dict(nails=lambda f:5*f.u())),
     S('sc_hill:night+motion',V(1160,553,1930),blackout,pan=(-130,-31,1.57),transition='out'),
     cues=['so','and by','the whole town'])

WAIVE={
    'FEET_OFF_FLOOR':{'c01_n1_a2'}, # Painted overhead pavement in the insert has its own floor.
    'HEAD_EDGE':{'c01_n1_a3'}, # Deliberate tilt from bare soles to the face and door.
}
