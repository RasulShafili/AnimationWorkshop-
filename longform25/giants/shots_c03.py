"""Sunday: the town, Omar, a chair."""
import math
import gi_kit as q
from gi_kit import chapter,ramp as R,bell,local,oval,box,line,poly,text,K,M,P,Frame,_ink_shape,INK
B,O,OM='BEN','OMAR','OMARMOM'
H,F,TO,OD,OC,D='gi_hill:day','gi_town:day+fence','gi_town:day','gi_omar:day','gi_omar:day+clear','gi_door:day'
FOLK=[('BAKER',1),('BOY',-1),('PIANO',1),('KEEPER',-1),('MAYOR',1)]
def grass(c,k,seed,t,off=0):
    """k=1 a forest of blades taller than Ben, k=.3 knee high"""
    import random
    r=random.Random(seed)
    for i in range(30):
        x=(i*97+r.uniform(0,60)-off)%2700-150;h=(900+r.uniform(-120,260))*k;b=r.uniform(-120,120)*k+14*math.sin(2*t+i);w=(26+r.uniform(0,16))*(.35+.65*k)
        _ink_shape(c,('4f9d44','62b04c','3f8a3c')[i%3],'2f6b33',(x-w,1360),(x-w*.5,1360-h*.5,x+b*.4,1360-h*.8,x+b,1360-h),(x+b*.5+w*.6,1360-h*.7,x+w*.9,1360-h*.4,x+w,1360),(x-w,1360),lw=3)
    for i in range(4):
        x=(i*640+200-off)%2700-150;h=1050*k;line(c,[(x,1360),(x+30*k,1360-h)],'3f8a3c',20*k+4)
        for a in range(8):oval(c,x+30*k+66*k*math.cos(a*.785),1360-h+66*k*math.sin(a*.785),42*k,42*k,'ffffff',INK,3)
        oval(c,x+30*k,1360-h,44*k,44*k,'f7bd55',INK,3)
def people(f,t,hx=0):
    for i,(w,d) in enumerate(FOLK):
        f.on(w,'idle' if i%2 else 'wave',(980+i*270,1150+i%2*46),-1 if i%2 else 1,emo='happy' if i%2==0 else 'smile')
def hand_cup(c,x,y,k=1,what='cup',t=0):
    """Ben's hand round a cup that fits, or two fingers on a spoon"""
    with local(c,x,y,k):
        if what=='cup':
            box(c,-150,-260,300,330,'ef7259',34,6);oval(c,0,-256,150,34,'ff9a80',INK,5);oval(c,0,-250,124,24,'8a4b30')
            c.save();c.set_line_width(34);K._rgb(c,INK);c.arc(-168,-100,78,1.6,4.7);c.stroke();c.set_line_width(24);K._rgb(c,'ef7259');c.arc(-168,-100,78,1.6,4.7);c.stroke();c.restore()
        else:
            box(c,-230,-210,460,330,'e6eef8',60,6);oval(c,0,-206,230,56,'c9d8ea',INK,5);oval(c,0,-200,200,44,'b0713f')
            a=70*math.cos(4*t);line(c,[(a,-190),(150+a*.4,-560)],INK,28);line(c,[(a,-190),(150+a*.4,-560)],'c9d6e0',18)
            with local(c,150+a*.4,-540,1.7,.5):
                box(c,40,-10,900,110,'2e65b6',18,3);box(c,26,-16,40,122,'3985e4',9,2)
                from la_hands import ball;ball(c,-4,44,62)
            return
        box(c,120,-190,900,200,'2e65b6',30,5);box(c,100,-200,60,220,'3985e4',14,4)
        from la_hands import ball;ball(c,40,-92,112)
