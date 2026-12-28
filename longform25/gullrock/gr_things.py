"""Gullrock insert art. One drawing unit = one plate pixel at actor scale 1."""
import math
import cairo
from gr_people import COAL, OB, CREAM, K, M, A, I, L, P, oval, pose, face

INK='382934'
WHITE='fffdf6'
STEEL='b3c0c5'
GOLD='ffba30'
WOOD='bc6934'
def rect(c,x,y,w,h,r,col,edge=INK,lw=1.6):
    I.rrect(c,x,y,w,h,r)
    K._rgb(c,col)
    c.fill_preserve()
    if edge:
        K._rgb(c,edge)
        c.set_line_width(lw)
        c.stroke()
    c.new_path()

def text(c,x,y,s,width,h=12,col=INK):
    if not s:return
    c.save()
    c.select_font_face('DejaVu Sans',0,1)
    c.set_font_size(h)
    c.set_font_size(h*min(1,width/max(1,c.text_extents(s)[4])))
    a,b,w,r,*_=c.text_extents(s)
    c.move_to(x-a-w/2,y-b-r/2)
    K._rgb(c,col)
    c.show_text(s)
    c.restore()

YARN=('dca12f','ffebc0','813b64','667340')
def place(c,x,y,s=1,a=0):
    c.save();c.translate(x,y);c.rotate(a);c.scale(s,s)
    c.set_line_join(cairo.LINE_JOIN_ROUND)

def scarf_line(c,x0,y0,x1,y1,sag=30,tension=0,s=1):
    """Return the sampled centreline, in plate coordinates."""
    w=43*s
    n=max(6,int((math.hypot(x1-x0,y1-y0)+2*abs(sag))/(w*.21)))
    pts=[(x0+(x1-x0)*u,y0+(y1-y0)*u+4*u*(1-u)*sag*(1-tension)) for u in (j/n for j in range(n+1))]
    L(c,pts,INK,w*1.1)
    L(c,pts,YARN[0],w)
    length=0
    for a,b in zip(pts,pts[1:]):
        d=math.dist(a,b)
        if not d:continue
        place(c,*a,w,math.atan2(b[1]-a[1],b[0]-a[0]))
        col=YARN[int(length/(w*.79))%4]
        rect(c,-.018,-.5,d/w+.036,1,0,col,None)
        for i in range(5):
            y=i*.18-.36
            L(c,[(0,y-.066),(.088,y),(.012,y+.065)],'fff6d5',.034,.32)
        L(c,[(0,.4),(d/w,.4)],INK,.18,.23)
        c.restore();length+=d
    return pts

def scarf_pile(c,x,y,amount=1,s=1):
    place(c,x,y,s)
    for j in range(round(10*amount)):
        w=153-6*j
        scarf_line(c,-w+12*math.sin(j*3),-j*25,w+13*math.cos(j*4),-j*25-7,14*math.cos(j),0,1.18)
    c.restore()

def scarf_wear(c,person,turns=2):
    x,y,r=person['head']
    place(c,x,y,r/65)
    scarf_line(c,-33,76,-42,167,0,0,.86)
    for i in range(6):L(c,[(-55+5*i,167),(-60+6*i,194+4*(i%2))],YARN[2],3)
    for j in reversed(range(turns)):
        scarf_line(c,-59,61+j*20,59,66+j*20,11+2*j,0,.76)
    c.restore()

def buried_omar(c,x,y,s=1):
    scarf_pile(c,x,y,1,s)
    place(c,x,y,s)
    for d in [-1,1]:
        rect(c,d*22-19,-289,38,33,9,'becfca',INK,5)
        L(c,[(d*22-10,-271),(d*22,-282)],WHITE,3)
    L(c,[(-4,-274),(4,-274)],INK,4)
    scarf_line(c,-79,-226,84,-228,-7,0,.87)
    c.restore()

