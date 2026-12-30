"""Kettle Lake objects use m pixels/metre. Actors use k, anchored at floor unless noted."""
from math import sin,cos,pi,atan2,hypot
from filmkit.lib import K,M,A,SL,FX,OB
import bg_people as P
from bg_people import at,person,badge
from la_core import box,rect,line,oval,poly,label,halo
from la_hands import grasp,ball

def ppm(k):return K.PPM*k
def arms(d,a,b):return dict(zip(M.lead(d),[(a[0]*d,a[1]),(b[0]*d,b[1])]))
def clamp(q):return max(0,min(q,1))
def smooth(q):
    q=clamp(q)
    return q*q*(3-2*q)
def chair(c,x,y,k=1,d=1,height=.43):
    with at(c,x,y,ppm(k)/1000,0,d):
        h=height*1000
        for i in (-1,1):
            line(c,[(180*i,-h+30),(210*i,-12)],'523638',33)
        line(c,[(-190,-h),(-224,-h-410)],'744139',42)
        box(c,-274,-h-445,103,265,'c16a43',21,9)
        line(c,[(-246,-h-425),(-234,-h-220)],'f9b674',11)
        box(c,-246,-h,510,69,'ae553d',16,8)
        line(c,[(-225,-h+17),(236,-h+17)],'f6b971',10)
def table(c,x,y,m,w=1.6,h=.74):
    with at(c,x,y,m/1000):
        a=w*500;b=h*1000
        for j in (-1,1):
            box(c,j*(a-83)-34,-b+54,68,b-54,'644043',9,6)
        box(c,-a,-b,2*a,86,'b7653c',14,8)
        box(c,-a,-b-26,2*a,63,'edb370',14,6)
        line(c,[(-a+22,-b-11),(a-22,-b-11)],'ffda9a',9)
def seated(c,who,x,y,t=0,d=1,k=1,**pose):
    h=K.CAST[who]['body']['height']
    # Account for the different thigh thickness and height in the seated rig.
    chair(c,x,y,k,d,{'GRETA':.219,'BROCK':.235}.get(who,.193)*h)
    return person(c,who,x,y,t,d,k,'sit',**pose)
def folded(c,x,y,t=0,d=1,k=1,desk=True,**pose):
    p=dict(motion_yaw=.14*d,face_yaw=.37*d,arms_front=True,reach=arms(d,(-.018,-.425),(.043,-.422)),elbows=arms(d,(.125,-.39),(-.13,-.39)),ankles=arms(d,(.105,-.0385),(-.083,-.0385)),lean=0)
    r=seated(c,'GRETA',x,y,t,d,k,**{**p,**pose})
    if desk:
        table(c,x,y,ppm(k),1.03)
        for hand in 'lr':grasp(c,'GRETA',r,hand)
    return r
def bag(c,x,y,t=0,d=1,k=1,**pose):
    p=dict(motion_yaw=.54*d,arms_front=True,reach=arms(d,(.232,-.464),(-.146,-.38)))
    r=person(c,'GRETA',x,y,t,d,k,'walk',**{**p,**pose})
    hand=M.lead(d)[0]
    OB.backpack(c,*r['hands'][hand],ppm(k),at='grip',col='316cc0',rot=.1*sin(6*t))
    grasp(c,'GRETA',r,hand)
    return r
def kneel(c,x,y,t=0,d=1,k=1,**pose):
    p=dict(look=(d*.8,.67),emo='smile',lean=.12*d,knees=arms(d,(.151,-.198),(-.015,-.04)),ankles=arms(d,(.161,-.0385),(-.203,-.05)),foot_roll=dict(zip(M.lead(d),(0,.78*d))),root_y=.219)
    r=person(c,'GRETA',x,y,t,d,k,'kneel',**{**p,**pose})
    b=person(c,'TOBY',x+d*.79*ppm(k),y,t,-d,k,emo='smile',look=(-d*.77,-.75))
    return r,b

# Hand props. The local drawing units are millimetres.
ink='352937'
cream='fff4d5'
gold='f5b836'
def dog(c,x,y,m,d=1,t=0,walk=False,sit=False):
    from assetlib.animals import dog as spaniel
    spaniel.draw(c,x,y,m*.54,d,dict(pose='walking' if walk else 'sitting' if sit else 'standing',phase=t*1.4,wag=.6*sin(8*t)))
def tray(c,x,y,m,food='none',**kw):
    return OB.tray(c,x,y,m,food=food,col='b94740',**kw)
