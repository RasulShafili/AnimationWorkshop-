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
    """giant round hand lying on the table, tip to the left"""
    from la_hands import ball
    fill,edge,light=q.SKIN[who]
    with local(c,x+shake,y,k):
        box(c,300,-250,1700,330,q.SLEEVE[who],60,7)
        ball(c,190,-86,200,fill,7);box(c,350,-262,90,354,q.SLEEVE[who],30,7)
        oval(c,200,-250,74,22,'e2604f',a=.6*mark)

STEP=(790,3.52)                                                       # c02_17: he waits left of the planks and steps up on "climb"
def step_up(f,t):
    """one real step on the planks: front foot up, body over it, back foot after it, then two small steps to the marks"""
    a0,b0=STEP;LO,HI=1235,1096
    u=t-b0;hh=f.s.scale(LO)
    H=K.height(B,hh)
    x0=a0;x1=990
    k1=R(u,0,.34);k2=R(u,.24,.62);k3=R(u,.46,.82)                      # front foot, body, back foot
    if u>.84:
        f.walk(B,(x1,HI),(1180,HI),b0+.84,emo='smile');return
    x=x0+(x1-x0)*(.22*k1+.78*k2);y=LO+(HI-LO)*k2
    d=.055*H
    front=(x0+d+(x1-x0)*k1,LO+(HI-LO)*k1-.10*H*math.sin(math.pi*k1)*(1-.3*k1))
    back=(x0-d+(x1-x0)*k3,LO+(HI-LO)*k3-.12*H*math.sin(math.pi*k3))
    def over(p):
        return dict(p,_mq_air=True,face_yaw=.9,lean=.13*bell(u,.05,.85),look=(.6,.5 if u<.5 else -.5),
            ankles={'r':((front[0]-x)/H,(front[1]-y)/H-K.I._SOLE),'l':((back[0]-x)/H,(back[1]-y)/H-K.I._SOLE)},
            reach={'l':(-.20-.05*k2,-.42-.08*bell(u,.1,.8)),'r':(.22+.03*k2,-.46-.10*bell(u,.1,.8))})
    f.on(B,'idle',(x,y),1,emo='smile',over=over)
ENTRY=(1172,1034)                                                      # where the splinter goes into Rosie's hand (c02_28, c02_29)
PULL=lambda p:{'l':(.27,-.47),'r':(.31,-.49)}
def stuck(c,r,shake,out):
    """the splinter in both of Ben's hands: tip in the skin (out=0) .. free (out=1)"""
    (a,b),(m,n)=r['hands']['l'][:2],r['hands']['r'][:2];hx,hy=(a+m)/2,(b+n)/2
    ex,ey=ENTRY[0]+shake,ENTRY[1]
    oval(c,ex+14,ey,46,58,'e2604f',a=.42);oval(c,ex+8,ey,25,33,'d8463c',a=.6)
    ang=math.atan2(ey-hy,ex-hx)*(1-out)-.55*out
    c.save()
    if out<=0:c.rectangle(-100,-100,ex+101,2000);c.clip()               # the rest of the tip is inside the skin
    q.splinter(c,hx+348*math.cos(ang),hy+348*math.sin(ang),.85,ang+math.pi);c.restore()   # he holds the blunt end
    if out<=0:oval(c,ex+1,ey,5,15,'7d2a26')
    for lab in 'lr':q.grasp(c,B,r,lab,1,k=.9)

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
            f.walk(B,(70,1235),(STEP[0],1235),-.1,emo='smile',over=lambda p:dict(p,look=(.7,-R(t,1.7,2.2)))) if t<STEP[1] else step_up(f,t)
        elif j==18:
            f.walk(B,(1070,1096),(1180,1096),0,emo='smile',over=lambda p:dict(p,look=(-.5*R(t,.4,.7),-1)))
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
            give=R(t,0,.75);bx=560-150*(1-give)                        # Mom holds it out with both hands and sets it down
            f.put(700,lambda c:q.lunchbox(c,bx,1080,.7,1))
            f.put(599,lambda c:(c.save(),c.rectangle(-50,-50,2500,1058),c.rectangle(-50,1008,bx-290,130),c.clip()))         # she stands behind the table, her hand lies on it at the box
            q.face(f,MO,480-60*(1-give),420,300,1,y=600,emo='smile',look=(.8,.7),blink=bell(t,2.6,2.8),reach={'l':(-.13,-.60),'r':(.10,-.60)});f.put(601,lambda c:c.restore())
            def sand(c):
                P.shade(c,1500,1220,560,34)
                for r in range(5):
                    for i in range(11):P.cube(c,1040+i*96+r*12-24,1080+r*36,64,i)
            f.put(1100,sand)
            f.on(B,'idle',(960,1230),1,feeling='understanding')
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
        elif j==28:                                                    # he stands on the table and holds the blunt end the whole shot
            shake=4*math.sin(23*t);f.put(900,lambda c:finger(c,1130,1160,1.05,RO,shake,0))
            f.fig(B,'pull',745+5*math.sin(5*t),1235,430,1,1001,emo='smile',arms_front=True,reach=PULL,look=(.8,-.7*bell(t,.5,3.4)),after=lambda c,r:stuck(c,r,shake,0))
        elif j==29:                                                    # same table, same places: the splinter comes out, he stumbles back
            y=R(t,.35,.5);hop=bell(t,.38,.72);shake=20*bell(t,.35,.8)
            f.put(900,lambda c:finger(c,1130,1160,1.05,RO,shake,0))
            f.fig(B,'pull',745-70*R(t,.38,.72),1235-26*hop,430,1,1001,_mq_air=hop>0,emo='focused' if t<.4 else 'happy',arms_front=True,reach=lambda p:{'l':(.27,-.47-.12*y),'r':(.31,-.49-.12*y)},body_roll=-.22*y+.12*R(t,.8,1.3),after=lambda c,r:stuck(c,r,shake,y))
            if t>.35:f.put(1500,lambda c:[line(c,[(ENTRY[0]+70*math.cos(a),ENTRY[1]+70*math.sin(a)),(ENTRY[0]+(90+130*R(t,.35,.8))*math.cos(a),ENTRY[1]+(90+130*R(t,.35,.8))*math.sin(a))],'fff3b0',11,1-R(t,.7,1.1)) for a in [math.pi*(.62+i*.19) for i in range(5)]])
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
            def pinch(c,r):                                            # far boy looks as if he walks on Ben's hand
                x,y=r['hands']['r'][:2];K.draw(c,'BOY',x+4,y-15,M.pose('walk',t,1,'BOY'),t,scale=48/K.height('BOY'))
                from la_hands import ball;ball(c,x,y,19)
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
    from la_hands import ball
    for a in (-1,1):ball(c,x+a*112,y+8,28)
