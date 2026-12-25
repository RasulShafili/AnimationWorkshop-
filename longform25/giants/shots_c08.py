"""The truth, the planks, the two lights."""
import math
import gi_kit as q
from gi_kit import chapter,ramp as R,bell,local,oval,box,line,poly,text,K,M,P,Frame,_ink_shape,INK
B,O,RO,MO,DA='BEN','OMAR','ROSIE','MOM','DAD'
HM,T,D,HN,HD,TD='gi_home:dusk','gi_table:dusk+empty','gi_door:dusk','gi_hill:night','gi_hill:dusk','gi_town:day'
C=(1200,675,.8)
def rain(c,t,n=70):
    for i in range(n):
        x=(i*211-300*t)%2600-100;y=(i*137+1500*t)%1500-80;line(c,[(x,y),(x-22,y+90)],'cfe0ff',5,.55)
def boot(c,x,g,k=1,tilt=0):
    with local(c,x,g,k,tilt):
        oval(c,40,0,360,30,INK,a=.35)
        _ink_shape(c,'6b4227',INK,(-220,-20),(-240,-300,-200,-500,-210,-640),(110,-640),(110,-480,90,-400,150,-330),(330,-270,440,-240,430,-60),(420,-20),(-220,-20),lw=9)
        box(c,-240,-34,690,50,'3a251a',12,6);box(c,-224,-690,350,80,'8a5836',24,7)
        for i in range(5):line(c,[(40+i*22,-560+i*54),(120+i*24,-590+i*54)],'e8d3a8',12)
def baby(c,x,y,k,t):
    """tiny baby asleep, a leaf as a blanket"""
    b=1+.02*math.sin(2.4*t)
    with local(c,x,y,k):
        oval(c,0,0,96,92,'f2c9a4','995b42',5)
        for i in range(4):_ink_shape(c,'5b3524','3a2016',(-30+i*18,-84),(-26+i*18,-124+i%2*14),(-8+i*18,-86),lw=3)
        for d in (-1,1):
            c.save();c.set_line_width(7);K._rgb(c,INK);c.arc(d*36,6,17,.2,math.pi-.2);c.stroke();c.restore();oval(c,d*56,34,16,9,'ee8a78',a=.6)
        oval(c,0,40+2*math.sin(2.4*t),9,7,'a14b45')
        with local(c,30,150,b,-.1):
            _ink_shape(c,'5aa545','2f6b33',(-190,20),(-120,-120,120,-120,230,10),(110,130,-110,130,-190,20),lw=6);line(c,[(-180,20),(220,10)],'3f8a3c',7)
            for i in range(5):line(c,[(-110+i*66,16),(-80+i*66,-54)],'3f8a3c',5);line(c,[(-110+i*66,16),(-80+i*66,80)],'3f8a3c',5)
def plate(c,x,g,k,food=False):
    with local(c,x,g,k):
        oval(c,0,8,250,34,INK,a=.25);oval(c,0,0,240,40,'ffffff',INK,5);oval(c,0,-4,170,24,'e6eef7','c5d2e2',3)
        if food:P.cube(c,-20,0,90)
        poly(c,[(290,10),(420,10),(355,-90)],'ef7259',4)
def tweezers(c,x,y,k,gap,ang=0):
    with local(c,x,y,k,ang):
        for d in (-1,1):_ink_shape(c,'b9c6d4',INK,(0,d*2),(-300,d*(20+gap*.5),-900,d*(60+gap),-1900,d*30),(-1900,d*70),(-900,d*(110+gap),-300,d*(60+gap*.5),0,d*14),(0,d*2),lw=6)
def lowdoor(c,open_=0):
    """a little door in the big door"""
    box(c,980,640,460,500,'fffdf4',10,6)
    if open_:P.grad(c,1006,666,408,474,'62b5ea','a8e07a')
    w=408*(1-.8*open_)
    box(c,1006,666,w,474,'ef7259',8,5);box(c,1006+w*.14,710,w*.72,160,'d9603f',6,4);oval(c,1006+w*.86,920,13,13,'f7bd55',INK,4)
    oval(c,1210,600,26,30,'d9a441',INK,4);oval(c,1210,634,8,8,INK)