LX,LTOP=800,846                                                       # c03_44: Ben on the ladder, his eyes level with Rosie's
def draw(s,j,t,u):
    kw={}
    if s.stage.startswith('gi_town'):kw=dict(painted=5+(t>3) if s.stage==F else None)
    if s.stage.startswith('gi_omar'):kw=dict(ben=j>=59)
    if s.stage.startswith('gi_door'):kw=dict(marks_n=17)
    with Frame(s,**kw) as f:
        if j==38:
            f.put(1000,lambda c:grass(c,1,3,t,90*t));f.walk(B,(520,1230),(1900,1230),-.2,emo='confident');f.put(2000,lambda c:grass(c,.8,8,t,150*t))
        elif j==39:
            f.walk(B,(520,1230),(1900,1230),-.2,emo='surprise',over=lambda p:dict(p,look=(.2,.9)));f.put(2000,lambda c:grass(c,.26,8,t,150*t))
        elif j==40:
            def fl(p):return dict(p,reach={'r':(.24,-.72)},look=(.6,.1))
            def bloom(c,r):
                x,y=r['hands']['r'];line(c,[(x,y+60),(x+4,y-70)],'3f8a3c',9)
                for a in range(8):oval(c,x+4+24*math.cos(a*.785),y-70+24*math.sin(a*.785),16,16,'ffffff',INK,2)
                oval(c,x+4,y-70,16,16,'f7bd55',INK,2);oval(c,x,y,17,15,'f2c9a4','995b42',2)
            f.on(B,'idle',(1160,1220),1,emo='surprise',over=fl,after=bloom)
        elif j==41:
            people(f,t);f.on(B,'idle',(460,1220),1,emo='surprise',over=lambda p:dict(p,reach={'r':(.26,-.84)},look=(.7,0)))
        elif j==42:
            def brush(c,r):
                x,y=r['hands']['r'];line(c,[(x-20,y+20),(x+40,y-34)],'8d5a30',12);box(c,x+34,y-60,34,34,'fffef8',6,3)
            f.on(O,'idle',(1390,1190),1 if t<1.5 else -1,emo='smile' if t<1.5 else 'surprise',over=lambda p:dict(p,reach={'r':(.30,-.50+.07*math.sin(5*t)*(t<1.5))}),after=brush)
            def pot(c):box(c,1210,1120,86,84,'9fb3c4',10,4);oval(c,1253,1122,43,12,'fffef8',INK,3)
            f.put(1205,pot);f.walk(B,(260,1200),(860,1200),.0,emo='smile')
        elif j==43:
            blink=bell(t%2.2,.8,1.0)
            q.face(f,B,760,650,285,1,y=1200,emo='surprise',look=(1,0),blink=blink);q.face(f,O,1640,650,290,-1,y=1201,emo='surprise',look=(-1,0),blink=bell(t%2.2,1.3,1.5))
        elif j==44:
            q.stepladder(f,LX,1262,LTOP)
            f.fig(B,'idle',LX,LTOP,430,1,1301,emo='smile',look=(1,-.05))
            q.face(f,'ROSIE',1470,470,400,-1,y=900,emo='smile',look=(-1,.05),blink=bell(t,1.75,1.95))
        elif j==45:q.face(f,B,1130,660,330,1,y=1200,emo='laugh')
        elif j==46:
            def br(c,r):
                x,y=r['hands']['r'];line(c,[(x-20,y+20),(x+40,y-34)],'8d5a30',12);box(c,x+34,y-60,34,34,'fffef8',6,3)
            f.on(O,'idle',(1260,1200),-1,emo='surprise',over=lambda p:dict(p,reach={'r':(-.27,-.52)}),after=br)
        elif j==47:
            k=bell(t,2.0,2.14)+bell(t,2.36,2.5);f.put(1150,front)
            f.on(B,'idle',(1000,1200),1,emo='happy',over=lambda p:dict(p,reach={'r':(.25+.05*k,-.72)}));f.on(O,'idle',(560,1210),1,emo='smile',over=lambda p:dict(p,reach={'r':(.30,-.62)} if t<1.6 else {}))
            f.put(2000,lambda c:[text(c,1010+i*170,380-i*70,'knock',74,INK) for i in range(2) if t>2.05+i*.36])
        elif j==48:garden(f,t)
        elif j==49:
            def fork(c):
                with local(c,1060,1080,1,-.14):
                    box(c,-620,-30,900,56,'c9d6e0',26,5);box(c,270,-90,120,176,'c9d6e0',30,5)
                    for i in range(4):box(c,380,-86+i*46,330,26,'c9d6e0',12,4)
            f.fig('LBEN','carry',900,1240+5*math.sin(9*t),430,1,1100,emo='focused',reach=lambda p:{'l':(-.16,-.42),'r':(.2,-.44)})
            f.put(1150,fork)
            f.put(1160,lambda c:q.hand_down(c,1560,1010-60*R(t,1.2,2.4),1.1,'ROSIE',.2))
        elif j==50:
            f.on(OM,'point',(620,1180),1,emo='smile');f.on(B,'idle',(1810,1150),-1,emo='happy')
        elif j==51:piano(f,t)
        elif j==52:
            y=R(t,.4,1.0)
            f.on(B,'idle',(1160,1160),1,emo='smile') if t<.35 else f.seat(B,'middle','sofa',d=1,emo='smile',over=lambda p:dict(p,look=(0,.9)))
        elif j==53:feet(f,t)
        elif j==54:q.face(f,B,1200,690,330,1,y=1300,feeling='tearful_smile',look=(.1,1))
        elif j==55:f.put(1300,lambda c:hand_cup(c,1200,980,1.35))
        elif j==56:f.put(1300,lambda c:hand_cup(c,1150,1080,1.25,'spoon',t))
        elif j==57:
            f.on(B,'idle',(1960,1150),-1,emo='smile',over=lambda p:dict(p,root_y=p.get('root_y',0)))
            def pen(c,r):
                x,y=r['hands']['r'];line(c,[(x-6,y+8),(x+44,y-26)],'d63b36',12)
            f.on(O,'idle',(1690,1170),1,emo='smile',over=lambda p:dict(p,reach={'r':(.30,-1.02)}),after=pen)
        elif j==58:
            def marks(c):
                grad=P.grad;grad(c,0,0,2400,1350,'e8c79a','d9b080');P.grain(c,0,0,2400,1350,'b98a5e',14,4,.5)
                for i in range(4):line(c,[(1500,1240-i*190),(1860,1236-i*190)],'4f9c86',22)
                text(c,1690,585,'OMAR',120,'4f9c86')
                k=R(t,.3,1.1);line(c,[(560,672),(560+400*k,668)],'d63b36',22)
                if t>1.2:text(c,740,585,'BEN'[:int(1+(t-1.2)*6)],120,'d63b36')
                with local(c,560+400*k+(0 if t<1.2 else 90),668,1.7,-.7):box(c,10,-24,520,48,'d63b36',10,4);poly(c,[(10,-24),(-44,0),(10,24)],'f3d2a4',3)
            f.put(1300,marks)
        elif j==59:q.face(f,O,1160,650,330,1,y=1200,emo='sad' if t<1.2 else 'smile',look=(.8,0))
        elif j==60:f.on(B,'idle',(1920,1150),1 if t<1.0 else -1,emo='sad',over=lambda p:dict(p,look=(0,-.8)))
        elif j==61:pass
        elif j==62:f.on(B,'shame',(1950,1150),-1,emo='sad')
