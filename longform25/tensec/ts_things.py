"""Bellwater props. Widths in plate pixels at scale one."""
import cairo
from math import sin,cos,pi
from random import Random
from filmkit.lib import K,M,A,SL,FX,OB
from la_core import box,line,oval,poly,label,rect,halo
import la_hands as hands
ink='493340'
paper='fff6dc'
blue='2879dc'
def at(c,x,y,k=1,d=1,angle=0):
    c.save();c.translate(x,y);c.scale(k*d,k);c.rotate(angle)
def ease(u):
    u=max(0,min(1,u));return u*u*(3-2*u)

def dial(c,x,y,k,value,wrist):
    at(c,x,y,k)
    if wrist:box(c,-44,-76,88,152,'534149',8,4)
    else:
        box(c,-14,-94,28,40,ink,5)
        box(c,-24,-98,48,19,'ec5341',6)
    for r,col in [(79,'514858'),(69,'ccc5b9'),(59,'fffce3')]:oval(c,0,0,r,r,col,4)
    for i in range(12):
        c.rotate(pi/6);line(c,[(0,47),(0,53)],ink,4)
    box(c,-55,-22,110,44,'c0d3bc',6,3)
    if value:label(c,str(value),0,11,min(31,161/len(str(value))),ink)
    else:line(c,[(0,0),(21,-34)],'be3829',7)
    c.restore()

def watch(c,x,y,value='10.00',k=1,wrist=False):
    at(c,x,y,k)
    if wrist:
        box(c,-162,-63,345,126,'a8714c',52,5)
        box(c,106,-82,1070,164,'3f9a55',30,6)
        box(c,106,-86,66,172,'307949',14,5)
        hands.ball(c,-168,0,84,'OMAR')
    else:
        line(c,[(-720,-732),(0,-84),(600,-732)],ink,10)
        box(c,-1150,70,1128,106,'3f9a55',44,5)
        box(c,-190,67,65,112,'307949',12,5)
        hands.ball(c,-67,78,73,'OMAR')
    dial(c,0,0,1,value,wrist)
    c.restore()

def ticket(c,x,y,k=1,crossed=True):
    at(c,x,y,k)
    box(c,-161,-75,322,150,paper,12,4)
    box(c,-151,-65,302,130,'ffce6a',9,2)
    box(c,-142,-57,284,114,paper,4,0)
    for i in range(-6,7):line(c,[(86,i*10),(86,i*10+4)],ink,2)
    label(c,'FRONT ROW',-28,-26,27,'a33536')
    label(c,'BEN',-28,31,49,ink)
    label(c,'01',113,9,26,ink)
    if crossed:
        for j in (-1,1):line(c,[(-91,19+j*22),(36,17-j*23)],'cb3327',7)
    c.restore()

def bolt(c,x,y,k=1,angle=0):
    at(c,x,y,k,1,angle)
    box(c,-77,-15,167,30,'858592',5,4)
    line(c,[(-69,-7),(84,-7)],'fff4ce',5)
    for i in range(10,91,9):line(c,[(i,-14),(i-8,14)],ink,3)
    poly(c,[(-90,-18),(-81,-30),(-58,-30),(-58,30),(-81,30),(-90,19)],'acaebb',4)
    rect(c,-88,-11,28,23,'767587')
    c.restore()

def spanner(c,x,y,k=1,angle=0):
    at(c,x,y,k,1,angle)
    box(c,-17,-195,34,395,'9896a5',14,5)
    line(c,[(-8,-171),(-8,165)],'f5e8df',6)
    for j in (-1,1):
        at(c,0,0,1,1,j*pi/2-pi/2)
        poly(c,[(-15,-166),(-46,-190),(-47,-232),(-25,-245),(-24,-207),(0,-194),(25,-207),(25,-245),(47,-232),(46,-190),(15,-166)],'c7c6c9',5)
        c.restore()
    c.restore()