SILVER='b9c6c9'
HOLT='a66a48'
BEN='f2c9a4'
def clicker(c,x,y,n=212,press=0,s=1):
    if not 0<=n<=999 or int(n)!=n:raise ValueError(n)
    place(c,x,y,s)
    for j in range(6):oval(c,-10-2*j,10+j*3,1.8,2.3,'8d959b',INK,.5)
    rect(c,-10,-17+4*press,5,9,1,SILVER,INK,.8)
    rect(c,-13,-18+4*press,11,3,1,WHITE,INK,.85)
    rect(c,12,-3,5,8,1,STEEL,INK,.9)
    rect(c,-15,-12,30,24,8,SILVER,INK,1)
    rect(c,-13,-10,26,18,6,'e7ece6','819093',.8)
    rect(c,-12,-6,24,12,2,'1d2026',INK,.8)
    for j,d in enumerate(f'{int(n):03}'):
        rect(c,-11.4+7.7*j,-5,7.1,10,.5,'34383c',None)
        text(c,(j-1)*7.7,0,d,7,9.6,WHITE)
    L(c,[(-7,9),(6,9)],'839396',1)
    c.restore()

_GROUP=[None,[]]                                              # round hands already drawn on this picture
def _round(c,x,y,r,skin,near=2.4):
    """One round hand for a whole group of old finger strokes (owner 2026-12-28: no fingers)."""
    from la_hands import ball
    if _GROUP[0] is not c:_GROUP[:]=[c,[]]
    X,Y=c.user_to_device(x,y);R=math.hypot(*c.user_to_device_distance(r,0))
    for a,b,q in _GROUP[1]:
        if math.hypot(X-a,Y-b)<near*max(R,q):return
    _GROUP[1].append((X,Y,R));ball(c,x,y,r,skin)

def finger(c,points,w,skin=BEN):
    x=sum(p[0] for p in points)/len(points);y=sum(p[1] for p in points)/len(points)
    _round(c,x,y,w*1.75,skin)

def palm(c,skin=BEN,cuff='2879dc'):
    L(c,[(52,54),(26,29)],INK,35)
    L(c,[(52,54),(26,29)],skin,33)
    L(c,[(40,43),(86,93)],INK,44)
    L(c,[(40,43),(86,93)],cuff,41)
    L(c,[(27,55),(53,31)],INK,9)
    L(c,[(27,55),(53,31)],cuff,7)
    _round(c,8,6,30,skin,.2)

def grip(c,skin=BEN,x=-14,y=0):
    """The held thing lies in front of the round hand; nothing wraps round it."""

def click_hand(c,x,y,n=212,press=0,s=1):
    place(c,x,y,s)
    palm(c,HOLT,'203b32')
    clicker(c,0,0,n,press)
    grip(c,HOLT,-16,10)
    finger(c,[(26,3),(21,-15),(9,-25+4*press),(-7,-23+4*press)],11,HOLT)
    c.restore()

# Geometry, background names and counts match the gr_hall plate.
from la_core import box, label, rect as fill_rect
NAMES=['TINA','FINCH','BORIS']+[a+b for a in 'BCDFGHJKLMNPRSTVW' for b in
    ('EL','ANA','OLLY','EN','ORA','IA','IL','AD','O','ARA','INA','ESS','IKE')][:207]+['BEN']

NAMES[NAMES.index('BEN')]='BEA'
NAMES[NAMES.index('TINA',3)]='TESSA'

def board(c,x=0,y=0,rows=None,arthur=9,s=1,wipe=0):
    """Top left. Float progress removes Arthur's three. wipe clears all rows."""
    place(c,x,y,s)
    chalk='fff4d6'
    box(c,0,0,1080,535,'90543c',8,8)
    box(c,21,21,1038,493,'213e40')
    box(c,-9,504,1098,30,'bd8053')
    fill_rect(c,936,491,59,12,chalk)
    c.rectangle(22,24+475*wipe,1034,475*(1-wipe));c.clip()
    label(c,'ARTHUR',52,115,91,chalk,anchor='l')
    c.save()
    days=arthur
    if isinstance(arthur,float) and 0<=arthur<=1:
        days=3
        fill_rect(c,930,29,90*arthur,102,'30494a')
        c.rectangle(930+90*arthur,26,90*(1-arthur),109);c.clip()
    if days not in (None,'blank',''):label(c,str(days),1008,115,96,chalk,anchor='r')
    c.restore()
    L(c,[(44,138),(1035,138)],chalk,4)
    if rows is None:
        rows=[(n,365 if days==365 else (81+days if n=='BEN' and isinstance(days,int) else 1+i*29%360))
              for i,n in enumerate(NAMES)]
    for i,(n,value) in enumerate(rows):
        if i>=211:break
        xx=42+i//24*112
        yy=156+i%24*14.5
        label(c,n,xx,yy,13,chalk,anchor='l')
        label(c,str(value),xx+98,yy,13,'a9c0bc',anchor='r')
    c.restore()