def garden(f,t):
    """behind the house: the door arrives, a hen moves in"""
    a=R(t,.1,.75);land=t>.75
    def g(c):
        P.R.hsky(c,'day',700,sun=(2000,190,80));P.far_hills(c,860,'day');P.grad(c,0,850,2400,500,'86cc5c','5aa545');P.grass_tufts(c,0,2400,950,1330,70,2,'3f8a3c',(16,34))
        box(c,-20,230,640,740,'fffaf0',4,5);poly(c,[(-40,250),(-40,20),(560,20),(690,250)],'ef7259',5)
        box(c,330,470,250,500,'2a2438',4,5)
        for i in range(8):poly(c,[(1900+i*66,940),(1900+i*66,780),(1928+i*66,752),(1956+i*66,780),(1956+i*66,940)],'fffef8',3)
    f.put(3,g)
    def door(c):
        x=520+880*a;y=720+430*a-420*math.sin(math.pi*a);rot=5.9*a
        if land:rot=2*math.pi-.14
        with local(c,x,y,1,rot-math.pi/2):
            box(c,-120,-250,240,500,'e8c79a',6,5);box(c,-90,-215,180,180,'d9b080',6,4);box(c,-90,10,180,205,'d9b080',6,4);oval(c,92,0,13,13,'f7bd55',INK,3)
    f.put(1200,door);f.put(1201,lambda c:q.FX.dust(c,1400,1210,t-.75,300))
    def hen(c):
        k=R(t,1.3,1.9);x=2100-640*k;y=1180-90*R(t,1.7,1.9)-40*abs(math.sin(14*t))*(k<1)
        oval(c,x,y-60,82,62,'ffffff',INK,5);_ink_shape(c,'ffffff',INK,(x+60,y-80),(x+130,y-190,x+110,y-60,x+50,y-40),(x+60,y-80),lw=5)
        oval(c,x-72,y-122,42,42,'ffffff',INK,5);oval(c,x-84,y-130,7,7,INK);poly(c,[(x-110,y-126),(x-140,y-114),(x-108,y-104)],'f7a83a',4)
        for i in range(3):oval(c,x-90+i*20,y-166,13,16,'e2453f',INK,3)
        for d in (-20,22):line(c,[(x+d,y-4),(x+d,y+34)],'f7a83a',9)
    f.put(1230,hen)
    if t>2.0:
        def sign(c):
            box(c,840,250,760,110,'241f38',26,5);text(c,1220,306,'Door has left the house',58,'fff6dc',w=700)
        f.put(3000,sign)
