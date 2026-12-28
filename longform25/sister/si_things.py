"""Sister insert and prop painters. All progress values 0..1."""
from math import sin,cos,pi
from random import Random
from si_people import K,M,person,piggyback,whistle,clamp,smooth,light
from la_core import box,line,oval,poly,label,rect,halo
ink='51394a'
pink='ef76a1'
paper='fff7da'
def at(c,x,y,s=1,d=1):
    c.save();c.translate(x,y);c.scale(d*s,s)

def stick(c,x,y,s,col=ink,buns=False,arms=True):
    at(c,x,y,s)
    oval(c,0,-25,11,11,paper,3)
    if buns:
        for j in [-1,1]:oval(c,j*10,-34,5,5,col,0)
    for j in [-1,1]:
        oval(c,j*4,-26,1.5,2,col,0)
        if arms:line(c,[(0,-9),(13*j,-18)],col,3)
    line(c,[(0,-14),(0,6)],col,3)
    line(c,[(-10,21),(0,6),(11,21)],col,3)
    c.restore()

def check(c,x,y,u):
    box(c,x-15,y-15,30,30,paper,3,2)
    a=clamp(u*3);b=clamp((u-1/3)*1.5)
    X=x-12+10*a+21*b;Y=y+10*a-32*b
    if u>0:line(c,[(x-12,y),(x-12+10*a,y+10*a),(X,Y)],ink,4)
    return X,Y

def crayon(c):
    rng=Random(1627)
    def wax(pts,col,w):
        for _ in range(7):
            line(c,[(x+rng.uniform(-3,3),y+rng.uniform(-3,3)) for x,y in pts],col,w,.45)
    for i in range(26):
        a=i/26
        wax([(-137*a-18,-113+101*a),(23+132*a,-115+98*a)],'98674b',3)
    wax([(-51,-117),(-13,-87),(15,-90),(53,-116),(-51,-117)],'ec4337',7)
    for j in [-1,0,1]:wax([(j*23,-117),(j*57,-152),(j*90,-164)],'ff7527',4)
    for i in range(8):
        x=-142+i*39;y=14+8*sin(i*7)
        wax([(x-14,y),(x-14,y-36),(x+14,y-35),(x+14,y),(x-14,y)],['e57f97','509975','e1a435'][i%3],3)
        wax([(x-18,y-35),(x,y-52),(x+17,y-32)],'c94236',3)
        wax([(x,y-15),(x,y)],ink,4)
    for i in range(9):stick(c,(i-4)*32,68,.77,['a62c42','357351','7c467b'][i%3],i%3==0)
    wax([(-149,85),(141,85)],'804135',3)
    stick(c,0,132,1.19,'296ac8',arms=False)
    wax([(0,121),(-37,88)],'296ac8',3);wax([(0,121),(37,88)],'296ac8',3)

# Pen paths on a 6 by 9 grid. A slash lifts the pencil.
_letters = dict(item.split('=') for item in """
B=19014061533414/345566584919 E=61111969/1454 N=19016960
M=0901356169 J=1061/5167482908 S=61301102244667592908
C=61402103172959 R=19105062543414/3469 H=1019/6069/1565
P=19105062543515 L=101969 A=093069/1555 V=103960 Y=103560/3539
a=645334151829486669/6469 b=101915345466482919
c=643315172959 d=60591907153455 e=1565543314072959
i=3439/3031 h=1019/16335569 k=1019/631669 l=203949 m=040914335559/557379
n=141915345369 o=3314183958665433 p=1319/1553664818
r=1319/163363 s=6333142646583909 t=303949/1464
u=141839586469 v=143964 w=0419354964 y=143758/645929
0=301103172958625130 1=133139/1959 2=023061530969
3=013051533457592908 4=400666/5159 5=6110144456683908
6=503013172959664515 7=016129 8=34546240201234566839180634
9=5515133051664929 .=3839 :=3334/3839
""".split())