CLICKER=clicker
BOARD=board

def sponge(c,x,y,s=1):
    place(c,x,y,s)
    rect(c,-22,-11,44,25,5,'9c6a30')
    rect(c,-22,-13,44,22,5,'f2be54')
    for i in range(19):oval(c,-18+i*11%36,-10+i*7%16,1+i%2,.86,'bf883c')
    c.restore()
SPONGE=sponge

def cup(c,x,y,s=1):
    place(c,x,y,s)
    oval(c,15,0,9,10,CREAM,INK,1.4)
    oval(c,15,0,5,6,'937157',INK,1)
    rect(c,-16,-15,32,33,7,'f9ecd3')
    rect(c,-15,6,30,4,1,'578873',None)
    oval(c,0,-13,16,4,WHITE,INK,1.2)
    oval(c,0,-12,13,2.4,'683722')
    c.restore()

def oil(c,x,y,s=1):
    place(c,x,y,s)
    P(c,[(-10,-5),(-47,-32),(-6,-13)],STEEL,INK,1.4)
    oval(c,-47,-31,1.8,2.6,'cc8a32')
    rect(c,-13,-15,26,31,5,'da8e32')
    rect(c,-14,-12,28,5,1,'ffce6a',None)
    rect(c,-6,-21,12,6,1,STEEL)
    text(c,0,0,'OIL',20,9)
    c.restore()

def wipe_hand(c,x,y,s=1):
    place(c,x,y,s)
    sponge(c,0,0)
    L(c,[(19,13),(34,27)],HOLT,21)
    _round(c,9,3,19,HOLT,.2)
    L(c,[(33,26),(90,76)],INK,35)
    L(c,[(33,26),(90,76)],'203b32',32)
    c.restore()

def hold_hand(c,x,y,kind='cup',s=1,skin=BEN,cuff='2879dc'):
    place(c,x,y,s)
    palm(c,skin,cuff)
    if kind=='scarf':scarf_line(c,-6,-52,-4,66,0,1,.68)
    elif kind=='cup':cup(c,0,0)
    elif kind=='oil':oil(c,0,0)
    else:raise ValueError(kind)
    grip(c,skin,-14,4)
    finger(c,[(26,4),(18,-6),(1,-6)],10,skin)
    c.restore()

def bars(c,x,y,bend=0,s=1,h=140,gap=30):
    """Two bar centres are x ± (gap + 38*bend)*s at contact."""
    place(c,x,y,s)
    for d in [-1,1]:
        c.save();c.scale(d,1)
        b=gap+38*bend
        place(c,b+15,0)
        palm(c)
        c.restore()
        pts=[(gap+38*bend*math.cos(math.pi*j/40)**2,h*j/20) for j in range(-20,21)]
        for w,col,offset in [(17,INK,0),(14,'62676b',0),(3,'9aa09d',-4)]:
            L(c,[(u+offset,v) for u,v in pts],col,w)
        _round(c,b+4,2,29,BEN,.2)                            # round fist closes over the bar
        c.restore()
    c.restore()

def toast(c,x,y,s=1,butter=1):
    place(c,x,y,s)
    rect(c,-35,-35,70,71,10,'ad592d')
    rect(c,-40,-41,80,28,12,'ad592d')
    rect(c,-31,-31,62,62,6,'ffe0a3',None)
    rect(c,-36,-36,72,23,10,'ffe0a3',None)
    if butter>0:
        rect(c,-29,-29,58*butter,57,min(4,23*butter),'ffce46',None)
        for j in range(5):L(c,[(-26,-22+j*11),(-26+52*butter,-25+j*11)],'fff08b',2,.75)
    c.restore()

