from si_kit import *
from shots_c02 import first_ask
G=globals()
HD='si_harbour:day';TD='si_town:day';SD='si_steps:day';SS='si_steps:day+side';Y=1195
def wave(f):
    f.town([(330+175*i,1165) for i in range(11)],['cheer','clap','laugh'],lambda i:1 if i<5 else -1,1,emo='happy')
    for i,n in enumerate(P.KIDS):f.on(n,(280+178*i,1245+10*(i%2)),('cheer','jump','laugh')[i%3],1 if i<5 else -1,emo='happy',name=n,t=f.t+.1*i)
def basket(f):
    who=P.TOWN[2]
    def b(c,r):
        (a,q),(p,w)=r['hands']['l'],r['hands']['r'];x,y=(a+p)/2,(q+w)/2+20
        c.save();c.translate(x,y);c.rotate(-.5*f.u(.1,.4));box(c,-95,-50,190,120,'d9a25c',16,6)
        for i in range(4):stroke(c,[(-88,-26+i*26),(88,-26+i*26)],'a8713a',4)
        c.restore()
        v=clamp((f.p-.4)*2.4)
        if v>0:box(c,x-120,y+20+(1190-y-40)*v*v,18,44,'ae6939',5,4)
    f.on(who,(1130,Y),'idle',1,emo='sad',look=(.1,.9),reach={'l':(-.17,-.42),'r':(.17,-.42)},after=b)
    def feet(c):
        for d in (-1,1):
            x=1130+d*30;box(c,x-24,Y-30,64,30,'e8b48e' if d else 0,14,4)
    f.put(1196,lambda c:None)
    f.on('MAYOR',(1480,Y+10),'laugh',-1,emo='laugh')
line(G,'c08_n1',S(HD,(1200,760,.88),wave,'wide',pan=(0,30,1.06)),S(TD,V(1260,960,1050),basket,pan=(0,0,1.05)),cues=['one man'])
def move_house(f):
    s=f.g
    x0=520;H=K.height('BEN',f.k(1215))
    def on_top(c,r):
        x=(r['hands']['l'][0]+r['hands']['r'][0])/2;y=min(r['hands']['l'][1],r['hands']['r'][1])-26
        c.save();c.translate(x,y+4*sin(f.t*9));c.rotate(.012*sin(f.t*4.5))
        box(c,-400,0,800,30,'8a5a3a',6,5);A.house(c,-370,-430,740,430,0,False)
        oval(c,180,-500,40,26,'ffffff',4);oval(c,214,-526,19,18,'ffffff',4);poly(c,[(230,-530),(256,-522),(230,-516)],'f2a53a',3);oval(c,218,-530,3,3,'2a2430',0)
        c.restore()
    f.walk('BEN',x0,3000,1215,'walk',emo='happy',speed=1.1,after=on_top,reach={'l':(-.2,-1.12),'r':(.2,-1.12)})
def newtown(f):
    k=f.k(1215)*.42;H=K.height('BEN',k)
    def hill(c):
        oval(c,1100,1660,2300,640,'8cbf6b',8);oval(c,1000,1800,2300,640,'a9d07e',0)
        stroke(c,[(-100,1130),(700,1085),(1400,1078),(2500,1130)],'e9cdb7',44,.8)
    f.put(1130,hill)
    def on_top(i):
        def go(c,r):
            x=(r['hands']['l'][0]+r['hands']['r'][0])/2;y=min(r['hands']['l'][1],r['hands']['r'][1])-6
            box(c,x-130,y,260,12,'8a5a3a',4,4);A.house(c,x-118,y-150,236,150,i,False)
        return go
    f.walk('BEN',900,3000,1112,'walk',k=k,z=1200,emo='happy',after=on_top(0),reach={'l':(-.2,-1.12),'r':(.2,-1.12)})
    def built(c):
        for i in range(4):x=1430+240*i;A.house(c,x,930+8*(i%2),210,165,i+1,False)
    f.put(1150,built)
    for i,n in enumerate((3,5,9)):f.on(P.TOWN[n],(200+150*i,1140),'clap',1,k=k,z=1201,emo='happy',name=f'W{i}')
