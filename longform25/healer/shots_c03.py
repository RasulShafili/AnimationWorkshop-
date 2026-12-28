"""A secret, three naps and an unexpected vacancy."""
from math import sin,pi
import he_kit as q
from he_kit import T,P,K,Frame,box,oval,label,line,poly,rect,ramp
import la_moves_extra as X
B,O,H,V='BEN','OMAR','HICCUP','VOSS'
C='he_corridor:day'
W='he_ward:day'
S='he_corridor_stairs:day'
D='track:dusk'
F='he_canteen:day'
CUTS=[]
def row(lid,cues,*views):
    beats=[]
    for key,cam in views:
        a='c03_'+str(1+sum(len(r[1]) for r in CUTS)+len(beats))
        beats.append(q.reprise(key,a,cam) if isinstance(cam,str) else q.cut(key,a,cam,dlg=lid=='o3',push=True))
    CUTS.append(('c03_'+lid,beats,[(w.lower(),(i+1)/len(views)) for i,w in enumerate(cues)]))
row('n4',['can finally','He says'],(C,(766,602,1.94)),('he_corridor:night',(610,552,2.88)),(C,(743,545,2.32)))
row('n7',['in a lift','in the soup','So Omar','Eleven'],('he_corridor:night','CUPBOARD'),(C,'LIFT'),('he_canteen:night','SOUP'),(C,(1160,742,1.17)),(C,(1270,961,2.68)))
row('n8',['Her bad','He was'],(S,(1210,665,1.68)),(S,(1180,654,2.04)),(S,(1400,750,1.29)))
row('o3',[],(S,(1468,521,1.71)))
row('n10',['Now she','You pretend'],(D,(1200,675,1.32)),(D,(1300,491,1.39)),(D,(1000,541,1.51)))
row('n12',['Nobody'],(F,(1410,489,1.63)),(F,(1430,473,2.15)))
row('n13',["You've"],(W,'BEDS'),(W,(1170,638,2.94)))
row('n14',['And he'],(W,(1290,1070,2.22)),(W,(1200,675,1.39)))

def c03_1(s):
    with Frame(s) as f:
        beat=max(0,sin(f.t*7))**5*(1-ramp(f.p,.66,.8))
        k=ramp(f.p,.54,.77)
        def tissue(c,r):
            x,y=r['hands']['r']
            T.heal(c,max(0,f.t-2.93),x,y,.22)
        f.seat(H,'wait',emo='shock' if beat>.2 else 'sad',over=dict(root_y=-.027*beat,reach={'r':(.31,-.39)},arms_front=True))
        f.on(B,at=(962,1030),d=-1,emo='happy',over=dict(motion_yaw=-1.15,reach={'r':(-.11-.193*k,-.36-.14*k),'l':(.14,-.25)},arms_front=True),after=tissue)
def c03_2(s):
    with Frame(s) as f:
        f.seat(H,'wait',over=dict(blink=1,face_roll=.32+.03*sin(f.t*2),lean=.03*sin(f.t*2),mouth=.13+.06*sin(f.t*2)))
def c03_3(s):
    with Frame(s) as f:
        f.seat(H,'wait',emo='sad',look=(.8,0),over=dict(reach={'r':(.08,-.44+.025*sin(f.t*10))},arms_front=True))
        f.on(B,at=(962,1030),d=-1,emo='shock' if f.p>.45 else 'happy')
def c03_4(s):
    with Frame(s) as f:q.SLEEP(f,'cupboard')
def c03_5(s):
    with Frame(s) as f:
        q.SLEEP(f,'lift')
        # Bridge the 1.6 s minimum shot length with a foreground match cut.
        k=ramp(s.t-q.word(f.id,'soup'),-.25,.27)
        if k:
            def bowl(c):
                with T.at(c,1060,1020-396*k,1.8):
                    box(c,-183,0,366,155,'d7ebe4',71,6)
                    oval(c,0,0,183,49,'fff6df',6)
                    oval(c,0,0,169,38,'ffac50',3)
                    for x in (-112,-48,48,112):oval(c,x,10*sin(x),17,9,'83a64b',2)
            f.put(1800,bowl)
