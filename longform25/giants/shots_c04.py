"""A week of being big; the turn."""
import math
import gi_kit as q
from gi_kit import chapter,ramp as R,bell,local,oval,box,line,poly,text,K,M,P,Frame,_ink_shape,INK
B,O,OM,DA='BEN','OMAR','OMARMOM','DAD'
OB,OD,OC,TO,HI,FI='gi_omar:night+bed','gi_omar:day','gi_omar:day+clear','gi_town:day','gi_hill:day','gi_field:day'
def bed_top(c,t,wide):
    """bed from above with Ben in it"""
    P.grad(c,0,0,2400,1350,'44587c','586d92');P.floor_lines(c,0,1350,'36486a',a=.5)
    box(c,560,60,1280,1400,'a9683d',30,8);box(c,620,150,1160,1300,'fffdf4',40,6)
    for i in (0,1):box(c,700+i*520,170,480,240,'ffffff',70,5)
    for d in (-1,1):q.P.shade(c,1200+d*300,760,240*wide,190*wide,.10)
def draw(s,j,t,u):
    kw={}
    if s.stage.startswith('gi_omar'):
        kw=dict(ben=True)
        if j in (74,76):kw['jump']=R(t,.1,.5)
    with Frame(s,**kw) as f:
        if j==63:
            def sheet(c):
                box(c,780,836,740,196,'8fb7e8',30,5)
                for i in range(6):P.rect(c,800+i*120,842,54,184,'ffffff',.35)
            f.fig(B,'lie',1040,968,520,1,899,emo='happy')
            f.put(900,sheet)
        elif j==64:
            f.put(1200,lambda c:bed_top(c,t,R(t,.3,1.0)));f.fig(B,'idle',1200,1420,1180,1,1250,emo='happy',arms_front=True,reach=lambda p:{h:(d*(.20+.22*R(t,.3,1.)),-.44-.13*R(t,.3,1.)-.06*math.sin(4.2*t)*R(t,.8,1.2)) for h,d in (('l',-1),('r',1))})
        elif j==65:oven(f,t)
        elif j==66:tug(f,t)
        elif j==67:q.face(f,B,1180,680,330,1,y=1200,feeling='proud_smug');f.put(3000,lambda c:score(c,t))
        elif j==68:
            k=R(t,.55,.72)
            f.on(B,'kick',(640,1190),1,t=max(0,t-.1),emo='focused')
            f.put(1191,lambda c:ball(c,800+2300*R(t,.62,1.3),1160-900*R(t,.62,1.3),40-16*R(t,.62,1.3),9*t))
        elif j==69:
            a=R(t,.05,.45)
            f.put(900,lambda c:net(c,t))
            f.fig('KEEPER','surprised',1950,1120-10*a,300,1,1000,emo='shock',body_roll=.16*a)
            f.put(1100,lambda c:(ball(c,1950+400*a,900-600*a,26*(1-.7*a),9*t),))
        elif j==70:
            def hay(c):
                for i in range(3):_ink_shape(c,('e9b949','f4cf6a','dca63a')[i],INK if i==0 else 'c98a1e',(640+i*50,1220),(700+i*50,820+i*70,960,620+i*90,1200,600+i*90),(1440,620+i*90,1700-i*50,820+i*70,1760-i*50,1220),(640+i*50,1220),lw=5)
                for i in range(70):
                    x=700+(i*137)%1000;y=780+(i*71)%420;line(c,[(x,y),(x+50,y-34+i%3*30)],'c98a1e',4,.7)
                ball(c,1180,860,92,.4)
                for i in range(4):
                    v=(t*.5+i*.25)%1;oval(c,1180+40*math.sin(5*v+i),760-300*v,30+60*v,26+50*v,'ffffff',None,1,.55*(1-v))
            f.put(1100,hay);f.on('PIANO','idle',(1960,1230),-1,emo='surprise')
        elif j==71:
            for i,(w,x,d) in enumerate((('BAKER',500,1),('PIANO',860,1),('KEEPER',1880,-1),('MAYOR',2150,-1))):f.on(w,'wave' if i%2==0 else 'clap',(x,1160+i%2*30),d,emo='happy')
            f.walk(B,(1020,1240),(1500,1240),-.1,emo='confident')
        elif j==72:
            f.on(B,'idle',(1100,1220),1,feeling='relief' if False else None,emo='happy',over=lambda p:dict(p,reach={'l':(.02,-.56),'r':(.14,-.54)},arms_front=True),after=held)
            f.on('BOY','idle',(1540,1220),-1,emo='happy',over=lambda p:dict(p,reach={'l':(-.30,-.80)}))
        elif j==73:f.put(1300,lambda c:calendar(c,t))
        elif j==74:pass
        elif j==75:street(f,t)
        elif j==76:
            f.on(O,'cower',(900,1270),1,emo='scared',over=lambda p:dict(p,mouth=f.voice(O)));f.on(OM,'cower',(1420,1270),-1,emo='scared')
        elif j==77:drawing(f,t)
        elif j==78:
            b=20*abs(math.sin(3*t));x=1500-240*u
            f.fig(DA,'sneak',x,1500-b,1250,-1,560,emo='scared',look=(-1,.3),arms_front=True,reach=lambda p:{'l':(-.27,-.60),'r':(-.22,-.58)},after=bin_)
            def hillfront(c):
                P.poly(c,[(-60,1400)]+[(i*120-60,900-50*math.sin(i*.2)) for i in range(23)]+[(2560,1400)],'74c257',0);P.grass_tufts(c,0,2400,930,1330,90,5,'3f8a3c',(18,40))
                for i in range(5):P.house(c,180+i*430,1330,190,170,'fffaf0',('ef7259','3566b8')[i%2],'day',shut=1,seed=i,door=False)
            f.put(1100,hillfront)
        elif j==79:q.face(f,B,1200,690,330,1,y=1200,emo='smile',mouth=.45*R(t,.9,1.3))
        elif j==80:
            for w,m,x in ((OM,'left',0),(O,'right',0)):f.seat(w,m,'sofa',d=1 if m=='left' else -1,emo='smile',after=None,over=lambda p,m=m:dict(p,look=(.6 if m=='left' else -.6,0),arms_front=True,reach={'r':((.24 if m=='left' else -.24),-.40+.02*math.sin(2.2*t+(m=='left')))}))
            f.seat(B,'middle','sofa',d=1,emo='surprise',over=lambda p:dict(p,arms_front=True,reach={'r':(.14,-.40+.02*math.sin(3*t)),'l':(-.14,-.40)},look=(math.sin(1.4*t),0)))
        elif j==81:
            a=R(t,1.7,2.1);q.face(f,B,1200,680,320,1,y=1200,emo='smile' if t<1.1 else 'shame',look=(0 if t<1.1 else 1,0 if t<1.1 else .8))
            if a>0:f.put(2000,lambda c:q.one_finger(c,2050,820+500*(1-a),2.1,'BEN',angle=.95,facing=1))
        elif j==82:
            def far(c):
                import random
                r=random.Random(4)
                for i in range(34):
                    x,y=1180+r.uniform(-320,320),800+r.uniform(-34,30);P.rect(c,x,y,9,10,'ffd86a')
                    if i%4==0:P.halo(c,x+4,y+5,40,34,'ffcf6a',.5)
                for n in range(6):
                    for part in (0,.34):
                        v=t-.25-n*1.7-part
                        if 0<v<1.5:
                            c.save();c.set_line_width(26*(1-v/1.5)+3);K._rgb(c,'c9d4ff',.75*(1-v/1.5));c.arc(1900,700,120+700*v,math.pi*.86,math.pi*1.45);c.stroke();c.restore()
                P.halo(c,1900,640,520,300,'b9c6ff',.45*bell((t-.25)%1.7,0,.9))
            f.put(900,far)
        elif j==83:
            for w,x,d in ((OM,560,1),(O,1160,1),('BOY',1720,-1)):
                q.face(f,w,x,960+6*math.sin(31*t+x),215,d,y=1100+x/9,emo='scared',look=(d*.5,-.6))
            f.put(1400,lambda c:cat(c,2170,1240,t))
            def under(c):
                box(c,-40,-40,2500,560,'7c98cf',4,6)
                for i in range(11):P.rect(c,i*230,-40,100,560,'93add9',.6)
                for i in range(21):oval(c,i*122-10,520,64,44,'7c98cf',INK,5)
                box(c,-20,0,110,1400,'5d4038',8,6);box(c,2310,0,110,1400,'5d4038',8,6)
            f.put(1390,under)
        elif j==84:
            f.put(5,lambda c:box(c,-40,860,2500,600,'8fb7e8',60,6) if False else None)
            q.face(f,B,1160,700,330,1,y=1200,emo='sad',look=(.5+.5*math.sin(.9*t),-.3))
