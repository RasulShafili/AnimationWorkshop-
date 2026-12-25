"""Sunday night: the sandwich."""
import math
import gi_kit as q
from gi_kit import chapter,ramp as R,bell,local,oval,box,line,poly,text,K,M,P,Frame,_ink_shape,INK
B,O,MO='BEN','OMAR','MOM'
TN,TE,BX,HM,HN='gi_town:night','gi_town:night+edge','gi_box:night','gi_home:dusk','gi_hill:night'
def lampglow(c,x=1200,y=560):P.halo(c,x,y,900,760,'ffd070',.30)
def scissors(c,x,y,k,open_,ang=0):
    with local(c,x,y,k,ang):
        for d in (-1,1):
            with local(c,0,0,1,d*(.08+.22*open_)):
                _ink_shape(c,'c9d6e0',INK,(0,-16),(-150,-26,-300,-14,-380,4),(-280,20,-120,20,0,16),(0,-16),lw=5)
                c.save();c.set_line_width(26);K._rgb(c,INK);c.arc(170,d*16,72,0,math.tau);c.stroke();c.set_line_width(16);K._rgb(c,'ef7259');c.arc(170,d*16,72,0,math.tau);c.stroke();c.restore();line(c,[(0,0),(100,d*8)],'c9d6e0',26)
        oval(c,0,0,14,14,'8d96b4',INK,4)
def party(f,t):
    for i in range(8):f.on(K_[i],('dance','cheer','clap','dance')[i%4],(190+i*290,1150+i%2*70),1 if i%2 else -1,emo='happy',t=t+i*.4)
    def lamps(c):
        for i in range(17):
            x=i*150;y=470+90*math.sin(math.pi*(i%8)/8);P.halo(c,x,y,70,70,('ffcf6a','ff9a80','a8e6c0')[i%3],.7);oval(c,x,y,22,28,('ffd86a','ef7259','8fd0b4')[i%3],INK,3)
        for a in (300,1330,1690,2040):
            for b in (0,1):P.rect(c,a+b*110,850,52,70,'ffd86a',.85)
    f.put(20,lamps)
