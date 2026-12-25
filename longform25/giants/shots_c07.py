"""Monday morning: Rosie, the arrow, one hand to hold."""
import math
import gi_kit as q
from gi_kit import chapter,ramp as R,bell,local,oval,box,line,poly,text,K,M,P,Frame,_ink_shape,INK
B,O,RO,OM='BEN','OMAR','ROSIE','OMARMOM'
TD,TR,TH,HI='gi_town:day+bare','gi_town:day+river','gi_town:day+high','gi_hill:day'
TS,RX,HX='gi_town:day+smash','gi_town:day+riverx','gi_town:day+highx'                  # after the scream: no windows, no arrow on the tower
C=(1200,675,.8)
def roofs(c,y=1120,k=.8,br=False):
    for i in range(9):P.house(c,-120+i*300,y+420,260,(380+i%3*46)*k,('fffaf0','f8e6cc','e6eef8')[i%3],('ef7259','3566b8','d95f4c')[i%3],'day',seed=i,door=False,broken=br)
def rosie(f,cx,cy,r,d=1,y=900,**kw):q.face(f,RO,cx,cy,r,d,y=y,outfit='pyjama',**kw)
def tears(t,k=1,d=1):
    """two streams of big drops, for after="""
    def go(c,rig):
        x,y,h=rig['head'][:3]
        for s in (-.12,.62):
            for i in range(3):
                v=(t*.75+i/3+s)%1;a=x+d*s*h;b=y+.25*h+1.15*h*v
                _ink_shape(c,'8fdcf6','4fa0c8',(a,b-.16*h*k),(a+.10*h*k,b,a+.07*h*k,b+.09*h*k,a,b+.09*h*k),(a-.07*h*k,b+.09*h*k,a-.10*h*k,b,a,b-.16*h*k),lw=5);oval(c,a-.025*h*k,b+.01*h,.016*h*k,.03*h*k,'ffffff')
    return go
def sitting(f,t,x=1300,g=1230,h=1500,d=-1,y=930,**kw):
    f.fig(RO,'sit_floor',x,g,h,d,y,outfit='pyjama',**kw)
def folk(f,mv,emo,xs,y=1215,d=1,t0=0,look=None):
    W=('BAKER','MAYOR',OM,'KEEPER','PIANO',O,'BOY')
    for i,x in enumerate(xs):
        f.on(W[i%7],mv,(x,y+i%2*34),d if d else (1 if x<1200 else -1),emo=emo,t=f.t+t0+i*.27,over=(lambda p:dict(p,look=look)) if look else None)