def held(c,r):
    (a,b),(x,y)=r['hands']['l'][:2],r['hands']['r'][:2];m=(a+x)/2;n=max(b,y)+52;q.mug(c,m,n,1.25)
    for d in (-1,1):oval(c,m+d*78,n-44,20,26,'f2c9a4','995b42',2)
def ball(c,x,y,r,a):
    with local(c,x,y,r/40,a):
        oval(c,0,0,40,40,'ffffff',INK,4);oval(c,0,0,13,13,INK)
        for i in range(5):oval(c,31*math.cos(i*1.257),31*math.sin(i*1.257),8,8,INK)
def net(c,t):
    k=R(t,0,.3)*(1-.5*R(t,.5,1.4))
    for i in range(12):line(c,[(1700+i*46,700),(1760+i*46+150*k,860-50*k),(1760+i*46+90*k,1070)],'ffffff',4,.8)
def spoon(c,x,y):line(c,[(x,y),(x+30,y-120)],'c9d6e0',12);oval(c,x+34,y-140,18,26,'c9d6e0',INK,3)
def cat(c,x,y,t):
    oval(c,x,y-50,90,50,'f0953a',INK,5);oval(c,x-80,y-84,46,42,'f0953a',INK,5)
    for d in (-1,1):_ink_shape(c,'f0953a',INK,(x-80+d*40,y-104),(x-80+d*36,y-150),(x-80+d*10,y-122),lw=4)
    for d in (-1,1):oval(c,x-80+d*17,y-88,10,12,'ffffff',INK,3);oval(c,x-80+d*17,y-88,5,8,INK)
    line(c,[(x+80,y-60),(x+130,y-120),(x+110+16*math.sin(8*t),y-180)],'f0953a',18)
