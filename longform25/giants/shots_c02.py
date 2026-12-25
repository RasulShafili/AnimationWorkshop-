"""Birthday, the door, the splinter, the little town."""
import math
import gi_kit as q
from gi_kit import chapter,ramp as R,bell,local,oval,box,line,poly,text,K,M,P,Frame,_ink_shape,INK
B,RO,DA,MO='BEN','ROSIE','DAD','MOM'
T,KI,D,HD,HO='gi_table:day+empty','gi_kitchen:day','gi_door:day','gi_hill:dusk','gi_home:day'
def cake(c,x,g,k,t):
    with local(c,x,g,k):
        oval(c,0,0,560,44,INK,a=.28);oval(c,0,-16,540,48,'e6eef8',INK,6)
        box(c,-440,-300,880,280,'f7a9b8',40,6)
        for i in range(9):oval(c,-392+i*98,-292,54,56+i%3*18,'fff6ec','d9a9a0',4)
        box(c,-446,-352,892,86,'fff6ec',40,5)
        for i in range(7):oval(c,-360+i*120,-372,36,36,'e2453f',INK,4)
        box(c,-24,-640,48,290,'7fa4e6',8,4)
        for i in range(4):line(c,[(-24,-420-i*60),(24,-450-i*60)],'fff6ec',10)
        P.halo(c,0,-700,200,200,'ffd05a',.6);_ink_shape(c,'ffb13b','e2703a',(0,-790+12*math.sin(9*t)),(50,-720,40,-660,0,-650),(-40,-660,-50,-720,0,-790+12*math.sin(9*t)),lw=5)
def finger(c,x,y,k=1,who=RO,shake=0,mark=1):
    """giant fingertip lying on the table, tip to the left"""
    fill,edge,light=q.SKIN[who]
    with local(c,x+shake,y,k):
        box(c,-20,-230,1900,300,fill,150,7);_ink_shape(c,light,edge,(10,-190),(-30,-140,-20,-90,40,-80),(150,-70),(190,-110,180,-190,120,-206),(10,-190),lw=5)
        for a in (700,740):line(c,[(a,-190),(a+22,40)],edge,5,.6)
        oval(c,430,-222,90,24,'e2604f',a=.6*mark)
