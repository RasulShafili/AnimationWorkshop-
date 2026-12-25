"""Sunday evening: Mom comes. One little word."""
import math
import gi_kit as q
from gi_kit import chapter,ramp as R,bell,local,oval,box,line,poly,text,K,M,P,Frame,_ink_shape,INK
B,O,MO='BEN','OMAR','MOM'
TD,TE,TH,HD='gi_town:dusk','gi_town:dusk+edge','gi_town:dusk+high','gi_hill:dusk'
RING=[('BAKER',330),('PIANO',640),('MAYOR',1700),('KEEPER',2010)]
def roofs(c,y0=1010,k=1.):
    """a dark front row of roofs, to stand things behind"""
    for i in range(9):P.house(c,-120+i*300,y0+520,260,(400+i%3*50)*k,('fffaf0','f8e6cc','e6eef8')[i%3],('ef7259','3566b8','d95f4c')[i%3],'dusk',seed=i,door=False)
def draw(s,j,t,u):
    with Frame(s) as f:
        if j==85:
            a=R(t,.4,1.9)
            for i,(w,x) in enumerate(RING):f.on(w,'look_up' if t>1.1+i*.15 else 'idle',(x,1170+i%2*30),1 if x<1200 else -1,emo='surprise' if t>1.1 else 'smile')
            def shade(c):
                c.save();c.move_to(2460,-20);c.line_to(2460-3000*a,-20);c.line_to(2460-2500*a,1370);c.line_to(2460,1370);c.close_path();K._rgb(c,'241a48',.52);c.fill();c.restore()
                for x in (560,1880):
                    if x>2460-2700*a:P.halo(c,x,790,260,260,'ffd06a',.75)
            f.put(3000,shade)
        elif j==86:
            up=R(t,.7,2.6);D=1500*(1-up)
            # camera goes up along her: everything slides down together
            f.fig(MO,'idle',1230,1240+1500*up-0,2650,1,700,emo='sad',look=(0,.8),blink=bell(t,3,3.2))
            def near(c):
                with local(c,0,1500*up):
                    roofs(c,900);
                    for x in (980,1330):q.leg(c,x,1300-60,.62,'mom',1,toe=.9,h=700) if False else None
            f.put(1100,near)
        elif j==87:
            def bell_(c):
                sw=.02*math.sin(3*t)
                with local(c,1230,240,1,sw):
                    line(c,[(0,-300),(0,40)],'8d5a30',26);_ink_shape(c,'d9a441',INK,(-90,40),(-250,60,-190,420,-330,520),(330,520),(190,420,250,60,90,40),(-90,40),lw=9)
                    line(c,[(-150,150),(-230,440)],'ffe08a',22);box(c,-344,500,688,56,'b8801f',18,6);oval(c,0,590,60,60,'8d5a30',INK,6)
            f.put(1000,bell_)
            f.put(1100,lambda c:finger_side(c,1520+260*(1-R(t,.1,.7)),720))
        elif j==88:
            for i,(d,x) in enumerate(((1,860),(-1,1560))):f.put(1000+i,lambda c,d=d,x=x:mitt(c,x,900,d))
            f.put(999,lambda c:q.lunchbox(c,1210,1130+8*math.sin(2*t),.62))
        elif j==89:
            f.walk('KEEPER',(200,1130),(2700,1130),-.2,gait='run_scared');f.walk('PIANO',(2300,1140),(-200,1140),-.2,gait='run_scared')
            x=260+520*u;f.put(1230,lambda c:q.cannon(c,x+520,1250,1.7,.35,1))
            f.fig('MAYOR','push',x+10,1262,620,1,1240,emo='angry',arms_front=True,reach=lambda p:{'l':(.24,-.44),'r':(.29,-.42)});f.fig('BAKER','push',x-190,1255,640,1,1229,emo='scared',arms_front=True,reach=lambda p:{'l':(.24,-.58),'r':(.28,-.54)})
        elif j==90:
            f.on(O,'idle',(1500,1210),-1,emo='scared',over=lambda p:dict(p,reach={'r':(-.30,-.56),'l':(-.28,-.50)}));f.on(B,'idle',(1090,1210),1 if t>.5 else -1,emo='sad',over=lambda p:dict(p,look=(.2,.6)))
        elif j==91:
            for i,(w,x) in enumerate(RING):f.on(w,'idle',(x,1150+i%2*50),1 if x<1200 else -1,emo='surprise' if i%2 else 'neutral',over=lambda p,x=x:dict(p,look=(1 if x<1200 else -1,0)))
            f.on(O,'idle',(1480,1220),-1,emo='sad');f.on(B,'idle',(1130,1240),1,emo='sad',over=lambda p:dict(p,look=(math.sin(1.9*t),.2),reach={'l':(.02,-.56),'r':(.14,-.54)},arms_front=True),after=held)
        elif j==92:
            q.face(f,MO,1330,480,430,-1,y=800,emo='sad' if t<1.2 else 'happy' if t<1.35 else 'smile',look=(-.5,.8))
            f.put(1000,lambda c:roofs(c,1090,.9))
            f.put(1600,lambda c:back_ben(c,650,1420,2.3))
        elif j==93:q.face(f,B,1200,680,320,1,y=1200,emo='shame',look=(-.1,1),blink=.25)
        elif j==94:
            f.put(1000,lambda c:ear(c,t))
        elif j==95:q.face(f,MO,1230,650,390,-1,y=1200,emo='smile' if t<1.5 else 'sad',look=(-.4,.8),blink=bell(t,1.2,1.6))
        elif j==96:
            y=1090-190*(1-R(t,.2,1.7));up=R(t,2.3,3.4)
            f.put(700,lambda c:q.lunchbox(c,1190,y+20,.66))
            for d,x in ((1,820),(-1,1560)):f.put(701,lambda c,d=d,x=x:mitt(c,x-d*320*up,y-190-280*up,d))
        elif j==97:
            v=u;x=1050+560*v;g=1210-330*v;h=900*(1-.52*v)
            f.fig(MO,'sneak',x,g,h,1,1000,emo='sad',look=(.2,.8),reach=lambda p:{'l':(-.36,-.62+.03*math.sin(5*t)),'r':(.36,-.62-.03*math.sin(5*t))},after=shoes)
        elif j==98:
            def win(c):
                P.grad(c,0,0,2400,1350,'fff3e0','f3d9bd');k=6*math.sin(40*t)*(1-R(t,.5,1.5))
                box(c,620,170,1160,960,'fffdf6',10,8);P.grad(c,680,230,1040,840,'ee7a6a','ffd28a')
                poly(c,[(680,1070),(680,900),(1100,760),(1500,830),(1720,780),(1720,1070)],'6d7f5a',0)
                K.draw(c,MO,1330,850,M.pose('sneak',t,1,MO),t,scale=170/K.height(MO))
                for a in (0,1):
                    for b in (0,1):line(c,[(720+a*520+k,430+b*420),(880+a*520+k,280+b*420)],'ffffff',20,.6)
                P.rect(c,1180+k*.5,230,40,840,'fffdf6');P.rect(c,680,620+k*.5,1040,40,'fffdf6')
                for d,x in ((-1,470),(1,1790)):box(c,x,180,140,940,'3566b8',8,6);[line(c,[(x+20,250+i*90),(x+120,250+i*90)],INK,4,.4) for i in range(10)]
                box(c,580,1120,1240,60,'e6d4b4',8,6)
                for i in range(7):oval(c,720+i*160,1100,46,40,('ef7259','f7bd55','ffffff')[i%3],INK,4)
            f.put(1300,win)