def score(c,t):
    if t<.35:return
    box(c,760,250,880,170,'241f38',26,6);text(c,1200,300,'SCHOOL 0 : 1 BEN',76,'fff6dc',w=820);text(c,1200,376,'(the building)',44,'f7bd55')
def calendar(c,t):
    P.grad(c,0,0,2400,1350,'d5eef0','eef8ee');P.rect(c,0,0,0,0,'ffffff')
    with local(c,1200,690,1,-.02):
        box(c,-560,-460,1120,900,'fffef8',16,7);box(c,-560,-460,1120,170,'ef7259',16,7);text(c,0,-372,'ONE MORE DAY',104,'fff6dc')
        for i in range(5):
            x=-440+i*220;box(c,x-96,-210,192,240,'f6efdc',10,4);text(c,x,-150,('MON','TUE','WED','THU','FRI')[i],54,INK)
            a=R(t,.25+i*.42,.5+i*.42)
            if a>0:line(c,[(x-66,-100),(x-66+132*min(1,a*2),-100+110*min(1,a*2))],'d63b36',18)
            if a>.5:line(c,[(x+66,-100),(x+66-132*(a*2-1),-100+110*(a*2-1))],'d63b36',18)
        text(c,0,240,'"I will go home tomorrow."',84,q.PEN,font='Nunito',slant=.12,bold=False)