def c03_6(s):
    with Frame(s) as f:
        f.p=.29+.71*f.p
        q.SLEEP(f,'soup')
        start=q.word(f.id,'So Omar')-s.t+f.t-.36
        def rescue(c):
            x,p,_=q.A.Walk(O,979,746,1.21,start,'walk','idle').at(f.t)
            p.update(emo='shock',reach={'l':(-.36,-.49)},arms_front=True)
            P.draw(c,O,x,1110,f.t,-1,1.21,pose_data=p)
        f.put(1109,rescue)
def kit(s,detail):
    with Frame(s) as f:
        f.on(O,at=(1000,1130),emo='happy',look=(.8,.7),_wear={'pack':False})
        def paint(c):
            box(c,899,1122,750,180,'8dbbb7',12,4)
            box(c,882,1100,781,28,'e4f4ed',8,4)
            T.kit(c,1270,1100,1.62,detail or f.p>.35)
            if detail:
                k=ramp(s.t-q.word(f.id,'megaphone'),-.35,.04)
                if k:
                    for i in range(3):line(c,[(1457,909+31*i),(1457+61*k,909+31*i+(i-1)*24*k)],'fff4df',7)
        f.put(1220,paint)
def c03_7(s):kit(s,False)
def c03_8(s):kit(s,True)

def stairs(s,i):
    with Frame(s,rail=False) as f:
        def draw(c):
            u=min(3,f.p*3.27) if i==3 else 0
            j=min(2,int(u));k=ramp(u-j,.06,.95);u=j+k
            hop=sin(pi*k)
            y=855+53*j+53*k-68*hop
            names=[B,'WIFE','HUSBAND']
            group=X.hand_chain(c,names,1024+148*u,y,f.t,floors=[y,y+53,y+106],
                    gap=.54,over=[dict(week=3,lean=.08*hop),dict(lean=.11*hop),dict(lean=.13*hop)],emo=['happy']+['happy' if i==3 else 'sad']*2)
            r=group['rigs'][0]
            T.worn(c,r,'l')
            if i==2:
                for n,(x,b) in enumerate(group['joints']):
                    T.heal(c,s.t-q.word(f.id,'Her bad')-.97*n+.3,x,b,.31)
        f.put(1240,draw)
def c03_9(s):stairs(s,1)
def c03_10(s):stairs(s,2)
def c03_11(s):stairs(s,3)

def bread(c,x,y,a=0):
    with T.at(c,x,y,1,1,a):
        for h,col in [(10,'be773e'),(5,'599447'),(0,'ffdfa3')]:
            poly(c,[(0,-48+h),(40,16+h),(-40,16+h)],col,2)
def c03_12(s):
    with Frame(s,rail=False) as f:
        k=ramp(s.t-q.word(f.id,'Like'),-.23,.18)
        def serve(c,r):
            for l,a in zip('lr',[-1,1]):bread(c,*r['hands'][l],a*(.5-k*.5))
        f.on(O,at='step6',emo='happy',over=dict(arms_front=True,reach={l:(a*(.26-.19*k),-.49+.04*a*k) for l,a in zip('lr',[-1,1])}),after=serve)
def c03_13(s):
    with Frame(s) as f:q.TOUCH(f,'SHIN',t=f.t,lift=34-34*ramp(f.p,0,.22))
def poster(c):
    box(c,741,158,663,124,'903e4c',10,5)
    label(c,'CITY MARATHON',1069,221,54,'fff8de')
def c03_14(s):
    with Frame(s) as f:
        f.put(300,poster)
        f.on(B,at=(930,814),emo='happy')
        def happy_tears(c,r):
            x,y,h=r['head']
            k=ramp(s.t-q.word(f.id,'cries'),-.26,.34)
            for d in [-1,1]:
                line(c,[(x+d*h*.48,y+h*.21),(x+d*h*.48,y+h*(.21+.49*k))],'acebff',10,k)
        f.walk('NIA',(1190,814),(1650,814),gait='run',t0=.64,after=happy_tears,emo='happy',over=dict(blink=int(s.t>q.word(f.id,'cries'))))
        def boot(c):
            with T.at(c,1150,814,1,1,-.65*ramp(f.p,0,.16)):
                box(c,-32,-125,66,123,'e9eaea',15,4)
                box(c,-36,-43,115,44,'fcf9ee',17,4)
                for h in [-95,-62]:rect(c,-30,h,62,12,'73808b')
        f.put(1140,boot)