def _write(c,text,x,y,size,col,early=False):
    rng=Random(text+str(y))
    if early:text=text.upper()
    def advance(ch):return 5 if ch in ' .:l' else 10 if ch=='m' else 8.6
    width=sum(map(advance,text))
    unit=min(size*.088,(174 if early and len(text)>4 else 260)/width)
    at(c,x-unit*width/2,y-4.5*unit,unit)
    j=.49 if early else .16
    for ch in text:
        if ch!=' ':
            c.save();c.translate(0,rng.uniform(-2*j,2*j));c.rotate(rng.uniform(-j,j)*.35)
            c.scale(1,1+rng.uniform(-j,j)*.36)
            for path in _letters[ch].split('/'):
                pts=[]
                for a,b in zip(path[::2],path[1::2]):
                    X,Y=int(a),int(b)
                    if ch in 'py' and b=='9':Y=12
                    if ch in '.:l':X-=2
                    if pts:
                        px,py=pts[-1]
                        pts.append(((px+X)/2+rng.uniform(-j,j),(py+Y)/2+rng.uniform(-j,j)))
                    pts.append((X+rng.uniform(-j,j),Y+rng.uniform(-j,j)))
                line(c,pts,col,rng.uniform(1.05,1.32) if early else 1.04)
            c.restore()
        c.translate(advance(ch),0)
    c.restore()