def draw(s,j,t,u):
    kw={};st=s.stage
    if st.startswith('gi_door'):kw=dict(marks_n=17 if j in (20,21,22) else 16,rosie=j in (18,19,20,21,22))
    with Frame(s,**kw) as f:
        if j==16:
            def chain(c):
                for i in range(17):
                    x=-20+i*152;y=170+120*math.sin(math.pi*(i%8)/7.5);c.save();c.set_line_width(22);K._rgb(c,('ef7259','8fd0b4','f7bd55','6d4a7c')[i%4]);c.arc(x,y,62,0,math.tau);c.stroke();c.restore()
            f.put(5,chain);f.put(1100,lambda c:cake(c,1330,1200,1,t))
            f.fig(B,'climb',1250,960-90*u,330,1,1101,emo='happy')
            q.face(f,RO,300,470,300,1,y=1050,emo='happy')
        elif j==17:
            f.on(B,'jump' if .3<t<1.0 else 'idle',(1180,1096-0*t),1,emo='happy')
        elif j==18:pass
        elif j==19:
            f.on(B,'idle',(1180,1096),1,emo='smile',over=lambda p:dict(p,look=(.4,-1)))
        elif j==20:
            def look(c):
                pass
            q.face(f,DA,1720,760,420,-1,y=1300,feeling=None,emo='happy' if t<1.3 else 'surprise',look=(-.9,.2))
            f.on(B,'idle',(1180,1096),1,emo='happy',over=lambda p:dict(p,look=(.8,-.5)))
        elif j==21:
            q.face(f,DA,1700,620,400,-1,y=1100,emo='smile',look=(math.sin(2.3*t),-.8),after=lambda c,r:q.oval(c,1560,420+140*u,20,30,'9fdcf2','5aa0c8',4))
            f.put(1400,lambda c:thumb(c,900,820,1.9))
        elif j==22:q.face(f,B,1200,650,330,1,y=1200,feeling='tearful_smile')
        elif j==23:
            f.put(700,lambda c:q.lunchbox(c,560,1080,.7,R(t,.2,.9)))
            def sand(c):
                P.shade(c,1500,1220,560,34)
                for r in range(5):
                    for i in range(11):P.cube(c,1040+i*96+r*12-24,1080+r*36,64,i)
            f.put(1100,sand)
            f.on(B,'idle',(760,1230),1,feeling='understanding')
        elif j==24:
            q.face(f,B,1200,700,340,1,y=1200,emo='shame',look=(math.copysign(1,math.sin(2*t)),.3))
            f.put(2000,lambda c:q.lunchbox(c,1200,1560,.5))
        elif j==25:
            def alarm(c):
                P.halo(c,1960,300,500,420,'ff4a3a',.45*abs(math.sin(5*t)))
                box(c,1700,170,520,220,'241f38',26,6);text(c,1960,250,'SPLINTER!',92,'ff6a4a',w=470);text(c,1960,340,'thumb, left hand',46,'fff6dc')
            f.put(30,alarm);f.put(900,lambda c:line(c,[(1000,-40),(1000,1350)],'f1d9a8',16))
            f.fig(B,'hang_rope',990,350+870*R(t,.1,1.5),500,1,1230,emo='focused',after=goggles)
        elif j==26:
            f.put(900,lambda c:finger(c,500,1160,1.05,DA))
            f.put(1000,lambda c:q.splinter(c,950,935,.86,-.5))
            f.fig(B,'think',470,1230,560,1,1240,emo='focused',after=goggles)
        elif j==27:q.face(f,RO,1200,640,430,-1,y=1200,emo='scared',outfit=None)
        elif j==28:
            f.put(900,lambda c:finger(c,900,1160,1.05,RO,4*math.sin(23*t)));f.put(1000,lambda c:q.splinter(c,1350,935,.86,-2.6+.02*math.sin(23*t)))
            f.fig(B,'pull',900+6*math.sin(5*t),948,430,1,999,emo='smile',arms_front=True,reach=lambda p:{'l':(.27,-.47),'r':(.31,-.49)})
        elif j==29:
            y=R(t,.35,.5)
            f.put(900,lambda c:finger(c,680,1240,1.7,RO,30*bell(t,.35,.8),1))
            def out(c,r):                                              # the splinter stays in his hands, he falls back on the nail
                (a,b),(m,n)=r['hands']['l'][:2],r['hands']['r'][:2];e=.62*(1-y)-.55*y;q.splinter(c,(a+m)/2-28*math.cos(e),(b+n)/2-28*math.sin(e),1.34,e)
                for lab in 'lr':q.grasp(c,B,r,lab,1,k=.9)
            f.fig(B,'pull',680-40*y,914,620,1,1001,emo='focused' if t<.4 else 'happy',arms_front=True,reach=lambda p:{'l':(.27,-.47-.12*y),'r':(.31,-.49-.12*y)},body_roll=-.10-.22*y+.10*R(t,.8,1.3),after=out)
            if t>.35:f.put(1500,lambda c:[line(c,[(1410+150*math.cos(a),840+150*math.sin(a)),(1410+(200+240*R(t,.35,.8))*math.cos(a),840+(200+240*R(t,.35,.8))*math.sin(a))],'fff3b0',16,1-R(t,.7,1.1)) for a in [i*math.pi/5+math.pi for i in range(6)]])
        elif j==30:q.face(f,RO,1240,640,450,-1,y=1200,feeling='jaw_drop' if t>9 else 'quiet_anger')
        elif j==31:
            f.on(B,'idle',(1200,1230),1,feeling='proud_smug',over=lambda p:dict(p,arms_front=True,reach={'r':(.30,-.56)}),after=lambda c,r:(q.splinter(c,r['hands']['r'][0]-14,r['hands']['r'][1]+120,.95,-1.45),oval(c,r['hands']['r'][0],r['hands']['r'][1],17,16,'f2c9a4','995b42',3)))
            q.face(f,RO,2050,520,330,-1,y=900,feeling='quiet_anger')
        elif j==32:
            b=26*abs(math.sin(2.6*t))
            f.fig(DA,'walk',1200,2900-b,2500,-1,1100,emo='smile',after=pocket)
        elif j==33:
            f.on(B,'idle',(560,1230),1,feeling='jaw_drop');f.put(990,fireflies(t))
        elif j==34:
            def pinch(c,r):                                            # far boy between thumb and finger
                x,y=r['hands']['r'][:2];K.draw(c,'BOY',x+56,y+13,M.pose('walk',t,1,'BOY'),t,scale=48/K.height('BOY'))
                for pts in ([(x+2,y-8),(x+22,y-46),(x+66,y-52)],[(x+4,y+6),(x+30,y+26),(x+66,y+20)]):line(c,pts,'995b42',19);line(c,pts,'f2c9a4',13)
                oval(c,x,y,17,18,'f2c9a4','995b42',3);oval(c,x+4,y,13,13,'f2c9a4')
            f.on(B,'idle',(1130,1200),1,emo='surprise',over=lambda p:dict(p,reach={'r':(.27,-.80)},look=(.9,.1)),after=pinch)
        elif j==35:
            q.face(f,DA,1330,560,400,-1,y=1000,emo='scared' if t<1 else 'smile',look=(-.2,-1),after=lambda c,r:oval(c,1130,330+260*u,22,34,'9fdcf2','5aa0c8',4))
        elif j==36:q.face(f,B,1200,700,330,1,y=1000,feeling='listening' if False else None,emo='smile',face_roll=.06*math.sin(6*t)*(t<1.4))
        elif j==37:f.walk(B,(330,1230),(1900,1130),.2,emo='confident',after=pack)