def held(c,r):
    (a,b),(x,y)=r['hands']['l'][:2],r['hands']['r'][:2];m=(a+x)/2;n=max(b,y)+52;q.mug(c,m,n,1.25)
    for d in (-1,1):oval(c,m+d*78,n-44,20,26,'f2c9a4','995b42',2)
def finger_side(c,x,y):
    fill,edge,light=q.SKIN['MOM']
    box(c,x-120,y-62,1400,128,fill,64,8);q._nail(c,x-66,y-24,3.2,(fill,edge,light)) if False else None
    _ink_shape(c,light,edge,(x-104,y-36),(x-20,y-58),(x+20,y-50,x+20,y-10,x-10,y-6),(x-96,y-8),(x-116,y-16,x-114,y-28,x-104,y-36),lw=4)
    for a in (260,300):line(c,[(x+a,y-52),(x+a+14,y+56)],edge,5,.6)
    for i in range(3):box(c,x+560+i*16,y+50+i*84,900,96,fill,48,7)
def mitt(c,x,y,d):
    """giant hand holding the box side; fingers toward d"""
    fill,edge,light=q.SKIN['MOM']
    with local(c,x,y,1.2):
        c.scale(d,1);_ink_shape(c,'4f9f5d',INK,(-1500,-300),(-230,-80),(-230,140),(-1500,120),(-1500,-300),lw=7);box(c,-262,-96,70,250,'4f9f5d',18,6)
        _ink_shape(c,fill,edge,(-200,-80),(-90,-110,20,-90,40,-60),(60,60,20,140,-60,140),(-200,130),(-200,-80),lw=6)
        for i in range(4):box(c,-50,-76+i*52,210-abs(i-1)*16,48,fill,24,5)
        with local(c,-70,-90,1,-.55):box(c,-20,-26,190,52,fill,26,5)