def butter_hand(c,x,y,u=1,s=1):
    place(c,x,y,s)
    oval(c,0,0,60,52,'fbf6e9',INK,1.6)
    oval(c,0,0,49,44,'e6dec9','588573',2)
    toast(c,0,0,1,u)
    place(c,-29+58*u,27)
    c.rotate(-.085)
    L(c,[(0,-52),(0,15)],INK,13)
    L(c,[(0,-52),(0,15)],SILVER,11)
    L(c,[(-3,-51),(-3,-17)],WHITE,2)
    L(c,[(0,9),(0,66)],'703c2a',13)
    place(c,1,33,.82)
    palm(c,'f1c7a3','ed79aa')
    L(c,[(0,-26),(0,42)],'703c2a',14)
    grip(c,'f1c7a3',-7,2)
    finger(c,[(19,1),(9,-11),(-2,-10)],10,'f1c7a3')
    c.restore();c.restore();c.restore()

def hinge_hand(c,x,y,lift=0,s=1):
    place(c,x,y,s)
    rect(c,-110,-140,107,305,0,'655c53')
    rect(c,-51,-4,52,37,3,'858584')
    for j in [-40,-18]:oval(c,j,14,4,4,STEEL,INK,1)
    rect(c,-5,-35,10,49,3,'c0bfad')
    rect(c,-9,-1,18,39,4,'64696b')
    place(c,0,-51*lift)
    rect(c,12,-142,160,320,2,'50585c')
    rect(c,21,-132,140,303,3,'687074')
    rect(c,0,-36,55,35,3,'90989a')
    for j in [19,43]:oval(c,j,-19,4,4,STEEL,INK,1)
    rect(c,-9,-39,18,39,4,'686e72')
    L(c,[(-5,-34),(-5,-6)],STEEL,2)
    place(c,21,37)
    palm(c)
    grip(c,BEN,-13,-4)
    finger(c,[(13,16),(28,0),(41,-13)],11)
    c.restore();c.restore();c.restore()

def kevin(c,x,y,mode='sit',s=1,t=0,d=1,wet=False,muddy=False):
    """Floor anchor except arm mode, which centres the cat beneath the arm."""
    place(c,x,y,s);c.scale(d,1)
    asleep=mode=='asleep'
    arm=mode=='arm'
    wet=wet or mode=='wet' or muddy
    fur='b87541' if wet else 'f29637'
    stripe='98451f'
    if arm:c.translate(0,44)
    if asleep:
        P(c,[(-42,-12),(-75,-27),(-70,-11),(-77,-1)],'b35947',INK,2)
        oval(c,5,-12,59,12,'e98065',INK,2)
        oval(c,50,-14,3,3,INK)
        for j in range(5):L(c,[(-37+13*j,-19),(-30+13*j,-8)],'ffd8a3',2)
        c.translate(0,-19)
    L(c,[(-14,-24),(-50,-17),(-65,-30),(-61,-48+5*math.sin(4*t))],INK,16)
    L(c,[(-14,-24),(-50,-17),(-65,-30),(-61,-48+5*math.sin(4*t))],fur,12)
    for j in range(2):L(c,[(-69,-30-9*j),(-59,-29-9*j)],stripe,4)
    oval(c,0,-34,54 if arm or asleep else 42,33,fur,INK,2.2)
    oval(c,4,-27,28,22,'ffe1a5')
    for a in [-1,1]:
        if arm:L(c,[(a*31,-24),(a*33,-1)],fur,15)
        oval(c,a*28,-6 if not arm else 0,14,7,'ffcf86',INK,1.8)
        for i in range(2):L(c,[(a*28+5*i,-5),(a*28+5*i,-1)],stripe,1)
    place(c,25 if asleep or arm else 0,-35 if asleep else -58 if arm else -66)
    c.rotate(.16 if asleep else -.08 if mode=='bite' else 0)
    for a in (-1,1):
        P(c,[(a*36,-7),(a*34,-40),(a*8,-24)],fur,INK,2)
        P(c,[(a*31,-17),(a*31,-33),(a*19,-23)],'e28070')
    oval(c,0,0,41,29,fur,INK,2)
    for i in [-1,0,1]:P(c,[(11*i-4,-26),(11*i,-13+4*(i!=0)),(11*i+4,-26)],stripe)
    for a in [-1,1]:
        for j in range(2):P(c,[(a*38,-6+10*j),(a*25,-2+9*j),(a*38,1+10*j)],stripe)
        if not asleep:
            oval(c,a*15,-2,8,6,'ffec98',INK,1.6)
            oval(c,a*14,-2,2.6,6,INK)
            oval(c,a*13,-3,1.2,1.2,WHITE)
            P(c,[(a*5,-2),(a*24,-6),(a*23,-13),(a*6,-11)],fur)
        L(c,[(a*6,-2),(a*23,-6 if not asleep else 0)],INK,2.7)
        oval(c,a*8,11,12,8,'ffe6b6')
        for i in range(2):L(c,[(a*15,10+i*4),(a*47,9+i*7)],INK,1.2)
    P(c,[(-5,5),(5,5),(0,10)],'9a4840',INK,1)
    if mode=='bite':oval(c,0,16,12,8,'671d27',INK,2)
    else:L(c,[(-9,16),(0,13),(9,16)],INK,1.8)
    P(c,[(3,15),(10,16),(7,23)],WHITE,INK,1.4)
    if wet:
        for a,b in [(-31,8),(-22,-21),(28,12),(23,-18)]:
            L(c,[(a,b),(a-1,b+7)],'bce7e7',2)
            oval(c,a-1,b+8,2,3,WHITE)
    if muddy:
        for a,b in [(-25,14),(23,17),(-13,-19),(31,-12)]:
            oval(c,a,b,7,4,'716258',a=.88)
            oval(c,a+6,b+4,3,2,'716258')
    c.restore();c.restore()