def fireflies(t):
    return lambda c:[P.halo(c,(i*433+60*math.sin(t+i))%2400,820+(i*97)%330+20*math.sin(2*t+i),26,26,'ffe27a',.9*abs(math.sin(1.7*t+i))) for i in range(16)]
def thumb(c,x,y,k):
    from la_hands import ball
    with local(c,x,y,k):
        box(c,-70,80,200,900,'d2553f',20,4)
        ball(c,30,-36,124,q.SKIN['DAD'][0],4);box(c,-84,66,228,44,'b84433',12,4)

CAM={
 'c02_17':[(0,900,880,1.12),(3.4,960,880,1.2),(4.7,1150,850,1.28),(5,1155,850,1.28)],     # with him to the step and up
 'c02_18':[(0,1000,560,.98),(3.43,1000,540,1.02)],
 'c02_23':[(0,1130,740,.86),(1.6,1130,740,.86),(4.97,1150,760,.90)],
 'c02_28':[(0,1080,930,1.30),(3.47,1010,1020,1.75)],                   # in on the two hands and the splinter
 'c02_29':[(0,1010,1020,1.75),(.36,1000,1025,1.84),(.75,1000,960,1.50),(1.8,975,955,1.56)],   # out with the jerk
}
move=q.camera_keys(CAM)
seq=chapter(globals(),'c02',16,draw)
W=(1200,675,.8)
seq('n1',[(T,(1130,700,.84)),(D,(900,880,1.12)),(D,(1000,560,.98)),(D,(1330,650,1.9))],('and every',),("rosie's",),('yours',))
seq('d1',[(D,(1420,760,.95),1)])
seq('n2',[(D,(1400,650,.88)),(D,(1200,700,1.35))],("you've",))
seq('n3',[(T,(1130,740,.86)),(T,(1200,760,1.35))],("you're seventeen",))
seq('n4',[(KI,(1330,700,.84)),(T,(1000,880,.98))],('nobody',))
seq('n5',[(T,(1200,650,1.05)),(T,(1080,930,1.30)),(T,(1010,1020,1.75))],("so you've",),('and you pull',))
seq('r1',[(T,(1240,650,.98),1)])
seq('b1',[(T,(1400,820,1.05),1)])
seq('n6',[(HD,(1200,980,.82)),(HD,(1130,830,1.0))],('far away',))
seq('b2',[(HD,(1200,880,1.35),1)])
seq('d2',[(HD,(1330,640,.95),1)])
seq('n7',[(HD,(1200,720,1.3)),('gi_hill:sunrise',(1200,800,.9))],('but the',))
# QA: Rosie's head is bigger than the picture; slides down a string; Dad walks at giant scale with Ben in the pocket.
WAIVE.setdefault('HEAD_EDGE',set()).update(['c02_b1_01', 'c02_n1_01', 'c02_n3_02', 'c02_n4_01'])
WAIVE.setdefault('WALK_IN_PLACE',set()).update(['c02_b2_01', 'c02_n6_01'])
WAIVE.setdefault('ARM_DIR',set()).update(['c02_n4_01'])
WAIVE.setdefault('EDGE_CUT',set()).update(['c02_n1_01', 'c02_n7_02'])
WAIVE.setdefault('CUT_JUMP',set()).update(['c02_n6_02'])
WAIVE.setdefault('TAIL_BEHIND',set()).update(['c02_d2_01'])
WAIVE.setdefault('CUT_GONE',set()).update(['c02_n2_01'])
WAIVE.setdefault('TAIL_BEHIND',set()).update(['c02_r1_01'])  # one face alone in the picture; a tail to the mouth would cross the eyes
WAIVE.setdefault('FEET_OFF_FLOOR',set()).update(['c02_b2_01'])  # the far boy between thumb and finger