def sleeve(c,x,y,a=0,r=62):
    at(c,x,y,r/62,1,a)
    box(c,-530,-64,503,128,blue,46,6)
    box(c,-101,-65,68,130,'1b60af',14,5)
    for i in range(5):line(c,[(-85,i*21-42),(-50,i*21-42)],'3783cd',5)
    hands.ball(c,0,0,62)
    c.restore()

def clap(c,x,y,u,k=1,light=True):
    at(c,x,y,k)
    a=62+178*(1-ease(u/.37))+86*ease((u-.49)/.51)
    z=ease((u-.37)/.63)
    if light and 0<z<1:
        halo(c,0,0,390,280,'ffdb76',.84*(1-z))
        rng=Random(72)
        for i in range(87):
            b=i*2.4;r=(85+340*z)*rng.uniform(.79,1.18)
            s=rng.uniform(1,7)
            oval(c,r*cos(b),r*sin(b),s,s,'fff2ae',0,1-z)
        for j in range(2):
            c.arc(0,0,65+z*(340+j*65),0,2*pi)
            c.set_source_rgba(1,.89,.54,(1-z)*.87);c.set_line_width(9-j*5);c.stroke()
    for j in (-1,1):sleeve(c,j*a,0,-.27 if j<0 else pi+.27)
    c.restore()

def count(c,x,y,n,k=1,angle=0):
    at(c,x,y,k,1,angle)
    c.scale(1,.69)
    halo(c,0,0,157,130,'ffbd3a',.47)
    c.save();c.set_operator(cairo.OPERATOR_SCREEN)
    label(c,str(n),0,0,174,'fff4b3')
    c.restore();c.restore()

def pockets(c,x,y,u,k=1):
    at(c,x,y,k)
    box(c,-214,-490,428,630,blue,55,6)
    for j in (-1,1):
        line(c,[(j*45,-460),(j*38,-178)],paper,10)
        sleeve(c,j*(189-103*ease(u)),12-102*(1-ease(u)),.76 if j<0 else pi-.76,51)
    box(c,-132,-69,264,153,'206bc4',32,5)
    for j in (-1,1):line(c,[(j*124,-47),(j*124,56)],'154881',9)
    c.restore()

def jar(c,x,y,k=1,lunch=False,opened=0,d=1):
    at(c,x,y,k)
    if lunch:
        box(c,-119,-43,238,115,'ce4437',19,5)
        box(c,-108,-23,216,80,'ea593f',13,0)
        box(c,-111,-83-opened*105,222,55,'fff3cc',16,5)
        box(c,-27,-46-opened*105,54,44,'ffbb33',8,5)
    else:
        box(c,-72,-86,144,184,'ebd6ba',24,5)
        box(c,-65,-62,130,150,'ad2240',18,0)
        box(c,-68,-37,136,92,paper,9,3)
        label(c,'JAM',0,19,43,'a02437')
        line(c,[(-57,62),(-52,74),(-32,78)],'ffe2bc',6)
        box(c,-75,-100-105*opened,150,36,'ffb72a',8,5)
        for i in range(-61,62,15):line(c,[(i,-92-105*opened),(i,-74-105*opened)],'bf672b',4)
    c.restore()

def jam(c,x,y,u,k=1,lunch=False):
    at(c,x,y+4*k*sin(27*u),k)
    c.rotate(.05*sin(u*23))
    jar(c,0,0,1,lunch)
    sleeve(c,-111 if lunch else -88,58,-.28,52)
    sleeve(c,101 if lunch else 66,-77,pi+.15,52)
    c.restore()

def wheel(c,x,y,r,roll=0):
    at(c,x,y,r/80,1,roll)
    for R,col in [(80,'302b39'),(59,'4d4250'),(48,'cbc4b9'),(23,'817784')]:oval(c,0,0,R,R,col,4)
    for i in range(6):
        c.rotate(pi/3);oval(c,35,0,5,5,ink,0)
    c.restore()