def gull(c,x,y,mode='stand',s=1,t=0,d=1):
    place(c,x,y,s);c.scale(d,1)
    fly=mode=='fly'
    peck=(.5-.5*math.cos(t*7)) if mode=='eat' else 0
    if not fly:
        for a in [-7,7]:
            L(c,[(a,-20),(a,-2),(a+7,-2)],'cc7425',3)
        if mode=='eat':oval(c,23,-3,6,3,'d48a32',INK,1)
    else:
        c.translate(0,24)
        def wing(far):
            c.save()
            c.translate(4 if far else -3,-29 if far else -25)
            c.scale(.84 if far else -1,.86 if far else 1)
            c.rotate(.94*math.sin(t*10)-.14)
            bend=5*math.cos(t*10)
            c.move_to(-7,1)
            c.curve_to(12,-24,38,-16,64,bend)
            c.curve_to(38,bend-5,28,8,3,6)
            c.curve_to(0,6,-4,4,-7,1)
            K._rgb(c,'a6b4bc' if far else 'e5edf0');c.fill_preserve()
            K._rgb(c,INK);c.set_line_width(1.5);c.stroke()
            c.restore()
        wing(True)
    P(c,[(-12,-25),(-40,-34),(-35,-23),(-12,-16)],STEEL,INK,1.5)
    oval(c,0,-24,26,12,WHITE,INK,1.6)
    if fly:wing(False)
    else:oval(c,-7,-26,18,7,STEEL,INK,1.3)
    place(c,17,-27,1,1.72*peck)
    L(c,[(0,1),(5,-11)],WHITE,14)
    oval(c,5,-11,10,10,WHITE,INK,1.4)
    P(c,[(12,-12),(26,-9),(26,-5),(13,-6)],'ffb936',INK,1.2)
    oval(c,9,-14,1.9,2,INK)
    c.restore();c.restore()

def lamp(c,x,y,s=1,lit=True,t=0):
    place(c,x,y,s)
    if lit:
        g=cairo.RadialGradient(0,3,2,0,3,93)
        g.add_color_stop_rgba(0,1,.83,.29,.83)
        g.add_color_stop_rgba(1,1,.59,.12,0)
        c.set_source(g);c.paint()
    oval(c,0,-14,26,36,'ffea9a' if lit else 'cad8d2','71512d',2,.24)
    rect(c,-14,-28,28,50,10,'fff6cd' if lit else 'b5ccc9',INK)
    L(c,[(-9,-18),(-9,7)],WHITE,2)
    if lit:
        P(c,[(-7,11),(-5,1),(2+3*math.sin(t*9),-14),(7,6),(4,13)],'ff9621')
        oval(c,0,7,4,8,'fffbe6')
    else:L(c,[(0,14),(0,6)],INK,3)
    for d in [-1,1]:
        L(c,[(d*10,-27),(d*20,3),(d*10,25)],'885328',4)
        L(c,[(d*10,-27),(d*20,3),(d*10,25)],'efb449',2)
    for a,b,w,h in [(-8,-39,16,12),(-18,-31,36,7),(-10,13,20,8),(-19,19,38,14),(-22,30,44,6)]:
        rect(c,a,b,w,h,3,'b8782b')
        L(c,[(a+3,b+2),(a+w-4,b+2)],'ffda70',1.6)
    c.restore()

