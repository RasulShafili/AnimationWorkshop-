"""The price of six empty beds."""
from math import sin,pi
import he_kit as q
from he_kit import T,P,K,Frame,box,oval,label,line,poly,rect,ramp
import la_moves_extra as X
B,O,V,A='BEN','OMAR','VOSS','AMARA'
C='he_corridor:day'
D='he_corridor:dusk'
N='he_corridor:night'
W='he_ward:day+grey'
G='he_ward:night'
E='he_out:dusk'
CUTS=[]
def row(lid,cues,*views):
    beats=[]
    for key,cam in views:
        a='c04_'+str(1+sum(len(r[1]) for r in CUTS)+len(beats))
        beats.append(q.reprise(key,a,cam) if isinstance(cam,str) else q.cut(key,a,cam,dlg=lid[0]!='n',push=True))
    CUTS.append(('c04_'+lid,beats,[(w.lower(),(i+1)/len(views)) for i,w in enumerate(cues)]))
row('v1',[],(W,(1390,582,1.69)))
row('n1',['In thirty','Saint'],(W,(1200,675,1.32)),('he_out:day',(1200,675,1.24)),(C,(1200,675,.8)))
row('n2',['and carries'],('he_canteen:day',(1480,490,2.19)),(E,(1450,742,1.18)))
row('n3',[],(E,q.frame(E,(B,'center'),size='face')))
row('n4',[],(C,(1200,675,1.32)))
row('a1',[],(C,(1080,623,1.62)))
row('o1',[],(D,(1010,565,1.22)))
row('n5',['You eat'],(D,(920,768,1.05)),(D,(614,553,2.44)))
row('n6',['So you'],(D,(840,685,1.14)),(D,(610,565,2.83)))
row('n7',['The boy'],(G,(1170,720,1.01)),(G,(1180,646,2.58)))
row('n8',['The beds','Voss stops','Nobody'],(G,(1200,675,1.32)),(W,'BEDS'),(C,(1200,625,1.16)),(C,(1200,675,1.78)))
row('n9',['the girl','You last'],(N,(1240,665,1.58)),(G,(1260,1100,2.45)),(N,(1190,718,.94)))

def c04_1(s):
    with Frame(s) as f:
        place=q.A.on_seat(q.SL,s.stage,'edge4',V,-1)
        def sit(c):
            r=q.M.draw(c,'sofa',V,t=f.t,over=s._face(V,dict(emo='neutral',lean=-.06+.04*sin(3*f.t),head_x=.018*sin(3*f.t))),**place)
            T.grip(c,r,T.clipboard,'l',d=-1)
            return r
        f.actor(V,1025,sit)
def c04_2(s):
    with Frame(s) as f:
        def sheet(c,t):
            c.rotate(-.06)
            box(c,-605,-323,665,630,'83574b',17,6)
            box(c,-576,-289,608,560,'fff9ee',3,3)
            label(c,'ST. WREN’S',-270,-185,53,'347976')
            label(c,'PATIENTS',-270,-57,53)
            label(c,'0',-270,101,172,'c34948')
            k=ramp(s.t-q.word(f.id,'no money'),-.49,.15)
            box(c,118,-72,488,334,'455462',24,7)
            box(c,150,-41,424,267,'243341',12,4)
            for x in (266,408):rect(c,x,-38,9,262,'526b76')
            box(c,118,-72-225*k,488,330-103*k,'84a799',23,6)
            label(c,'CASH',360,87-271*k,68,'ffffff')
        q.insert(f,sheet)
def c04_3(s):
    with Frame(s) as f:q.paper(f)
def c04_4(s):
    with Frame(s) as f:
        def lights(c):
            for i in range(4):
                k=ramp(f.p,.02+.22*i,.085+.22*i)
                rect(c,600*i,0,600,1350,'15283d',.53*k)
                box(c,600*i+97,65,406,45,'536073' if k else 'fffdf1',15,4)
        f.put(2000,lights)
