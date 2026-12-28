"""Noon to dawn. Hold Ben left of visitors, even after the move to bed."""
import he_kit as q
from he_kit import Frame,T,P,K,box,line,oval,poly,label,rect,ramp,sin,cos,pi
CUTS=[]
def seq(lid,cues,*shots):
    beats=[]
    for stage,cam in shots:
        i=1+len(beats)+sum(len(b) for _,b,_ in CUTS)
        name=f'c06_{i}'
        globals()[name]=lambda s,n=i:scene(s,n)
        beats.append(q.cut(stage,name,q.VIEWS.get(cam,cam),dlg=lid[0]!='n' and lid!='r2',push=True))
    CUTS.append(('c06_'+lid,beats,[(w,(i+1)/len(shots)) for i,w in enumerate(cues.split('|')) if w]))
from filmkit import core
from filmkit.lib import X,OB
from la_core import halo
D='he_street:day'
A='he_street:dawn'
V='he_valley:day'
H='he_room_high:day'
N='he_room_high:night'
B='he_room_high:dawn'
seq('n1','reaches',(D+'+withdoor_open',(1460,784,1.13)),(V,'LINE'))
seq('n2','then',(D,(1162,891,3.36)),(D,(1265,868,2.54)))
seq('n3','somebody else',(D,(1270,848,2.73)),(D,(1310,903,1.72)))
seq('n4','and nobody|after',('he_street:dusk',(1060,904,1.59)),('he_street:night',(1230,837,2.23)),(A,(1250,884,2.68)))
seq('r1','',(A,(1270,817,1.37)))
seq('b1','',(A,(1230,800,2.6)))
seq('n5','',(A,(1410,840,4.48)))
seq('n6','and the gold',(A,(1280,948,1.66)),(A,(1200,730,2.24)))
seq('n7','nobody',(H,(1290,619,1.01)),(N,(527,655,2.08)))
seq('n8',"and there's",('he_ward:night','BEDS'),(N,(1301,769,5.76)))
seq('n8b',"he's",(H,(737,790,2.66)),(H,(1510,657,1.35)))
seq('o1','',(H,(1800,515,2.47)))
seq('n9',"she's",(N,(1280,635,1.07)),(N,(1644,660,5.08)))
seq('r2','i forgot',(B,(1490,605,1.55)),(B,(1810,526,2.72)))
seq('b2','',(B,(1205,563,3.02)))
seq('r3','',(B,(1700,560,2.25)))
seq('n10','down',(H,(1320,617,1.17)),(V,(1260,707,1.22)))

