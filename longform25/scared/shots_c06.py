"""Whitepan's alarm. The same pulse goes from the pillar to the bed."""
from sc_kit import *
G=globals()
def cut(id,*shots,cues=()):line(G,'c06_'+id,*shots,cues=cues)
BED='sc_bedroom:night+wardrobe'
GAP='sc_bedroom:night+gap'
PUMP='sc_pump:night+motion'
MINE='sc_cut:night+motion'
LAKE='sc_lake:night+motion'
J,Y,MIL='JUNO','BEN','MILO'
coat=dict(pj=True,hoodie=True)
def blank(f):pass
def pump(view,paint=blank,**kw):
    return S(PUMP,view,paint,live=dict(running=1,t=lambda f:f.T),**kw)
def insert(fn,**kw):return ins(lambda f,c:fn(c,f.p,f.t),**kw)
def moment(f,word,fallback):
    try:return clamp(f.p-f.word(word)/f.s.length)
    except IndexError:return fallback

def impact(i):
    def paint(f):
        hit=moment(f,('hits','bigger','shoe')[i],.55)
        if i<2:
            bedding(f)
            jump=f.u(hit-.04,hit+.17)
            f.on(Y,(1230,959-45*i-42*jump),k=1,d=-1,pj=True,asleep=i==0 and f.p<hit,lean=-.13+.22*jump,
                 emo='surprise',look=(-.84,-.42),reach={'l':(-.23,-.48-.18*jump)})
        def draw(c):
            a=moment(f,('hits','bigger','shoe')[i],.55)
            q=(f.p-a)/(.37 if i else .31)
            if abs(q)>1:return
            # The outside pane catches the throw and sends it back down.
            y=489+204*q*q
            c.save();c.rectangle(866,339,279,243);c.clip()
            c.translate(990-92*abs(q),y)
            c.rotate((i+1)*q*.48)
            if i==2:
                z=.92-.46*abs(q)
                c.scale(z,z)
                box(c,-92,-29,183,53,'e06c4a',25,4)
                box(c,-92,9,183,21,'fff1cc',9,4)
                oval(c,-49,-24,26,9,'573344',2)
                for x in range(-8,42,16):stroke(c,[(x,-25),(x-9,-8)],'fff1cc',5)
            else:
                r=13+i*16
                poly(c,[(-r,0),(-r*.6,-r),(.7*r,-.8*r),(r,.4*r),(0,r)],'c3c1bc',3)
            c.restore()
            if q>=0:bang(c,990,490,100,q)
        f.put(100,draw)
    return S(BED,V(1115,561,754-i*80),paint,live=dict(nails=5),shake=(.47,.56,.35)[i])
def pull(f):
    q=f.u(.54,.97)
    def plank(c,r):
        x,y=r['hands']['l']
        c.save();c.translate(x,y);c.rotate(.05-.55*q)
        box(c,-340,-26,390,52,'b57a48',4,3)
        for a in [-315,28]:oval(c,a,0,6,6,'ddd7c8',2)
        c.restore();T.grasp(c,Y,r,'l')
    f.on(Y,(1245,884),d=-1,pj=True,emo='surprise',reach={'l':(-.31+.13*q,-.59+.16*q)},after=plank)
def last_throw(f):
    impact(2).paint(f)
    pull(f)
def bedding(f):
    def pillow(c):
        box(c,1090,544,340,290,'6d4140',46,6)
        box(c,1100,568,320,209,'fff2d4',61,4)
    f.put(830,pillow)
    f.put(1140,lambda c:rect(c,0,0,2400,1350,"182145",.22))
    f.put(1090,lambda c:box(c,982,722,492,214,'b46044',50,5))
def doze(f):
    bedding(f)
    f.on(Y,(1230,965),k=1,d=-1,pj=True,asleep=True,lean=-.18)
cut('n1',S(BED,V(1115,585,920),doze,live=dict(nails=5),transition='in'),impact(0),impact(1),
    S(BED,V(1070,558,829),last_throw,live=dict(nails=4),shake=.35),cues=['a little','then a bigger','then a shoe'])