def draw(s,j,t,u):
    kw={}
    if j==125:kw=dict(water=1330-150*R(t,0,2.6))
    if j==122:kw=dict(water=1330-170*R(t,.2,3.2))
    if j==126:kw=dict(water=1190)
    if j in (129,133,143):kw=dict(water=1190)
    if j in (128,130,135,136,138,142):kw=dict(water=1205)
    with Frame(s,**kw) as f:
        if j==115:
            rosie(f,1210,430,360,1,y=900,emo='scared');f.put(1000,lambda c:roofs(c))
            def cup(c,d):
                box(c,1210+d*330-(0 if d>0 else 300),560,300,1200,'f3a6c8',50,6);_ink_shape(c,q.SKIN[RO][0],q.SKIN[RO][1],(1210+d*460,620),(1210+d*250,560),(1210+d*200,470,1210+d*300,420,1210+d*360,470),(1210+d*520,560),(1210+d*460,620),lw=6)
            def wash(c):
                line(c,[(140,880),(980,900)],INK,5)
                for i in range(6):
                    a=190+i*130-1500*R(t,.2+i*.1,2.2);b=890-330*R(t,.2+i*.1,2.2);box(c,a,b,90,110,('fffef8','ef7259','f7bd55','8fd0b4')[i%4],8,4)
            f.put(1100,wash)
        elif j==116:
            def bridge(c):
                c.save();c.set_fill_rule(1);c.rectangle(-40,-40,2500,1450);c.move_to(420,1400);c.line_to(420,760);c.curve_to(420,60,1980,60,1980,760);c.line_to(1980,1400);c.close_path();K._rgb(c,'c9b08a');c.fill_preserve();K._rgb(c,INK);c.set_line_width(8);c.stroke();c.restore()
                for i in range(15):
                    a=math.pi*(i+.5)/15;line(c,[(1200-800*math.cos(a),760-540*math.sin(a)),(1200-960*math.cos(a),760-690*math.sin(a))],'8d7550',7)
            f.put(1000,bridge)
            def up(c):
                r=300;y=250+90*R(t,.2,.7)
                with local(c,1200,y,1,math.pi):
                    p=M.pose('idle',.4,1,RO);hx,hy,hr=M.probe(RO,0,0,p,.4,1)['head'];k=r/hr;p=M.pose('idle',t,1,RO);p.update(emo='surprise',look=(.3+.7*math.sin(2.4*t),0));f.s.rigs[RO]=K.draw(c,RO,-hx*k,-hy*k,p,t,scale=k,**q.PJ)
            f.put(990,up)
            for i in range(5):f.put(995,lambda c,i=i:duck(c,1200+(i-2)*190+(i-2)*260*R(t,.7,1.6),1130+i%2*60,1 if i>1 else -1,t))
        elif j==117:
            lift=230*R(t,.35,1.3)
            f.put(880,lambda c:P.church(c,1400,1180,1050,lift,arrow=t<1.75))
            if t>1.75:f.put(1210,lambda c:P.gold_arrow(c,1505+60*(t-1.75),150+1050*R(t,1.75,2.4),1.2,3*(t-1.75)))
            def grab(c):
                for x,m in ((860,-1),(1240,1)):
                    with local(c,x,1180-690-lift+120,.8):c.scale(m,1);q.hand_down(c,0,0,1,RO,.2,'f3a6c8')
            f.put(870,grab)
            def choir(c):
                k=R(t,1.0,1.3)
                for i,w in enumerate(('PIANO','BOY',OM,'KEEPER')):
                    x=840+i*150;c.save();c.rectangle(740,200,670,545);c.clip();p=M.pose('idle',t+i,1,w);p.update(emo='surprise',look=(0,-1));K.draw(c,w,x,960-k*0+120*(1-k),p,t,scale=330/K.height(w));c.restore()
            f.put(881,choir)
        elif j==118:
            a=R(t,.55,.8)
            f.put(900,lambda c:P.gold_arrow(c,1240,1040+14*a,1.9,math.pi-.16));f.put(1000,lambda c:q.leg(c,1190,1070-900*(1-a),2.0,'pj',1,toe=.1))
            if t>.8:f.put(1400,lambda c:[line(c,[(1240+330*math.cos(v),1050+200*math.sin(v)),(1240+(400+260*R(t,.8,1.1))*math.cos(v),1050+(240+170*R(t,.8,1.1))*math.sin(v))],'fff3b0',20,1-R(t,1.1,1.5)) for v in [i*.7 for i in range(9)]])
        elif j==119:rosie(f,1200,600,400,1,y=1000,look=(.2,1),**(dict(feeling='wail',after=tears(t)) if t>1.3 else dict(emo='surprise')))
        elif j==120:
            a=R(t,.0,.5);sitting(f,t,1250,700+470*a,1450,-1,930,feeling='wail',after=tears(t,.9,-1))
            f.put(1000,lambda c:(P.grad(c,0,1010,2400,170,'4aa8d8','9adcf0'),q.splash(c,1250,1080,t-.42,1.5,22),box(c,-20,1170,2440,40,'e3d0ae',4,4)))
            if t>.5:f.put(1300,lambda c:q.P.flood(c,1330-190*bell(t,.5,2.6),t))
        elif j==121:rosie(f,1150,560,430,1,y=1000,feeling='wail',after=tears(t,1.4));f.put(1100,lambda c:(roofs(c,1200,.7)))
        elif j==122:
            f.put(1235,lambda c:[box(c,(300+i*520+70*t)%2500-100,1120+14*math.sin(2*t+i),120,90,'4f9c86',12,4) for i in range(4)])
            for i,(w,x) in enumerate((('BAKER',900),('MAYOR',300),(OM,-500),('KEEPER',-1400),('PIANO',-2300),(O,-3100),('BOY',-3700))):f.walk(w,(x,1170+i%3*24),(3000,1170+i%3*24),-.2,gait='run_scared',emo='scared')
        elif j==123:
            a=8*math.sin(20*t);f.put(900,lambda c:q.sole(c,1960,560,1.05,1,.5*math.sin(17*t)))
            for i,w in enumerate(CROWD_):f.on(w,'pull',(250+i*220,1192),-1,emo='focused',t=t+.13+i*.17)
            def rope(c):
                x,y=1990+a*.4,762
                for w,col in ((26,'7a5a2c'),(18,'c09a5c')):line(c,[(x,y),(1300,930),(200,960),(-60,962)],col,w)
                for i in range(3):c.save();c.translate(x+6-i*6,y-22+i*20);c.rotate(.3);c.scale(1,.42);c.arc(0,0,30,0,math.tau);c.restore();c.save();c.set_line_width(15);K._rgb(c,'7a5a2c');c.stroke_preserve();c.set_line_width(10);K._rgb(c,'c09a5c');c.stroke();c.restore()
            f.put(1300,rope)
            for i in range(5):f.on(('BAKER','KEEPER',OM,'MAYOR',O)[i],'pull',(360+i*220,1225+i%2*20),-1,emo='focused',t=t+i*.2)
        elif j==124:
            k=R(t,.35,.6);rosie(f,1210,420,360,1,y=900,feeling='jaw_drop')
            def wins(c):
                roofs(c,1090,.95,t>.35)
                if t>.35:
                    for i in range(46):
                        v=t-.35;x=(i*211)%2400+(i%5-2)*260*v;b=900+(i*61)%330-520*v+700*v*v;poly(c,[(x,b),(x+34,b+12),(x+12,b+40)],'d9f2fb',2,max(0,1-v*.6))
            f.put(1000,wins)
            f.put(890,lambda c:[ring(c,1290,540,300+900*((t*1.2+i*.33)%1),.5*(1-(t*1.2+i*.33)%1)) for i in range(3)])
        elif j==125:
            rosie(f,1700,420,330,-1,y=800,feeling='wail',after=tears(t,.9,-1))
            f.put(1200,lambda c:q.cannon(c,820,1250,1.5,.55,1));f.fig('MAYOR','idle',420,1255,600,1,1201,emo='angry',arms_front=True,reach=lambda p:{'r':(.34,-.62)},after=match_)
        elif j==126:
            f.fig(B,'run',150+720*t,1230,560,1,1230,emo='focused')
        elif j==127:q.face(f,B,1160,660,330,1,y=1200,emo='sad' if t<1.8 else 'focused',look=(.9,-.7) if t<1 else (-.9,.2) if t<1.8 else (0,.9))
        elif j==128:
            k=1.7;x0,g=900,1250;e=q.cannon_end(.42);ex,ey=x0+k*e[0],g+k*e[1];a=R(t,.3,1.3)
            f.put(1200,lambda c:q.cannon(c,x0,g,k,.42,1))
            if t<1.3:f.fig(B,'climb',ex-560+520*a,ey+300-250*a,480,1,1201,emo='focused')
            else:f.fig(B,'sofa',ex-70,ey+165,480,1,1201,emo='focused',look=(.4,-.2))
            f.fig('MAYOR','idle',330,1262,600,1,1202,emo='surprise')
        elif j==129:
            k=1.7;x0,g=700,1290;e=q.cannon_end(.42);ex,ey=x0+k*e[0],g+k*e[1]
            rosie(f,1890,400,300,-1,y=800,feeling='wail',after=tears(t,.8,-1))
            f.put(1200,lambda c:q.cannon(c,x0,g,k,.42,1));f.fig(B,'sofa',ex-60,ey+175,520,-1,1201,emo='shout',arms_front=True,reach=lambda p:{'l':(-.42,-.62+.03*math.sin(3*t)),'r':(.42,-.62-.03*math.sin(3*t+1))})
        elif j==130:folk(f,'idle','surprise',(330,640,950,1260,1570,1880,2130),1180,1,look=(.5,-1))
        elif j==131:
            up=R(t,.5,3.0)
            def body(c):
                with local(c,0,-1500+1500*up):
                    pass
            f.fig(RO,'idle',1200,1330+1000*up,2300,1,900,outfit='pyjama',emo='sad' if t<9 else 'sad',look=(-.2,.9),after=lambda c,r:teddy(c,r))
            f.put(1000,lambda c:roofs(c,830+400*up,.9,True));f.put(1001,lambda c:roofs(c,1130+100*up,.9,True))
        elif j==132:
            f.put(900,lambda c:q.leg(c,1650,1180,2.0,'pj',-1,toe=.12));f.put(1190,lambda c:P.flood(c,1165,t,.75))
            f.walk(B,(120,1230),(1150,1230),-.1,gait='run',emo='focused');f.put(1300,lambda c:P.flood(c,1262,t,.8))
        elif j==133:
            f.put(900,lambda c:q.sole(c,1200,470,1.5,1,.35*math.sin(19*t)))
            for d,x,y in ((-1,1244,806),(1,1266,716)):f.put(1900-d,lambda c,d=d,x=x,y=y:hand_on(c,x,y,d,t,1.75))
        elif j==134:rosie(f,1200,560,400,-1,y=1000,emo='sad',look=(-.3,.9),after=tear1);f.put(1100,lambda c:roofs(c,1240,.6,True))
        elif j==135:
            f.put(900,lambda c:q.sole(c,1880,640,.95,1,.2*math.sin(19*t)))
            hold(f,t,1880,640,.95,emo='smile' if t>1.6 else 'sad',look=(.5,-1))
        elif j==136:
            dx=16*math.sin(37*t)
            folk(f,'cower','scared',(420+dx,800+dx,1500+dx,2010+dx),1200,0)
            f.put(1400,lambda c:[poly(c,[(x:=(i*263)%2400,y:=(-100+(i*97)%300+700*((t*.9+i*.13)%1))),(x+54,y+8),(x+46,y+40),(x-6,y+30)],'ef7259',4) for i in range(12)])
        elif j==137:
            f.put(900,lambda c:q.fist(c,1200,1130,1.45,RO,.5+.5*math.sin(5*t)));f.put(1250,lambda c:P.flood(c,1215,t,.8))
        elif j==138:
            hold(f,t,1880,640,.95,emo='sad',look=(-.9,-.3) if t>.5 else (.6,-.5));f.put(900,lambda c:q.sole(c,1880,640,.95,1,.4*math.sin(23*t)))
        elif j==139:
            f.put(900,lambda c:q.fist(c,1500,1120,1.5,RO,.8))
            a=R(t,1.4,1.9)
            if t<1.5:f.walk(O,(300,1240),(1130,1240),-.1,emo='focused')
            else:f.on(O,'idle',(1150,1240),1,emo='smile',over=lambda p:dict(p,arms_front=True,reach={'l':(.33,-.33),'r':(.36,-.47)}))
            f.put(1300,lambda c:P.flood(c,1240,t,.8))
        elif j==140:
            f.put(900,lambda c:q.fist(c,1500,1120,1.5,RO,.8))
            for w,x,s0 in ((O,1140,0),(OM,860,0),('BAKER',560,.4)):f.on(w,'idle',(min(x,x-500+700*max(0,t-s0)),1240),1,emo='focused' if w!=O else 'smile',over=lambda p,w=w:dict(p,arms_front=True,reach={'l':(.33,-.33),'r':(.36,-.47)} if w==O else {'l':(.33,-.50),'r':(.36,-.66)}))
            f.put(1300,lambda c:P.flood(c,1240,t,.8))
        elif j==141:
            f.put(900,lambda c:q.fist(c,1200,1120,1.5,RO,.6))
            W=[O,'BAKER','KEEPER','PIANO',OM,'MAYOR','BOY','Q'][:7]
            for i,(w,x) in enumerate(zip(W,(840,560,280,40,1600,1880,2160))):f.on(w,'idle',(x+4*math.sin(9*t+i),1215+i%2*30),1 if x<1200 else -1,emo='focused' if i%2 else 'smile',over=lambda p,x=x:dict(p,arms_front=True,reach={'l':((.32 if x<1200 else -.32),-.52),'r':((.35 if x<1200 else -.35),-.66)}))
            f.put(1300,lambda c:P.flood(c,1250,t,.8))
        elif j==142:
            f.put(900,lambda c:q.sole(c,1880,640,.95,1,.12*math.sin(15*t)));hold(f,t,1880,640,.95,emo='focused',look=(.5,-1))
        elif j==143:
            f.put(900,lambda c:q.sole(c,1700,560,1.35,1,.1*math.sin(15*t)));hold(f,t,1700,560,1.35,move='pull',emo='focused',body_roll=-.14)
        elif j==144:
            v=min(t,1.6);f.put(900,lambda c:P.gold_arrow(c,1100+240*v,900-620*v+300*v*v,3.6,-1.5+7*v))
            if t<.8:f.put(1000,lambda c:[line(c,[(600+260*math.cos(a),1150+260*math.sin(a)),(600+(330+500*R(t,0,.5))*math.cos(a),1150+(330+500*R(t,0,.5))*math.sin(a))],'fff3b0',26,1-R(t,.4,.8)) for a in [i*.62 for i in range(10)]])
        elif j==145:rosie(f,1240,560,430,-1,y=1000,feeling='quiet_anger',look=(-.4,.9));f.put(1100,lambda c:roofs(c,1240,.6,True))
        elif j==146:
            f.put(1200,lambda c:P.gold_arrow(c,1640,1240,2.0,.3));f.fig(B,'sit_floor',1130,1245,620,1,1201,emo='laugh',look=(.4,-.9));f.put(1300,lambda c:P.flood(c,1262,t,.7))
        elif j==147:
            rosie(f,1210,400,360,1,y=900,emo='laugh',mouth=.9);f.put(1000,lambda c:roofs(c,1100,.85,True))
            f.put(1200,lambda c:[hat(c,120+i*250+(i%3-1)*160*t,1010-(260+i%4*90)*R(t,.2+i*.03,1.5)+60*t*t,i,2.4*t+i) for i in range(10)])
        elif j==148:
            up=R(t,.3,2.0)
            f.put(890,lambda c:q.leg(c,760,1185,1.25,'pj',1));f.put(891,lambda c:q.leg(c,1500,1185,1.25,'pj',1))
            f.put(895,lambda c:P.gold_arrow(c,2050,1175,.01))
            def wat(c):
                P.grad(c,0,940+90*up,2400,240-90*up,'4aa8d8','9adcf0')
                for i in range(30):x=(i*331+420*t)%2500-60;y=965+90*up+(i*57)%(150-60*up);line(c,[(x,y),(x+90,y)],'e6fbff',6,.7)
                box(c,-20,1170,2440,40,'e3d0ae',4,4)
            f.put(1000,wat)
            folk(f,'cheer','happy',(300,1130,1960,2200),1240,0);f.put(1300,lambda c:P.flood(c,1230+160*up,t,.8*(1-.6*up)))