def pickup(c,x,y,k=1,d=1):
    """Centre chassis underside, tyres extend 107 lower."""
    at(c,x,y,k,d)
    box(c,-625,-219,1250,205,'b53832',33,7)
    box(c,-587,-48,1158,48,ink,12,5)
    poly(c,[(-89,-201),(-56,-394),(235,-394),(363,-212)],'e05139',6)
    poly(c,[(-58,-230),(-36,-372),(219,-372),(325,-230)],'416674',5)
    for X in (19,45,178):line(c,[(X,-241),(X+71,-358)],'88bcc1',13)
    line(c,[(93,-380),(93,-212)],'cb453a',19)
    box(c,-619,-211,1234,89,'e75a40',15,4)
    box(c,-82,-215,422,159,'d84936',11,4)
    box(c,-58,-193,67,14,'ffdbac',5)
    box(c,-631,-224,531,21,ink,8)
    box(c,557,-197,72,58,'fff1b7',12,4)
    box(c,-629,-198,34,59,'ffac31',8,4)
    for j in (-1,1):
        box(c,575*j-66,-99,132,57,'b8b1a7',12,5)
        wheel(c,431*j,1,106)
    c.restore()

def cap(c,x,y,k=1,angle=0):
    at(c,x,y,k,1,angle)
    box(c,-99,-32,198,64,'fffbea',18,4)
    box(c,-98,10,196,13,'e45042',4,3)
    c.restore()

def van(c,x,y,k=1,d=1,roll=0,sink=0,wet=0,driver=False,t=0):
    at(c,x,y,k,d)
    if sink:
        c.rectangle(-1050,-990,2100,990);c.clip()
    c.translate(0,sink*890);c.rotate(.39*sink)
    box(c,-581,-509,845,443,'fff0c9',40,6)
    poly(c,[(220,-75),(220,-464),(425,-464),(547,-286),(574,-75)],'ed817c',6)
    poly(c,[(277,-300),(277,-439),(407,-439),(504,-300)],'436474',5)
    if driver:
        from ts_people import person
        c.save();c.move_to(279,-302);c.line_to(279,-437);c.line_to(405,-437);c.line_to(501,-302)
        c.close_path();c.clip()
        person(c,'BELL',343,-96,t,1,.8,emo='shock' if sink else 'smile',no_shadow=True)
        c.restore()
    for i in (403,424):line(c,[(i,-317),(i+28,-361)],'8fbfbd',11)
    box(c,292,-276,52,13,ink,6)
    box(c,-590,-176,1177,96,'d64757',18,6)
    box(c,525,-217,50,51,'fff6bc',8)
    box(c,-511,-427,478,218,'574555',11,6)
    for i in range(10):
        box(c,-535+i*52,-451,52,93,paper if i%2 else 'ef6370',16,3)
    box(c,-537,-224,526,22,'94ccc0',7,4)
    at(c,-255,-288,1,d);label(c,'ICE CREAM',0,0,66,paper);c.restore()
    poly(c,[(48,-375),(192,-375),(119,-204)],'efad53',5)
    for X,Y,col in [(79,-378,'ef8d90'),(151,-378,'85cdb0'),(114,-423,'ffedbb')]:oval(c,X,Y,45,46,col,4)
    for j in (-1,1):wheel(c,j*373,-88,88,roll)
    if wet:
        rng=Random(8)
        for i in range(55):
            X=rng.uniform(-537,450);Y=rng.uniform(-388,-90)
            line(c,[(X,Y),(X,Y+rng.uniform(8,51))],'c4faff',6,.75*wet)
    c.restore()
    if 0<sink<1:
        at(c,x,y,k,d)
        for i in range(16):
            oval(c,-590+i*75,0,61,8+5*sin(i+sink*30),'daf8ec',0,sin(pi*sink))
        c.restore()