def socks(c,x,y,s=1):
    place(c,x,y,s)
    for j in (1,0):
        place(c,3-6*j,-4+9*j,1,.11-.23*j)
        rect(c,-21,-10,42,20,9,'d2b489' if j else 'ffebc4',INK,1.1)
        rect(c,-20,-11,17,22,4,'ecc995',INK,1)
        for x in (-16,-11):L(c,[(x,-10),(x,10)],'a45144',2.6)
        L(c,[(12,-9),(10,-3),(10,4),(13,9)],'bb8c63',1)
        L(c,[(-2,6),(5,5)],'c39974',1)
        c.restore()
    c.restore()

def suitcase(c,x,y,s=1,opened=False,packed=True):
    place(c,x,y,s)
    if opened:
        rect(c,-68,-69,136,77,9,'854627')
        rect(c,-61,-62,122,66,6,'d29967')
        L(c,[(-60,-37),(60,-37)],'ae7042',5)
        rect(c,-69,-2,138,76,8,'935331')
        rect(c,-62,5,124,58,5,'653923')
        rect(c,-58,12,116,47,8,'e2d1b5')
        rect(c,-55,17,60,39,4,'76907a')
        if packed:socks(c,25,35)
    else:
        rect(c,-23,-6,46,25,6,'643923')
        rect(c,-15,1,30,11,3,'dac3a6')
        rect(c,-69,9,138,87,10,'935431')
        rect(c,-65,13,130,75,9,'ad6b42','d19564')
        L(c,[(-68,31),(68,31)],INK,2)
        for j in [-46,46]:
            rect(c,j-7,10,14,84,2,'603524')
            rect(c,j-10,25,20,16,3,'deb15a')
            rect(c,j-5,29,10,7,1,'805535')
    c.restore()

def page(c,x,y,s=1,reply=False):
    place(c,x,y,s)
    rect(c,-31,-40,62,80,1,'fff5dc')
    for j in range(3):L(c,[(-24,-32+j*4),(22-7*(j%2),-32+j*4)],'9f8273',1)
    P(c,[(6,8),(-3,-16),(-8,-10),(-23,-16),(-16,3)],'bbd58a',INK,1)
    L(c,[(-23,8),(-11,14),(6,11),(10,-7),(18,-8)],INK,10)
    L(c,[(-23,8),(-11,14),(6,11),(10,-7),(18,-8)],'74a765',8)
    oval(c,15,-9,8,5,'92b464',INK,1)
    oval(c,14,-10,1.4,1.4,INK)
    P(c,[(22,-8),(29,-12),(27,-6),(30,-4)],'ed8822')
    for j in [-8,4]:L(c,[(j,14),(j,19),(j+4,19)],INK,2)
    if reply:
        text(c,0,26,'THE DRAGON',53,6)
        text(c,0,33,'SHOULD WIN',53,6)
    else:
        for j in range(3):L(c,[(-24,25+j*4),(22-j*4,25+j*4)],'96746b',1)
    c.restore()