def queue(f,n):
    p,t=f.p,f.s.t
    if n==1:
        q.LINE(f)
        f.on('BEN',at='door',emo='surprise' if p>.2 else 'neutral',look=(.9,.1),over=dict(_wear=dict(shoes='fffcf2')))
        return
    # Back row continues east of frame. Draw only people inside this lens.
    f.opts['queue']={3:2,4:1,5:1,6:4,7:2,8:2,9:1,10:0,11:0,12:2,13:5}.get(n,0)
    if n==13:
        f.put(1112,lambda c:gate_open(c))
        f.put(1270,lambda c:X.catch_head(c,1160,1170,t-q.word(f.id,'knees')+.1,1,f.s.scale(1170)))
        return
    if n==14:
        def palm(c):
            rect(c,0,0,2400,1350,'967975')
            for i in range(4):
                line(c,[(0,220+i*359),(2400,48+i*359)],'775e5c',12)
                line(c,[(540+i*336,181+i*332),(458+i*336,544+i*332)],'775e5c',12)
            oval(c,1110,817,517,112,'604243',0,.48)
            T.tube(c,[(485,758),(1150,732)],'fad0ae',213,6)
            box(c,320,621,550,268,'216cca',66)
            for j in range(4):
                y=656+51*j
                T.tube(c,[(1180,y),(1470-24*(j-1)**2,y+7)],'fad0ae',56,4)
            T.tube(c,[(1080,713),(1194,598),(1276,587)],'fad0ae',71,4)
            oval(c,1144,738,160,113,'fad0ae',0)
            u=1-ramp(t,q.word(f.id,'gold'),q.word(f.id,'out'))
            if u:
                halo(c,1170,730,225*u,158*u,'ffc72a',1)
                oval(c,1170,730,41*u,34*u,'fffeae',0)
        f.put(1430,palm)
        return
    weak={3:0,4:.04,5:.1,6:.16,7:.36,8:.57}.get(n,.94)
    def ben(c,r):
        x,y=r['hands']['r']
        if n in (3,8,9):
            i=int(p*2) if n==3 else int(p*3) if n==8 else 2
            skin=('bc775b','ffceaa','935341')[i%3]
            cloth=('cb5269','86ae62','aa617d')[i%3]
            dx=490*max(0,1-abs(p*(2 if n==3 else 3)-round(p*(2 if n==3 else 3)))*9)**2 if n!=9 else 0
            T.tube(c,[(x+128+dx,y+31),(x+15+dx,y+14)],skin,33,3)
            T.tube(c,[(x+760+dx,y+96),(x+330+dx,y+70),(x+96+dx,y+25)],cloth,62,4)
            if n==3:
                T.tube(c,[(x+53+dx,y+21),(x+160+dx,y+37)],'fff9e9',54,3)
                for j in range(4):
                    line(c,[(x+73+22*j+dx,y+2+3*j),(x+56+22*j+dx,y+42+3*j)],'c3b6ad',3)
            oval(c,x+3,y,16,13,'ffd2b0',2)
            u=.72+.23*sin(t*7) if n!=9 else .38+.36*sin(t*26)
            if dx<9:
                halo(c,x+4,y,105,86,'ffbb22',u)
                oval(c,x+5,y,11,7,'fff999',0,u)
        if weak>.3:
            a,b,h=r['head']
            for j in (-1,1):oval(c,a+h*(j*.36+.22),b+h*.25,.19*h,.055*h,'73455c',0,.48*weak)
    tremor=.013*sin(40*t) if n in (9,11) else 0
    f.on('BEN',at=(1080,1170),emo='surprise' if n in (4,5,6) else 'sad' if weak else 'focused',
         look=(-.84,.27) if n==7 else (.68,.66*weak),face_roll=.14*weak,
         over=dict(blink=.48*weak,lean=.11*weak,root_y=.046*weak,arms_front=True,
              _wear=dict(shoes='fff9ed'),reach={'r':(.31,-.49+tremor+.04*weak)}),after=ben)
    if n==4:
        def paper(c,r):
            x,y=r['hands']['l']
            poly(c,[(x-89,y-116),(x+10,y-78),(x,y),(x-98,y-28)],'fffef1',3)
            oval(c,x,y,15,14,'e7b085',2)
            line(c,[(x-11,y-6),(x-6,y+4)],'be3a42',3)
            for j in (-1,0,1):line(c,[(x-26,y+14*j),(x-40,y+25*j)],'bd374d',4)
        f.walk('HICCUP',(1750,1170),(1450,1170),t0=0,emo='scared',
               over=dict(_wear=dict(costume='suit'),reach={'l':(-.25,-.53-.06*ramp(p,.31,.68))}),after=paper)
    if n==5:
        def perch(c,r):
            x,y=r['hands']['l']
            T.parrot(c,x,y-7,1.45,-1,t,.5+.5*sin(13*t))
        f.on('WIFE',at=(1450,1170),d=-1,emo='smile',over=dict(reach={'l':(-.26,-.41)}),after=perch)
    if n==6:
        def motor(c):
            OB.car(c,1750,1145,229,d=-1)
            for j in range(7):
                u=(t*.73+j/7)%1
                halo(c,1320+78*u+25*sin(t+j),947-244*u,41+68*u,68+39*u,'463e4b',.9*(1-u))
        f.put(1145,motor)
    if n==7:
        def tin(c):
            T.laundry_cart(c,659,1168,.98)
            box(c,588,820,157,89,'db623d',11)
            box(c,598,829,137,70,'fff9dd',11)
            box(c,571,903,190,61,'c84f32',12)
            box(c,579,905,174,24,'573938',10)
        f.put(1172,tin)
    if n in (8,9):
        f.put(1150,lambda c:box(c,1426,797,38,359,'674452',8))
        def clock(c):
            x,y=1445,815
            oval(c,x,y,101,101,'fff4db',9)
            for i in range(12):oval(c,x+84*sin(i*pi/6),y-84*cos(i*pi/6),4,4,'423040')
            h=22+3*p if n==8 else 7
            for l,a in ((51,h*pi/6),(75,h*2*pi)):line(c,[(x,y),(x+l*sin(a),y-l*cos(a))],'412b38',9)
        f.put(1151,clock)
    if n in (10,11,12):
        if n==10:
            for i,age in enumerate(('adult','teen','elder','adult','kid')):
                f.on(K.extra(893+i,age),at=(1600+111*i,987),d=-1,emo='surprise' if i%2 else 'sad')
        a=t-q.word('c06_n5','her')
        u=ramp(f.t,.1,.74) if n==10 else 1-ramp(a,.1,.76) if n==12 else 1
        x=1565-47*u
        def gate(c):
            for j in range(8):box(c,x+j*56,963,27,226,'935442',8)
            box(c,x-10,934,465,46,'cc8059',8)
        f.put(1200,gate)
        f.on('ROSIE',at=(1410,1170),d=1 if n==10 else -1,emo='angry' if n==10 or (n==12 and a<.4) else 'sad',
             look=(.9,0) if n==10 else (-.78,.26),over=dict(motion_yaw=.12 if n==10 else -.43,reach={'r':((x-1400)/425 if n==10 else .12+.14*u,-.49+.15*(1-u))},arms_front=True))