def draw(s,j,t,u):
    kw={}
    if s.stage.startswith('gi_door'):
        kw=dict(marks_n=17,n=17)
        if j in (158,159):kw=dict(marks_n=17)
        if j==160:kw=dict(marks_n=0,n=int(min(17,1+u*18)),rosie=False)
        if j==165:kw=dict(marks_n=0,n=0,x=1900,rosie=False)
        if j==171:kw=dict(n=max(0,17-int(17*R(t,.4,2.6))),top=1240-17*9-560)
        if j==172:kw=dict(n=0,top=None,marks_n=0)
    with Frame(s,**kw) as f:
        if j==149:
            b=14*abs(math.sin(3*t));x=1500-420*u
            f.fig(RO,'walk',x,2000-b,1700,-1,1100,outfit='pyjama',emo='happy',reach=lambda p:{'l':(-.30,-.60)},arms_front=True,after=onhand)
        elif j==150:
            f.seat(MO,'left','sofa',d=1,emo='sad',over=lambda p:dict(p,look=(.3,.9)));f.seat(DA,'right','sofa',d=-1,emo='sad',over=lambda p:dict(p,look=(-.3,.9)))
            f.put(1230,lambda c:(P.halo(c,1200,900,500,300,'ffe08a',.5),plate(c,1200,962,.24)))
        elif j==151:
            f.put(1100,lambda c:(P.halo(c,1200,1000,800,420,'ffe08a',.45),plate(c,1170,1130,2.1)))
        elif j==152:
            f.put(1090,lambda c:P.reel(c,1010,1130));f.seat(B,'reel','sofa',d=1,emo='sad',over=lambda p:dict(p,look=(.4+.15*math.sin(1.3*t),-.8),head_dy=0))
            q.face(f,DA,1830,420,360,-1,y=960,emo='sad',look=(-.7,.8))
        elif j==153:q.face(f,DA,1200,570,400,-1,y=1000,emo='sad',look=(-.5,.8),blink=bell(t,.9,1.3))
        elif j==154:
            def night(c):
                P.halo(c,1300,620,700,500,'ffcf6a',.22);box(c,1340,-60,1200,1262,'6b5a72',4,8)
                for i in range(9):line(c,[(1344,60+i*140),(2400,60+i*140)],'54465c',7)
                box(c,1300,1196,1200,60,'7d7688',6,7);box(c,1460,-60,840,1250,'4a3550',8,7);box(c,1500,-60,760,1250,'8a5c40',12,8);box(c,1600,60,560,460,'9d6b4c',12,6);box(c,1600,620,560,440,'9d6b4c',12,6);P.rect(c,1500,1172,760,24,'ffe08a',.9)
                boot(c,960,1240,.85,-.03);rain(c,t)
                if (t%2.6)<.16:P.rect(c,0,0,2400,1350,'e6ecff',.45)
            f.put(1100,night)
        elif j==155:
            def inboot(c):
                P.grad(c,0,0,2400,1350,'8a5836','4a2c1a')
                for i in range(12):line(c,[(i*220-60,0),(i*190+40,1350)],'5e3a22',10,.5)
                oval(c,1200,900,900,560,'3a2114');_ink_shape(c,'fff1d0','d9b98f',(560,1010),(760,740,1640,740,1850,1010),(1700,1280,700,1280,560,1010),lw=8);P.halo(c,1200,800,900,560,'ffe6a8',.4)
                baby(c,1120,850,1.7,t)
            f.put(1300,inboot)
        elif j==156:q.face(f,MO,1200,580,400,1,y=1000,feeling='quiet_cry' if t>1.3 else None,look=(-.3,.8),emotion_time=t,**({} if t>1.3 else dict(emo='smile')))
        elif j==157:
            f.on(B,'sit_floor',(760,1262),1,emo='sad',over=lambda p:dict(p,look=(.8,.4)))
        elif j==158:f.put(1300,lambda c:planks(c,t))
        elif j==159:
            g=R(t,.2,.5)
            y=700+375*R(t,.1,.7);f.put(1238,lambda c:box(c,900,y-4,560,14,'d79a5e',2,3));f.put(1240,lambda c:q.hand_down(c,1180,y+14-420*R(t,1.0,1.6),1.1,DA,.1))
        elif j==160:
            years=min(16,int(u*17));w='LBEN' if years<9 else B
            n=kw['n'];h=160+400*years/16
            f.fig(w,'idle',1180,1240-9*n,h,1,1101,emo='happy' if years%2 else 'smile')
            f.put(2000,lambda c:text(c,1700,420,f'{years+1}',300,'fff6dc'));f.put(2001,lambda c:text(c,1700,610,'years old',90,'fff6dc'))
        elif j==161:q.face(f,B,1180,680,330,1,y=1200,feeling='sob',look=(-.1,1),after=q.streams)
        elif j==162:q.face(f,MO,1200,580,400,1,y=1000,feeling='tearful_smile',look=(-.3,.9))
        elif j==163:
            f.put(1100,lambda c:q.flat_palm(c,1150,1010,1.75,MO,-1));eat(f,1130,1015,480,t);f.put(1130,lambda c:[P.cube(c,1290+(i%3)*66,1010-(i//3)*56,62,i) for i in range(7)])
            q.face(f,MO,2010,330,300,-1,y=900,emo='smile',look=(-.8,.8))
        elif j==164:
            f.put(1100,lambda c:q.flat_palm(c,1150,1010,1.75,MO,-1));eat(f,1130,1015,480,t,True);f.put(1130,lambda c:[P.cube(c,1290+(i%3)*66,1010,62,i) for i in range(2)])
            q.face(f,MO,2010,380,300,-1,y=900,emo='smile',blink=1,face_roll=.12)
            f.put(2000,lambda c:[text(c,1660-i*50,330-i*90-20*math.sin(2*t+i),'z',90+30*i,'fff6dc') for i in range(3)])
        elif j==165:
            a=R(t,.3,.8);f.put(1000,lambda c:lowdoor(c,a))
            if t>.6:f.on(O,'idle',(1230+60*R(t,.7,1.5),1190),-1,emo='happy',over=lambda p:dict(p,arms_front=True,reach={'l':(-.20,-.50),'r':(.12,-.50)}),after=cakebox)
            f.on(B,'wave',(700,1220),1,emo='happy')
        elif j==166:
            b=10*abs(math.sin(2.2*t));x=1200-160*u
            def near(c):
                for i in range(5):P.house(c,150+i*470,1330,190,150,'fffaf0',('ef7259','3566b8')[i%2],'dusk',seed=i,door=False)
            f.fig(DA,'sneak',x,1130-b,900,-1,1000,emo='smile',arms_front=True,reach=lambda p:{'l':(-.27,-.60),'r':(-.22,-.58)},after=lambda c,r:(binn(c,r),shh(c,r)))
            for i in (0,1):f.put(1001,lambda c,i=i:None)
            f.put(1200,near)
        elif j==167:
            q.face(f,RO,1830,820,330,-1,y=1000,emo='happy',look=(-.8,0))
            def arm(c):
                q.flat_palm(c,330,1212,.62,RO,-1,arm=False,sleeve='f7c63d');_ink_shape(c,'f7c63d',INK,(1720,1230),(1600,1010,1380,850,1160,850),(900,850,700,1000,470,1195),(560,1310),(800,1120,980,1010,1150,1010),(1330,1010,1470,1180,1600,1400),(1720,1230),lw=7)
            f.put(1050,arm)
            for i,w in enumerate(('BOY','KEEPER','PIANO')):
                v=(t*.55+i*.37)%1;x=1330-830*v;y=850+390*v**1.6;f.put(1060+i,lambda c,x=x,y=y,w=w:K.draw(c,w,x,y+60,dict(M.pose('sit_floor',t,-1,w),emo='laugh'),t,scale=300/K.height(w)))
        elif j==168:
            def th(c):
                P.halo(c,1200,800,1000,600,'ffe6b0',.3);q.one_finger(c,1080,560,4.6,'BEN',angle=0,facing=1);q.splinter(c,1080,640,.62,-.75)
            f.put(1300,th)
        elif j==169:
            f.fig(B,'idle',560,1240,560,1,1200,emo='scared',reach=lambda p:{'r':(.28,-.62)},look=(.8,-.7),after=lambda c,r:q.splinter(c,r['hands']['r'][0],r['hands']['r'][1],.12,-.8))
            y=R(t,.2,2.4);f.put(1300,lambda c:tweezers(c,2500-1745*y,420+462*y,1.0,60-40*y,math.pi-.24))
        elif j==170:q.face(f,RO,1230,600,420,-1,y=1000,emo='focused',look=(-.5,.9));f.put(1200,lambda c:tweezers(c,520,1100,.75,34,-2.9))
        elif j==171:
            n=kw['n'];f.fig(B,'idle',1180,1240-9*n,560,1,1101,emo='smile',look=(.3,.8))
            v=(t*2.6)%1;x=1470+900*v
            if n:f.put(1238,lambda c:box(c,x-90,1160-60*v,560,12,'d79a5e',2,3));f.put(1240,lambda c:q.hand_down(c,x,1180-60*v,.75,DA,.1,ang=.35))
        elif j==172:
            f.fig(B,'idle',1100,1248,640,1,1101,emo='happy',look=(.4,-.8))
            a=R(t,.4,1.0);w='finished.'[:int(max(0,(t-1.4)*7))]
            def last(c):
                line(c,[(1010,566),(1010+290*a,564)],'d63b36',12)
                if w:text(c,1370,556,w,96,'d63b36',slant=.14,align='l')
                x=1010+290*a if t<1.3 else 1385+42*len(w)
                with local(c,x,564 if t<1.3 else 576,1.5,-.75):box(c,10,-22,560,44,'d63b36',10,4);poly(c,[(10,-22),(-40,0),(10,22)],'f3d2a4',3)
            f.put(1300,last)
        elif j==173:
            f.on(B,'sit_floor',(1180,1200),1,emo='smile',over=lambda p:dict(p,look=(math.sin(1.2*t),-.1)));f.put(900,lambda c:biglight(c,t));f.put(990,flies(t))
        elif j==174:
            q.face(f,B,1200,690,320,1 if t>1.7 else -1,y=1200,emo='smile',look=(.8 if t>1.7 else -.8,-.1));f.put(900,lambda c:biglight(c,t));f.put(1300,flies(t))
def flies(t):return lambda c:[P.halo(c,(i*433+60*math.sin(t+i))%2400,760+(i*97)%420+20*math.sin(2*t+i),30,30,'ffe27a',.9*abs(math.sin(1.7*t+i))) for i in range(18)]
def biglight(c,t):
    """the giants' house on the right hill"""
    x,g=2030,1010
    poly(c,[(1500,1100),(1700,960),(2030,900),(2460,930),(2460,1200),(1500,1200)],'6fae4a',0)
    box(c,x-290,g-520,580,520,'f0c98a',8,7);_ink_shape(c,'7a4f8c',INK,(x-360,g-500),(x-180,g-820),(x+180,g-820),(x+360,g-500),(x-360,g-500),lw=8);box(c,x+90,g-900,80,170,'a9683d',5,5)
    for d in (-170,60):P.halo(c,x+d+55,g-330,190,190,'ffd86a',.6);P.pane(c,x+d,g-400,110,130,'night')
    box(c,x-60,g-190,120,190,'a9683d',6,5);box(c,x-20,g-52,40,52,'ef7259',4,3)
    for i in range(3):
        v=(t*.25+i*.33)%1;oval(c,x+130+60*v,g-910-190*v,26+40*v,22+34*v,'fff6ec',None,1,.55*(1-v))
def onhand(c,r):
    x,y=r['hands']['l'][:2];q.flat_palm(c,x-30,y-6,.62,RO,-1,sleeve='f3a6c8',arm=False)
    p=M.pose('sit_floor',.5,1,B);p.update(emo='happy');K.draw(c,B,x-40,y+22,p,.5,scale=230/K.height(B))
def cakebox(c,r):
    (a,b),(x,y)=r['hands']['l'][:2],r['hands']['r'][:2];m=(a+x)/2;g=max(b,y)
    box(c,m-90,g-10,180,26,'fff6ec',6,4);box(c,m-70,g-90,140,82,'f7a9b8',12,4);box(c,m-72,g-100,144,30,'fff6ec',12,4)
    for i in range(3):oval(c,m-44+i*44,g-108,13,13,'e2453f',INK,3)
def eat(f,x,y,h,t,tired=False):
    k=.5+.5*math.sin(5*t)
    f.fig(B,'sit_floor',x-190,y+20,h,1,1120,emo='happy' if not tired else 'smile',blink=0 if not tired else .55,mouth=.25+.5*(1-k),arms_front=True,reach=lambda p:{'r':(.18-.05*k,-.46-.14*k),'l':(.10,-.30)},after=lambda c,r:P.cube(c,r['hands']['r'][0],r['hands']['r'][1]+14,40))
def binn(c,r):
    a,b=r['hands']['l'][:2];box(c,a-140,b-44,220,310,'596079',20,6);box(c,a-154,b-80,248,52,'747c98',16,5)
def shh(c,r):
    x,y,h=r['head'][:3];text(c,x-1.9*h,y-.7*h,'shhh',90,'fff6dc',slant=.1)
def planks(c,t):
    P.grad(c,0,0,2400,1350,'cf9f70','b98a5e');P.grad(c,0,1160,2400,200,'8c5a78','b27a8c')
    n=17
    for i in range(n):
        g=1190-i*60;x=500+(i*37)%26;a=R(t,i*.06,.25+i*.06)
        box(c,x-(1-a)*160,g-58,1400,58,('d79a5e','c5854d','e3ad72')[i%3],8,5);P.grain(c,x+20-(1-a)*160,g-54,1360,50,'8c4e2d',2,i,.6)
        if a>.5:text(c,x+130,g-29,str(i+1),44,'7a3f1d');line(c,[(x+220,g-29),(x+300,g-29)],'7a3f1d',5,.5)
    if t>1.6:text(c,2130,240,'Happy birthday,',56,'7a3f1d',slant=.15) if False else None
seq=chapter(globals(),'c08',149,draw)
seq('n1',[(HD,(1150,760,.9)),(HM,(1200,760,.95)),(T,(1200,900,1.0))],'mom and dad',"there's a plate")
seq('b1',[(T,(1330,760,.92),1)])
seq('d1',[(T,(1200,620,.95),1)])
seq('n2',[(HN,C),(HN,(1180,830,.95))],'there was a very')
seq('m1',[(T,(1200,620,.95),1)])
seq('n3',[(D,(1000,960,1.2)),(D,(1200,690,.86)),(D,(1450,800,.95)),(D,(1300,800,.9))],"it's seventeen","he's put",'every')
seq('b2',[(T,(1200,690,1.0),1)])
seq('m2',[(T,(1200,620,.95),1)])
seq('n4',[(T,(1330,700,.86)),('gi_table:night+empty',(1330,700,.86))],'even that')
seq('n5',[('gi_door:day',(1100,880,1.0)),(HD,(1150,760,.86)),(TD,(1200,820,.84))],'dad puts','and the')
seq('n6',[('gi_table:sunrise+empty',(1200,800,.95)),('gi_table:sunrise+empty',(1150,740,.84))],"she's got")
seq('r1',[('gi_table:sunrise+empty',(1230,660,.92),1)])
seq('n7',[('gi_door:day',(1200,860,1.0)),('gi_door:day',(1330,800,1.0))],'he draws')
seq('n8',[(HD,(1250,740,.84)),(HD,(1200,690,.92))],'or at')
# QA: Giant heads fill the picture; Ben rides in Rosie's hand, stands on the planks, grows up in one shot; children slide down Rosie's arm; the door opens and Omar is there.
WAIVE.setdefault('HEAD_EDGE',set()).update(['c08_b1_01', 'c08_n4_01', 'c08_n4_02'])
WAIVE.setdefault('WALK_IN_PLACE',set()).update(['c08_n1_01', 'c08_n5_02'])
WAIVE.setdefault('FEET_OFF_FLOOR',set()).update(['c08_n1_01', 'c08_n3_04', 'c08_n5_03', 'c08_n7_01'])
WAIVE.setdefault('POP',set()).update(['c08_n3_04', 'c08_n5_01'])
WAIVE.setdefault('SLIDE_NO_STEPS',set()).update(['c08_n1_01', 'c08_n5_01', 'c08_n5_03'])
WAIVE.setdefault('CUT_GONE',set()).update(['c08_n4_01'])
WAIVE.setdefault('FROZEN',set()).add('c08_b1_01')  # a quiet line, only eyes and mouth move
WAIVE.setdefault('TAIL_BEHIND',set()).update(['c08_d1_01', 'c08_r1_01'])  # one face alone in the picture; a tail to the mouth would cross the eyes