from cast import CROWD
CROWD_=[w for w in CROWD if ':kid' not in w][8:13]
def hold(f,t,sx,sy,k,move='idle',h=620,body_roll=0,**kw):
    """Ben in front of the sole, both hands round the pole of the arrow"""
    px,py=sx+k*(20+.3*62),sy+k*(236-.96*62)                       # middle of the pole
    ax,ay=.30,(py-1240)/h
    if body_roll:ax+=.10;ay-=.02
    f.fig(B,move,px-.30*h,1240,h,1,1201,arms_front=True,reach=lambda p:{'l':(ax-.01,ay+.045),'r':(ax+.01,ay-.03)},body_roll=body_roll,after=lambda c,r:[q.grasp(c,B,r,a,1,k=.85) for a in 'lr'],**kw)
def ring(c,x,y,r,a):c.save();c.set_line_width(18);K._rgb(c,'ffffff',a);c.arc(x,y,r,0,math.tau);c.stroke();c.restore()
def local_roofs(c,y):
    if y<1900:roofs(c,y,.9)
def match_(c,r):
    x,y=r['hands']['r'][:2];line(c,[(x,y),(x+44,y-46)],'c98a4e',8);P.halo(c,x+48,y-60,80,80,'ffb13b',.7);oval(c,x+48,y-62,13,22,'ff9a3c','e2703a',3)