def outside(f):
    def bin(c):
        # The camera looks up the alley, past the lip of the bin.
        grad(c,400,0,1470,1200,'1e233e','846481')
        for i in range(44):
            oval(c,600+i*137%1070,210+i*79%610,2,2,'fff2c5',0,.75)
        halo(c,894,495,205,205,'fff3c9',.26)
        oval(c,894,495,52,52,'fff2cf',0)
        for side in (-1,1):
            c.save();c.translate(1170,0);c.scale(side,1)
            poly(c,[(214,1180),(450,529),(809,194),(809,1180)],'675569',5)
            for i in range(3):
                x=373+112*i
                y=745-101*i
                poly(c,[(x,y),(x+83,y-74),(x+42,y+97),(x-42,y+158)],'ffce86',6)
                stroke(c,[(x+38,y-31),(x-4,y+128)],'654355',8)
            stroke(c,[(398,578),(809,184)],'382f46',32)
            c.restore()
        poly(c,[(1093,900),(1307,900),(1350,1135),(1050,1135)],'44716c',6)
        for x in range(1130,1290,45):box(c,x,937,14,165,'305452',6,2)
        box(c,1080,880,240,32,'7fa58d',10,5)
    f.put(870,bin)
    def paper(c,r):
        x,y=r['hands']['l']
        T.mine_map(c,x-73,y,198,f.u(0,.36))
        T.grasp(c,J,r,'l')
    count=f.id.endswith('j2')
    slip=f.u(.54,.64)-f.u(.66,.83)
    wind=sin(8*pi*f.p)
    def gust(c):
        for i in range(5):
            x=730+(i*237+1510*f.p)%920
            y=445+i*87
            stroke(c,[(x-90,y+6),(x,y),(x+36,y-7)],'fff5da',3,.52)
            poly(c,[(x+39,y-8),(x+52,y-21),(x+76,y-16),(x+54,y-7)],'ce9356',1)
    f.put(874,gust)
    f.on(J,(1200+42*slip,880),listen=True,k=1,lean=.045*wind+.27*slip,d=-1,face_yaw=-.12,arms_back=True,emo='focused',look=(-.5,.6 if count and f.p<.48 else -.9),
         ra=(.79+.36*wind+1.1*slip,.22),reach={'l':(-.21,-.47)} if count else {'l':(-.35,-.54)},after=paper if count else None)
cut('j1',S('sc_street:night',V(1110,707,1050),outside,tilt=-60,air=True,live=dict(front=False,scroll=0,holes=[12,7])))
cut('b1',S(BED,V(1070,517,607),lambda f:f.on(Y,(1180,884),d=-1,after=lambda c,r:TALKBOX(c,f.s.shot,f.T,r,{}),pj=True,emo='surprise',look=(-.7,.8)),dlg=False,live=dict(nails=4)))
cut('j2',S('sc_street:night',V(1100,686,1020),outside,tilt=-25,air=True,live=dict(front=False,scroll=0,holes=[12,7])))
def jamb(c):
    # The cornice projects above the wardrobe, even while the opening is blocked.
    box(c,1510,313,279,468,'86624c',4,4)
    box(c,1524,329,248,451,'f1d6af',3,3)
    rect(c,1534,342,226,438,'43384a')

def turn(f):
    f.put(110,jamb)
    def sash(c):
        grad(c,856,319,294,270,'24243f','846481')
        for x,y in [(891,389),(1094,376),(1063,427),(911,454)]:
            oval(c,x,y,2,2,'fff5ce',0)
        box(c,841,306,325,25,'ffe2bb',4,3)
        box(c,839,581,330,20,'efcca7',4,3)
    f.put(140,sash)
    vault=f.u(0,.46)
    drop=f.u(.29,.57)
    u=f.u(.06,.49)
    f.on(J,(1006-46*vault,790-32*sin(pi*vault)+220*drop),
         'climb' if vault<1 else 'idle',t=.31+.78*vault,
         k=.83+.32*vault,listen=True,lean=.19*(1-vault),motion_yaw=.36,
         emo='focused',face_yaw=.12+.72*f.u(.63,.91),
         reach={'l':(-.145-.085*drop,-.39-.01*drop),'r':(.23,-.52-.06*drop)})
    def hem(c,r):
        if u>=1:return
        x,y=r['hands']['l']
        a,b=r['hands']['r']
        box(c,x,y,a-x,117*(1-u)+6,'9cc3ef',6,2)
        if u<.68:
            stroke(c,[(1300,y+8),(1300,y+104*(1-u))],'6994bc',3)
            oval(c,1306,y+24,4,4,'fff5dd',1)
        box(c,x,y-13,a-x,20,'2065be',8,3)
        for side in 'lr':T.grasp(c,Y,r,side)
    f.on(Y,(1300,1010),emo='surprise',face_yaw=-.4+1.24*f.u(.53,.84),
         lean=0,arms_front=True,after=hem,
         reach={'l':(-.105-.085*f.u(.5,.73),-.595+.245*u),'r':(.105+.125*f.u(.5,.73),-.595+.245*u-.21*f.u(.55,.87))},**coat)