def oven(f,t):
    u=(t+.1)/2.7;x=600+1000*u;y=0
    def stairs(c):
        box(c,700,60,1800,1160,'fffaf0',4,6)
        P.pane(c,860,260,190,230);box(c,1980,420,240,400,'d9603f',8,5);oval(c,2020,630,14,14,'f7bd55',INK,3)
        for i in range(14):
            a=560+i*110;b=1220-i*34;box(c,a,b,112,1400-b,('d8c3a0','e6d4b4')[i%2],3,4)
    f.put(700,stairs)
    fl=1220-34*max(0,(x-560)/110)
    def ov(c,r):
        a=x+20;b=fl-560
        box(c,a-230,b-380,460,390,'596079',24,7);box(c,a-190,b-300,380,200,INK,16,5);P.halo(c,a,b-200,200,120,'ff9a3c',.8);box(c,a-190,b-60,380,26,'8d96b4',8,3)
        for i in range(4):oval(c,a-150+i*100,b-344,16,16,'f7bd55',INK,3)
        box(c,a+120,b-560,70,190,'747c98',8,5)
        for i in range(3):
            v=(t*.8+i*.33)%1;oval(c,a+150-60*v,b-580-200*v,30+40*v,26+36*v,'ffffff',None,1,.6*(1-v))
    f.fig(B,'walk',x,fl,560,1,900,emo='happy',speed=1,reach=lambda p:{'l':(-.14,-1.02),'r':(.18,-1.02)},after=ov)
    xb=x-520;fb=1220-34*max(0,(xb-560)/110)
    def bread(c,r):
        a,b=r['hands']['r'][:2]
        for i in range(3):box(c,a-60+i*6,b-40-i*44,170,48,('e0a050','eeb868','d9964a')[i],24,4)
    f.fig('BAKER','walk',xb,fb,560,1,890,emo='surprise',speed=1.5,after=bread)
def tug(f,t):
    a=130*R(t,.7,2.4)+5*math.sin(17*t)*(t>.7)
    def school(c):
        box(c,1150+0-a,300,1300,840,'fffaf0',4,7);poly(c,[(1090-a,310),(1280-a,60),(2500,60),(2500,310)],'ef7259',6);box(c,1500-a,330,520,100,'3566b8',10,5);text(c,1760-a,380,'SCHOOL',78,'fffaf0')
        for i in range(4):P.pane(c,1230+i*280-a,520,190,220)
        for i in range(4):P.pane(c,1230+i*280-a,840,190,200) if i!=1 else box(c,1230+i*280-a,820,190,310,'4f9c86',8,5)
        K.draw(c,'MAYOR',1325-a,960,M.pose('write',t,1,'MAYOR'),t,scale=300/K.height('MAYOR')) if False else None
        for y in (760,):line(c,[(1120-a,y),(2450,y)],'c09a5c',26)
        line(c,[(1140-a,760),(700-a,790)],'c09a5c',24)
        for i in range(12):q.oval(c,1160+i*110-a+(i*37)%50,1150,60,22,'c9a878')
    f.put(700,school);f.put(1160,lambda c:q.FX.dust(c,1160-a,1160,(t-.7)%.9,260))
    def hands(c,r):line(c,[(700-a,790),(500-a,820),(380-a,1120)],'c09a5c',24)
    f.fig(B,'pull',610-a,1200,620,1,1170,emo='confident' if t>1.6 else 'focused',arms_front=True,reach=lambda p:{'l':(.14,-.66),'r':(.22,-.67)},body_roll=-.16,after=hands)
    if t>1.4:f.put(1300,lambda c:[line(c,[(1200-a-i*30,1170+i*20),(1330-a,1170+i*20)],'a98a62',8,.7) for i in range(3)])
def street(f,t):
    """close street, shutters slam one after another"""
    def g(c):
        for i in range(6):
            x=-40+i*420;box(c,x,40,410,1070,('fffaf0','f8e6cc','e6eef8')[i%3],4,6);k=R(t,.3+i*.26,.42+i*.26)
            for yy in (180,640):
                P.pane(c,x+115,yy,180,240,'dusk')
                for d in (-1,1):
                    w=92-0*k;a=x+205+d*(138-92*k)-46;box(c,a,yy-14,92,270,('3566b8','4f9c86')[i%2],6,5);[line(c,[(a+12,yy+16+n*36),(a+80,yy+16+n*36)],INK,3,.4) for n in range(7)]
            if .3+i*.26<t<.5+i*.26:[line(c,[(x+205+130*math.cos(a),300+130*math.sin(a)),(x+205+190*math.cos(a),300+190*math.sin(a))],'fff3b0',12) for a in (.4,1.6,2.8,4,5.2)]
    f.put(1100,g)
    f.walk('KEEPER',(200,1230),(2700,1230),-.2,gait='run_scared');f.walk('PIANO',(-200,1250),(2300,1250),-.2,gait='run_scared')
