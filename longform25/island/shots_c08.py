"""Home. The second trip and the sixteenth boat."""
from is_kit_c2 import *
from is_kit_c1 import open_sea
import shots_c02 as trip
from dataclasses import replace

def angle(action):
    return next(b[1] for _,beats,*_ in trip.CUTS for b in beats if b[3]==action)
R='rescue_ship'
T='tv_studio'
C='classroom'
G='roof_garden'
L='school_hall'
D='ferry+mirror'
A='ferry_rail+mirror'
rows=[
('n1',R,[('ship',1200,675,.83),('wave',1200,690,.88),('chair',1240,753,2.25)],['finds','one chair']),
('n2',T,[('tv',1200,675,.92),('banner',1200,590,1.32),('credit',1150,770,2.12),('eat',1180,808,2.6)],['genius','you say','eleven']),
('n2b',C,[('rule',1200,675,.86),('chalk',1180,526,1.36),('team',1150,630,1.18),('grin',1370,812,1.87)],['you are',"you're",'liked']),
('n3',G,[('garden',1200,650,1.12),('red',1230,804,1.91)],['the tomatoes']),
('n4',L,[('map',1200,630,1.19),('route',1200,600,2.91),('mia',1200,735,1.58),('smile',1510,798,2.85)],['the way','she is','slightly']),
('n5',D,[('ferry',*angle('c02_deck_selfie')),('closed',640,820,2.55)],['engine']),
('o1',A,[('bro',*angle('c02_omar_dolphins'))],[]),
('n6',A,[('watch',1320,720,1.18)],[]),
('n7',G,[('sixteen',1200,820,1.23),('gift',1180,850,2.39),('crooked',1200,853,2.55),('keep',1220,836,2)],['you give',"it's",'she keeps']),
('n8',G,[('listen',1210,814,1.82),('end',1200,675,.86)],['if it'])]
AIR={'c08_chair'}
def ship(k,n):
    c,t=k.c,k.t
    if n=='ship':
        open_sea(k,560); F.rescue_ship(c,1170+250*k.p,740,t,55)
    F.raft(c,1820,1210,t,108,crew=lambda c,y,s: [mv(k,'wave',w,x*s,y,1,s/PPM) for w,x in [('BEN',-1.7),('TANK',-.8),('ROSIE',1.3)]])
    F.boat(c,675,1150,t,122,fold=1,crew=lambda c,y,s:mv(k,'wave','OMAR',-1.8*s,y,1,s/PPM))
    if n=='chair':
        dy=(1070-180)/18; h=dy/M.LADDER_STEP
        p=M.climb(k.u,1,'KAI',rate=1.65,chair=True)
        r=act(k,'KAI',1330-M.LADDER_X*h,200+dy*17-p['_climb']*h,p,h/H('KAI'))
        M.chair_on_back(c,r,'KAI',1)
def tv(k):
    c=k.c
    F.tv_banner(c)
    K.sit_plate(k,'BEN',T,'sofa_l',1,emo='smile',over={'mouth':.28+.25*sin(k.t*18)})
    a=.5+.5*sin(k.t*3)
    r=K.sit_plate(k,'OMAR',T,'sofa_r',-1,emo='happy',over={'reach':{'l':(-.17,-.45-.19*a)}})
    x,y=r['hands']['l']
    oval(c,x,y-7,18,18,'d88f43')
    for dx,dy in [(-8,-6),(6,-13),(0,1)]:oval(c,x+dx,y+dy,3,3,'6f351f',0)
    M._hand(c,'OMAR',r,'l')
def ferry(k,n):
    c,t=k.c,k.t
    if n in ('ferry','closed'):
        if n=='ferry':trip.deck_kids(k,[(900,[1220,1410]),(1000,[300,1900]),(1120,[1340,2120])],stage=D)
        K.sit_plate(k,'BEN',D,'bench_a2',emo='happy')
        box(c,453,786,136,145,'93432b',24)
        box(c,464,767,115,142,'193c60')
        K.text(c,'ENGINE',522,792,21)
        K.text(c,'MANUAL',522,817,19)
        box(c,450,839,142,94,'d66f37',19)
        line(c,[(458,858),(583,858)],'72311e',6)
        if n=='ferry':mv(k,'wave','OMAR',1030,1150,-1,sc_at(D,1150),props=False,over=dict(emo='happy'))
    else:
        K.paint_layer(c,A,'far')
        F.dolphins(c,1500,700,t,174)
        K.paint_layer(c,A,'mid')
        mv(k,'point','OMAR',1250,1110,1,sc_at(A,1110),high=True,emo='happy')
        act(k,'BEN',950,1110,M.idle(t,1,'BEN',emo='happy'),sc_at(A,1110),view='back' if n=='watch' else 'front')
def birthday(k,n):
    c=k.c
    u=ease(seg(k.lp,.32,.73)) if n not in ('listen','end') else 1
    rigs=[]
    for w,x,d,a in [('BEN',1040,1,1-u),('ROSIE',1340,-1,u)]:
        r=person(k,w,x,d,'idle','smile',reach={lab:(d*dist,-(.57+.06*a)*(1.12 if d<0 else 1)) for lab,dist in zip(M.lead(d),(.32,.17))})
        rigs.append((w,r))
    table(c);cake(c,962,940,16)
    x,y=lerp(*(lerp(*r['hands'].values(),.5) for w,r in rigs),u)
    F.paper_boat(c,x,y+20,width=131,crooked=.98)
    for w,r in rigs:
        for lab,(hx,hy) in r['hands'].items():
            if hy<941:M._hand(c,w,r,lab)
def draw(k,n):
    c,t,p=k.c,k.t,k.p
    if k.shot.stage==R:ship(k,n)
    elif k.shot.stage==T:tv(k)
    elif k.shot.stage==C:
        words='BEN IS NOT IN CHARGE.'
        K.text(c,words[:int(len(words)*clamp(k.lp*2.25))],746,454,65,'fffcea','l')
        K.text(c,'BEN IS ON THE TEAM.'[:int(19*seg(k.lp,.42,.7))],746,589,65,'f9dc75','l')
        person(k,'PARK',624,1,'point','smile',1000,reach={'r':(.29,-.65+.04*sin(15*t)),'l':(-.12,-.36)})
        person(k,'BEN',1430,-1,'idle','happy',1130)
    elif n in ('garden','red'):
        r,(x,y)=grasp(k,'KAI',1480,-1,emo='happy',height=.60)
        box(c,x-69,y-14,138,100,'578994',19)
        line(c,[(x-40,y+56),(x-160,y+18)],'537985',24)
        rehand(k,'KAI',r)
        for j in range(20):
            a=(j/20+t*1.7)%1
            oval(c,x-160-90*a,y+18+62*a*a,4,7,'b0edfc',0)
    elif k.shot.stage==L:
        if n not in ('map','route'):
            person(k,'BEN',878,1,'idle','smile')
            person(k,'MIA',1524,-1,'idle','smile' if n=='smile' and p>.36 else 'neutral')
    elif k.shot.stage in (A,D):ferry(k,n)
    else:birthday(k,n)
CUTS,ACT=register('c08',rows,draw)

def move(cam,shot,u):
    mirror={'c08_ferry':'c02_deck_selfie','c08_bro':'c02_omar_dolphins'}
    if shot.action in mirror:
        return trip.move(cam,replace(shot,action=mirror[shot.action]),u)
    return cam