def shove(f):
    q=f.u(.13,.86)
    def slide(c):
        with B.cam_of(GAP).on():
            B.wardrobe(c,B.DOOR-.12-.76*q,5.12,1.3,col='503b38')
    f.put(110,jamb)
    f.put(855,slide)
    edge=1769-168*q
    def torch(c):
        u=f.u(.31,.72)
        x=edge+26
        halo(c,x,674,112*u+1,124*u+1,'ffed91',.94*u)
        poly(c,[(x,665),(x+11,680),(x+405,955),(x+127,994)],'fff4ac',0,.42*u,False)
    f.put(862,torch)
    for i,who in enumerate((Y,J)):
        y=875+55*i
        k=.93+.1*i
        h=K.height(who,k)
        f.on(who,(edge+(.30+.31*i)*h,y),'walk',t=.85*q,k=k,d=-1,lean=-.17-.08*sin(pi*q),emo='focused',
             reach={'l':(-.30,-.57),'r':(-.30,-.68)},arms_front=True,
             **(coat if not i else dict(listen=True)))
def peek(f):
    return (f.u(0,.45),lambda c,x,y,k:P.person(c,MIL,x,y,f.u(0,.45)*.86,-1,k,'walk' if f.p<.45 else 'idle',emo='sad',look=(-.6,-.4)))
cut('n2',S(BED,V(1150,597,1160),turn,pan=(205,0,1)),
    S(GAP,V(1865,605,753),shove,pan=(-155,0,1)),
    S(GAP,V(1660,626,650),blank,live=dict(peek=peek),push=1.09),cues=['small','milo'])
cut('m1',S(GAP,V(1570,645,558),lambda f:f.on(MIL,(1665,856),d=-1,emo='sad',look=(-.6,-.5))))
def run(f):
    def beam(c,r):
        x,y=r["torch"]
        halo(c,x,y,69,69,"fff4ac",.86)
        poly(c,[(x,y-6),(x+479,1050),(x+453,1126),(x,y+6)],"fff3ac",0,.24,False)
        oval(c,x+460,1090,105,21,"fff7c1",0,.48)
    for who,x,y,k in [(J,167,1028,.81),(Y,427,1070,.88),(MIL,722,1100,.94)]:
        speed=1040/(f.s.length*K.height(who,k)*M.pose('run',1,1,who)['travel'])
        f.walk(who,x,2200,y,'run',speed=speed,k=k,after=beam if who==MIL else None,view='side',emo='focused',**(coat if who==Y else dict(listen=True) if who==J else {}))
def reeds(c):
    for i in range(29):
        x=i*234-120
        for j in range(5):
            a=x+27*j
            b=940+102*sin(i*13+j)
            poly(c,[(x,1120),(a,b),(x+29,1120)],'183d42',0)
        stroke(c,[(x,1110),(x+20,885+80*sin(i))],'244243',6)
        oval(c,x+20,871+80*sin(i),10,36,'603e38',2)
race=S(LAKE,V(690,883,1380),run,live=dict(torch=True),parallax=reeds)
race.follow=lambda u,l:(min(1710,690+1040*u/l),883)
def steps(f):
    t=f.p*1.25
    x=1590+K.height(Y,.78)*M.pose('walk',t,1,Y)['travel']
    f.on(Y,(x,999-141*f.u(.1,.92)),'walk',k=.78,t=t,view='side',**coat)
cut('n3',race,S(LAKE,'house',blank,live=dict(torch=True),tilt=110),S(LAKE,V(1710,992,506),steps,pan=(213,-107,1)),cues=['old','but'])
def signature(f):
    q=f.u(.08,.56)
    f.on(Y,(1334,936),k=1.06,d=-1,look=(-.91,.35-.68*q),
         face_yaw=-.7+.42*q,emo='surprise',mouth=.36*q,**coat)
cut('n4',pump('wheel',push=1.08),pump(V(590,555,1170),pan=(338,-26,1)),pump(V(820,566,954),whip=V(967,549,356)),
    pump(V(1291,542,436),signature,pan=(17,-6,1)),cues=['it keeps','note','signed'])