def notebook(c,x,y,w=340,page='cover',u=1,entry='van',turn=0):
    at(c,x,y,w/360)
    box(c,-180,-220,360,440,'c83970',22,4)
    for i in range(4):box(c,-164-i*2,-206-i*2,332,412,'fbe6be' if i<3 else paper,13,1.5)
    if page=='cover':
        box(c,-180,-220,352,432,pink,22,4)
        box(c,-124,-112,236,158,'fff0d9',14,3)
        _write(c,'BEN',-6,-60,55,ink,True)
        stick(c,-3,3,.86,'246acc');stick(c,-32,-8,.62,'c74b73',True)
        box(c,122,-218,19,437,'9b335e',6,2)
    elif page=='first':crayon(c)
    elif page=='last':
        _write(c,'Monday',0,-95,48,ink)
        line(c,[(-94,-51),(95,-55)],pink,4)
        if u>.35:_write(c,'Just play.',0,6,46,ink)
        stick(c,-28,125,1.35,'297dd2');stick(c,31,133,1.06,'be3b74',True)
        line(c,[(-11,101),(16,114)],ink,4)
    elif page=='index':
        for n in range(99):
            X=-118+94*(n//33);Y=-189+11.7*(n%33)
            _write(c,str(n+1),X,Y,10,ink)
            at(c,X+22,Y,.28);check(c,0,0,n!=98);c.restore()
    else:
        for j in range(10):line(c,[(-146,-142+j*36),(147,-142+j*36)],'ddcec7',1.2)
        _write(c,'BEN',0,-173,38,ink,page=='levels')
        if page=='levels':
            for i,name in enumerate(['1   Carry me','2   Peas','3   Lava']):
                Y=-88+i*98
                _write(c,name,-49,Y,28,ink,True);check(c,119,Y,1)
                if i==0:stick(c,63,Y,.58);stick(c,46,Y-13,.44,'c3315e',True)
                if i==1:
                    for j in range(3):oval(c,42+j*17,Y+sin(j*4)*7,7,7,'8ab942',2)
                if i==2:line(c,[(21,Y),(39,Y-15),(56,Y+9),(74,Y-12)],'ef542b',5)
        elif page=='sunday':
            _write(c,'99',-36,-80,68,ink);check(c,83,-80,0)
            _write(c,'Sunday',0,29,55,'ad3540')
        elif page=='times':
            for i,name in enumerate(['Summer    4:55','Sunday    4:23','Summer    4:10','Sunday    4:00']):
                _write(c,name,0,-94+70*i,29,ink)
        else:
            name={'van':'Bread van','comic':'Rest week','laugh':'Stomach muscles','hide':'Hide and seek','rescue':'Carry me'}[entry]
            _write(c,name,-27,6,22 if len(name)>12 else 29,ink)
            if entry=='van':
                box(c,-68,-106,102,57,'f5bd48',7,3);box(c,31,-87,42,38,'f5bd48',6,3)
                for X in (-42,48):oval(c,X,-47,13,13,ink,0)
            elif entry=='comic':
                for d in [-1,1]:
                    box(c,min(0,d*66),-119,66,87,'ffcd60',4,3);stick(c,d*34,-70,.91,'933543')
            else:
                for d in [-1,1]:
                    at(c,37*d,-81);c.rotate(d*.88 if entry=='laugh' else 0);stick(c,0,0,1.1,ink,d>0);c.restore()
            X,Y=check(c,117,6,u)
            if page=='tick':
                at(c,X+56*clamp(-u),Y-65*clamp(-u));c.rotate(.76)
                poly(c,[(-8,-25),(0,0),(8,-25)],'eab378',2);box(c,-9,-205,18,182,'f6b32f',4,2)
                box(c,-10,-216,20,25,'ea8197',3,2)
                box(c,19,-112,126,86,'f1c7a3',35,3)
                for i in range(3):box(c,-13+i*5,-112+i*24,76,29,'f1c7a3',14,2)
                box(c,96,-123,330,116,pink,24,3);c.restore()
    if turn:
        a=clamp(turn);X=160-320*a
        poly(c,[(X,-210),(163,-195),(163,190),(X,199),(X-19,0)],'efdfbf',2)
    for i in range(9):box(c,-186,-180+i*44,31,10,'eeaf54',5,2)
    c.restore()

def tick(c,x,y,w,u,entry='van'):notebook(c,x,y,w,'tick',u,entry)
def first_page(c,x,y,w=340):notebook(c,x,y,w,'first')
def last_page(c,x,y,w=340,u=1):notebook(c,x,y,w,'last',u)

def handprint(c,x,y,w,u,d=1,both=False):
    at(c,x,y,w/400,d)
    down=smooth(u*4)
    for i in range(16):
        a=i*2.4
        X=(177 if both else 151)*cos(a);Y=151*sin(a)+34
        if Y<0 and abs(X)<(120 if both else 70):continue
        bounce=(u*5+i*.31)%1
        lift=4*bounce*(1-bounce)*smooth((u-.26)*6)*(13+i)
        oval(c,X,Y+6,12+lift*.12,5,ink,0,.32-lift*.006)
        at(c,X,Y-lift,.62+i%4*.13);c.rotate(.025*lift*(-1)**i)
        poly(c,[(-12,0),(-5,-11),(8,-9),(13,3),(-8,5)],'a68a7a',2)
        poly(c,[(-11,0),(-5,-10),(7,-8),(1,-3)],'dfc5ac',0)
        c.restore()
    # Back of the hand. Build a continuous outline before filling the digits.
    fingers=[([(-26,13),(-58,31),(-82,53)],26),
             ([(-32,43),(-39,87),(-44,121)],23),
             ([(-9,46),(-10,96),(-8,135)],24),
             ([(15,45),(22,91),(29,123)],22),
             ([(36,39),(48,72),(57,99)],19)]
    for j in ([1,-1] if both else [1]):
        at(c,80*j if both else 0,0,.79 if both else 1,j)
        def shape(col,pad):
            line(c,[(0,-56),(0,15)],col,79+pad)
            line(c,[(0,14),(1,33)],col,102+pad)
            for pts,width in fingers:line(c,pts,col,width+pad)
        c.save();c.translate(7,9)
        c.push_group();shape(ink,6);c.pop_group_to_source();c.paint_with_alpha(.13+.12*down);c.restore()
        c.translate(0,-86*(1-down))
        shape(ink,6);shape('d99174',0)
        c.save();c.translate(-1,-3);shape('f1c7a3',-3);c.restore()
        for pts,width in fingers:
            X,Y=pts[-1]
            oval(c,X-1,Y-4,5,7,'ffddc4',0)
            X,Y=pts[1]
            line(c,[(X-4,Y),(X+3,Y-1)],'d7987b',1.7)
        line(c,[(-37,11),(-31,21),(-32,31)],'d7987b',2)
        box(c,-59,-305,118,268,pink,23,3)
        box(c,-53,-69,106,46,'d45985',14,3)
        for X in range(-39,45,13):line(c,[(X,-61),(X,-32)],pink,4)
        c.restore()
    c.restore()

def thing(c,name,x,y,w,t=0,d=1,value='4:00'):
    """Centre anchor, nominal width w."""
    at(c,x,y,w/100,d)
    if name=='melon':
        oval(c,0,0,50,45,'437e39',3)
        for j in range(-2,3):
            line(c,[(19*j*cos(i*.14),42*sin(i*.14)) for i in range(-10,11)],'a2cf52',7)
        line(c,[(-3,-42),(2,-53),(12,-55)],'476233',5)
    elif name=='cactus':
        pts=[(-41,-33),(-41,-11),(0,0),(39,-16),(39,-47)]
        for col,W in [(ink,23),('539857',18)]:line(c,pts,col,W)
        box(c,-19,-73,38,105,'62ae5e',18,3)
        for i in range(12):
            X=(-1)**i*13;Y=i*7-60
            line(c,[(X,Y),(X*1.86,Y-7)],'fcebb4',2)
        for j in range(5):oval(c,8*cos(j*1.26),-74+8*sin(j*1.26),7,7,pink,1)
        poly(c,[(-37,24),(37,24),(26,74),(-26,74)],'bb5536',3)
        box(c,-42,20,84,17,'f28c51',5,3)
    elif name=='goldfish':
        poly(c,[(-16,0),(-49,-23),(-42,0),(-49,22)],'ff9635',2)
        oval(c,10,0,35,24,'ffb631',2);oval(c,26,-6,7,8,ink,1);oval(c,28,-9,2,2,paper,0)
        oval(c,-5,4+4*sin(t*6),11,7,'f48028',1)
    elif name=='sock':
        box(c,-24,-57,48,100,'f7cc62',15,3)
        box(c,-24,12,74,39,'f7cc62',18,3)
        box(c,-26,-65,52,22,'ca4757',4,2);oval(c,35,31,14,18,'ca4757',1)
    elif name=='cake':
        oval(c,0,31,56,12,'fff5d8',2);box(c,-49,4,98,25,'cc7742',8,2)
        poly(c,[(-46,8),(-15,-39),(14,-39),(46,8)],'84412f',2)
        poly(c,[(-29,-17),(-16,-42),(16,-42),(32,-11),(15,-22),(6,0),(-7,-27)],'fd5333',1)
        for X in (-9,0,9):
            line(c,[(X,-39),(X,-54)],paper,3);oval(c,X,-58+sin(t*9+X),2,5,'ffab26',1)
        c.save();c.scale(d,1);label(c,'GLADYS',0,22,14,paper);c.restore()
    elif name=='metronome':
        poly(c,[(-47,61),(47,61),(18,-66),(-18,-66)],'8b4434',3)
        box(c,-10,-56,20,96,'ffdf94',2,2)
        for i in range(9):line(c,[(-7,i*9-47),(6,i*9-47)],ink,1)
        at(c,0,40);c.rotate(.52*sin(t*6));line(c,[(0,0),(0,-115)],ink,6)
        box(c,-11,-75,22,18,'e9a035',2,2);c.restore()
    elif name=='clipboard':
        box(c,-50,-66,100,132,'a76440',9,3);box(c,-42,-59,84,118,paper,3,2)
        box(c,-24,-71,48,20,'ada6a2',5,2)
        for j in range(5):
            line(c,[(-18,j*19-35),(33,j*19-35)],ink,2)
            at(c,-30,j*19-35,.33);check(c,0,0,j<3);c.restore()
    elif name=='watch':
        box(c,-12,-61,24,21,'d45539',5,3);oval(c,0,0,48,48,'ebe1bc',4)
        oval(c,0,0,39,39,ink,2);c.scale(d,1);label(c,value,0,9,25,paper)
    elif name=='lunch':
        box(c,-20,-46,40,28,'eaaa48',8,3);box(c,-50,-29,100,64,'fcbb4e',9,3)
        box(c,-52,-31,104,21,pink,7,3);box(c,-9,-17,18,18,paper,3,2)
    elif name=='pea':
        oval(c,0,0,48,47,'89be2f',5);oval(c,-16,-20,13,9,'e4f887',0)
    elif name=='rock':
        halo(c,0,0,105,105,'ff6f13',.8)
        for i in range(5):
            Y=i*16-30
            poly(c,[(-20,Y),(80+25*sin(t*22+i),Y-42),(18,Y+19)],'ff9123' if i%2 else 'ffda43',0)
        c.rotate(5*t)
        poly(c,[(48*cos(i*.78),47*sin(i*.78)) for i in range(8)],'652e32',4)
        for j in range(3):
            c.rotate(2.09);line(c,[(-4,3),(9,21),(-2,26),(5,44)],'ff9a23',5)
    else:raise KeyError(name)
    c.restore()

def pea(c,x,y,u,d=-1,s=1,mode='catch',t=0):
    """x,y = Ben's feet. Upper right to hair for d=-1."""
    H=K.height('BEN',s);a=clamp(u/.78);b=clamp((u-.78)/.22)
    rock=mode=='rock'
    if mode=='hit':
        r,_=piggyback(c,x,y,t,d,s,move='steps',girl=dict(cord=False),ben=dict(cord=True,emo='surprise' if b else 'neutral'))
    else:
        duck=.31*smooth((u-.42)/.32) if rock else 0
        p=dict(root_y=duck,motion_yaw=d*1.18,face_yaw=d*.82,emo='focused',lean=d*duck)
        if not rock:
            k=smooth((u-.27)/.48)
            p.update(reach={'l' if d==1 else 'r':(-.203*d,-.36-.49*k)})
        else:
            k=smooth((u-.42)/.32);p.update(reach={'l':(d*(.16+.2*k) if d<0 else -.16+.32*k,-.44+.08*k),'r':(.16-.32*k if d<0 else .16+.2*k,-.44+.1*k)})
        r=person(c,'BEN',x,y,t,d,s,**p)
    X,Y,R=r['head']
    if rock:
        X=x-d*H*(.99-1.5*u);Y=y-H*(1.21-.45*u)
    elif mode=='catch':
        X,Y=r['hands']['l' if d==1 else 'r']
        X-=d*H*(.025+.64*(1-a));Y=y-H*(.85+.21*(1-a))
    else:
        X-=d*(.62*R+H*(.64*(1-a)+.09*b));Y-=R*.92+H*(.47*(1-a)+.3*b*(1.5-b))
    for j in [-1,1]:
        line(c,[(X-d*H*.05,Y+j*.024*H),(X-d*.164*H,Y+H*(.024*j-.041))],paper,H*.005,.8)
    thing(c,'rock' if rock else 'pea',X,Y,H*(.196 if rock else .04),u,-d)
    return r,(X,Y)

def _palm(c,recess=0):
    strokes=[([(-9,-10),(-22,-25)],7),([(-7,-18),(-14,-43)],6),
             ([(0,-19),(-2,-50)],6),([(7,-18),(11,-46)],6),
             ([(12,-13),(21,-36)],5.6), ([(0,0),(1,-14)],24)]
    for col,pad in ([('dddbe1',14),('392d40',10),('62566a',6)] if recess else [(ink,3.4),(light,0)]):
        for pts,w in strokes:line(c,pts,col,w+pad)
    if not recess:
        line(c,[(-8,-17),(-3,-14),(-1,-8)],'cf916e',1.6)
        line(c,[(2,-19),(9,-18)],'cf916e',1.4)

def van(c,x,y,s=1,d=1,dent=0,roll=0,hop=0):
    """Front contact x, ground y. Pivot at the loaded front tyre."""
    at(c,x,y,s,d)
    c.translate(260,0);c.rotate(-hop*.078);c.translate(-260,0)
    c.save();c.translate(43,0)
    box(c,323,-501,779,432,'fff3c9',35,6)
    box(c,323,-158,779,82,'cc5238',16,4)
    box(c,379,-510,166,18,ink,8,3)
    poly(c,[(90,-104),(96,-323),(196,-469),(355,-469),(355,-104)],'e68c2f',5)
    poly(c,[(164,-330),(215,-449),(330,-449),(330,-330)],'598288',5)
    box(c,271,-307,48,14,ink,6,2)
    box(c,-56,-330,218,222,'ffb13c',24,5)
    poly(c,[(-47,-333),(12,-468),(212,-468),(154,-333)],'ffce59',5)
    poly(c,[(-27,-346),(22,-452),(190,-452),(143,-346)],'49727f',5)
    for X in (25,46,200):line(c,[(X,-368),(X+29,-432)],'a4d4d6',11)
    for X in (0,74):line(c,[(X,-353),(X+55,-366)],ink,4)
    poly(c,[(-48,-326),(-26,-344),(154,-344),(168,-326)],'ffdf80',3)
    box(c,3,-210,91,55,ink,9,3)
    for Y in (-197,-183,-169):line(c,[(13,Y),(84,Y)],'afa5aa',5)
    for X in (-28,126):
        box(c,X-23,-216,46,52,'fff9c1',14,4)
        line(c,[(X-12,-174),(X+12,-174)],'ffbd45',7)
    box(c,-86,-319,262,96,'817987',13,5)
    line(c,[(-74,-296),(163,-296)],'dcd6d2',7)
    c.restore()
    c.save();c.translate(260,0);c.rotate(hop*.078);c.translate(-260,-248)
    if dent:
        at(c,0,0,dent);_palm(c,1)
        for sign in (-1,1):
            line(c,[(sign*18,-8),(sign*35,-15),(sign*29,-20),(sign*49,-26)],ink,3)
        c.restore()
    c.restore()
    c.translate(43,0)
    box(c,9,-146,80,32,'fffbea',5,3)
    at(c,49,-128,1,d);label(c,'2 T',0,0,24,ink);c.restore()
    at(c,708,-307,1,d)
    box(c,-161,-82,322,98,'d97b30',48,5)
    for X in [-90,0,90]:line(c,[(X+15,-68),(X-15,-36)],'ffe1a0',17)
    label(c,'FRESH BREAD',0,75,61,'af342a');c.restore()
    for X in [217,855]:
        at(c,X,-89);c.rotate(roll)
        for R,col in [(89,'373240'),(52,'ada7a2'),(24,'564652')]:oval(c,0,0,R,R,col,4)
        for j in range(5):
            c.rotate(2*pi/5);oval(c,37,0,6,6,ink,0)
        c.restore()
    c.restore()

def stop_van(c,x,y,u,d=1,s=1):
    H=K.height('BEN',s)
    a=smooth((u-.53)/.32);slide=.129*H*a;X=x-d*slide
    gap=H*1.47*max(0,1-u/.53)
    palm=X+d*.382*H
    impact=clamp((u-.53)/.47)
    hop=sin(pi*clamp((u-.53)*4))
    van(c,palm+d*gap,y,s,d,smooth((u-.53)*12),(gap-slide)/(89*s),hop)
    for i in range(4):
        f=clamp((impact-i*.054)*1.2)
        if not 0<f<1:continue
        at(c,palm,y,s,d)
        at(c,491+21*i-(995+55*i)*f,-519-34*hop-(125+37*i)*4*f*(1-f)+325*f**4)
        c.rotate(-f*(5+i))
        box(c,-34,-17,68,34,'d98135',17,3)
        for z in (-14,1,16):line(c,[(z,-12),(z-5,-3)],'ffe69e',5)
        c.restore();c.restore()
    if slide:
        for j in [-1,1]:
            Z=x+j*.126*H+d*.044*H
            for off in (-4,2):
                line(c,[(Z,y+off*s),(Z-d*slide,y+off*s)],'715358',H*.011,.72)
    k=smooth((u-.09)/.4)
    rb,rr=piggyback(c,X,y,u,d,s,move='idle',girl=dict(emo='neutral'),ben=dict(emo='neutral',blink=.53,lean=.15*d,
        ankles={'l':(-.126,-.0385),'r':(.126,-.0385)},
        reach={'r':(d*(.144+.238*k),-.31-.266*k),'l':(-.12*d,-.368)}))
    px,py=rb['hands']['r']
    at(c,px,py,H/430,d);_palm(c);c.restore()
    hx,hy=rb['hands']['l'];thing(c,'lunch',hx,hy+.086*H,.224*H)
    return rb,rr

def boat(c,x,y,s=1,d=1,t=0):
    """Keel centre, uncle resting along the bench."""
    at(c,x,y,s,d)
    box(c,-365,-167,730,107,'93583d',23,4)
    box(c,-306,-169,610,44,'f2bb75',12,4)
    line(c,[(236,-166),(334,-355),(396,-398),(446,-398)],ink,7)
    line(c,[(446,-398),(461,-203)],ink,2)
    oval(c,461,-203,7,15,"ff6955",2)
    box(c,-386,-213,42,46,paper,7,3);oval(c,-365,-212,20,5,"975330",2)
    r=K.draw(c,'UNCLE',0,-150+K.height('UNCLE')*.25,dict(_rot=-pi/2,no_shadow=True,_mq_air=True,
          ankles={'l':(-.1,-.04),'r':(-.061,-.056)},motion_yaw=.14,emo='neutral',reach={'l':(-.023,-.5),'r':(.052,-.47)}),t,1)
    X,Y,R=r['head'];at(c,X,Y-12-6*sin(t*9));c.rotate(-.24)
    box(c,-55,-62,110,86,'efbd65',23,4);box(c,-57,-11,114,27,'a04e35',5,3)
    oval(c,0,14,101,24,'ffe59d',4);c.restore()
    poly(c,[(-437,-157),(446,-157),(307,-13),(244,0),(-282,0),(-357,-28)],'ad4336',5)
    line(c,[(-399,-109),(393,-109)],'fee89e',19)
    box(c,-451,-177,911,33,'ef9d46',14,5)
    for X in (-270,260):
        oval(c,X,-102,55,55,'f9e8c9',4);oval(c,X,-102,29,29,'9a402e',4)
        for j in (-1,1):box(c,X-13,-112+j*43,26,20,'e94e38',3,1)
    c.restore()

def lift_boat(c,x,y,u,s=1,d=1):
    """Ben stands beside the boat, then hoists it overhead."""
    H=K.height('BEN',s);a=smooth(u)
    z=-1.105*a-.02*(1-a)
    # Lift from the near side, then centre the keel.
    q=smooth((a-.35)/.65)
    dx=d*(.278*(1-q))
    bend=.29*(1-a)**1.6
    p=dict(motion_yaw=d*.58,root_y=bend,lean=d*.38*(1-a),emo='focused',
           reach={'l':(dx-.145,z),'r':(dx+.145,z)},arms_front=True)
    boat(c,x+dx*H,y+z*H,s,d,u)
    return K.draw(c,'BEN',x,y,p,u,s)

def _review():
    from si_people import sheet
    sheet([1,-1],'bread',lambda c,d,w,h:stop_van(c,w/2-515*d,h-15,.70,d,1),1,1598,820)
    sheet([1,-1],'van',lambda c,d,w,h:stop_van(c,w/2-91*d,h-20,.70,d,1.18),2,710,607)
    def render(c,n,w,h):
     notebook(c,w/2,h/2,370,'entry' if n in ('comic','laugh','hide','rescue') else n,.77,n if n!='tick' else 'van')
    sheet('cover first levels index tick comic laugh sunday last times hide rescue'.split(),'pages',render,4,400,470)
    sheet(['levels','last'],'script',render,2,500,490)
    sheet([(d,b) for b in (False,True) for d in (1,-1)],'handprint',lambda c,i,w,h:handprint(c,w/2,246,540,.62,*i),2,580,510)
    names='melon cactus goldfish sock cake metronome clipboard watch lunch pea rock whistle'.split()
    def paint(c,i,w,h):
        n,d=i
        if n=='whistle':whistle(c,w/2,h/2,123,d)
        else:thing(c,n,w/2,h/2,133,.34,d)
    sheet([(n,d) for n in names for d in [1,-1]],'objects',paint,6,254,247)
    sheet([(d,u) for d in [1,-1] for u in (0,.5,1)],'lift',lambda c,i,w,h:lift_boat(c,w/2-i[0]*30,h-10,i[1],.455,i[0]),3,532,450)
    sheet([(m,d,u) for m in ('catch','rock','hit') for d in (-1,1) for u in (.41,.78,.96)],'pea',lambda c,i,w,h:pea(c,w/2+80*i[1],560,i[2],i[1],1,i[0],.3),3,525,398)

def equipped(c,who,x,y,t=0,d=1,s=1,value='4:00',**pose):
    """Standing presenters. Centre the props between hands or on the raised wrist."""
    H=K.height(who,s)
    if who=='BAKER':pose.setdefault('reach',{'l':(-.115,-.355),'r':(.115,-.355)})
    pose.setdefault('face_yaw',d*.45)
    pose.setdefault('reach',{'l':(-.145,-.48),'r':(.151,-.52)})
    pose.setdefault('motion_yaw',.18*d)
    r=person(c,who,x,y,t,d,s,**pose)
    L,R=(r['hands']['l'],r['hands']['r'])
    if who=='OMAR':
        thing(c,'clipboard',*L,H*.208,t)
        thing(c,'watch',*R,H*.13,t,value=value)
    elif who=='PIANO':
        X,Y=R if d>0 else L
        thing(c,'metronome',X,Y-H*.058,H*.13,t,d)
    elif who=='BAKER':
        thing(c,'cake',(L[0]+R[0])/2,(L[1]+R[1])/2-H*.097,H*.29,t)
    return r

if __name__=='__main__':
    from si_people import sheet
    _review()
    sheet([(n,d) for n in ('OMAR','PIANO','BAKER') for d in (1,-1)],'held',lambda c,i,w,h:equipped(c,i[0],w/2,h-18,.3,i[1],.96),3,350,530)
    def detail(c,i,w,h):
        name,u=i
        if name=='tick':tick(c,157,208,393,u)
        else:handprint(c,w/2,180,350,u,both=name=='two')
    sheet([(n,u) for n in ('tick','one','two') for u in (0,.32,.62,1)],'detail',detail,4,399,360)