line(G,'c08_n2',S('si_gladys:day+smoke','wide',newtown,'wide',pan=(0,0,1.08),live=dict(socks=False)),S(TD,V(900,700,2000),move_house,track=lambda u,T:(640+165*u,700)),cues=['you carry'])
def note(f):
    f.on('ROSIE',(1010,Y+15),'idle',1,emo='happy',look=(.7,-.3),reach={'r':(.3,-.6+.05*sin(f.t*5)),'l':(-.13,-.42)})
    def pad(c,r):
        x,y=r['hands']['l'];box(c,x-46,y-60,92,112,'fffdf2',6,4)
        for i in range(int(6*f.u(0,.95))):stroke(c,[(x-34,y-40+i*15),(x+30-8*(i%3),y-40+i*15)],'51394a',3)
        a,b=r['hands']['r'];stroke(c,[(a,b),(a-26,b+22)],'ffc83d',9)
    f.on('MAYOR',(1330,Y+8),'idle',-1,emo='focused',look=(-.3,.8),reach={'l':(-.2,-.52),'r':(-.02+.02*sin(f.t*19),-.54)},after=pad)
line(G,'c08_n3',S(TD,V(1180,960,1000),note,pan=(0,0,1.05)))
def fish(c,x,y,w,d=1,t=0):
    c.save();c.translate(x,y);c.scale(d,1);poly(c,[(-w*.4,0),(-w*.8,-w*.3-6*sin(t*12)),(-w*.72,0),(-w*.8,w*.3+6*sin(t*12))],'ff9a3a',5);oval(c,0,0,w*.5,w*.32,'ff8a2a',6);oval(c,w*.24,-w*.08,w*.09,w*.1,'ffffff',3);oval(c,w*.27,-w*.08,w*.045,w*.05,'2a2430',0);poly(c,[(-w*.1,-w*.3),(w*.08,-w*.48),(w*.16,-w*.28)],'ffb35a',4);c.restore()
def bowl(f,c):
    blur(c,'f2c08a','ffe9bd');oval(c,960,600,640,470,'dff3f7',10);oval(c,960,660,600,400,'8fd3e6',0,.85)
    for i in range(6):v=(f.t*.4+i*.17)%1;oval(c,560+i*150,980-560*v,13,13,'eafcff',3,.9)
    for i in range(9):oval(c,960+(i-4)*72,600+470*(1-((abs(i-4)*72+44)/640)**2)**.5-34-10*(i%2),44,24,('f3c558','ef8f7a','8ccab2')[i%3],4)
    x=605+775*f.u(.05,.95)
    back=x>960
    if back:pass
    c.set_line_width(20);c.save();c.translate(960,640);c.scale(.42,1);c.arc(0,0,180,pi/2,3*pi/2);c.restore();c.set_source_rgb(.85,.24,.3);c.stroke()
    fish(c,x,640+16*sin(f.t*5),230,1,f.t)
    c.set_line_width(20);c.save();c.translate(960,640);c.scale(.42,1);c.arc(0,0,180,-pi/2,pi/2);c.restore();c.set_source_rgb(.94,.35,.4);c.stroke()
    stroke(c,[(960,460),(1000,60)],'d8443f',16)
    arm(c,1260,-120,1090,-20,'3f9a55',170);box(c,930,0,170,110,DARK,48,7)