def point(f):
    hero=f.id.endswith('n12')
    q=f.u(.19,.72)
    f.on(Y if hero else J,(1006,1055),k=1.63 if hero else 1.71,
         emo='surprise' if hero else 'focused',look=(.91*q,-.81*q),
         face_yaw=1.05*q,motion_yaw=.74*q,
         reach={'r':(.23+.08*q,-.54-.27*q)},**(coat if hero else dict(listen=True)))
cut('n5',insert(T.ins_salt_glass),pump(V(1193,480,902),point,pan=(66,-14,1.03)),
    S(MINE,'wide',blank,tilt=78),S(MINE,V(1200,842,1760),blank,live=dict(water=lambda f:.72*f.u(.04,.68),thin=lambda f:.64*f.u(.42,1)),tilt=61),
    cues=['juno','the whole','and every'])
wet=dict(water=.72,thin=.64)
def crack(f):
    def draw(c):
        pts=[(1151,807),(1204,834),(1183,866),(1245,887)]
        for i in range(3):
            x,y=pts[i];a,b=pts[i+1];q=1 if f.g.tilt else f.u(.12+.08*i,.24+.08*i)
            if q:stroke(c,[(x,y),(x+(a-x)*q,y+(b-y)*q)],'603848',9)
        for d in (-1,1):
            q=f.u(.38,1)
            if q:halo(c,1200+d*1120*q,568,138,65,'fff0a3',.95)
    f.put(200,draw)
def neighbours(f):
    def paint(c):
        for x,who,col,d,h,quilt in [(640,P.TOWN[6],'845368',-1,209,'bc6646'),
                                    (1760,P.TOWN[11],'385857',1,241,'709451')]:
            box(c,x-240,186,480,263,'804737',7,6)
            grad(c,x-221,205,442,226,col,'98746b')
            poly(c,[(x-254,186),(x-118,82),(x+127,82),(x+254,186)],'934033',5)
            if d<0:
                box(c,x-182,226,135,77,'edc38d',4)
                rect(c,x-174,234,119,61,'382f56')
                rect(c,x-116,233,6,62,'edc38d')
                oval(c,x-143,252,11,11,'ffe4a9',0)
                box(c,x+115,356,93,75,'70403c',4)
                for y in (349,339,329):box(c,x+127,y,59,10,'ebbe78',2)
            else:
                oval(c,x+120,259,34,34,'ffc879',3)
                stroke(c,[(x+120,236),(x+120,259),(x+135,259)],'603747',4)
                box(c,x-148,240,125,13,'9c6741',3)
                for i in range(6):box(c,x-141+17*i,211+i%3*5,15,29-i%3*5,('bb6962','efdca1')[i%2],2)
            cx=x+(18 if d==1 else -47)
            y=431-.32*h
            k=h/K.height(who,1)
            t=f.t+(1 if d<0 else 0)
            p=M.sleep(t,d,who)
            bed=dict(x=cx,bed_y=y,d=d,H=h,who=who,p=p,
                     r0=M.probe(who,cx,y+h*p['_off'][1],p,t,k))
            M.pr_bed(c,bed)
            bed['r']=M.draw(c,'sleep',who,cx,y,t,d,k,props=False,seat=(cx,y))
            M.pr_quilt(c,bed,quilt)
    f.put(130,paint)
def feet(f,c):
    wood(c,'674451','965d58')
    for d in [-1,1]:
        with T.at(c,960+330*d,233-(110*f.u(.65,.96) if d>0 else 0),1.82):T._foot(c,0,0,d)
cut('n6',S(MINE,V(1200,832,1120),crack,shake=.33,live=wet),
    S(MINE,V(1200,741,2210),crack,live=dict(**wet,wave=lambda f:f.p),tilt=-132),
    S(MINE,V(1200,411,1800),neighbours,live=wet,pan=(0,-42,1.07)),ins(feet),cues=['old pipes','but','nobody who\'s'])