def sandwich(c,x,y,m,half=False,crusts=True,rot=0,d=1,bite=False):
    with at(c,x,y,m/1000,rot,d):
        a=54 if half else 91
        if half or bite:
            c.move_to(-105,-55);c.line_to(a,-55);c.line_to(a,-32)
            for z in (-32,-12,8):c.curve_to(a-19,z,a-19,z+20,a,z+20)
            c.line_to(a,45);c.line_to(-105,45);c.close_path();c.clip()
        edge='bd6834' if crusts else 'edc386'
        for z in (12,-17):
            if z<0:
                poly(c,[(-a-4,-8),(a+3,-8),(a,10),(a-19,8),(a-39,22),(a-58,8),(-a-5,9)],'ffbf24',2)
            box(c,-a,z-12,2*a,27,edge,10,2)
            box(c,-a+4,z-12,2*a-8,20,'ffedb7',7,0)
            if z<0:
                for j in range(4):oval(c,-a+14+j*16,z+2*(j%2),3,2,'e1af6e',0)
def duck(c,x,y,m):
    with at(c,x,y,m/1000):
        oval(c,0,7,28,17,'ffcc31',2)
        oval(c,10,-8,16,16,'ffdc47',2)
        poly(c,[(23,-10),(36,-7),(23,-3)],'f27629',1)
        oval(c,14,-11,2.7,3,ink,0)
        oval(c,-8,7,13,7,'f7a626',0)
def lunchbox(c,x,y,m,rot=0):
    with at(c,x,y,m/1000,rot):
        box(c,-46,-105,92,48,'489789',14,5)
        box(c,-28,-92,56,38,'fff2cd',7,3)
        box(c,-145,-65,290,145,'eb8552',21,6)
        box(c,-143,-70,286,134,'ffdf9a',19,5)
        box(c,-125,-55,250,104,'fff2c7',12,3)
        duck(c,0,0,1650)
        for i in (-1,1):box(c,i*90-17,-76,34,31,'488e81',6,3)
def pencil_case(c,x,y,m,rot=0):
    with at(c,x,y,m/1000,rot):
        box(c,-110,-38,220,76,'70caba',17,4)
        line(c,[(-98,-23),(98,-23)],'32585c',5)
        for i in (-1,0,1):duck(c,i*66,6,840)
        box(c,80,-28,13,26,cream,4,2)
def notebook(c,x,y,m,number=47,rot=0):
    with at(c,x,y,m/1000,rot):
        box(c,-87,-110,174,229,'9a3540',8,4)
        box(c,-84,-108,168,220,cream,6,2)
        box(c,-88,-119,175,223,'da3843',9,4)
        line(c,[(-67,-112),(-67,96)],'a32334',5)
        box(c,48,-119,15,233,'292330',3,0)
        if number is not None:label(c,str(number),-8,10,63,'fff4da')
def flag(c,x,y,m,t=0,d=1,rot=0,base=False):
    with at(c,x,y,m/1000,rot,d):
        c.translate(0,-250 if base else 0)
        box(c,-10,-350,20,600,'b87744',8,4)
        poly(c,[(9,-344),(327,-239+16*sin(4*t)),(9,-142)],'ee3637',5)
        line(c,[(24,-330),(24,-160)],'ff8880',5)
def axe(c,x,y,m,d=1,rot=0):
    """Pivot at grip, +y down to the head, blade towards +d."""
    with at(c,x,y,m/1000,rot,d):
        box(c,-22,-133,44,770,'9e5532',18,5)
        line(c,[(-9,-114),(-9,523)],'e4a768',9)
        for j in range(5):line(c,[(-18,59+12*j),(17,54+12*j)],'633631',5)
        poly(c,[(-68,536),(38,536),(157,500),(180,582),(158,670),(39,622),(-68,620)],'59636c',7)
        poly(c,[(136,511),(157,500),(180,582),(158,670),(134,658),(150,582)],'e0e8e4',3)
        line(c,[(-52,552),(36,552),(115,528)],'a1afad',7)
def lantern(c,x,y,m,star=False,t=0,d=1,rot=0,stick=True):
    with at(c,x,y,m/1000,rot,d):
        if stick:
            box(c,-10,-443,20,620,'975a33',6,4)
            c.translate(0,-492)
        halo(c,0,0,570,570,'ff9c26',.83)
        halo(c,0,0,330,330,'ffdd51',.83+.07*sin(8*t))
        if star:
            pts=[]
            for i in range(10):
                a=i*pi/5-pi/2
                r=(196 if i%2==0 else 103)*(1+.09*sin(i*7))
                pts.append((r*cos(a),r*sin(a)))
            poly(c,pts,'ffed88',0)
            line(c,pts+[pts[0]],'ff9f28',22)
            for pt in pts[::2]:line(c,[pt,(0,0)],'ffc34a',6)
            halo(c,0,0,128,128,'fffde0',.95)
        else:
            box(c,-102,-148,204,296,'ffda58',58,6)
            for j in range(-3,4):line(c,[(-97,j*31),(97,j*31)],'ef9534',5)
            for z in (-148,130):box(c,-76,z,152,23,'a74726',8,4)