from cast import CROWD
K_=[w for w in CROWD if ':kid' not in w][:8]
def draw(s,j,t,u):
    kw=dict() 
    with Frame(s,**kw) as f:
        if j==99:
            party(f,t);f.put(1241,lambda c:q.cannon(c,1180,1290,1.0,.3,1))
            f.fig('MAYOR','idle',860,1292,560,1,1242,emo='happy',body_roll=.12,reach=lambda p:{'l':(.24,-.52),'r':(.27,-.60)},arms_front=True)
            f.put(1300,lambda c:[q.P.poly(c,[(a:=(i*317+60*math.sin(t+i))%2400,b:=(i*173+260*t)%1350),(a+20,b+8),(a+8,b+24)],('ef7259','f7bd55','8fd0b4','fff6dc')[i%4],0) for i in range(44)])
        elif j==100:
            f.put(900,lambda c:(P.halo(c,1500,900,760,460,'ffcf6a',.18),q.lunchbox(c,1560,1130,1.0)))
            f.walk(B,(200,1210),(880,1210),-.1,gait='walk',emo='sad')
            f.walk(O,(-120,1230),(600,1230),-.1,emo='surprise',after=lant)
        elif j==101:
            k=R(t,.9,1.7)
            def inside(c):
                P.grad(c,0,0,2400,1350,'2a1420','5a2026');P.halo(c,1200,900,1100,600,'ffcf6a',.35)
                P.grad(c,0,980,2400,400,'cbb596','a8906e')
                box(c,-60,-600,2520,1312-620*k,'c9372f',30,9)
                P.rect(c,0,696-620*k,2400,14,'ffe7a8',.6)
            f.put(5,inside)
            for w,x,d in ((B,860,1),(O,1540,-1)):f.fig(w,'idle',x,1260,560,d,1200,emo='focused' if k<.6 else 'happy',arms_front=True,reach=lambda p:{'l':(-.17,-.98-.03*math.sin(20*t)*(1-k)),'r':(.17,-.98-.03*math.sin(20*t)*(1-k))})
        elif j==102:
            def city(c):
                P.grad(c,0,0,2400,1350,'e9dcc0','c9b490');P.halo(c,1200,675,1200,800,'ffd070',.4)
                for r in range(11):
                    for i in range(19):
                        x=60+i*128;y=40+r*122;box(c,x-46,y-46,98,98,'b9834c',8,3);box(c,x-50,y-52,94,94,'fae0b0',10,3)
                        oval(c,x-18,y-20,7,5,'d9a86a');oval(c,x+16,y+10,8,5,'d9a86a')
                box(c,-30,-30,2460,50,'c9372f',4,5)
                for (a,b,col,h) in ((1150,1010,'3985e4','5b3524'),(1290,1040,'3f9a55','231a17')):
                    oval(c,a+20,b+22,50,40,INK,a=.3);oval(c,a,b,56,34,col,INK,4);oval(c,a,b-6,32,32,h,INK,4)
            f.put(1300,city)
        elif j==103:q.face(f,O,1250,660,320,-1,y=1200,emo='surprise',look=(-.7,.8))
        elif j==104:
            def palm(c):
                q.flat_palm(c,1130,900,1.7,'BEN',1);P.cube(c,1120,912,330)
            f.put(1300,palm)
        elif j==105:snip(f,t)
        elif j==106:
            q.face(f,MO,1200,470,330,1,y=1100,emo='focused',look=(.1,1),arms_front=True,reach={'l':(-.10,-.60),'r':(.13,-.635)},after=spect);f.put(900,lambda c:lampglow(c))
            f.put(1400,lambda c:(box(c,-20,1130,2440,300,'e3a066',12,5),[P.cube(c,820+i*70,1180+i%2*24,56,i) for i in range(5)],snips(c,f.s.rigs[MO],.75,.5+.5*math.sin(7*t))))
        elif j==107:
            k=int(min(3,u*4));f.put(3,lambda c:P.season(c,k))
            f.seat(MO,'middle','sofa',d=1,emo='focused' if k<3 else 'smile',over=lambda p:dict(p,look=(.2,.9),reach={'l':(-.17,-.42),'r':(.22+.02*math.sin(8*t),-.47)},arms_front=True),after=lambda c,r:spect(c,r))
            f.put(1230,lambda c:([P.cube(c,800+i*46,956+i%2*12,34,i) for i in range(2+k*2)],snips(c,f.s.rigs[MO],.30,.5+.5*math.sin(8*t))));f.put(40,lambda c:lampglow(c,1200,620))
        elif j==108:
            # three ages, the same box
            v=u*3;k=int(min(2,v));w=(B if k==2 else 'LBEN');h=(300,430,600)[k];x=500+1500*(v-k)
            f.put(1000,lambda c:q.hand_down(c,430-200*min(1,(v-k)*2),760,.9,MO,.3,ang=-.35))
            f.fig(w,'run',x,1230,h,1,1200,emo='happy' if k<2 else 'confident',speed=1.1,reach=lambda p:{'r':(.22,-.40)},arms_front=True,after=lambda c,r:q.lunchbox(c,r['hands']['r'][0]+20,r['hands']['r'][1]+90*h/600+20,.17*h/600+.02))
        elif j==109:
            q.face(f,B,1120,640,320,1,y=1200,feeling='tearful_smile' if t>99 else 'ashamed');f.put(1300,lambda c:(line(c,[(1390,1290),(1530,1180)],INK,136),line(c,[(1390,1290),(1530,1180)],'3985e4',126),q.flat_palm(c,1710,1130,.62,B,1,arm=False),P.cube(c,1700,1144,215)))
        elif j==110:q.face(f,B,1200,660,330,1,y=1200,feeling='sob',look=(.1,.3),after=q.streams)
        elif j==111:
            f.on(O,'idle',(1200,1230),1,emo='sad',over=lambda p:dict(p,look=(.7,.7),reach={'r':(.24,-.46)}),after=lant);f.on(B,'idle',(760,1230),-1,feeling='ashamed')
        elif j==112:
            q.face(f,O,1180,680,320,1,y=1200,emo='sad',look=(.9,-.5),arms_front=True,reach={'r':(.27,-.80)},after=lambda c,r:(q.lantern(c,r['hands']['r'][0],r['hands']['r'][1]+75,2.4),q.grasp(c,O,r,'r',1)))
        elif j==113:
            f.put(5,q.town_lights);f.walk(B,(420,1240),(2400,1100),-.1,emo='sad',after=lant)
        elif j==114:
            f.on(B,'look_up' if t>.7 else 'walk',(620+40*min(t,.7),1240),1,emo='surprise' if t>.7 else 'sad',after=lant)
            x=-500+2130*R(t,.35,1.9);y=1130-900*bell(t,.35,1.9)
            f.put(1300,lambda c:(q.leg(c,x,y+80,1.7,'pj',1,toe=-.4*bell(t,.35,1.9)),))
            if t>1.85:f.put(1301,lambda c:q.FX.dust(c,1640,1210,t-1.85,420))