def c03_15(s):
    with Frame(s) as f:
        f.put(300,poster)
        k=ramp(f.p,.09,.67)
        def lace(c,r):
            x,y=r['hands']['r']
            line(c,[(983,790),(1018,803),(1060,800),(x,y) if k>.96 else (1101,791)],'414055',9)
            line(c,[(983,790),(1018,803),(1060,800),(x,y) if k>.96 else (1101,791)],'fffdf6',5)
        f.on(B,'pick_up',at=(930,814),t=1.16-.49*k,after=lace,emo='sad',look=(.5,.8),over=dict(arms_front=True))
def prize(s):
    with Frame(s,peek=True,prize=False) as f:
        f.on('COOK',at='cook',emo='laughcry' if s.shot.action=='c03_17' and f.p>.35 else 'happy',over=dict(blink=int(f.id=='c03_n12' and s.shot.action=='c03_17' and f.p>.47),face_roll=.04*sin(13*f.t)))
        def trophy(c):
            T.soup_prize(c,1327,673,1.8)
            for x in (1625,1750,1875):
                box(c,x-50,622,100,48,'fff7df',20,3)
                oval(c,x,621,50,12,'a7bf54',3)
        f.put(1040,trophy)
def c03_16(s):prize(s)
def c03_17(s):prize(s)
def c03_18(s):
    with Frame(s) as f:
        q.BEDS(f)
        def pong(c):
            k=f.t*1.63%2; a=1-abs(1-k)
            for x,d in [(892,1),(1500,-1)]:
                r=P.draw(c,'AMARA' if d==1 else 'COOK',x,1160,f.t,d,emo='happy',reach={'r' if d==1 else 'l':(d*.31,-.48)})
                a,b=r['hands']['r' if d==1 else 'l']
                line(c,[(a,b),(a+d*18,b-45)],'774534',12)
                oval(c,a+d*18,b-54,30,42,'cf494d',4)
            oval(c,1044+302*a,900-90*sin(pi*a),16,16,'ffffff',3)
        f.put(1160,pong)
def c03_19(s):
    with Frame(s) as f:
        k=ramp(s.t-q.word(f.id,'Or'),-.2,.22)
        f.on(B,at=(1170,1210),emo='happy' if k>.35 else 'sad',over=dict(blink=.78*(1-k),face_roll=-.09*k))
def c03_20(s):
    with Frame(s) as f:
        f.on(B,at=(1170,1210),emo='happy')
        f.walk(V,(1920,1180),(1390,1180),t0=0,after=lambda c,r:T.grip(c,r,T.clipboard,'l',d=-1))
        f.put(1250,lambda c:oval(c,890+446*ramp(f.p,0,.84),1166,16,16,'ffffff',3))
def c03_21(s):
    with Frame(s) as f:
        def chart(c,t):
            c.rotate(-.09)
            box(c,-415,-335,830,670,'8a5444',38,6)
            box(c,-370,-294,740,590,'fffaf0',4,4)
            box(c,-155,-330,310,67,'afbfc5',9,5)
            label(c,'WARD  3',0,-187,58)
            for i in range(6):
                x=-308+i*112
                box(c,x,-61,84,115,'daedeb',7,4)
                box(c,x+9,-53,66,32,'ffffff',6,2)
                if f.p*8>i+1:line(c,[(x+12,4),(x+39,31),(x+82,-25)],'288778',12)
            label(c,'PATIENTS   '+('0' if f.p>.77 else ''),0,173,74,'b83f46')
        q.insert(f,chart)

# Three linked jumps, deliberately airborne between tread centres.
AIR={'c03_11'}
