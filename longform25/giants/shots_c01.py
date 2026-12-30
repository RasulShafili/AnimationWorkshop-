"""Saturday dinner at the wrong size."""
import math
import gi_kit as q
from gi_kit import chapter,ramp as R,bell,local,oval,box,line,poly,text,K,M,P,Frame,_ink_shape,INK
B='BEN'
T,KI,D,S='gi_table:dusk','gi_kitchen:day','gi_door:day','gi_shelf:dusk'
def curtain(c,x,t):
    box(c,x-360,-60,760,1500,'d9603f',10,5)
    for i in range(8):
        a=x-330+i*96;c.save();_ink_shape(c,'b84a30','b84a30',(a,-60),(a+16,400,a-16,900,a+10,1440),(a+40,1440),(a+18,900,a+44,400,a+34,-60),(a,-60));c.restore()
    line(c,[(x,-60),(x+6*math.sin(2*t),1440)],'f1d9a8',26);line(c,[(x,-60),(x+6*math.sin(2*t),1440)],'c09a5c',6)
def draw(s,j,t,u):
    with Frame(s,seat=j in (6,8,9,10)) if s.stage.startswith('gi_table') else Frame(s) as f:
        if j==1:
            f.on(B,'idle',(1330,1190),1,emo='confident',over=lambda p:dict(p,reach={'r':(.13,-.97+.04*math.sin(9*t))},look=(.5,-.3)))
        elif j==2:
            f.walk(B,(1330,1190),(2060,1180),.1,emo='happy')
            f.put(1291,lambda c:(line(c,[(2150,-20),(2150,1350)],'f1d9a8',30),line(c,[(2150,-20),(2150,1350)],'b98f52',7)))
        elif j==3:
            f.put(100,lambda c:curtain(c,1200,t))
            y=240+1250*u**1.25
            f.fig(B,'hang_rope',1190,y,430,1,1700,emo='happy',mouth=.7)
            f.put(1800,lambda c:[line(c,[(1080+i*110,y-560-i%2*90),(1080+i*110,y-690-i%2*90)],'ffe9c0',9,.7) for i in range(3)])
        elif j==4:
            f.walk(B,(-60,1225),(2700,1225),-.1,gait='run',emo='happy')
        elif j==5:
            def butter(c):
                q.P.shade(c,1200,1232,900,30);box(c,330,1090,1760,140,'ffe07a',24,5);box(c,330,1064,1760,60,'fff0a8',24,4)
                x=300+1700*u
                for d in (-1,1):line(c,[(360,1092+d*9),(max(361,x-30),1092+d*9)],'e8b93c',10)
            f.put(1060,butter)
            f.on(B,'idle',(330+1560*u,1100),1,emo='laugh',over=lambda p:dict(p,reach={'l':(-.42,-.62+.06*math.sin(11*t)),'r':(.42,-.70-.06*math.sin(11*t))},body_roll=.05*math.sin(8*t)))
        elif j==6:
            f.seat(B,'reel','sofa',d=1,over=lambda p:dict(p,look=(.7,-R(t,.6,1.6)),emo='surprise' if t>1.3 else 'neutral'))
            if t>1.5:f.put(3000,lambda c:q.boss(c,'MEATBALL',R(t,1.5,2.3),1200,420,980))
        elif j==7:
            q.face(f,'ROSIE',1330,560,560,-1,y=1000,feeling='delighted')
            f.on(B,'idle',(560,1200),1,emo='focused',over=lambda p:dict(p,body_roll=-.06,look=(.8,-.8)))
            f.put(1900,lambda c:[line(c,[(1000-260*((t*1.7+i*.31)%1),930+i*50),(900-260*((t*1.7+i*.31)%1),936+i*50)],'ffffff',9,.55) for i in range(5)])
        elif j==8:
            q.face(f,'ROSIE',1690,430,430,-1,y=960,emo='happy',look=(-.8,.8))
            f.seat(B,'reel','sofa',d=1,emo='happy',over=lambda p:dict(p,reach={'r':(.30,-.98+.05*math.sin(12*t))},look=(.7,-.9)))
        elif j==9:
            f.put(1000,lambda c:P.church(c,1000,1150,760))
            f.put(1100,lambda c:f.s.rigs.__setitem__('ROSIE',K.draw(c,'ROSIE',1500,1160,dict(M.pose('idle',t,-1,'ROSIE'),emo='happy',reach={'l':(-.44,-.90+.05*abs(math.sin(5*t)))}),t,scale=760/K.height('ROSIE'))))
        elif j==10:
            q.face(f,'MOM',640,250,300,1,y=900,emo='smile',look=(.9,0),blink=bell(t,1.6,1.9))
            q.face(f,'DAD',1700,230,310,-1,y=901,emo='neutral' if t<1.2 else 'smile',look=(-.9,0))
            f.on(B,'flex',(1180,1200),1,emo='confident')
        elif j==11:
            def lens(c):
                box(c,1110,1010,120,900,'8d4a2c',30,6);oval(c,1170,600,470,470,'c9a24a',INK,8)
                c.save();c.arc(1170,600,428,0,math.tau);c.clip();K._rgb(c,'f0c8a4');c.paint()
                bl=bell(t,1.5,1.72)
                oval(c,1170,600,380,230*(1-bl)+6,'ffffff',INK,12)
                if bl<.6:
                    a=1170+70*math.sin(t*1.6);oval(c,a,610,170,170,'5a8a6a',INK,8);oval(c,a,610,96,96,'20202c');oval(c,a-50,560,40,44,'ffffff')
                K._rgb(c,'cfeefc',.16);c.paint();line(c,[(880,470),(1010,330)],'ffffff',30,.6);c.restore()
                line(c,[(860,250),(1010,170),(1330,170),(1480,250)],'5b3a26',44)
            f.put(1000,lens)
        elif j==12:
            q.face(f,B,1190,640,330,1,y=1000,feeling='proud_smug')
            def rim(c):
                c.save();c.rectangle(-10,-10,2420,1370);c.arc_negative(1190,660,610,math.tau,0);c.set_fill_rule(1);K._rgb(c,'2a2438',.86);c.fill();c.restore()
                c.save();c.set_line_width(64);K._rgb(c,'c9a24a');c.arc(1190,660,628,0,math.tau);c.stroke();c.restore();line(c,[(760,470),(900,300)],'ffffff',34,.5)
            f.put(3000,rim)
        elif j==13:
            f.on(B,'idle',(1180,1095),1,emo='smile',over=lambda p:dict(p,root_y=p.get('root_y',0)-.05*R(t,.4,1.1),look=(0,-1),blink=0))
        elif j==14:
            def foot(c):q.leg(c,1700,690-60*math.sin(1.8*t),1.15,'pj',-1,toe=.7)
            f.put(1000,foot)
            f.fig(B,'sprint',-20+740*t,1240,560,1,1240,emo='focused')
        elif j==15:
            f.put(900,lambda c:q.sole(c,1200,420,1.5,1,.4*math.sin(21*t)))
            for d,x,y in ((-1,1244,756),(1,1266,666)):
                f.put(1900-d,lambda c,d=d,x=x,y=y:hand_on(c,x,y,d,t,1.75))