cut('n7',pump(V(1530,530,743),pan=(104,11,1.06)),insert(T.ins_photo,pan=(0,0,.91)),ins(lambda f,c:T.ins_photo(c,1,0),pan=(-30,20,1.16)),cues=['old man',"that's your"])
@T._insert
def shift(c,u,t):
    T._mine(c,t)
    # Receding timber frames and rails behind the shaft.
    grad(c,497,59,442,410,'251923','794737')
    for j in range(5):
        a=.62**j
        x,y=718-211*a,288-204*a
        stroke(c,[(x,288+182*a),(x,y),(1436-x,y),(1436-x,288+182*a)],'a96b42',21*a)
        stroke(c,[(x+7*a,y+12*a),(1429-x,y+12*a)],'d39356',4*a)
    for x in (523,895):stroke(c,[(718,288),(x,470)],'e19b65',6)
    grad(c,0,438,970,130,'b77c4c','513333')
    for x in range(0,1000,96):stroke(c,[(x,438),(x*1.25-120,550)],'593331',3)
    for j in range(9):box(c,-43,j*69-18,259,68,'82513c',8,4)
    v=max(0,(u-.13)/.52)
    lean=1-smooth((u-.12)/.16)
    hit=T._knocks(v)
    r=P.person(c,'GRANDPA',435-87*lean,491,t,-1,.96,'idle',face_yaw=-1.07,motion_yaw=-.94,
               blink=lean,lean=-.12*lean,arms_front=True,reach={'l':(-.14-.11*hit,-.52)},emo='focused')
    a,b=r['hands']['l']
    pts=[(216+35*(1-hit)*(1-lean),b-23),(a,b),(a+104,b+29),(a+120,b+15)]
    stroke(c,pts,'37232a',23);stroke(c,pts,'da9658',16)
    T.grasp(c,'GRANDPA',r,'l')
    T._rings(c,216,b-23,v)
    box(c,521,413,395,62,'271c22',11,6)
    for i,who in enumerate(('DRIVER','DAD','FATHER')):
        x=847-i*126
        for dx in (-46,46):box(c,x+dx,347,10,117,'bb8051',4,2)
        for y in range(364,470,31):box(c,x-47,y,102,8,'edb16e',3,2)
        q=ramp(u,.286+.156*i,.53+.156*i)
        if not q:continue
        step=ramp(u,.84,.94)
        pat=ramp(u,.87,.918)-ramp(u,.975,1)
        h=270+32*i
        c.save();c.rectangle(450,0,500,467+24*step);c.clip()
        rig=P.person(c,who,x-32*step,467+h*(1-q)+21*step,q*4+step*.28,-1,h/K.height(who,1),
            'climb' if q<1 else 'walk' if 0<step<1 else 'idle',hat='cap',hat_col=('a86438','d99a42','b87b36')[i],
            outfit=dict(top=('794235','98754e','734e39')[i]),emo='smile',
            **({'reach':{'l':(-.27-.12*pat,-.63-.18*pat)},'arms_front':True} if i==2 and q==1 else {}))
        mx,my,mr=rig['head']
        halo(c,mx-mr,my-mr*.66,31,28,'ffe285',.8)
        oval(c,mx-mr*.92,my-mr*.67,7,7,'fff6cc',2)
        c.restore()
    T.falling(c,216,38,667,403,t,.23)
    # Enamel pendant and a hot filament, kept in colour.
    stroke(c,[(693,0),(693,81)],'342229',7)
    halo(c,693,108,244,244,'ffab3e',.71)
    oval(c,693,108,23,31,'fff3a9',3)
    poly(c,[(633,105),(674,72),(711,72),(753,105)],'714233',4)
    stroke(c,[(637,106),(750,106)],'ffcf70',6)
    halo(c,693,122,66,54,'fff8a4',.88)

def listening(f,c):
    # Close enough to see his closed eyes and the grain of the wood.
    c.save()
    c.translate(960,540)
    z=1.63-.14*f.u()
    c.scale(z,z)
    c.translate(-612,-343)
    shift(c,.02+.11*f.p,f.t)
    c.restore()
def memory(f,c):
    start=moment(f,'knocked',.6)
    u=.28+.33*ramp(f.p,start,.39)+.39*ramp(f.p,.39,.93)
    shift(c,u,f.t)