def fridge(c,x,y,k=1,d=1):
    """Grip on the torn-off door."""
    at(c,x,y,k,d)
    box(c,-24,-224,198,452,'88b7ae',18,5)
    box(c,-21,-222,177,437,'d5f2df',16,4)
    line(c,[(-20,-94),(156,-94)],ink,5)
    for Y in (-180,157):box(c,158,Y,24,28,'aaa6a8',4)
    box(c,-8,-72,17,140,'7f9394',8,4)
    line(c,[(-3,-63),(-3,59)],paper,4)
    at(c,81,-149,.54,d,-.1)
    box(c,-81,-65,162,130,paper,3,4)
    label(c,'MILK',0,9,46,ink)
    oval(c,0,-63,17,17,'ed533a',4)
    c.restore();c.restore()

def bear(c,x,y,k=1,d=1):
    """Plush, base anchor."""
    at(c,x,y,k,d)
    fur='4e9fdc';pad='afe1f2'
    for j in (-1,1):
        oval(c,103*j,-327,51,55,fur,6)
        oval(c,103*j,-327,31,32,pad,4)
        oval(c,142*j,-143,73,62,fur,5)
    oval(c,0,-123,134,112,fur,6)
    oval(c,0,-105,85,83,pad,3)
    for j in (-1,1):
        oval(c,127*j,-61,74,61,fur,6)
        oval(c,136*j,-56,41,37,pad,4)
    oval(c,0,-257,145,109,fur,5)
    oval(c,0,-225,61,40,pad,3)
    for j in (-1,1):
        oval(c,54*j,-275,13,18,ink,2)
        oval(c,54*j-4,-282,4,5,paper,0)
        line(c,[(0,-229),(j*13,-214),(j*26,-222)],ink,4)
        poly(c,[(0,-162),(j*53,-187),(j*49,-133)],'ee5962',5)
    oval(c,0,-243,23,14,ink,3)
    oval(c,0,-161,17,16,'ffbe3e',4)
    c.restore()

def cat(c,x,y,k=1,d=1,t=0):
    c.save();c.translate(x,y);c.scale(1.23,1)
    OB.cat(c,0,0,K.PPM*k,d=d,col='ef913d',look=.3*sin(3*t))
    c.restore()

def ball(c,x,y,k=1):
    at(c,x,y,k)
    oval(c,0,-28,28,28,'ffbd3b',3)
    line(c,[(-26,-28),(26,-28)],'bd5028',4)
    line(c,[(-12,-52),(-5,-28),(-12,-4)],'bd5028',4)
    oval(c,10,-42,7,5,paper,0)
    c.restore()

def review():
    from ts_people import sheet
    def paint(c,item,w,h):
        n,u=item
        rect(c,0,0,w,h,'734952' if n!='count' else '925742')
        X=w/2;Y=h/2
        if n=='dry':clap(c,X,Y,u,.54,False)
        if n=='clap':clap(c,X,Y,u,.54)
        if n=='count':count(c,X,Y,round(10*(1-u)),1,-.09)
        if n=='jam':jam(c,X,Y,u,.82)
        if n=='lunch':jam(c,X,Y,u,.82,True)
        if n=='pockets':pockets(c,X,Y+26,u,.61)
        if n=='watch':watch(c,X,Y,'23:59' if u>.5 else '10.00',1,u>.5)
        if n=='ticket':ticket(c,X,Y,.97,u<.5)
        if n=='bolt':bolt(c,X,Y,1.6,.34)
        if n=='spanner':spanner(c,X,Y,.68,1.14)
        if n=='van':van(c,X,Y+58,.294,1 if u<.5 else -1,6*u,u if u<1 else 0,u==1,driver=u<1)
    sheet([(name,u) for name in ('clap','pockets','count','jam','lunch','van') for u in (0,.37,.58,1)]+
          [('watch',0),('watch',1),('ticket',0),('ticket',1),('bolt',0),('spanner',0),('dry',.37),('dry',.58)],'inserts',paint,4,395,228)