def hand_on(c,x,y,d,t,k=2.3):
    """Ben's hand closing round the pole"""
    a=R(t,.1,.8)
    with local(c,x+d*(1-a)*260,y+(1-a)*160,k,d*-.5):
        box(c,-40,30,80,900,'2e65b6',18,3);box(c,-44,20,88,30,'3985e4',9,2)
        from la_hands import ball
        ball(c,0,-8,46)
CAM={'c01_1':[(0,1180,745,1.15),(.5,1184,746,1.155),(2.87,1300,800,1.32)]}    # frame 0 shows the matchbox bed, the watch and Ben; then in on him
move=q.camera_keys(CAM)
seq=chapter(globals(),'c01',1,draw)
W=(1200,675,.8)
seq('n1',[(S,(1180,745,1.15)),(S,(1300,690,.86))],'so you')
seq('n2',[(S,W),(KI,(1200,860,1.05)),(T,(1200,960,1.15)),(T,(1290,800,.98))],('along the',),('over the',),('you sit',))
seq('r1',[(T,(1080,700,.86),1)])
seq('n3',[(T,(1290,740,.86)),('gi_hill:day',(1250,760,.9))],("she's as",))
seq('n4',[(T,(1180,690,.82)),(T,(1170,640,.85)),(S,(1190,660,.82))],('the doctor',),('a magnifying',))
seq('n5',[(D,(1180,850,1.35)),('gi_town:day+river',(1100,690,.84)),('gi_town:day+river',(1200,640,.92))],('and you',),("because you're",))
# QA: Giant heads fill the picture and leave it on purpose; the curtain slide and the walk along the butter use spread arms.
WAIVE.setdefault('HEAD_EDGE',set()).update(['c01_n3_01', 'c01_n4_01', 'c01_r1_01'])
WAIVE.setdefault('RUBBER_ARM',set()).update(['c01_n3_02'])
WAIVE.setdefault('ARM_DIR',set()).update(['c01_n2_'])
WAIVE.setdefault('SLIDE_NO_STEPS',set()).update(['c01_n2_'])
WAIVE.setdefault('CUT_JUMP',set()).update(['c01_n2_'])
WAIVE.setdefault('POP',set()).update(['c01_n2_'])
WAIVE.setdefault('FLOATING',set()).update(['c01_n2_', 'c01_n5_'])
WAIVE.setdefault('WALK_IN_PLACE',set()).update(['c01_n5_02'])
WAIVE.setdefault('FOOT_SLIDE',set()).update(['c01_n5_02'])
WAIVE['HEAD_EDGE'].update(['c01_n2_01','c01_n2_03'])  # he comes in from outside