cut('n8',ins(lambda f,c:shift(c,.02*f.p,f.t),mem=True),ins(listening,mem=True,pan=(-28,12,.95)),ins(memory,mem=True,pan=(0,0,.92)),cues=['he listened','he knocked'])
def cradle(f,home=False):
    awake=home and f.p>moment(f,'cough',.81)
    def draw(c):
        x,y=(1240,880) if home else (795,917)
        for a in [-156,156]:box(c,x+a-10,y,20,143,'78412c',7,4)
        box(c,x-184,y-102,368,166,'ad6039',34,5)
        box(c,x-171,y-86,342,120,'fff0cf',26,4)
        T._baby(c,x-66,y-31-10*awake,1.12)
        if awake:
            u=f.u(moment(f,'cough',.72),.98)
            for i in range(2):
                a=35+i*21+53*u
                stroke(c,[(x-66-a,y-59),(x-69-a*1.1,y-42),(x-66-a,y-23)],'fff6bf',6,1-u)
        box(c,x-193,y,386,62,'df964a',18,6)
        for a in range(-155,160,52):oval(c,x+a,y+30,8,8,'fff2bc',2)
    if not home:
        def old_panel(c):
            # Before Dole's orders the machinery carried two flow meters.
            box(c,835,351,442,322,'436259',19,8)
            for x in (944,1164):
                C.dial(c,x,504,88,.72+.11*sin(f.p*27))
                for j in range(3):box(c,x-66,610+j*15,132,8,'213c3b',3)
            for x in (855,1258):
                for y in (372,649):oval(c,x,y,6,6,'c3caaf',1)
        f.put(910,old_panel)
    if home:
        def bed(c):
            box(c,475,580,518,470,'844631',33,5)
            box(c,504,622,403,237,'fff1c6',44,6)
            box(c,438,822,615,229,'c7754d',26,6)
            if abs(f.p-moment(f,'thunder',.24))<.095:
                poly(c,[(1111,340),(995,537),(1070,519),(1007,675),(1190,450),(1104,468),(1195,340)],'fffcc8',4)
                halo(c,1090,510,430,421,'fff9ba',.62)
        f.put(900,bed)
        f.on('MOM',(780,1000),'idle' if awake else 'asleep',k=1.03,lean=.12 if awake else -.18,emo='surprise' if awake else 'neutral',look=(.76,.6))
        f.put(1050,lambda c:box(c,443,760,610,275,'d98158',40,6))
    f.put(1100,draw)
def dream(f,c):
    cut_at=max(.48,min(.83,moment(f,'feet',.68)))
    if f.p<cut_at:
        grad(c,-100,-100,2120,1280,'35304c','925557')
        box(c,216,72,1450,998,'f6d8b2',226,14)
        q=f.u(.18,cut_at)
        P.person(c,Y,935,2455-56*q,f.t,1,5.35,'idle',pj=True,blink=1,emo='sad',
                 face_roll=.13-.1*q,mouth=0,front=True)
        box(c,-60,892-62*q,2070,333,'a55544',100,12)
        rect(c,0,0,1920,1080,'152657',.23)
    else:
        wood(c,'594353','916053')
        for i in range(2):
            q=f.u(cut_at+.09*i,cut_at+.13+.09*i)
            x=630+i*645
            halo(c,x,561,312,354,'241930',.22+.57*q)
            with T.at(c,x,93+163*q,1.65,0,1):T._foot(c,0,0,2*i-1)

def danger(f,c):
    T.ins_map(c,f.p,f.t,reveal=1)
    for i in range(7):
        q=f.u(.08*i,.08*i+.12)
        if q:
            x=948-i*91;y=554+31*(-1)**i
            oval(c,x,y,24*q,16*q,'25374c',0)
            oval(c,x+29,y,8*q,10*q,'3f506b',0)
    if f.p>.64:bang(c,378,552,92,(f.p-.64)*1.25)
cut('n9',pump(V(598,752,1140),cradle,mem=True),S('sc_bedroom:night',V(929,706,1220),lambda f:cradle(f,True),mem=True),
    ins(dream),ins(danger),cues=['your mom',"that's you",'and they'])
def shoulders(f):
    f.on(Y,(975,1095),emo='sad',look=(.8,.2),**coat)
    f.on(J,(1140,1095),d=-1,listen=True,emo='focused' if f.p<.47 else 'smile',lean=-.07,
         reach={'l':(-.476,-.676),'r':(-.271,-.598)},arms_front=True)
cut('j3',pump(V(1086,753,709),shoulders,pan=(-69,0,1)))
def saved(f):
    scroll=3090*(.56*f.p+.44*f.u(0,1))
    f.live(scroll=scroll,holes=[12,7],fences=[12,7],front=False)
    for i,n in enumerate([12,1,2,3,4,5,6,7]):
        x=362+649*i-scroll
        group=(J,'DAD') if not i else ('MOTHER','FATHER','IVY') if n==7 else (P.TOWN[20 if i==2 else i*2],P.TOWN[i*2+1],P.KIDS[i])
        for j,who in enumerate(group):
            a=x+(j-(len(group)-1)/2)*157
            if who=='MOTHER' and -125<a<2525:
                def bundle(c,r):
                    hx,hy=r['hands']['l']
                    T._baby(c,hx+7,hy-15,.52)
                    T.grasp(c,'MOTHER',r,'l')
                f.on(who,(a,1060),emo='smile',reach={'l':(-.1,-.46),'r':(.14,-.5)},after=bundle)
                continue
            if -125<a<2525:
                d=-1 if j==0 else 1
                f.on(who,(a,1025+51*((i+j)%3)),'wave',t=f.t*1.45+.32*i+.17*j,
                     d=d,listen=who==J,emo='happy' if j!=1 else 'smile',front=True)