def gate_open(c):
    for j in range(8):box(c,1610+j*56,939,27,178,'935442',8)
    box(c,1600,912,465,40,'cc8059',8)

def room(f,n):
    t,p=f.s.t,f.p
    awake=n>=24
    def rest(c):
        u=ramp(t,q.word('c06_r2','wanted'),q.word('c06_r2','see'))
        box(c,982,444,396,231,'fff9eb',62)
        c.save();c.rectangle(977,280,409,393);c.clip()
        r=P.draw(c,'BEN',1180,1012,t,1,1.31,line_id=f.id,blink=1-u,
                 emo='sad' if awake else 'neutral',mouth=core.speaking(f.s.shot,t) if n==26 else 0,
                 look=(.74,.21) if n!=28 else (-.64,-.7),face_roll=.15*(1-u))
        f.s.rigs['BEN']=r
        c.restore()
        box(c,1003,648,354,64,'c8e0e4',25)
        for j in (-1,1):
            x=1180+j*107
            T.tube(c,[(x-j*65,654),(x,698)],'246bd2',48,3)
            if n>=22:T.glove(c,x,696,1.14,j,j<0,pi-j*.33)
            else:
                oval(c,x,708,24,29,'ffd6b5',3)
                for a in range(4):T.tube(c,[(x-15+10*a,716),(x-13+10*a,741-3*abs(a-1))],'ffd6b5',11,1)
    f.put(1155,rest)
    def table(c):
        box(c,480,871,443,238,'a65f48',13)
        box(c,453,853,495,39,'dba674',9)
        box(c,501,613,18,246,'694553',6)
        line(c,[(473,610),(681,610)],'573e47',14)
        if n>15:
            arrival=ramp(t,q.word('c06_n7','somebody'),q.word('c06_n7','parrot'))
            y=610-6*(1-arrival)
            x=604-835*(1-arrival)**2
            if n==16:
                h=x-779*ramp(t,q.word('c06_n7','parrot'),q.word('c06_n7','parrot')+.57)
                T.tube(c,[(h-783,y+145),(h-127,y+42)],'e273a2',77,4)
                T.tube(c,[(h-130,y+42),(h+32,y+11)],'f4c9a8',35,3)
            T.parrot(c,x,y,2.21,1,t)
            box(c,x+2,y-89,69,38,'fff9ea',4)
            label(c,'BEN',x+36,y-70,23)
        if n==16:
            # "Nobody leaves a card": the stand is empty, only the outlines of missing cards and a cobweb
            box(c,566,690,262,166,'c78f63',10);box(c,580,704,234,104,'8a5a44',6,2)
            for j in range(3):
                X=592+j*74
                c.save();c.set_dash([9,7]);c.set_line_width(3);c.set_source_rgba(1,.94,.86,.75)
                c.rectangle(X,716,62,80);c.stroke();c.restore()
            for k in (18,34):line(c,[(814-k*1.5,704),(814-k,704+k*.6),(814,704+k*1.1)],'e9e2da',2)
            label(c,'CARDS',697,832,30,'fff4e4')
        if n==19:
            box(c,661,660,204,196,'fffbeb',14)
            box(c,661,660,204,54,'bf4055',10)
            label(c,'DAY',763,687,37,'ffffff')
            label(c,'2',763,785,111)
        if n<22:
            for j in range(2):T.glove(c,523+j*62,850,1.1,1,j==0,.94)
        if n==28:
            a=t-q.word(f.id,'windows')
            u=ramp(a,0,.35)
            box(c,741,672,122,181,'dcf9ff',13)
            rect(c,748,744,108,101,'76c9d7')
            oval(c,802,742+15*u*sin(t*30),54,12,'b0f3f8')
            for j in range(4):
                oval(c,756+j*28,742-u*(53+27*sin(t*22+j)),6,10,'b0f3f8',0,u)
    f.put(1165,table)
    if n==15:
        f.put(1500,lambda c:rect(c,0,0,2400,1350,'19275e',.58*sin(pi*p*2.5)**2))
    if n in (20,21):
        def stool(c):
            box(c,1575,913,196,67,'94614b',10)
            box(c,1575,907,196,14,'d7a574',5)
        f.put(940,stool)
        # The tray bridges the gap between the chair and the quilt. Slide the
        # stack onto it on "sandwiches", then hold the folded-arms reaction.
        put_down=ramp(t,q.word('c06_n8b','sandwiches'),q.word('c06_n8b','anyway')+.12)
        def tray(c):
            box(c,1475,772,42,328,'465468',10)
            box(c,1418,1080,174,22,'354358',8)
            box(c,1234,754,399,32,'ba8062',11)
            if n==21:
                for j in range(6):OB.sandwich(c,1580,754-j*38,327)
        f.put(1166,tray)
        def lunch(c,r):
            x,y=r['hands']['l']
            for j in range(6):OB.sandwich(c,x+(1580-x)*put_down, y+(754-y)*put_down-j*38,327)
        crossed=q.M.arms_crossed(f.t,-1,'OMAR')
        pose={k:crossed[k] for k in ('reach','elbows','arms_front')} if n==21 else dict(
            reach={'l':(-.29-.047*put_down,-.41+.078*put_down)},arms_front=True)
        f.seat('OMAR','chair',d=-1,emo='angry',over=pose,after=lunch if n==20 else None)
    if n>=22:
        f.put(941,lambda c:box(c,1530,901,226,79,'ac785d',10))
        stop=q.word('c06_r2','run')
        k=min(t,stop)
        def knit(c,r):
            X.knitting(c,r,-1,k,.82)
            x,y=[sum(v[j] for v in r['hands'].values())/2 for j in (0,1)]
            for i in range(6):
                line(c,[(x-20+8*i,y+51),(x-20+8*i,y+76+7*sin(i))],'d89121',7)
            oval(c,x+5,y+32,7,6,'57333c',2)
        f.seat('ROSIE','chair',move='knit',t=k,d=-1,
               over=dict(motion_yaw=-.38,lean=(-.083*ramp(t,q.word('c06_r3','said'),q.word('c06_r3','sleep')) if n==27 else 0)+.014*sin(2.1*t),face_roll=.02*sin(1.4*t),**({'mouth':core.speaking(f.s.shot,t)} if n in (24,25) else {})),
               emo='smile' if n==27 and p>.46 else 'scared' if n==28 else 'sad',
               look=(-.74,.74-.94*ramp(t,stop,stop+.26)),after=knit)