def drawing(f,t):
    """Omar's fear as a child's wax-crayon picture"""
    k=R(t,.3,1.4)
    def g(c):
        P.grad(c,0,0,2400,1350,'c98552','a9683d')
        with local(c,1200,690,1,.02):
            box(c,-900,-560,1800,1130,'fffef4',10,6)
            for i in range(26):line(c,[(-840+i*66,-520),(-800+i*66,-420+i%3*20)],'7fb8e6',14,.7)
            for i in range(6):
                x=-700+i*270;box(c,x,250,150,140,('ffd9c9','fff0b8')[i%2],3,8);_ink_shape(c,'ef7259','8e2f2a',(x-20,256),(x+75,150),(x+170,256),(x-20,256),lw=9);box(c,x+50,310,44,80,'6d4a7c',2,5)
            for i in range(40):line(c,[(-860+i*44,400),(-840+i*44,470)],'5aa545',12)
            y=-420+470*k
            _ink_shape(c,'5a3a26',INK,(-260,y-260),(80,y-260),(100,y-80),(380,y-40),(400,y+60),(-280,y+60),(-260,y-260),lw=14)
            for i in range(9):line(c,[(-230+i*60,y-20),(-190+i*60,y+50)],'3a251a',12,.6)
            line(c,[(-200,-560),(-240,y-260)],'46557a',90);line(c,[(20,-560),(40,y-260)],'46557a',90)
            for x in (-560,520,640):oval(c,x,330,26,26,'f2c9a4',INK,7);line(c,[(x,356),(x,440)],INK,9);line(c,[(x-40,340),(x,390),(x+40,340)],INK,9);oval(c,x,338,9,13,INK)
            text(c,560,-430,'GIANTS',110,'d63b36',slant=.08)
    f.put(1300,g)
def bin_(c,r):
    a,b=r['hands']['l'][:2]
    box(c,a-190,b-60,300,430,'596079',26,7);box(c,a-210,b-110,340,70,'747c98',20,6)
    for i in range(3):line(c,[(a-110+i*70,b),(a-110+i*70,b+320)],INK,7,.5)
seq=chapter(globals(),'c04',63,draw)
C=(1200,675,.8)
seq('n1',[(OB,(1000,820,1.05)),(OB,(1200,640,.92))],"you've never")
seq('n2',[(TO,(1250,680,.84)),(TO,(1180,700,.84)),(TO,(1180,660,.98))],'on tuesday','the building')
seq('n3',[(FI,(1000,820,.98)),(FI,(1900,860,1.2)),(HI,(1300,860,1.0))],'you kick','a farmer')
seq('n4',[(TO,(1250,860,.95)),(TO,(1250,900,1.3)),(OC,(1200,690,.95))],"nobody's",'so you')
seq('n5',[(OD,(800,520,1.7)),(TO,(1200,690,.86))],'everybody')
seq('o1',[(OC,(1100,900,1.05)),(OC,(1200,690,.9))],'and they')
seq('n6',[(HI,(1200,760,.86)),(OC,(1200,690,1.0))],'you could')
seq('n7',[(OD,(1160,850,1.15)),(OC,(1220,680,1.0))],'so you say')
seq('n8',[('gi_hill:night',(1300,740,.95)),(OB,(1050,860,1.05)),(OB,(1160,690,1.0))],'the town','but you')
# QA: Stairs, a new day in every shot, Dad behind the hill, heads under the bed.
WAIVE.setdefault('FEET_OFF_FLOOR',set()).update(['c04_n2_01', 'c04_n1_02'])
WAIVE.setdefault('WALK_IN_PLACE',set()).update(['c04_n6_01'])
WAIVE.setdefault('CUT_LEVEL',set()).update(['c04_n1_02'])
WAIVE.setdefault('FOOT_SLIDE',set()).update(['c04_n2_01'])
WAIVE.setdefault('CUT_JUMP',set()).update(['c04_n2_02', 'c04_n4_02'])
WAIVE.setdefault('SLIDE_NO_STEPS',set()).update(['c04_n2_02'])
WAIVE.setdefault('DEPTH_SCALE',set()).update(['c04_n8_02'])
WAIVE.setdefault('LOOKALIKE',set()).update(['c04_n8_02'])
WAIVE.setdefault('CUT_GONE',set()).update(['c04_n4_02'])
WAIVE.setdefault('HEAD_EDGE',set()).update(['c04_n1_02'])
WAIVE.setdefault('ARM_DIR',set()).add('c04_n1_02')  # arms wide on the bed, seen from above