def scarf(c,x,y,m,rot=0):
    with at(c,x,y,m/1000,rot):
        for i in (-1,1):
            with at(c,59*i,0,1,-.12*i):
                box(c,-64,-40,128,621+70*i,'d99a2b',18,6)
                for j in range(8):line(c,[(-51+14*j,579+i*70),(-53+14*j,620+i*70)],'bc721c',9)
                for j in (0,28):line(c,[(-61,508+j+i*70),(61,508+j+i*70)],cream,13)
        box(c,-211,-77,422,157,'e3a332',59,6)
def cocoa(c,x,y,m,huge=False,d=1):
    with at(c,x,y,m*(1.93 if huge else 1)/1000,0,d):
        oval(c,57,0,31,34,'bc4736',4)
        oval(c,57,0,19,21,'fce5bc',2)
        box(c,-57,-53,114,116,'d44e39',17,4)
        oval(c,0,-51,57,15,cream,3)
        oval(c,0,-50,50,11,'623228',1)
        for j in (-1,1):
            box(c,j*18-9,-61,17,13,'fff5de',3,1)
            line(c,[(j*18,-76),(j*23,-94),(j*16,-112)],'fffaf4',5,.8)
        oval(c,0,4,24,24,cream,0)
def tuba(c,x,y,m,d=1,rot=0):
    with at(c,x,y,m/1000,rot,d):
        for w,col in [(91,'7d471d'),(79,'d68b24'),(48,'ffc44b'),(13,'fff2ae')]:
            c.move_to(100,-176);c.line_to(100,111);c.curve_to(100,323,-178,323,-178,111)
            c.line_to(-178,-48);c.curve_to(-178,-156,-34,-156,-34,-50);c.line_to(-34,103)
            c.set_source_rgb(*K.C(col));c.set_line_width(w);c.stroke()
        poly(c,[(58,-123),(28,-267),(-70,-355),(275,-355),(177,-267),(144,-123)],'f5ab30',7)
        oval(c,102,-355,182,50,'ffdc61',7)
        oval(c,102,-355,159,36,'9d5619',4)
        line(c,[(55,-303),(77,-259),(93,-162)],'ffe786',12)
        for j in range(3):
            a=-100+46*j
            box(c,a,0,30,140,'e79a26',8,5)
            box(c,a-3,-18,36,20,'ffec9b',6,4)
        line(c,[(-179,-57),(-240,-132),(-273,-132)],gold,23)
        box(c,-289,-154,21,45,'ffea99',6,4)

def lake_map(c,x,y,m,rot=0):
    with at(c,x,y,m/1000,rot):
        box(c,-442,-287,884,574,'fff1ca',6,6)
        oval(c,0,15,385,201,'95d9d9',6)
        for j in range(5):
            for i in range(5):line(c,[(-207+i*91,-91+j*54),(-160+i*91,-91+j*54)],'ceeef0',5)
        for i in range(14):
            a=2*pi*i/14
            flag(c,308*cos(a),31+150*sin(a),130,base=True)
        for j,name in [(-1,'TOWN'),(1,'SCHOOL')]:
            label(c,name,341*j,234,27)
        label(c,'KETTLE LAKE',0,-221,44)
        label(c,'MILL',-65,-90,28)
        oval(c,-124,-150,29,29,'ce945e',4)
        for i in range(7):line(c,[(-124,-150),(-124+27*cos(2*pi*i/7),-150+27*sin(2*pi*i/7))],ink,3)
def _print(c,text,x,y,size,col,child=False):
    if not child:
        label(c,text,x,y,size,col,True,'DejaVu Sans Mono')
        return
    for i,ch in enumerate(text):
        with at(c,x+(i-(len(text)-1)/2)*size*.69,y+size*.056*sin(17*i),1,.105*sin(21*i)):
            label(c,ch,0,0,size,col,True,'Nunito')
def receipt(c,x,y,m,new=False,rot=0):
    with at(c,x,y,m/1000,rot):
        box(c,-139,-177,278,354,'ffe78b',4,3)
        for j in range(11):line(c,[(-135,-136+j*28),(135,-136+j*28)],'ceaa66',1.3)
        line(c,[(-121,-174),(-121,173)],'df8359',2)
        _print(c,'ONE FRIEND' if new else 'ONE BODYGUARD',0,-110,26,ink,new)
        _print(c,'NO END DATE' if new else '30 DAYS',0,-54,25,ink,new)
        _print(c,'PAID',0,3,37,'863737',new)
        _print(c,'ANOTHER TOOTH' if new else '4.35 $ + 1 TOOTH',0,54,21,ink,new)
        _print(c,'TOBY',51,138,35,ink,True)