def scene(s,n):
    with Frame(s) as f:
        if n==2:q.LINE(f)
        elif n<=14:queue(f,n)
        elif n==17:
            q.BEDS(f)
            f.on('VOSS',at='right',d=-1,emo='sad',after=lambda c,r:T.grip(c,r,T.clipboard,'l',d=-1))
        elif n==29:
            u=ramp(s.t,q.word(f.id,'falls')-.24,q.word(f.id,'river')+.34)
            f.opts.update(fall=u)
            def runners(c):
                for x,d in ((765,1),(1780,-1)):
                    a=min(1,max(0,(u-(.045 if d<0 else 0))/.72))
                    c.save();c.rectangle(602,502,1298,402);c.clip()
                    c.translate(x,727);c.scale(d,1);c.rotate(.43*a*a+.48*max(0,(u-.72)/.28)**1.4)
                    for j in range(15):
                        b=18+j*33+5*sin(6*s.t+j)
                        line(c,[(b-7,-8),(b,-26),(b+6,-9)],'412f45',5)
                        box(c,b-9,-46,18,23,'fa742b',6,1)
                        oval(c,b,-53,8,8,('a35942','ffd7ac','bf754d')[j%3],1)
                    c.restore()
            f.put(925,runners)
        else:room(f,n)

def move(camera,shot,u):
    if shot.action=='c06_12':
        dt=shot.start/30+u-shot.line['t0']
        return dict(camera,z=shot.camera[2]*(1+.021*dt))
    if shot.action=='c06_28':
        a=shot.start/30+u-q.word('c06_n10','windows')
        intensity=ramp(a,0,.33)*(1-ramp(a,.67,1.36))
        return dict(camera,cx=camera['cx']+10*intensity*sin(a*47),
                    cy=camera['cy']+8*intensity*cos(a*37))
    return camera

# The next people in the noon montage arrive after the preceding patient leaves.
# Gate clock to dawn compresses the night. Calendar rewinds to day two.
NEW_TIME={'c06_n2_01','c06_n3_01','c06_n3_02','c06_n4_01','c06_n4_02','c06_n4_03',
          'c06_n8b_01','c06_n9_01','c06_r2_01'}
# Cut from the wrist and clock to Rosie already at the gate.
NEW_TIME.add('c06_r1_01')
WAIVE={
    # Ben is tucked into the high bed or the first bed in the matching ward view.
    'FEET_OFF_FLOOR':{'c06_15','c06_17','c06_20','c06_22','c06_28'},
    # Tight insert of the crossed needles and the extra knitted finger.
    'HEAD_EDGE':{'c06_23'},
    # She is addressing the people on her right. Ben is the only named listener.
    'EYELINE':{'c06_10'},
}