def tear1(c,r):
    x,y,h=r['head'][:3];oval(c,x-.62*h,y+.34*h,.05*h,.08*h,'aee6f8','4fa0c8',5)
def teddy(c,r):
    x,y=r['hands']['r'][:2];k=r.get('h',2300)/2300
    with local(c,x,y+150*k,k*1.2):
        oval(c,0,120,96,120,'b98352',INK,7);oval(c,0,-30,86,80,'b98352',INK,7)
        for d in (-1,1):oval(c,d*66,-92,32,32,'b98352',INK,6);oval(c,d*92,90,34,56,'b98352',INK,6);oval(c,d*52,220,40,46,'b98352',INK,6);oval(c,d*28,-38,9,11,INK)
        oval(c,0,-8,30,24,'e8c79a',INK,4);oval(c,0,-16,10,8,INK)
def duck(c,x,y,d,t):
    with local(c,x,y+6*math.sin(6*t+x),1):
        c.scale(d,1);oval(c,0,0,66,36,'ffffff',INK,5);oval(c,54,-48,30,28,'4f9c86',INK,5);_ink_shape(c,'f7a83a',INK,(78,-52),(116,-42),(78,-34),(78,-52),lw=4);oval(c,62,-54,5,6,INK);line(c,[(-90,34),(100,34)],'effcff',7,.8)