def release(f):
    q=f.u(.16,.65)
    def after(c,r):
        x,y,h=r['head']
        for d in [-1,1]:
            if q:
                a=x+d*.39*h
                stroke(c,[(a,y+.19*h),(a+d*q*5,y+(.19+.47*q)*h)],'abecfa',8)
                oval(c,a+d*q*5,y+(.19+.47*q)*h,5*q,8*q,'e7ffff',1)
    laugh=f.u(.49,.72)
    beat=sin(9*pi*f.p)*laugh
    f.on(Y,(957,1095+5*beat),emo='sad' if f.p<.55 else 'happy',blink=f.u(.42,.59),
         mouth=laugh*(.53+.22*beat),face_roll=.07*beat,front=True,after=after,**coat)
    hug=f.u(.37,.78)
    f.on(MIL,(794,1096),lean=.05+.29*hug,emo='smile',blink=hug,
         reach={'r':(.28,-.58),'l':(-.16,-.37)},arms_front=True)
cut('n10',S('sc_street',V(1140,838,2140),saved,pan=(90,0,.95)),pump(V(910,789,593),release,pan=(-43,19,.94)),cues=["you weren't"])
cut('n11',insert(T.ins_string_finger),S('sc_bedroom:night+barricaded',V(960,430,800),blank,push=1.15),cues=['they'])
def ask(f):
    def phrase(c,r):
        import ifnlib as I
        from filmkit import core
        ln=f.s.shot.line
        n=core._aligned_visible(ln,f.T)[0]
        if not n:return
        for words in phrases(f.id,ln['text']):
            if n<=len(words):break
            n-=len(words)
        x,y,h=r['head']
        tip=c.user_to_device(x-.93*h,y+.46*h)
        TOP.append(lambda ctx:I.bubble(ctx,' '.join(words),n,540,325,tip,6,*core._bubble_size()))
    f.on(Y,(957,1095),d=-1,face_yaw=-.68,emo='sad',look=(-.8,.72),after=phrase,**coat)
cut('b2',pump(V(866,738,499),ask,dlg=False))
def witness(f):
    def speak(c,r):TALKBOX(c,f.s.shot,f.T,r,{})
    f.on(MIL,(665,1100),emo='sad',look=(.84,-.61),after=speak)
def floor_hit(f,c):
    wood(c,'565168','796263')
    a=moment(f,'floor',.4)
    q=(f.p-a)/.29
    halo(c,920,731,462,118,'321e32',.61)
    T._arm(c,920,348+218*smooth(1-abs(q)),530,-440,167,'9cc3ef')
    if q>0:bang(c,920,685,285,q)
def knocks(f):
    h=K.height(Y,f.k(1085))
    edge=1310+.365*h
    def panel(c):
        rect(c,edge,0,1000,1400,'695366')
        for i in range(9):
            x=edge+i*96
            box(c,x,0,95,1400,'765a57' if i%2 else '84675a',3,4)
            for y in range(80,1350,314):
                oval(c,x+35,y,6,6,'d0bb9c',2)
                stroke(c,[(x+18,y+30),(x+26,y+135),(x+19,y+228)],'65454b',4)

    a=moment(f,'walls',.12)
    b=moment(f,'ceiling',.4)
    if f.p>b-.075:
        beats=[b,b+.115,b+.225,b+.38,b+.49,b+.60]
        t=(f.p-min(beats,key=lambda u:abs(f.p-u)))/.055
        q=smooth(1-abs(t))
        def loft(c):
            grad(c,650,360,1480,780,'594353','aa7a6a')
            for x in range(660,2140,88):rect(c,x,400,24,630,'ebbd9b',.12)
            box(c,849,441,298,368,'593b38',5,5)
            rect(c,868,477,260,310,'36405a')
            for i in range(5):
                box(c,826,494+i*60,344,51,'a66b48',4,4)
                for x in (852,1144):oval(c,x,519+i*60,5,5,'decdbc',2)
            box(c,1660,438,380,562,'503b38',6,5)
            box(c,1680,480,154,415,'694544',4,4)
            oval(c,1810,695,9,9,'d9a458',2)
            for i in range(4):
                y=254+54*i
                box(c,650,y,1480,54,'926552' if i%2 else '815746',3,4)
                for x in range(790,2000,263):
                    oval(c,x,y+27,5,5,'dab893',2)
                    stroke(c,[(x+23,y+22),(x+121,y+18),(x+223,y+26)],'674540',3)
            box(c,869,966,991,207,'824537',19,5)
            box(c,903,939,888,134,'f7dec1',42,4)
            box(c,1150,927,650,138,'d58f41',28,5)
            box(c,939,882,241,72,'ffedcd',30,4)
            oval(c,1380,927,98,10,'693d43',0,.4)
        f.put(990,loft)
        f.on(Y,(1380,927),z=1095,k=1,asleep=True,pj=True,
             reach={'r':(.24-.06*q,-.79-.222*q),'l':(-.16,-.43)},arms_front=True)
        if t>=0:f.put(1250,lambda c:bang(c,1460,470,64,t))
        return
    f.put(980,panel)
    hits=(a,)
    q=min(hits,key=lambda p:abs(f.p-p))
    t=(f.p-q)/.05
    f.on(Y,(1310,1085),'knock',knock=.30+.095*clamp(abs(t)),pj=True,asleep=True)
    if t>=0:f.put(1250,lambda c:bang(c,edge,1085-.602*h,91,t))