def front(c):
    """Omar's house front, close"""
    box(c,760,-40,1700,1160,'fffaf0',4,6);box(c,740,1090,1740,40,'d8c3a0',4,5)
    box(c,1090,300,380,800,'fffdf4',8,5);box(c,1116,326,328,774,'e8c79a',8,5);box(c,1156,370,248,270,'d9b080',6,4);box(c,1156,700,248,330,'d9b080',6,4);oval(c,1160,672,17,17,'f7bd55',INK,4)
    P.pane(c,1720,420,330,300,'day')
    for d in (1610,2070):box(c,d,400,90,340,'3566b8',6,5);[line(c,[(d+14,440+k*34),(d+76,440+k*34)],INK,3,.4) for k in range(8)]
    box(c,1680,770,410,90,'a9683d',10,5)
    for i in range(8):oval(c,1710+i*50,752,30,28,('ef7259','f7bd55','ffffff')[i%3],INK,3)
def piano(f,t):
    """he carries a floor board; on it the piano in profile and the lady, still playing"""
    x=1200+60*math.sin(1.1*t);y=800
    def pi(c):
        box(c,x-520,y,1040,44,'a9683d',6,5)
        box(c,x+60,y-430,330,430,'7a3f35',14,6);box(c,x+40,y-450,370,40,'9a5545',8,5);box(c,x+96,y-390,250,150,'8d4d41',8,4)
        box(c,x-90,y-240,170,44,'7a3f35',6,5);box(c,x-92,y-254,150,18,'f8f6ee',4,3);box(c,x-80,y-200,26,200,'7a3f35',4,4)
        box(c,x-330,y-134,150,26,'ef7259',8,4)
        for d in (-318,-206):box(c,x+d,y-110,20,110,'5a3a26',3,3)
        line(c,[(x+100,y-450),(x+80,y-600),(x+230,y-600)],'c9d6e0',6);box(c,x+80,y-600,150,130,'fffef8',4,3)
    f.put(1100,pi)
    f.fig(OM,'sofa',x-255,y,470,1,1102,emo='happy',reach=lambda p:{'l':(.26+.015*math.sin(9*t),-.50),'r':(.30+.015*math.sin(9*t+2),-.50)},arms_front=True)
    f.fig(B,'lift_over',x,1300,480,1,1099,emo='smile',t0=2.)
    f.put(1250,lambda c:[text(c,x-120+i*120+30*math.sin(3*t+i),300-70*((t*.9+i*.3)%1),'♪',90,'6d4a7c',font='DejaVu Sans') for i in range(4)])