def secret(f):
    f.sit('OMAR','table_l',d=1,over=dict(emo='focused',look=(.9,-.1),face_yaw=.3,reach={'l':(-.06,-.5),'r':(.06,-.52)}),after=lambda c,r:T.thing(c,'clipboard',(r['hands']['l'][0]+r['hands']['r'][0])/2,r['hands']['l'][1]+26,104,f.t))
    f.sit('BEN','table_r',d=-1,over=dict(emo='surprise',look=(-.9,.2),lean=.1))
    def tank(c):
        oval(c,1660,850,92,80,'dff3f7',5);oval(c,1660,862,84,64,'8fd3e6',0,.9);fish(c,1660+38*sin(f.t*2),862,46,1 if cos(f.t*2)>0 else -1,f.t);stroke(c,[(1610,782),(1710,782)],'51394a',6)
    f.put(1400,tank)
line(G,'c08_n4',ins(bowl),S('si_home:day+kitchen',V(1640,800,1000),secret,live=dict(peas=False),pan=(0,0,1.05)),cues=["he won't"])
SY=1062
def pair(f,ben=None,girl=None,bx=1000,rx=1290):
    f.on('BEN',(bx,SY),'idle',1,**{**dict(emo='smile',look=(.7,.1)),**(ben or {})})
    f.on('ROSIE',(rx,SY+4),'idle',-1,**{**dict(emo='neutral',look=(-.7,-.1)),**(girl or {})})
def lift_off(f):
    u=f.u(.3,.85)
    def w(c,r):
        (a,b),(p,q)=r['hands']['l'],r['hands']['r'];stroke(c,[(a,b),((a+p)/2,(b+q)/2+96),(p,q)],'8a6410',13);stroke(c,[(a,b),((a+p)/2,(b+q)/2+96),(p,q)],'ffdd47',8);P.whistle(c,(a+p)/2,(b+q)/2+106,48)
    f.on('ROSIE',(1290,SY+4),'idle',-1,cord=False,emo='smile',look=(0,-.5),reach={'l':(-.13-.1*u,-.66-.32*u),'r':(.13+.1*u,-.66-.32*u)},after=w)
    f.on('BEN',(1000,SY),'idle',1,emo='surprise',look=(.7,0))
def given(f):pair(f,ben=dict(cord=f.p>.3,emo='surprise' if f.p<.55 else 'smile',look=(.4,.8),lean=.12*(1-f.u(.3,.7))),girl=dict(cord=False,emo='smile',reach={'l':(-.44,-.86),'r':(-.24,-.84)} if f.p<.4 else {'l':(-.16,-.4)}),rx=1230)
def full(f,c):
    blur(c,'7fbfe0','f7e3b0');c.save();c.translate(960,560);c.rotate(-.04);T.notebook(c,0,0,820,'index');c.restore()
    if f.p>.35:
        c.save();c.translate(960,560);c.rotate(-.2);s=1+.4*(1-f.u(.35,.5));c.scale(s,s);box(c,-330,-105,660,210,'fff6da',18,12);box(c,-306,-82,612,164,'fff6da',12,8);label(c,'FULL',0,2,150,'c43b4c');c.restore()
line(G,'c08_n5',S(SD,(1160,640,.92),pair,'wide',pan=(0,60,1.14)),ins(full),S(SD,V(1160,800,900),lift_off,'close'),S(SD,V(1110,820,860),given,'close'),cues=['the notebook','rosie takes','and gives'])
NC=dict(cord=False)
line(G,'c08_r1',S(SD,V(1230,790,800),lambda f:pair(f,ben=dict(cord=True),girl=dict(cord=False,emo='sad' if f.p<.65 else 'smile',look=(-.7,-.4),face_roll=.09)),'close',pan=(0,0,1.05)))
line(G,'c08_b1',S(SD,V(1060,780,800),lambda f:pair(f,ben=dict(cord=True,emo='smile',face_roll=-.08,reach={'r':(.05,-.5)}),girl=NC),'close',pan=(0,0,1.05)))
def arms(f):
    u=f.u(.05,.4);pair(f,ben=dict(cord=True,emo='smile'),girl=dict(cord=False,emo='happy',reach={'l':(-.14-.27*u,-.4-.34*u),'r':(.13-.27*u,-.4-.25*u)}))