def c04_5(s):
    with Frame(s,prize=False) as f:
        k=ramp(s.t-q.word(f.id,'puts'),0,1.4)
        f.on('COOK',at='cook',d=-1,emo='sad',look=(-.6,.8),over=dict(motion_yaw=-.17,blink=.7*k,arms_front=True,reach={'l':(-.17,-.75+.22*k)}))
        def pack(c):
            box(c,1264,501,247,166,'926043',8,4)
            T.soup_prize(c,1388,513+140*k,1.74)
            with T.at(c,1396,496+119*k,1,1,.08):
                box(c,-61,-33,122,46,'faf7dd',11,2)
                for j in (0,9):line(c,[(-48,-19+j),(44,-19+j)],'c26b57',4)
                oval(c,54,-12,17,16,K.CAST['COOK']['skin'],2)
            box(c,1264,557,247,116,'c98e59',5,4)
            label(c,'KITCHEN',1387,619,33,'623d34')
        f.put(1030,pack)
def c04_6(s):
    with Frame(s) as f:
        def carry(c):
            x,p,_=q.A.Walk('COOK',1000,1840,1.38,0,'walk','idle').at(f.t)
            return T.carry_prize(c,x,1160,f.t,1,1.38,'walk')
        f.actor('COOK',1108,carry)
def c04_7(s):
    with Frame(s) as f:
        f.on(B,emo='sad',look=(.8,.25+.6*f.p),over=dict(blink=ramp(f.p,.73,.92)))
        def glass(c):
            c.push_group()
            step=f.t*.56
            path=q.A.Walk('COOK',330,2400,1.36,0,'walk','idle')
            T.carry_prize(c,path.at(step)[0],1120,step,1,1.36,'walk')
            c.pop_group_to_source();c.paint_with_alpha(.22)
            for x in (378,447,1020):
                line(c,[(x+230,0),(x-80,1100)],'e4ffff',33,.19)
        f.put(1900,glass)
def c04_8(s):
    with Frame(s) as f:
        def letter(c,t):
            k=ramp(f.p,.53,.99)
            c.translate(0,-90*k);c.rotate(-.09+.11*k)
            sk,H=K.CAST[A]['skin'],340*(1-k)
            for i in range(4):T.tube(c,[(560+H,58+i*41),(462+H,52+i*41)],sk,42)
            box(c,-498,-221,996,462,'fff5e2',18,6)
            for a in [-1,1]:line(c,[(a*490,-201),(0,65)],'d1baa4',6)
            box(c,-262,-33,524,130,'fffdf7',9,3)
            label(c,'NURSE AMARA',0,32,57,'345559')
            with T.at(c,H,0):
                T.tube(c,[(1010,190),(720,150)],K.CAST[A]['top'],168)
                T.tube(c,[(690,146),(600,130),(566,122)],sk,132)
                T.tube(c,[(610,88),(520,60),(438,84)],sk,50)
                line(c,[(610,90),(632,150)],sk,60)
                with T.at(c,440,82,1,1,.28):box(c,-20,-15,34,28,'d9a184',11,2)
        q.insert(f,letter)
def c04_9(s):
    with Frame(s) as f:
        f.on(A,at=(1050,1100),emo='sad',look=(.4,.6))
        def belongings(c):
            k=ramp(s.t-q.word(f.id,'fits'),-.55,.62)
            box(c,750,955,822,241,'67948b',13,4)
            box(c,973,763,415,191,'975f39',8,4)
            with T.at(c,1220,699+110*k,1,1,.12):
                box(c,-90,-117,180,215,'fff7df',6,3)
                oval(c,44,-72,24,24,'ffab55',2)
                poly(c,[(-74,0),(-17,-65),(41,0)],'cf664d',3)
                rect(c,-62,0,93,69,'83bf9f')
            oval(c,1034,769,44,34,'ffffff',5)
            box(c,1044,724,96,107,'eafafa',13,4)
            box(c,973,793,415,162,'c89662',5,4)
            with T.at(c,1120,867,1,1,-.08):
                box(c,-96,-33,192,66,'fff8db',7,4)
                label(c,'AMARA',0,0,30,'26625f')
        f.put(1220,belongings)