def snips(c,r,k,open_,a=-.32):
    """nail scissors in Mom's right hand, blades to the left and down"""
    x,y=r['hands']['r'][:2];scissors(c,x-170*k*math.cos(a),y-170*k*math.sin(a),k,open_,a);q.grasp(c,MO,r,'r',-1)
def lant(c,r):
    x,y=r['hands']['r'][:2];q.lantern(c,x,y+10,.9);oval(c,x,y,15,14,'f2c9a4','995b42',2)
def spect(c,r):
    x,y,h=r['head'][:3];a=.30
    for d in (-.18,.62):
        c.save();c.set_line_width(h*.05);K._rgb(c,'c9a24a');c.arc(x+d*h,y+.02*h,h*.29,0,math.tau);c.stroke();c.restore()
    line(c,[(x+.11*h,y),(x+.33*h,y)],'c9a24a',h*.05)
def snip(f,t):
    k=(t*1.6)%1
    def g(c):
        P.grad(c,0,0,2400,900,'f0b56a','f7cf8a');box(c,-20,860,2440,560,'e3a066',12,6);P.grain(c,0,880,2400,470,'9c5a34',7,3,.4);P.halo(c,1200,500,1100,700,'fff0b0',.35)
        P.shade(c,900,1140,560,40);P.cube(c,800,1130,560)
        for i in range(6):P.cube(c,1500+i*140,1160+i%2*70,110,i)
        v=k;box(c,430-60*v,560+560*v*v,120,46,'a8703a',14,4) if t>.3 else None
        scissors(c,1160,700,1.35,1-abs(2*k-1),.18)
        fill,edge,light=q.SKIN['MOM']
        with local(c,1500,770,1.5,.18):
            box(c,60,-40,900,190,'4f9f5d',30,5);_ink_shape(c,fill,edge,(90,-60),(20,-90,-60,-70,-70,-20),(-60,60,0,140,90,140),(90,-60),lw=5)
            for i in range(3):box(c,-90,-60+i*58,150,50,fill,25,4)
    f.put(1300,g)
seq=chapter(globals(),'c06',99,draw)
C=(1200,675,.8)
seq('n1',[(TN,(1200,760,.88)),(TE,(1080,790,.9))],'you go')
seq('n2',[(BX,(1200,720,.9)),(BX,(1200,720,.9))],'in four')
seq('o1',[(BX,(1250,660,1.1),1)])
seq('n3',[(BX,(1200,760,.92)),(HM,(1150,760,.9)),('gi_home:dusk+bare',(1200,690,.92))],'the crust','her hands')
seq('n4',[(HM,(1200,650,1.0)),('gi_table:day+empty',(1200,850,.9))],"that's six")
seq('n5',[(BX,(1200,700,.95))])
seq('b1',[(BX,(1200,680,1.1),1)])
seq('n6',[(BX,(1000,860,1.1)),(BX,(1250,680,.95))],'then he')
seq('n7',[(HN,(1200,820,.95)),('gi_hill:sunrise',(1150,760,.86))],'but halfway')
# QA: They walk in from outside; Ben grows up in one shot; a new place on the same hill.
WAIVE.setdefault('FEET_OFF_FLOOR',set()).update(['c06_n1_02'])
WAIVE.setdefault('POP',set()).update(['c06_n4_02'])
WAIVE.setdefault('CUT_JUMP',set()).update(['c06_n7_02'])
WAIVE.setdefault('CUT_GONE',set()).update(['c06_n6_01', 'c06_n6_02'])
WAIVE.setdefault('TAIL_BEHIND',set()).update(['c06_o1_01'])  # one face alone in the picture; a tail to the mouth would cross the eyes