line(G,'c08_n6',S(SD,V(1150,790,1000),arms,pan=(0,0,1.05)),S('si_steps:dusk',V(1150,960,860),first_ask,mem=True,pan=(0,0,1.05)),cues=['like she'])
def up(first,ben=None,girl=None,after=None,rate=STEP):
    return lambda f:f.climb(first+f.t/rate,17,{**dict(cord=True,emo='smile'),**(ben(f) if callable(ben) else ben or {})},{**dict(cord=False,emo='smile'),**(girl(f) if callable(girl) else girl or {})},after=after(f) if after else None)
def bonk(f):
    def go(c,rb,rr):
        x,y,R=rb['head'];X,Y0,Q=rr['head'];v=clamp((f.p-.42)*2.2)
        if f.p<.42:
            u=clamp((f.p-.12)/.3);x0,y0=X-.2*Q,Y0-1.35*Q;x1,y1=x-.55*R,y-.95*R
            if f.p>.12:pea_dot(c,x0+(x1-x0)*u,y0+(y1-y0)*u-260*u*(1-u),10)
        elif v<1:
            pea_dot(c,x-R*.55-130*v,y-R*.95-150*v*(1-v)*2.2+110*v*v,9)
            for i in range(4):a=pi+.3+i*.45;stroke(c,[(x+R*1.05*cos(a),y+R*1.05*sin(a)),(x+R*1.32*cos(a),y+R*1.32*sin(a))],'fff7da',5,1-v)
    return go
line(G,'c08_n7',S(SS,V(1000,760,1700),up(3),'wide',track=follow(3,up=150,lead=150)),S(SS,V(1200,600,760),up(11,lambda f:dict(emo='surprise' if f.p>.45 else 'smile',face_roll=.08*(f.p>.45))if 1 else 0,lambda f:dict(emo='smile'),bonk),'close',track=follow(11,up=330,lead=10)),cues=['and halfway'])
line(G,'c08_r2',S(SS,V(1200,500,560),up(15,dict(emo='surprise',look=(-.8,-.2)),dict(emo='happy',look=(.3,.3))),'close',track=follow(15,up=360,lead=-10)))
line(G,'c08_n7b',S(SS,V(1300,600,900),up(9,lambda f:dict(emo='focused' if f.p<.6 else 'sad',face_yaw=-.5,look=(-.9,-.4)),dict(emo='laugh')),track=follow(9,up=290,lead=20)),
 S(SS,V(1300,600,700),up(12,lambda f:dict(emo='surprise' if f.p<.5 else 'focused',look=(.1,.8) if f.p<.5 else (.7,0),face_roll=-.06),dict(emo='happy',look=(.7,.2))),'close',track=follow(12,up=320,lead=-20)),cues=["when you're"])
def ending(f):
    f.climb(12+f.t/STEP,17,dict(cord=True,emo='happy'),dict(cord=False,emo='happy'))
    n=11-f.t/.3
    if n>0:
        i=int(n);v=n-i;x=555+78*(i+v);y=1046-29*(i)-14-70*4*v*(1-v)*.5
        f.put(1290,lambda c:pea_dot(c,x,y,11))
line(G,'c08_n8',S(SS,V(1100,600,760),up(8,dict(emo='smile',look=(.1,.1),face_yaw=-.3),dict(emo='smile',look=(.4,.4))),'close',track=follow(8,up=325,lead=10)),S(SS,(1200,680,.88),ending,'wide',pan=(20,-20,1.04)),cues=['and what'])

WAIVE={'HANDS_LOW':{'c08_n7_01','c08_n7_02','c08_n7b_01','c08_n7b_02','c08_n8_01','c08_n8_02','c08_r2_01'},'FEET_OFF_FLOOR':{'c08_n2_01'}}  # piggyback; new hill road