def goggles(c,r):
    x,y,rr=r['head'][:3];d=1
    line(c,[(x-rr*.9,y-.02*rr),(x+rr*.9,y-.02*rr)],INK,rr*.16)
    for a in (.12,.72):oval(c,x+rr*a*d,y-.02*rr,rr*.30,rr*.30,'ffcf5a',INK,rr*.05,.75)
def pack(c,r):
    pass
def pocket(c,r):
    """Dad's shirt pocket with Ben in it"""
    x=1235;y=1000
    p=M.pose('idle',.5,-1,B);p.update(emo='happy',reach={'l':(-.17,-.60),'r':(.17,-.60)},look=(-.7,-.2));K.draw(c,B,x,y+330,p,.5,scale=560/K.height(B))
    box(c,x-190,y+20,380,470,'d2553f',26,7)
    for i in range(5):line(c,[(x-150+i*75,y+26),(x-150+i*75,y+480)],'8e2f2a',14)
    for i in range(5):line(c,[(x-186,y+100+i*86),(x+186,y+100+i*86)],'f3c08a',8)
    box(c,x-198,y+8,396,54,'b84433',18,6)
    for a in (-1,1):box(c,x+a*112-26,y-16,52,46,'f2c9a4',20,3)
def fireflies(t):
    return lambda c:[P.halo(c,(i*433+60*math.sin(t+i))%2400,820+(i*97)%330+20*math.sin(2*t+i),26,26,'ffe27a',.9*abs(math.sin(1.7*t+i))) for i in range(16)]
def thumb(c,x,y,k):
    fill,edge,light=q.SKIN['DAD']
    with local(c,x,y,k):
        box(c,-70,80,200,900,'d2553f',20,4);box(c,-84,66,228,44,'b84433',12,4)
        _ink_shape(c,fill,edge,(-60,80),(-70,0,-70,-60,-40,-80),(100,-84),(140,-60,130,40,110,80),(-60,80),lw=4)
        with local(c,-22,-60,1,-.08):box(c,-30,-150,62,180,fill,30,4);q._nail(c,0,-116,2.1,(fill,edge,light))
        for i in range(4):box(c,16,-78+i*40,112,38,fill,19,3)
seq=chapter(globals(),'c02',16,draw)
W=(1200,675,.8)
seq('n1',[(T,(1130,700,.84)),(D,(1180,850,1.4)),(D,(1000,560,.98)),(D,(1330,650,1.9))],('and every',),("rosie's",),('yours',))
seq('d1',[(D,(1420,760,.95),1)])
seq('n2',[(D,(1400,650,.88)),(D,(1200,700,1.35))],("you've",))
seq('n3',[(T,(1160,850,.98)),(T,(1200,760,1.35))],("you're seventeen",))
seq('n4',[(KI,(1330,700,.84)),(T,(1000,880,.98))],('nobody',))
seq('n5',[(T,(1200,650,1.05)),(T,(1350,820,1.05)),(T,(1200,720,.95))],("so you've",),('and you pull',))
seq('r1',[(T,(1240,650,.98),1)])
seq('b1',[(T,(1400,820,1.05),1)])
seq('n6',[(HD,(1200,980,.82)),(HD,(1130,830,1.0))],('far away',))
seq('b2',[(HD,(1200,880,1.35),1)])
seq('d2',[(HD,(1330,640,.95),1)])
seq('n7',[(HD,(1200,720,1.3)),('gi_hill:sunrise',(1200,800,.9))],('but the',))
# QA: Rosie's head is bigger than the picture; Ben stands on her thumb; slides down a string; Dad walks at giant scale with Ben in the pocket.
WAIVE.setdefault('HEAD_EDGE',set()).update(['c02_b1_01', 'c02_n1_01', 'c02_n1_02', 'c02_n3_02', 'c02_n4_01'])
WAIVE.setdefault('FEET_OFF_FLOOR',set()).update(['c02_n5_02'])
WAIVE.setdefault('WALK_IN_PLACE',set()).update(['c02_b2_01', 'c02_n6_01'])
WAIVE.setdefault('ARM_DIR',set()).update(['c02_n4_01'])
WAIVE.setdefault('EDGE_CUT',set()).update(['c02_n1_01', 'c02_n7_02'])
WAIVE.setdefault('CUT_JUMP',set()).update(['c02_n6_02'])
WAIVE.setdefault('TAIL_BEHIND',set()).update(['c02_d2_01'])
WAIVE.setdefault('CUT_GONE',set()).update(['c02_n2_01'])
WAIVE.setdefault('TAIL_BEHIND',set()).update(['c02_r1_01'])  # one face alone in the picture; a tail to the mouth would cross the eyes
WAIVE['FEET_OFF_FLOOR'].update(['c02_n5_03','c02_b2_01'])  # Ben stands on her thumbnail; the far boy between thumb and finger
WAIVE.setdefault('CUT_SIZE',set()).update(['c02_n5_03'])      # closer view of the same thumb