def letters(c,x,y,s=1,count=61):
    place(c,x,y,s)
    for i in sorted(set(range(0,count,max(1,count//12))) | set(range(max(0,count-6),count))):
        # Expose the last few letters in a fan above the compressed bundle.
        k=max(0,i-count+6)
        place(c,3*math.sin(i*2)+(k%2*2-1)*k,24-i*.42-k*6,1,.065*math.cos(i)+.035*k*(-1)**k)
        edge=('ba5851','438378','bb803a')[i%3]
        rect(c,-30,-16,60,32,1,'fff6e2',INK,.75)
        rect(c,-28,-14,56,28,.5,'fff6e2',edge,1)
        L(c,[(-28,-14),(0,4),(28,-14)],'ad9075',.86)
        for d in (-1,1):L(c,[(d*28,14),(d*8,-1)],'bca48d',.7)
        rect(c,16,-12,9,11,.3,edge,WHITE,1)
        oval(c,20.5,-7,2.5,3,'ffdf91')
        c.restore()
    c.restore()

def tuba(c,x,y,s=1):
    place(c,x,y,s)
    for pts in [[(-31,-49),(-31,50),(-14,72),(22,72),(40,56),(40,-22),(27,-36),(4,-36),(4,42),(17,42),(17,-14)],[(24,20),(24,-47),(52,-47)]]:
        for w,col in [(17,INK),(13,'d79223'),(5,'ffe18a')]:L(c,pts,col,w)
    P(c,[(-38,-30),(-43,-57),(-70,-83),(6,-83),(-18,-57),(-24,-30)],'e7a42f',INK,2)
    oval(c,-32,-83,39,10,'8e5224',INK,2)
    oval(c,-32,-83,35,7,'613822','ffd76c',3)
    for j in range(3):
        rect(c,-16+j*11,-17,8,50,3,'ffd673')
        rect(c,-17+j*11,-21,10,6,1,WHITE)
    c.restore()

def prop(c,kind,x,y,s=1,angle=0,**opts):
    place(c,x,y,s,angle)
    if kind in ('cup','oil','toast','sponge','suitcase','lamp','socks','tuba','page','letters','clicker'):
        globals()[kind](c,0,0,**opts)
    elif kind=='photo':
        rect(c,-27,-23,54,46,1,WHITE)
        rect(c,-23,-20,46,34,1,'b7cfcb',None)
        kevin(c,3,12,'asleep',.32)
    elif kind in ('letter','sandwich'):
        OB.REG[kind]['fn'](c,0,19 if kind=='letter' else 15,K.PPM,at='base',**opts)
    elif kind=='bread':
        oval(c,0,0,46,20,'be6828',INK,2)
        oval(c,0,-3,44,16,'e69b40')
        for j in [-24,-6,12]:L(c,[(j,-13),(j+9,0)],'ffda89',6)
    elif kind=='jam':
        rect(c,-13,-18,26,38,6,'b82b43')
        rect(c,-15,-22,30,8,2,'ffc95d')
        rect(c,-12,-9,24,21,1,CREAM,None)
        c.move_to(0,9)
        c.curve_to(-12,1,-7,-7,0,-4)
        c.curve_to(7,-7,12,1,0,9)
        K._rgb(c,'e23540');c.fill_preserve()
        K._rgb(c,'9e2030');c.set_line_width(.7);c.stroke()
        P(c,[(-6,-7),(-2,-6),(0,-9),(2,-6),(6,-7),(3,-4),(5,-2),(0,-3),(-4,-2)],'388448')
        for i in range(3):
            for j in range(3-i):oval(c,(j-1+i*.5)*3.6,.1+i*2.75,.52,.84,'ffe191')
        L(c,[(-10,-12),(-10,6)],WHITE,1.7,.65)
    elif kind=='pan':
        L(c,[(-60,0),(24,0)],INK,12)
        L(c,[(-40,0),(-11,0)],'69432b',6)
        oval(c,-68,0,37,37,COAL,INK,2)
        oval(c,-68,0,30,30,'292b31',STEEL,2)
    elif kind=='keys':
        def ring(y,r,w,col):
            for width,color in ((w+1.6,INK),(w,col)):
                c.arc(0,y,r,0,math.tau);K._rgb(c,color);c.set_line_width(width);c.stroke()
        ring(0,10,2.7,STEEL)
        for i in (-1,1,0):
            place(c,0,0,1,i*.72)
            col=GOLD if not i else 'dce3e2'
            h=37 if not i else 32
            P(c,[(-2,15),(2,15),(2,h-9),(8,h-9),(8,h-6),(5,h-6),(5,h-4),(8,h-4),(8,h),( -2,h)],col,INK,1.2)
            ring(13,4.5,2.4,col)
            L(c,[(-.8,19),(-.8,h-2)],WHITE,.8)
            c.restore()
    elif kind=='wallet':
        rect(c,-19,-12,38,24,4,'894e29')
        rect(c,0,-6,19,12,2,'ac7345')
        oval(c,6,0,2,2,GOLD)
    elif kind=='watch':
        rect(c,-5,-25,10,50,3,'82512f')
        oval(c,0,0,11,11,GOLD,INK,1)
        oval(c,0,0,8,8,WHITE)
        L(c,[(0,-6),(0,0),(4,3)],INK,1.5)
    elif kind=='horse':
        for j in (-14,5,-5,14):
            end=j+(-3 if j<0 else 3)
            L(c,[(j,0),(end,21)],'854222' if j in (-14,5) else 'ce7630',5)
            L(c,[(end-2,22),(end+3,22)],INK,3)
        L(c,[(-12,-2),(-23,-5),(-29,9)],INK,6)
        oval(c,0,0,18,10,'d58939',INK,1)
        L(c,[(10,-4),(14,-20),(24,-15)],'c47831',10)
        P(c,[(4,-8),(10,-28),(14,-20),(10,-6)],INK)
        oval(c,17,-21,1.7,1.7,INK)
    elif kind=='bucket':
        oval(c,0,-15,29,25,'a7b3ad',INK,2,.16)
        P(c,[(-31,-20),(31,-20),(24,28),(-24,28)],STEEL,INK,2)
        oval(c,0,-20,31,8,'636e70',INK,2)
    elif kind=='door':
        rect(c,-103,-248,206,496,5,'525e60',INK,5)
        rect(c,-87,-230,174,458,3,'70797a',INK,3)
        rect(c,-65,-184,130,76,3,'293337')
        for j in range(-2,3):L(c,[(24*j,-183),(24*j,-109)],STEEL,7)
        rect(c,48,-5,35,48,3,COAL)
        L(c,[(64,12),(28,12)],STEEL,9)
        for j in [-178,165]:rect(c,-113,j,18,41,3,STEEL)
    else:raise ValueError(kind)
    c.restore()

def carry(c,who,kind,x,floor,t=0,d=1,scale=1,p=None,version=None,state='dry',**opts):
    p=dict(p if p is not None else pose(who,t,d,version=version,state=state))
    a=M.lead(d)[0]
    p['_held']=kind
    h=K.height(who,scale)
    low=kind in ('suitcase','keys')
    p=A.touch(p,who,x,floor,scale,**{a:(x+d*.255*h,floor-(.34 if low else .54)*h)})
    r=K.draw(c,who,x,floor,p,t,scale)
    gx,gy=r['hands'][a]
    dx,dy={'page':(26,-10),'letter':(21,-8),'photo':(21,-8),'lamp':(0,48),
           'jam':(12,-7),'clicker':(18,-8),'pan':(0,0),'bread':(17,-13)}.get(kind,(0,0))
    if kind=='pan' and d==1:
        c.save();c.translate(gx,gy);c.scale(-1,1)
        prop(c,kind,0,0,scale,**opts);c.restore()
    else:prop(c,kind,gx+d*dx*scale,gy+dy*scale,scale,**opts)
    I._mitten(c,K.ch_for(who),gx,gy,K.hand_size(who)*h,0,True)
    r['prop']=(gx,gy)
    return r

def tina_kevin(c,x,floor,t=0,d=1,scale=1,state='muddy',emo='neutral'):
    """Front three-quarter with Kevin nestled under the nearer arm."""
    p=pose('TINA',t,d,emo,state=state)
    p.update(motion_yaw=.19*d,arms_front=True)
    side='r' if d==1 else 'l'
    h=K.height('TINA',scale)
    p=A.touch(p,'TINA',x,floor,scale,**{side:(x+.121*d*h,floor-.41*h)})
    def cat(ctx,bot):
        kevin(ctx,d*.121,bot-.122,'arm',1.15*scale/h,t,-d,state=='wet',state=='muddy')
    p.update(_under_arm=cat,elbows={side:(.218*d,-.462)})
    return K.draw(c,'TINA',x,floor,p,t,scale)