cut('m2',pump(V(734,839,433),witness,dlg=False),ins(floor_hit,dlg=False),
    S('sc_bedroom:night+barricaded',V(1397,736,1230),knocks,dlg=False),cues=['you knocked','and the walls'])
def trace(f,c):
    T.ins_map(c,f.p,f.t,reveal=1,walk=f.u(0,.65),circle=f.u(.58,1))
def dance(f,c):
    # Opposing turns with a pulse on each step, keeping the central match.
    market_circle(SimpleNamespace(t=6.8*f.p+.11*sin(8*pi*f.p)),c)
cut('n12',pump(V(1214,474,938),point,pan=(39,-11,1.04)),*MATCH(ins(trace),ins(dance)),cues=['tunnels','nine hundred'])
def stop(f):
    end=max(.24,moment(f,'stops',.71))
    a=end*.16
    q=clamp((f.p-a)/(end-a))
    clock=f.s.length*(min(f.p,a)+(end-a)*(q-.5*q*q))
    f.live(t=clock-f.s.length*(a+end)/2,running=float(q<1))
    f.put(1600,lambda c:rect(c,0,0,2400,1350,'11152e',.24*f.u(.73*end,min(1,end+.11))))
    for who,x,y,d in [(MIL,775,1090,-1),(Y,978,1095,-1),(J,1184,1080,-1)]:
        f.on(who,(x,y),k=1.44 if who==MIL else 1.1,d=d,emo='surprise' if q>.74 else 'focused',look=(.36-1.3*ramp(q,.44,.76),-.26),mouth=.51 if q>.74 else 0,**(coat if who==Y else dict(listen=True) if who==J else {}))
cut('n13',S(PUMP,V(815,699,1080),stop,pan=(25,0,1.04)))


# The old portrait is the same still on the pump wall and in both close-ups.
# Grandpa cradles the baby across his lap. Its drawn arm is inside the wrap.
WAIVE={
    # Juno extends the far arm away from the window to balance on the lid.
    'ARM_DIR':{'c06_j1_a1','c06_j2_a1'},
    # Static photographed arm holding the sleeping baby, including its appearances on the pump wall.
    'ELBOW':{'c06_n5_a2','c06_n12_a1','c06_n7_a1','c06_n7_a2','c06_n7_a3','c06_n13_a1'},
    # Cross-section sleepers stay asleep while camera and pipes move.
    'FROZEN':{'c06_n5_a3','c06_n6_a3'},
    # Family track passes heads at both edges. Every family is anchored to the moving street.
    'SLIDE_NO_STEPS':{'c06_n10_a1'},
    # First helmet rises through bottom of frame. Families cross both margins.
    'HEAD_EDGE':{'c06_n8_a3','c06_n10_a1'},
    # The opaque shaft insert covers the entire underlying living room.
    'ON_PROP':{'c06_n8_a3'},
    # Sepia work clothes. Driver has a headlamp, Grandpa a flat cap and white moustache.
    'LOOKALIKE':{'c06_n8_a3'},
    # Last beat cuts from the sleeping face to the two drawn bare feet.
    'EMPTY_EDGE':{'c06_n9_a3'},
}