def feet(f,t):
    a=R(t,.25,.9)
    def g(c):
        P.grad(c,0,0,2400,900,'f1dfc2','e8c79a');P.grad(c,0,900,2400,450,'d99e6a','f0c48e');P.floor_lines(c,900,1350,'9c5a34',a=.5)
        for x in (520,1810):box(c,x,-20,90,1160,'a9683d',8,6)
        box(c,430,-30,1560,120,'c98552',14,6)
        for i,x in enumerate((960,1350)):
            y=1140-150*(1-a);sw=30*math.sin(6*t+i)*(1-a)
            q.shade=P.shade;P.shade(c,x+60,1150,190,22,.3*a)
            _ink_shape(c,'2f3550',INK,(x-80,60),(x+80,60),(x+70+sw,y-150),(x-70+sw,y-150),(x-80,60),lw=6)
            with local(c,x+sw,y):
                _ink_shape(c,'f6f6fa',INK,(-90,-160),(74,-160),(90,-90,230,-90,250,-30),(256,0),(-100,0),(-90,-160),lw=6);box(c,-104,-22,364,28,'dfe3ee',10,4)
                for i2 in range(3):line(c,[(60+i2*34,-120+i2*14),(96+i2*34,-140+i2*18)],'9aa4b8',8)
    f.put(1300,g)
CAM={'c03_44':[(0,1150,506,1.74),(2.2,1130,498,1.84),(3.25,1180,745,.90),(4.1,1180,748,.91)]}   # eye to eye, then the ladder
move=q.camera_keys(CAM)
seq=chapter(globals(),'c03',38,draw)
C=(1200,675,.8)
seq('n1',[(H,(1200,780,.98)),(H,(1200,780,.98)),(TO,(1180,860,1.45)),(TO,(1080,800,.95))],'the trees','the flowers','and the')
seq('n2',[(F,(1050,860,1.05)),(TO,(1200,660,.92)),('gi_table:day+empty',(1150,506,1.74))],'he stops',"you've never")
seq('b1',[(TO,(1200,660,1.15),1)])
seq('o1',[(TO,(1260,820,1.35),1)])
seq('n3',[('gi_town:day+empty',(1200,700,.9)),('gi_hill:day+empty',C)],'the door')
seq('n4',[('gi_table:day+empty',(1200,860,1.0)),(OD,(1200,800,.88)),(OC,(1200,760,.86))],'here','you move the')
seq('n5',[(OD,(1160,850,1.4)),(OD,(1200,760,.95))],'and your')
seq('n6',[(OC,(1200,700,1.05)),(OC,(1200,760,1.05)),(OC,(1200,760,1.0))],"there's a cup","there's a spoon")
seq('n7',[(OC,(1800,760,1.15)),(OC,(1200,800,.95))],'he puts')
seq('o2',[(OC,(1200,660,1.1),1)])
seq('n8',[(OC,(1880,760,1.45)),(D,(1420,640,2.0)),(OC,(1800,760,1.0))],"you've been",'and you')
# QA: Insert of the feet has no head; the memory of the fork is walked on the spot with a passing table; the piano player sits on her own stool on the board Ben lifts.
WAIVE.setdefault('HEAD_EDGE',set()).update(['c03_n2_03', 'c03_n3_01'])
WAIVE.setdefault('WALK_IN_PLACE',set()).update(['c03_n4_01'])
WAIVE.setdefault('SEAT_MISSING',set()).update(['c03_n4_03'])
WAIVE.setdefault('FEET_OFF_FLOOR',set()).update(['c03_n4_', 'c03_n5_01'])
WAIVE.setdefault('CUT_JUMP',set()).update(['c03_n1_02'])
WAIVE.setdefault('TEXT_OUT',set()).update(['c03_n3_01'])
WAIVE.setdefault('EDGE_CUT',set()).update(['c03_n3_01'])
WAIVE.setdefault('FEET_OFF_FLOOR',set()).update(['c03_n2_03'])  # he stands on the platform of a stepladder that is drawn under him
