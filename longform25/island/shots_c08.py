"""Home. The second trip and the sixteenth boat."""
from is_kit_c2 import *
import shots_c02 as trip
from shots_c07 import crew,raft_crew
from shots_c06 import low_seat
from dataclasses import replace

def angle(action):
    return next(b[1] for _,beats,*_ in trip.CUTS for b in beats if b[3]==action)
R='rescue_ship'
T='tv_studio+withlow'
C='classroom'
G='roof_garden+withinset'
L='school_hall+withinset'
D='ferry+mirror'
A='ferry_rail+mirror'
rows=[
('n1',R,[('ship',1200,675,.83),('wave',1200,690,.88),('chair',1340,765,2.77)],['finds','one chair']),
('n2',T,[('tv',1200,675,.92),('banner',1200,590,1.32),('credit',1150,846,2.08),('eat',1150,863,2.42)],['genius','you say','eleven']),
('n2b',C,[('rule',1200,675,.86),('chalk',1050,577,1.32),('team',1050,630,1.12),('grin',1050,720,1.14)],['you are',"you're",'liked']),
('n3',G,[('garden',1200,650,1.12),('red',1230,804,1.91)],['the tomatoes']),
('n4',L,[('map',1200,630,1.19),('route',1200,600,2.91,'school_hall'),('mia',1200,735,1.58),('smile',1445,792,2.44)],['the way','she is','slightly']),
('n5',D,[('ferry',*angle('c02_deck_selfie')),('closed',640,820,2.55)],['engine']),
('o1',A,[('bro',*angle('c02_omar_dolphins'))],[]),
('n6',A,[('watch',1320,720,1.18)],[]),
('n7',G,[('sixteen',1200,820,1.23),('gift',1180,850,2.39),('crooked',1155,853,2.10),('keep',1220,836,2)],['you give',"it's",'she keeps']),
('n8',G,[('listen',1210,814,1.82),('end',1200,675,.86)],['if it'])]
AIR={'c08_chair'}
def ship(k,n):
    c,t=k.c,k.t
    if n=='ship':
        K.paint_layer(c,R,"far"); F.rescue_ship(c,1170+250*k.p,740,t,55)
    F.raft(c,1820,1210,t,127,crew=raft_crew(k))
    F.boat(c,718,1150,t,135,fold=1,rail_first=True,crew=crew(k,'ladder' if n=='chair' else 'escape'))
    if n=='chair':
        dy=(1070-180)/18; h=dy/M.LADDER_STEP
        p=M.climb(k.u,1,'KAI',rate=1.65,chair=True)
        p["no_shadow"]=True
        r=act(k,'KAI',1330-M.LADDER_X*h,200+dy*17-p['_climb']*h,p,h/H('KAI'))
        M.chair_on_back(c,r,'KAI',1)
def tv(k):
    c=k.c
    F.tv_banner(c,inset=True)
    low_seat(k,'BEN',T,'sofa_l',1,1.12,'smile',{'mouth':.28+.25*sin(k.t*18)})
    a=.5+.5*sin(k.t*3)
    r=low_seat(k,'OMAR',T,'sofa_r',-1,1.12,'happy',{'reach':{'l':(-.18+.074*a,-.415-.16*a),'r':(.13,-.21)}})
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
    table(c,1150);cake(c,946,940,16)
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
        # Clip the actual glyph run at the chalk tip. Reset on the cut between lines.
        second=n!='rule'
        u=clamp((k.lu-70/30)/(103/30)) if second else clamp(k.u/(68/30))
        for j,words in enumerate(('BEN IS NOT IN CHARGE.','BEN IS ON THE TEAM.')):
            if j and not second:break
            y=474+j*155
            col=('fffcea','f9dc75')[j]
            width=K.text(c,words,746,y,59,col,'l',a=0)
            dist=width*(1 if second and not j else u)
            tip=746+dist
            c.save();c.rectangle(728,y-50,dist+18,100);c.clip()
            K.text(c,words,746,y,59,col,'l')
            c.restore()
        h=482
        floor=1020 if second else 966
        # Side-step facing the class. Each planted shoe stays fixed for half a stride.
        travel=dist/h
        stride=width/h/round(width/h/.245)
        phase=travel/stride
        step=int(phase)
        phase-=step
        ankles={}
        for foot,side,q in [('r',1,2*phase),('l',-1,2*phase-1)]:
            q=clamp(q)
            ankles[foot]=(side*.076+stride*(step+ease(q))-travel,-M.SOLE-.047*sin(pi*q))
        pose=M.idle(t,-1,'PARK')
        pose.update(travel=travel,stance=['l' if phase<.5 else 'r'],ankles=ankles,
                    motion_yaw=-.06,face_yaw=-.66,look=(-.7,-.4),
                    reach={'l':(-.335,(y+15-floor+6*sin(t*26))/h),'r':(.14,-.36)})
        r=act(k,'PARK',tip+183,floor,pose,h/H('PARK',1))
        line(c,[r['hands']['l'],(tip,y+5*sin(26*t))],col,9)
        M._hand(c,'PARK',r,'l')
        K.sit_plate(k,'BEN',C,'desk1080_0r',scale=1.03,emo='happy',over={'look':(.55,-.58)})
    elif n in ('garden','red'):
        r,(x,y)=grasp(k,'KAI',1480,-1,emo='happy',height=.60)
        box(c,x-69,y-14,138,100,'578994',19)
        line(c,[(x-40,y+56),(x-160,y+18)],'537985',24)
        rehand(k,'KAI',r)
        land=1040-F.Home.P(1040)*.48
        path=[(x-160-96*a,y+18+(land-y-18)*a*a) for a in (j/32 for j in range(33))]
        line(c,path,'7bd3f2',8)
        for j in range(18):
            a=(j/18+t*1.7)%1
            oval(c,x-160-96*a,y+18+(land-y-18)*a*a,3,4,'c9f5ff',0)
        for j in range(6):
            a=(j/6+3*t)%1
            oval(c,x-256+(j-2.5)*10*a,land-47*a*(1-a),3,3,'95e6fa',0)
    elif k.shot.stage==L or n=='route':
        if n not in ('map','route'):
            person(k,'BEN',878,1,'idle','smile')
            person(k,'MIA',1524,-1,'idle','smile' if n=='smile' and p>.36 else 'neutral')
    elif k.shot.stage in (A,D):ferry(k,n)
    else:birthday(k,n)
CUTS,ACT=register('c08',rows,draw)

def move(cam,shot,u):
    if shot.action=='c08_chalk':return dict(cam,cx=1040+12*u)
    mirror={'c08_ferry':'c02_deck_selfie','c08_bro':'c02_omar_dolphins'}
    if shot.action in mirror:
        return trip.move(cam,replace(shot,action=mirror[shot.action]),u)
    return cam