def back_ben(c,x,y,k):
    """Ben seen from behind, soft, in the foreground"""
    with local(c,x,y,k):
        box(c,-130,-190,260,400,'2f6cc4',70,6);_ink_shape(c,'2459a8',INK,(-96,-190),(-80,-110,80,-110,96,-190),(-96,-190),lw=5)
        oval(c,0,-290,122,120,'5b3524',INK,6)
        for i in range(9):_ink_shape(c,'5b3524','3a2016',(-112+i*25,-330),(-120+i*28+6,-440+abs(i-4)*13),(-84+i*25,-340),lw=3)
def ear(c,t):
    fill,edge,light=q.SKIN['MOM']
    P.grad(c,0,0,2400,1350,'ee7a6a','ffc27a');oval(c,420,720,1300,1250,fill,edge,9)
    for i in range(11):
        x=-100+i*170;_ink_shape(c,'6a3e28','4a2818',(x,-60),(x+260,-60),(x+240,300,x+120,640+i%3*120,x+40-i*6,900-i*36),(x+70,500,x+30,200,x,-60),lw=5)
    _ink_shape(c,fill,edge,(1010,620),(880,260,1380,190,1420,560),(1440,820,1250,900,1230,1050),(1190,1180,1000,1120,1030,930),(1050,820,1040,700,1010,620),lw=10)
    _ink_shape(c,'d99a78',edge,(1110,640),(1050,400,1310,370,1320,570),(1330,760,1180,790,1160,940),(1120,900,1180,780,1110,640),lw=6)
    for i in range(3):
        v=(t*.8+i*.33)%1;c.save();c.set_line_width(14);K._rgb(c,'fff6dc',.8*(1-v));c.arc(2050-520*v,860-160*v,90+60*v,2.5,4.0);c.stroke();c.restore()
    text(c,2090,900,'no.',70,'fff6dc',a=1) if False else text(c,2090,900,'no.',76,'fff6dc')
def shoes(c,r):
    x,y=r['hands']['r'][:2];k=r.get('h',600)/600
    for d in (-1,1):
        with local(c,x+d*20*k,y+30*k,k*.55,.5*d):_ink_shape(c,'7a4a38',INK,(-30,-40),(20,-40),(30,-10,90,-10,96,16),(-34,16),(-30,-40),lw=5)
seq=chapter(globals(),'c05',85,draw)
C=(1200,675,.8)
seq('n1',[(TD,(1200,720,.86)),('gi_town:dusk+high',C),(TD,(1250,690,.95))],"it's mom",('on her toes',))
seq('n2',[(TE,(1200,860,1.0)),(TD,(1150,820,.95))],'people')
seq('o1',[(TD,(1290,830,1.35),1)])
seq('n3',[(TD,(1200,850,1.0)),(TH,(1200,690,.86))],"and it's")
seq('b1',[(TD,(1200,690,1.05),1)])
seq('n4',[(TH,(1240,690,.95)),(TH,(1220,660,1.0))],'but giants')
seq('n5',[(TE,(1200,760,.88)),(HD,(1250,760,.9)),(TD,(1200,680,.9))],'and she goes','not one')
# QA: Mom is a giant behind the houses and far away on the hill; two people push the cannon.
WAIVE.setdefault('HEAD_EDGE',set()).update(['c05_n1_02', 'c05_n3_02'])
WAIVE.setdefault('WALK_IN_PLACE',set()).update(['c05_n5_'])
WAIVE.setdefault('FEET_OFF_FLOOR',set()).update(['c05_n5_'])
WAIVE.setdefault('FOOT_SLIDE',set()).update(['c05_n5_'])
WAIVE.setdefault('SLIDE_NO_STEPS',set()).update(['c05_n2_02'])
WAIVE.setdefault('CUT_GONE',set()).update(['c05_n3_01'])