def hat(c,x,y,i,a):
    with local(c,x,y,1,.3*math.sin(a)):
        col=('241f38','ef7259','f7bd55','4f9c86')[i%4];oval(c,0,0,86,20,col,INK,5);box(c,-50,-74,100,76,col,14,5);box(c,-50,-22,100,18,'fff6dc',2,2)
def hand_on(c,x,y,d,t,k=2.3):
    a=R(t,.1,.8)
    with local(c,x+d*(1-a)*260,y+(1-a)*160,k,d*-.5):
        box(c,-40,30,80,900,'2e65b6',18,3);box(c,-44,20,88,30,'3985e4',9,2)
        _ink_shape(c,'f2c9a4','995b42',(-36,30),(-46,-10,-40,-40,-24,-44),(26,-44),(44,-36,44,0,36,30),(-36,30),lw=2)
        for i in range(4):box(c,-34,-48+i*17,66,18,'f2c9a4',9,2)
seq=chapter(globals(),'c07',115,draw)
seq('r1',[(TH,(1200,680,.86),1)])
seq('n1',[(TR,(1200,700,.86)),('gi_town:day+edge',(1250,690,.82)),(TD,(1200,760,.86))],'she looks for you in','and then')
seq('n2',[(TH,(1200,660,.92)),(TR,C)],'and rosie')
seq('n3',[(TH,(1180,680,.88)),(TD,(1200,820,.95))],'it comes')
seq('n4',[(TR,(1150,760,.84)),(HX,(1200,690,.84)),(TS,(1130,760,.84))],'she screams','then the mayor')
seq('n5',[(TS,(1200,860,.95)),(TS,(1180,680,1.0)),(TS,(1150,790,.86))],'but you',('you climb',))
seq('b1',[(TS,(1230,740,.88),1)])
seq('n6',[(TS,(1200,800,1.0)),(HX,(1200,690,.9))],'and they see')
seq('n7',[(RX,(1150,800,.88)),(RX,(1200,680,.92))],'and you put')
seq('r2',[(HX,(1200,640,.95),1)])
seq('b2',[(RX,(1400,820,.98),1)])
seq('n8',[(TS,(1200,780,.92)),(RX,(1200,800,1.0)),(RX,(1400,820,.98))],'she needs','and yours')
seq('n9',[(RX,(1130,820,.95)),(RX,(1050,820,.92)),(RX,(1200,790,.84))],'then his','the whole')
seq('b3',[(RX,(1420,820,1.05),1)])
seq('b4',[(RX,(1300,780,1.0),1)])
seq('n10',[(HX,(1200,680,.9))])
seq('r3',[(HX,(1200,640,.95),1)])
seq('b5',[(RX,(1220,900,1.15),1)])
seq('n11',[(HX,(1200,690,.86)),(RX,(1200,760,.86))],'and she')
# QA: Rosie is a giant: upside down under the bridge, sitting in the river, bigger than the picture; the choir stands inside the church; the shaking street moves everybody; running people wade.
WAIVE.setdefault('HEAD_EDGE',set()).update(['c07_b1_01', 'c07_n11_01', 'c07_n1_01', 'c07_n2_02', 'c07_n4_02', 'c07_n4_03', 'c07_n6_02'])
WAIVE.setdefault('FEET_OFF_FLOOR',set()).update(['c07_n1_01', 'c07_n1_02', 'c07_n2_02'])
WAIVE.setdefault('CUT_JUMP',set()).update(['c07_n5_02', 'c07_n9_02', 'c07_n9_03'])
WAIVE.setdefault('CUT_LEVEL',set()).update(['c07_n5_03'])
WAIVE.setdefault('SLIDE_NO_STEPS',set()).update(['c07_n8_01', 'c07_n9_02'])
WAIVE.setdefault('CUT_SIDE',set()).update(['c07_n9_03'])
WAIVE.setdefault('CUT_GONE',set()).update(['c07_n5_03', 'c07_n9_03'])
WAIVE.setdefault('WALK_IN_PLACE',set()).update(['c07_n5_01'])
WAIVE.setdefault('FOOT_SLIDE',set()).update(['c07_n5_01'])
WAIVE.setdefault('TAIL_BEHIND',set()).update(['c07_r2_01'])  # one face alone in the picture; a tail to the mouth would cross the eyes