def trolley(f):
    def gear(c):
        for x in (935,1150):oval(c,x,1142,25,25,'344057',4)
        box(c,888,1089,310,39,'81a8a9',10,4)
        line(c,[(1175,1090),(1175,813),(1250,813)],'476172',17)
        T.kit(c,1038,1094,1.42,False)
        rect(c,922,965,233,19,'503e41')
    f.put(1220,gear)
def c04_10(s):
    with Frame(s) as f:
        trolley(f)
        f.on(B,at=(656,1100),emo='sad',look=(.7,.8*ramp(f.p,.58,.83)))
        f.on(O,at=(1375,1100),d=-1,emo='sad' if f.p>.6 else 'angry',_wear={'pack':False})
def c04_11(s):
    with Frame(s) as f:
        trolley(f)
        f.on(B,at=(656,1100),emo='sad')
        f.walk(O,(1375,1100),(2420,1100),t0=.06,emo='sad')
def eating(s,i):
    with Frame(s) as f:
        k=ramp(f.p,.03,.39) if i==12 else 1 if i==13 else 1-ramp(f.p,.05,.84)
        def bite(c,r):
            x,y=r['hands']['r']
            for h,col in [(12,'b36b43'),(6,'78aa62'),(0,'f8d693')]:
                poly(c,[(x-41,y+11+h),(x+41,y+11+h),(x-28,y-42+h)],col,2)
        f.seat(B,'wait',emo='sad',look=(.38,.65),over=dict(lean=.032*sin(f.t*2.3),head_x=.017*sin(f.t*3),arms_front=True,reach={'r':(.27-.18*k,-.13-.45*k)},mouth=.13*abs(sin(7*f.t)) if i==12 else 0),after=bite)
        if i==13:
            trolley(f)
            f.put(2000,lambda c:rect(c,0,0,2400,1350,'ff5852',.19*max(0,sin(6*f.t))**4))
def c04_12(s):eating(s,12)
def c04_13(s):eating(s,13)
def c04_14(s):eating(s,14)
def dilemma(s):
    with Frame(s,patients=0,cast={2:'TEO',4:'IVY'},curtain=.94) as f:
        k=ramp(s.t-q.word(f.id,'or the girl'),-.15,.27)
        f.on(B,emo='sad',look=(-.96+1.92*k,.24),over=dict(motion_yaw=-.52+1.04*k,face_roll=-.11+.22*k,blink=sin(pi*k)))
def c04_15(s):dilemma(s)
def c04_16(s):dilemma(s)
def c04_17(s):
    with Frame(s,cast={2:'TEO',4:'IVY'},curtain=.94) as f:
        def seal(c,t):
            for d in (1,-1):
                beat=s.t-q.word(f.id,'Gloves')
                k=ramp(beat,-1.32 if d==1 else -.35,-.63 if d==1 else .32)
                x=d*212;y=104+366*(1-k)
                box(c,x-104,y,208,720,'2066bf',45,6)
                T.glove(c,x,y,6,d,d==-1,d*(.04+.17*sin(10*t)*(1-ramp(t,2.15,2.87))))
        q.insert(f,seal)
def c04_18(s):
    with Frame(s) as f:q.BEDS(f)