def new_receipt(c,x,y,m,rot=0):receipt(c,x,y,m,True,rot)
def wall(c,x,y,m,state=0,brick=True):
    """Origin at centre of floor. 2.65 m wide, 1.96 m tall. brick=False for existing set."""
    with at(c,x,y,m/1000):
        if brick:
            rect(c,-1325,-1960,2650,1960,'84504a')
            for j in range(14):
                for i in range(8):
                    a=-1325+i*374-187*(j%2)
                    if a>=1325:continue
                    box(c,max(a,-1325),-1954+j*140,min(a+363,1325)-max(a,-1325),128,('a86251','ab6957','ae6350')[(j*3+i+j//2)%3],9,0)
        _print(c,'IS ANYBODY HERE?',0,-1460,226,'fff7e4')
        if state>=1:label(c,'YES',0,-1110,236,'fff9db',False,'DejaVu Sans')
        if state>=2:_print(c,'NOT ANY MORE',0,-757,218,'fff7e4')
        if state>=3:label(c,'is anybody here?',50,-178,78,cream,False,'Nunito')
def tooth(c,x,y,m):
    with at(c,x,y,m/1000):
        c.move_to(0,-6);c.curve_to(-13,-11,-8,1,-6,6);c.curve_to(-2,13,-3,0,0,2)
        c.curve_to(3,0,3,13,6,6);c.curve_to(9,-1,11,-10,0,-6)
        K.I.fill_line(c,K.C('fffef6'),.7)
def note(c,x,y,m,rot=0):
    with at(c,x,y,m/1000,rot):
        box(c,-76,-32,152,64,'a1c590',3,1.8)
        box(c,-70,-26,140,52,'d7e3b2',3,1)
        oval(c,0,0,19,22,'76a16f',1)
        label(c,'$',0,8,24,cream)
        for j in [-1,1]:label(c,'1',j*54,6,18,'3b6b50')
def coin(c,x,y,m,value=25):
    with at(c,x,y,m/1000):
        r=12 if value==25 else 9
        oval(c,0,1,r,r,'8e6540',.9)
        oval(c,0,0,r,r,'ffce64',.7)
        label(c,str(value),0,r*.31,r*.89,'69452d')
def money(c,x,y,m,count=7):
    for i in range(min(4,count)):note(c,x+i*.008*m,y-i*.011*m,m,.06*i)
    if count>=5:coin(c,x+.107*m,y+.02*m,m)
    if count>=6:coin(c,x+.133*m,y+.018*m,m,10)
    if count>=7:tooth(c,x+.16*m,y+.019*m,m)
HATS=('a52c3c','488b65','cf7240','80478e','bf9458','624145','cb517e','54883c','914337','9d6cae','4b4443')
def hat(c,x,y,m,i=0,rot=0,d=1):
    col=HATS[i%11]
    with at(c,x,y,m/1000,rot,d):
        if i%3==0:
            top=(167,129,208,148)[i//3]
            box(c,-139,-top,278,top-14,col,38,6)
            rect(c,-137,-81,274,44,cream)
            box(c,-210,-39,420,39,col,18,6)
        else:
            if i==7:
                for j in (-1,1):
                    poly(c,[(j*135,-88),(j*138,-208),(j*45,-129)],col,5)
            oval(c,0,-82,158,82,col,6)
            box(c,-156,-85,312,85,col,19,0)
            if i%3==1:
                oval(c,0,-167,33,33,cream,5)
                box(c,-165,-58,330,58,col,13,6)
                for j in range(-6,7):line(c,[(j*23,-48),(j*23,-14)],cream,5)
            else:
                box(c,-166,-36,392,36,col,17,6)
                if i==8:
                    for j in range(-1,2):line(c,[(j*47,-146),(j*53,-58)],cream,11)
                else:
                    oval(c,0,-103,28,28,cream,3)
                    if i==5:label(c,'5',0,-87,44,col)

def shaking(c,x,y,t=0,d=1,k=1,amp=1):
    """Insert centred between hands. Camera is under the table."""
    m=ppm(k)
    with at(c,x,y,m/1000,0,d):
        box(c,-347,-140,694,301,'b96840',30,7)
        box(c,-239,-263,478,298,'2a2833',20,5)
        for j in (-1,1):
            box(c,j*138-105,-39,210,447,'433e4c',85,7)
            q=11*amp*sin(36*t+j)
            p=[(j*227,-208),(j*282,33),(j*139+q,1-q)]
            for col,w in [(ink,129),('373542',116)]:line(c,p,col,w)
            ball(c,*p[-1],61,'GRETA',4)
            for a in (0,1):
                line(c,[(j*(60-21*a)+q,-28),(j*(53-21*a)+q,2),(j*(58-21*a)+q,32)],'d6c5ae',6)
        box(c,-670,-281,1340,125,'ad6038',14,7)
        line(c,[(-655,-249),(655,-249)],'efb374',16)
def salad(c,x,y,m):
    with at(c,x,y,m/1000):
        oval(c,0,-199,307,65,'478b75',6)
        for j in range(23):
            a=-251+(j*113)%504
            b=-228-(1-abs(a/305))*((j*67)%166)
            oval(c,a,b,52,54,('7fbf47','4f8f42','baca54')[j%3],4)
            if j%4==0:oval(c,a+17,b,33,30,'ed5136',4)
        c.move_to(-306,-210);c.curve_to(-286,73,286,73,306,-210)
        c.curve_to(180,-151,-180,-151,-306,-210)
        K.I.fill_line(c,K.C('fff5dc'),7)
        line(c,[(-273,-149),(-102,-119),(102,-119),(273,-149)],'4f9085',22)
def brock_salad(c,x,y,t=0,d=1,k=1,**pose):
    p=dict(emo='scared',root_y=.192,look=(d*.72,-.22),motion_yaw=.26*d,ankles=arms(d,(.124,-.0385),(-.114,-.0385)),
           arms_front=True,reach=arms(d,(.15,-.48),(-.15,-.48)),elbows=arms(d,(.196,-.416),(-.196,-.416)))
    r=seated(c,'BROCK',x,y,t,d,k,**{**p,**pose})
    table(c,x,y,ppm(k),1.2)
    salad(c,x,y-.74*ppm(k),ppm(k))
    for hand in 'lr':grasp(c,'BROCK',r,hand)
    return r
def brock_receipt(c,x,y,t=0,d=1,k=1,**pose):
    m=ppm(k)
    chair(c,x,y,k,d)
    p=dict(emo='smile',look=(d*.35,.86),arms_front=True,motion_yaw=.15*d,face_yaw=.26*d,
           reach=arms(d,(.145,-.581),(-.043,-.581)),elbows=arms(d,(.18,-.494),(-.141,-.494)))
    r=person(c,'BROCK',x,y-.43*m,t,d,k,**{**p,**pose})
    receipt(c,x+d*.094*m,y-1.50*m,m)
    for hand in 'lr':grasp(c,'BROCK',r,hand)
    return r
def ben_hats(c,x,y,t=0,d=1,k=1,**pose):
    m=ppm(k)
    r=seated(c,'BEN',x,y,t,d,k,**{**dict(emo='happy',arms_front=True,reach=arms(d,(.164,-.545),(-.164,-.545)),elbows=arms(d,(.21,-.432),(-.21,-.432)),motion_yaw=.12*d,ankles=arms(d,(.109,-.0385),(-.09,-.0385))),**pose})
    a,b,h=r['head']
    hat(c,a,b-.39*h,m*1.6,2,.04*d,d)
    hat(c,a,b-.98*h,m*1.43,0,-.11*d,d)
    table(c,x,y,m,2.6)
    for j,i in enumerate((1,3,4,5,6,7,8,9,10)):
        hat(c,x+d*(j-4)*.279*m,y-.74*m,m*.74,i,.04*sin(i),d)
    return r
def otis_lunch(c,x,y,t=0,d=1,k=1,u=0,desk=True,**pose):
    m=ppm(k)
    q=smooth(u)
    z=.82+.104*(1-q)+.012*(1-q)*sin(39*t)
    a=.091+.016*sin(34*t)*(1-q)
    p=dict(emo='scared',look=(d*.42,.73),arms_front=True,motion_yaw=.24*d,face_yaw=.35*d,
           reach=arms(d,((a+.143)/1.32,-z/1.32),((a-.143)/1.32,-z/1.32)),
           elbows=arms(d,(.177,-.514),(-.012-.098*q,-.527)))
    r=person(c,'OTIS',x,y,t,d,k,**{**p,**pose})
    if desk:table(c,x+.15*m*d,y,m,1.16)
    lunchbox(c,x+a*m*d,y-z*m,m)
    for hand in 'lr':grasp(c,'OTIS',r,hand)
    return r
def count_money(c,x,y,t=0,d=1,k=1,u=0):
    """Overhead. u spans four bills, two coins, then the tooth."""
    m=ppm(k)
    phase=min(6.999999,clamp(u)*7)
    i=int(phase)
    q=smooth((phase-i)/.68)
    release=smooth((phase-i-.71)/.29)
    rect(c,x-.52*m,y-.47*m,1.04*m,.94*m,'c88a5a')
    for j in range(5):
        line(c,[(x-.39*m,y+(.085*j-.17)*m),(x+.39*m,y+(.085*j-.17)*m)],'ac6846',.002*m)
    a=x-.076*m*d
    for j in range(min(i,4)):note(c,a+d*.008*j*m,y-.011*j*m,m,d*.06*j)
    if i>=5:coin(c,a+.107*m*d,y+.02*m,m)
    if i>=6:coin(c,a+.133*m*d,y+.018*m,m,10)
    j=min(6,i)
    dx,dz=[(.008*j,-.011*j),(.107,.02),(.133,.018),(.16,.019)][max(0,j-3)]
    left=(x-d*.212*m,y-.08*m)
    # Retract to a common pickup point outside the insert between payments.
    offset=.065 if j<4 else .048
    px=(x+d*(.178-offset)*m)*(1-q)+(a+d*dx*m)*q
    py=y+(-.278*(1-q)+dz*q)*m
    if i<4:note(c,px,py,m,i*.06*d)
    elif i<6:coin(c,px,py,m,25 if i==4 else 10)
    elif i==6:tooth(c,px,py,m)
    hand=(px+d*offset*m,py-.041*m)
    hand=tuple(a+(b-a)*release for a,b in zip(hand,(x+d*.178*m,y-.319*m)))
    for side,(hx,hy) in [(-d,left),(d,hand)]:
        line(c,[(hx+side*.08*m,y-.52*m),(hx,hy)],'292833',.114*m)
        ball(c,hx,hy,.059*m,'GRETA')

def toby_pull(c,x,y,t=0,d=1,k=1,**pose):
    """Greta at x. Toby leads towards d."""
    m=ppm(k)
    def walker(who,a,lab,free,look):
        h=K.CAST[who]['body']['height']
        # Match the two strides at the same world speed.
        step=abs(M.pose('walk',1,d,who)['travel'])*h
        p=M.pose('walk',t*1.16/step,d,who)
        p.update(arms_front=True,motion_yaw=.13*d,face_yaw=.42*d,look=look,emo='smile',
                 reach={lab:((.463-a)*d/h,-(.836+.02*sin(6*t))/h),('r' if lab=='l' else 'l'):(free*d,-.393)})
        if who=='GRETA':p.update(pose)
        else:p['elbows']=arms(d,(.14,-.48),(-.195,-.60))
        return person(c,who,x+a*d*m,y,t,d,k,**p)
    a,b=M.lead(d)
    r=walker('GRETA',0,a,-.15,(.72*d,.9))
    s=walker('TOBY',.818,b,.193,(.87*d,-.21))
    grasp(c,'GRETA',r,a)
    grasp(c,'TOBY',s,b)
    return r,s
def toby_star(c,x,y,t=0,d=1,k=1,move='idle',**pose):
    p=dict(arms_front=True,motion_yaw=.36*d,emo='smile',look=(.9*d,-.51),
           reach=arms(d,(.307,-.636),(.307,-.532)),elbows=arms(d,(.195,-.49),(.062,-.468)))
    r=person(c,'TOBY',x,y,t,d,k,move,**{**p,**pose})
    lantern(c,x+.307*r['h']*d,y-.59*r['h'],ppm(k),True,t,d,.025*sin(t*5))
    for hand in 'lr':grasp(c,'TOBY',r,hand)
    return r

def axe_walk(c,x,y,t=0,d=1,k=1,move='walk',tap=None,**pose):
    m=ppm(k)
    q=0 if tap is None else clamp(tap)
    z=.823-.153*q if tap is not None else .82+.025*sin(7*t)
    a=.465 if tap is None else .466
    angle=0 if tap is not None else -.31+.05*sin(6*t)
    p=dict(arms_front=True,motion_yaw=.72*d,face_yaw=.48*d,look=(.63*d,.76),
           reach=arms(d,((a+.089*sin(angle))/1.88,-(z+.089*cos(angle))/1.88),
                      ((a-.079*sin(angle))/1.88,-(z-.079*cos(angle))/1.88)),
           elbows=arms(d,(.134,-.5),(.018,-.47)),lean=(.14+.13*q)*d)
    r=person(c,'GRETA',x,y,t,d,k,move,**{**p,**pose})
    axe(c,x+a*m*d,y-z*m,m,d,angle*d)
    for hand in 'lr':grasp(c,'GRETA',r,hand)
    return r
def axe_tap(c,x,y,t=0,d=1,k=1,u=None,**pose):
    return axe_walk(c,x,y,t,d,k,'idle',(.5-.5*cos(7*t))**3 if u is None else u,**pose)
def axe_fall(c,x,y,t=0,d=1,k=1,u=0):
    """From walking grip. At 1 the handle lies flat on ice."""
    m=ppm(k)
    q=clamp(u)
    ang=.31+(pi/2-.31)*smooth(q)
    z=max(.82*(1-q*q),(.637*cos(ang)+.068*sin(ang))*(1-.55*q*q))
    with at(c,x+.465*d*m,y-z*m,1,0,d):
        # Foreshorten the blade as it lands.
        c.scale(1,1-.55*q*q)
        axe(c,0,0,m,1,-ang)

# Ice. Anchor x is the hip, y is the ice. No frame history.
SEALS=P.MAIN[:]
def seal(c,who,x,y,t=0,d=1,k=1,stretch=None,target=None,slide=True,**pose):
    h=K.height(who,k)
    b=K.CAST[who]['body']
    leg=b['leg_len_ratio']
    q=.5+.5*cos(5*t) if stretch is None else clamp(stretch)
    if slide:
        # Weight over the wrists on the power stroke, glide on the recovery.
        cycle=5*t/(2*pi)
        stage=cycle%1
        advance=.088*(1-q) if stage<.5 else .088+.024*q
        x+=d*h*(.112*cycle if stretch is not None else .112*(cycle-stage)+advance)
    length=1-leg
    hip=max(.101,b["hip_w"]*.405)+.014*b["belly"]
    a=leg-.05
    front=length-.059+.088*q
    lift=.045*max(0,-sin(5*t)) if stretch is None else 0
    if target is None:
        grips=arms(d,(front,-.04-lift),(front-.082,-.044-lift*.54))
    else:
        tx,ty=target
        grips=arms(d,((tx-x)*d/h,(ty-y)/h),((tx-x)*d/h+.052,(ty-y)/h-.012))
    p=dict(prone=True,_no_hem=True,root_y=leg-hip,lean=d*1.355,upright=True,face_roll=-d*1.05,
           motion_yaw=.98*d,face_yaw=.42*d,look=(.88*d,.28),no_shadow=True,emo='focused',
           arms_front=True,reach=grips,elbows=arms(d,(length-.20,-.045),(length-.255,-.052)),
           ankles=arms(d,(-a,-.071),(-a+.056,-.086-.035*(1-q))),
           knees=arms(d,(-a*.51,-.042),(-a*.44,-.06)),foot_roll=dict.fromkeys('lr',d*.64))
    if who=='BEN':p['outside']=True
    if who=='GRETA':p.update(emo='neutral',look=(.89*d,-.08))
    if who=='TUBA':p['root_y']-=.048
    oval(c,x+d*h*(.50-leg),y,h*.50,h*.021,'305568',0,.26,False)
    r=person(c,who,x,y,t,d,k,**{**p,**pose})
    if who=='TUBA':
        # The bell projects beyond the near edge. Flatten the tube in perspective.
        with at(c,x+.031*d*h,y-.081*h,1,0,d):
            c.scale(1,.56)
            tuba(c,0,0,ppm(k)*.89,1,-pi*.5)
    if target:
        for lab in M.lead(d):grasp(c,who,r,lab)
    return r
def chain(c,x,y,t=0,d=1,k=1,stretch=1,pull=0,n=8,others=None,ben=None):
    """x is Ben's starting hip. pull in metres towards the rear. Returns rigs head first."""
    cast=(['BEN','GRETA','BROCK','ZADIE']+list(P.KIDS if others is None else others))[:n]
    out=[]
    x-=d*ppm(k)*pull
    target=None
    for who in cast:
        if target:
            length=1-K.CAST[who]['body']['leg_len_ratio']
            x=target[0]-d*K.height(who,k)*(length-.077+.076*clamp(stretch))
        r=seal(c,who,x,y,t,d,k,stretch,target,False,**((ben or {}) if not out else {}))
        out.append(r)
        target=r['ankles'][M.lead(d)[0]]
    return out

def toby_jump(c,x,y,t=0,d=1,k=1,u=0,n=1,stretch=1,pull=0,gap=.48,**pose):
    """c07_n13. x = Ben hip as chain(). Plate edge is beyond his extended hands."""
    m=ppm(k)
    q=clamp(u)
    catch=smooth((q-.38)/.62)
    start=x+d*(1.12+gap)*m
    end=x+d*(1.115-pull)*m
    tx=start+(end-start)*q
    ty=y-m*(1.47*q*(1-q)-.059*catch)
    p=dict(emo='scared' if q<.78 else 'smile',look=(-.76*d,.61),no_shadow=q>0,
           lean=d*(-.17+.155*catch),reach=arms(-d,(.293,-.64),(.22,-.55)),_mq_air=q>0,
           ankles=arms(-d,(.06-.209*catch,-.039-.059*catch),(-.09-.143*catch,-.039-.104*catch)),
           foot_roll=dict.fromkeys('lr',-.42*d*catch))
    if catch:
        p['knees']=arms(-d,(.06-.036*catch,-.2+.016*catch),(-.09+.04*catch,-.2+.032*catch))
    child=person(c,'TOBY',tx,ty,t,-d,k,**p)
    ben=dict(emo='scared' if q<.8 else 'smile',look=(d*.79,-.78),face_roll=-1.40*d,head_x=-.085*d*catch,
             reach=arms(d,(.669+.036*catch,-.04-.235*catch),(.59+.045*catch,-.04-.162*catch)),
             elbows=arms(d,(.46,-.042),(.416,-.042)))
    ben.update(pose)
    r=chain(c,x,y,t,d,k,stretch,pull,n,ben=ben)
    return r,child
def carry(c,x,y,t=0,d=1,k=1,**pose):
    m=ppm(k)
    rise=.025*sin(8*t)
    p=dict(emo='smile',arms_back=True,look=(d*.37,.69),face_yaw=.25*d,motion_yaw=d*.19,
           reach=arms(d,(.267,-.494-rise/1.88),(-.267,-.494-rise/1.88)),
           elbows=arms(d,(.168,-.468),(-.168,-.468)))
    g=person(c,'GRETA',x,y,t,d,k,'walk',**{**p,**pose})
    kids=[]
    for side,who in ((d,'TOBY'),(-d,'BEN')):
        lab='r' if side==1 else 'l'
        hx,hy=g['hands'][lab]
        h=K.height(who,k)
        a=.12*sin(6*t+side)
        r=person(c,who,hx+.012*h*side,hy+.50*h,t,-side,k,emo='smile',outside=True,
                 look=(-.78*side,-.61),no_shadow=True,_mq_air=True,lean=.102*side,
                 ankles=arms(side,(.153+a*.25,-.084),(-.04+a*.24,-.102)),
                 reach=arms(side,(.21,-.388),(-.156,-.59)))
        kids.append(r)
        # Near forearm wraps in front of the child, with the same endpoint as the rig.
        ex,ey=g['arms']['lr'.index(lab)][1]
        for col,w in [(ink,.133),('302c39',.118)]:line(c,[(ex,ey),(hx,hy)],col,m*w)
        grasp(c,'GRETA',g,lab)
    return g,kids[1],kids[0]

def coat(c,x,y,m,d=1,rot=0):
    """Greta's coat folded across one arm, with the grip at the fold."""
    with at(c,x,y,m/1000,rot,d):
        poly(c,[(-112,-33),(98,-30),(166,586),(-123,607)],'211e2b',6)
        box(c,-142,-56,259,560,'2a2833',35,6)
        box(c,-111,-37,103,628,'35323f',29,6)
        line(c,[(41,-35),(61,492)],'514b60',8)
        for j in range(4):oval(c,73+4*j,93+95*j,13,13,'a32f40',4)
def coat_arm(c,x,y,t=0,d=1,k=1,move='walk',**pose):
    p=dict(emo='sad',coat_off=True,arms_front=True,look=(d*.32,.88),
           reach=arms(d,(.184,-.508),(-.146,-.386)),motion_yaw=.44*d)
    r=person(c,'GRETA',x,y,t,d,k,move,**{**p,**pose})
    lab=M.lead(d)[0]
    a,b=r['hands'][lab]
    coat(c,a-d*.075*ppm(k),b,ppm(k),d,.053*sin(t*6))
    grasp(c,'GRETA',r,lab)
    return r

# Two-sided grips for hand-offs. Width and height are metres relative to the chest.
def hold(c,who,thing,x,y,t=0,d=1,k=1,move='idle',props=None,**pose):
    opts=dict(props or {})
    width={'sandwich':.074 if opts.get('half') else .095,'pencil_case':.109,
           'lunchbox':.14,'tray':.198,'receipt':.151,'notebook':.112,
           'cocoa':.101 if opts.get('huge') else .063,'tuba':.163}[thing]
    m=ppm(k)
    h=K.height(who,k)
    u=width*m/h
    mid=.022 if thing=='tuba' else .038
    z=M.pose(move,t,d,who).get('root_y',0)-.543
    if thing=='tuba':z+=.064
    p=dict(arms_front=True,motion_yaw=.16*d,face_yaw=.35*d,
           reach=arms(d,(mid+u,z),(mid-u,z)),
           elbows=arms(d,(mid+u+.078,z+.074),(mid-u-.083,z+.073)))
    r=person(c,who,x,y,t,d,k,move,**{**p,**pose})
    a,b=r['hands'].values()
    cx,cy=(a[0]+b[0])/2,(a[1]+b[1])/2
    if thing=='tray':cy+=.022*m
    if thing=='tuba':opts.setdefault('d',d)
    paint={fn.__name__:fn for fn in (sandwich,pencil_case,lunchbox,tray,receipt,notebook,cocoa,tuba)}
    paint[thing](c,cx,cy,m,**opts)
    for lab in 'lr':grasp(c,who,r,lab)
    return r