def c04_19(s):
    with Frame(s) as f:
        k=ramp(f.p,.12,.9)
        f.on(V,at=(1090,1110),over=dict(arms_front=True,reach={'l':(-.08,-.43),'r':(.27,-.72+.29*k)}),after=lambda c,r:T.grip(c,r,T.clipboard,'l',d=-1))
        def peel(c):
            k=ramp(f.p,.12,.9)
            x,y=s.rigs[V]['hands']['r']
            with T.at(c,x,y,1,1,-.44*k):
                c.translate(200,56)
                box(c,-215,-157,430,314,'fff9eb',7,4)
                label(c,'ST. WREN’S',0,-77,41,'26776a')
                label(c,'CLOSING IN 30 DAYS',0,29,34)
                oval(c,-199,-56,19,17,K.CAST[V]['skin'],2)
        f.put(1290,peel)
def rain(c,t):
    for i in range(64):
        x=832+i*79%746;y=236+(i*151+t*(78+i%5*22))%760
        oval(c,x,y,4,9,'d0edf6',0,.58)
        line(c,[(x,y),(x+3,y-24)],'e4faff',3,.28)
def wall(f,count):
    def paint(c):
        box(c,780,146,840,934,'31495f',13,6)
        rect(c,805,174,790,875,'537585' if not count else '263d58')
        rain(c,f.t)
        if count:
            box(c,918,385,566,422,'fff8e7',8,6)
            rect(c,921,389,560,105,'ba4c49')
            label(c,'JULY',1200,442,62,'ffffff')
            for i in range(7):
                x=953+70*i
                label(c,str(i+1),x+36,571,42)
                if i<count:
                    for a in (-1,1):line(c,[(x+36+a*26,637),(x+36-a*26,720)],'ab3f44',10)
        else:
            box(c,778,350,841,207,'af7756',4,5)
            oval(c,1200,450,59,59,'8faeb8',5)
            line(c,[(1200,449),(1200,598),(1287,598),(1287,530)],'dae6e7',27)
            box(c,1010,689,380,119,'fff5df',9,5)
            label(c,'AMARA',1200,747,72)
    f.put(960,paint)
def c04_20(s):
    with Frame(s) as f:wall(f,0)
def c04_21(s):
    with Frame(s) as f:wall(f,4)
def c04_22(s):
    with Frame(s,cast={4:'IVY'},curtain=1) as f:
        f.walk(B,(580,1190),(1045,1190),t0=0,emo='sad')
        def wave(c):
            for i in range(12):
                box(c,1280+i*52,320,62,741+9*sin(i),'91c9bc' if i%2 else '74afa7',22,2)
            k=ramp(f.p,.09,.41)
            with T.at(c,1510-201*k,1072,1,1,.1*sin(f.t*9)):
                T.tube(c,[(227,-143),(134,-21),(64,0)],'ffcd51',58)
                T.tube(c,[(71,0),(0,0)],K.CAST['IVY']['skin'],39)
                T.puppet(c,0,0,1.46,-1,talk=abs(sin(10*f.t)))
            # The arm disappears behind the curtain, never a free sleeve end.
            for i in range(6):
                box(c,1470+i*52,320,63,711+8*sin(i),'91c9bc' if i%2 else '74afa7',22,2)
        f.put(1280,wave)
def c04_23(s):
    with Frame(s) as f:
        wall(f,6)
        def walk(c):
            r,g=X.push_rolling(c,'laundry_cart',B,1040,1200,.81*f.t,scale=1.42)
            T.worn(c,r)
            return r
        f.actor(B,1200,walk)

WAIVE = {
    # he_inside.bed clips the sleepers at the quilt. Their hidden feet are
    # deliberately above the aisle, both in the two-bed and six-bed views.
    'FEET_OFF_FLOOR': {'c04_n7_01','c04_n7_02','c04_n8_01','c04_n8_02'},
    # Cut from Ben's face to his first-person view of both gloved hands.
    'CUT_GONE': {'c04_n8_01'},
    # X.push_rolling uses M.walk for ankles, travel and wheel rotation in
    # one clock. Its final rig omits the travel field that QA reads.
    'SLIDE_NO_STEPS': {'c04_n9_03'},
}
