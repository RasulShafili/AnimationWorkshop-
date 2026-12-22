"""The lie and Omar's departure."""
from is_kit_c2 import *
from math import atan2,hypot
import is_nature as N
from shots_c03 import movie
import is_sets_city as City

NO_NEAR={'c05_shell','c05_deck','c05_storm'}

R='radio:dusk+nocone'
D='bencity:dusk'
A='bencity+fun'
rows=[
('n1',R,[('radio',1200,665,.86),('engine',1250,850,2),('coil',1650,855,4)],['radio','coconut']),
('n2',R,[('answer',840,219,2.65),('storm',1200,680,.89,'ferry:storm'),('bad',1330,800,2.5)],['storm','no']),
('n3',D,[('look',1170,840,2,R),('dance',1200,680,.89),('joy',1500,850,1.55)],['kids','they']),
('n4',R,[('lie',1150,800,2.7),('lift',1250,830,1.6)],['into']),
('b1',R,[('announce',1230,810,2)],[]),
('n5',D,[('cheer',1210,745,1.1),('blink',1000,837,3.8)],["it's"]),
('o1',D,[('truth',1240,830,2.25)],[]),
('b2',D,[('deny',1040,820,2.65)],[]),
('o2',D,[('mean',1240,820,2.3)],[]),
('n6',D,[('idea',1330,870,2),('sand',1240,1120,2.65),('plan',1250,930,1.4)],['everyone','slow']),
('b3',D,[('dumb',1020,825,2.3)],[]),
('n7',D,[('public',1200,710,.96),('laugh',1700,840,1.65),('hurt',1240,835,2.4)],['thirty','omar']),
('n8','jungle_path:night',[('away',1200,780,1.17),('tools',1170,890,1.4,'kai:night+dry')],['he']),
('n9',A,[('fun',1200,670,.85),('ride',730,430,1.34),('shell',2040,925,2.05),('deck',1000,355,2.28,'volcano')],['bamboo','hot','viewing']),
('n10',A,[('shout',1200,675,.84),('fast',665,475,1.42),('empty',1210,620,1.2,'beach:dusk')],['screaming','ten'])]
AIR={'c05_'+n for n in ['ride','fun','shout','fast','shell']}
def draw(k,n):
    c,p,t=k.c,k.p,k.t
    if n=='storm':
        N.asky(c,'storm',570,21,clouds=[(x,470,760,430) for x in range(-200,2800,500)],raysn=0)
        N.sea(c,570,1380,'storm',glint=.5)
        for i in range(7):
            F.waves(c,t+i,630+i*i*17,4+i*1.8,1)
        F.rain(c,t); F.lightning(c,k.u-.5); F.spray(c,800,850,t,170)
    elif k.shot.stage==R:
        F.aerial(c,731,78,t,240)
        if n in ('radio','engine','bad','look','lie'):
            engine(k,n)
            F.cone(c,1782,893,t,sound=False)
            F.ripple(c,1653,820,t,87,-1.4)
        elif n in ('lift','announce'):
            engine(k,n)
            person(k,'BEN',1150,m='cone',e='focused')
            if n=='announce':speech_anchor(k,'BEN')
        else:
            person(k,'BEN',1190,m='think',e='sad' if n in ('lie','bad','look') else 'focused')
            F.cone(c,1782,893,t,sound=False)
            F.ripple(c,1653,820,t,87,-1.4)
    elif n in ('dance','joy'):
        movie(k)
        classmates(k,False)
    elif n=='away':
        r=travel(k,'OMAR',790,1)
        x,y=r['x']-.19*r['h'],1150-.61*r['h']
        box(c,x-55,y,95,125,'864829',21);box(c,x-53,y+55,54,54,'d89848')
    elif n=='tools':
        boat_work(k)
    elif n=='empty':beach_surf(k)
    elif n=='shell':
        mv(k,'wave','ROSIE',2120,1150,1,1.06,props=False,over={'emo':'happy'})
        
        oval(c,2120,1040,235,54,'80d7d5')
        for i in range(13):oval(c,1930+i*30,1030+18*sin(t*4+i),12,9,'dafbfb',0)
        poly(c,[(1885,1040),(2355,1040),(2270,1160),(1980,1160)],'f9b5a4')
        for i in range(7):line(c,[(1900+i*73,1050),(2090+i*10,1150)],'d9797e',6)
    elif n=='deck':
        lookout(k)
    elif k.shot.stage==A:
        x,y=ride(k)
        if n in ('fun','shout'):school(k)
        else:K.speed(k,x,y,.35)
    else:
        movie(k,projector=False)
        if n in ('public','laugh','hurt'):
            classmates(k,True)
        elif n=='cheer':
            K.crowd(k,[470,700,1640,1870,2100],1140,sc_at(D,1140),mood='cheer')
        if n in ('sand','plan'):
            r=person(k,'OMAR',1360,-1,'idle','focused',reach={'l':(-.23,-.36)})
            path=[(1110,1190),(1280,1190),(1240,1240),(1120,1240),(1110,1190),(1170,1190),(1170,1115),(1240,1180),(1170,1180)]
            path=[(x+62,y+14) for x,y in path]
            q=7.99*p if n=='sand' else 7.99
            i=int(q);tip=lerp(path[i],path[i+1],q-i)
            line(c,path[:i+1]+[tip],'a35e34',8)
            line(c,[r['hands']['l'],tip],'764028',10)
        else:
            person(k,'OMAR',1350,-1,'talk' if n in ('truth','mean') else 'think' if n=='idea' else 'idle','sad' if n in ('hurt','laugh','public','dumb') else 'focused')
        person(k,'BEN',1030,1,'talk' if n in ('deny','dumb') else 'idle','smile' if n in ('blink','cheer') else 'focused',**({'blink':max(0,sin(14*k.u))**8} if n=='blink' else {}))
        if n in ('truth','mean'):speech_anchor(k,'OMAR')
CUTS,ACT=register('c05',rows,draw)

def ride(k):
    # The foreground trestle and wheel contacts use the very same smoothed vertices.
    c=k.c
    # Start with the plain square so no second trestle shows through.
    K.cover_with_set(c,'bencity',0,0,1440,1350)
    rail=City.coaster(c,City.p(760),None,sparse=True)
    distances=[0.]
    for (x,y),(xx,yy) in zip(rail,rail[1:]):
        distances.append(distances[-1]+hypot(xx-x,yy-y))
    def sample(s):
        i=next(j for j,v in enumerate(distances) if v>s)
        return lerp(rail[i-1],rail[i],(s-distances[i-1])/(distances[i]-distances[i-1]))
    s=distances[10]+k.p*(distances[62]-distances[10])
    a,b=sample(s-38),sample(s+38)
    x,y=lerp(a,b,.5)
    w=hypot(b[0]-a[0],b[1]-a[1])/2
    c.save()
    c.translate(x,y);c.rotate(atan2(b[1]-a[1],b[0]-a[0]));c.translate(-x,-y)
    mv(k,'wave','TANK',x,y-22,1,.32,props=False,over={'emo':'happy'})
    box(c,x-60,y-76,120,52,'db4133',12)
    box(c,x-63,y-79,126,10,'ffbf51',4,2)
    line(c,[(x-45,y-44),(x+45,y-44)],'ff9160',4)
    for dx in (-w,w):
        oval(c,x+dx,y-21,12,12,'41344b',2)
        oval(c,x+dx,y-21,5,5,'d4deea',1)
    c.restore()
    # Mask the track with the actual foreground objects.
    sx,sg=City.BC_SIGN
    ss=City.p(sg)
    c.save()
    c.move_to(sx-ss,sg-1.9*ss)
    for dx,dy in [(1,-1.95),(.95,-1.25),(-1,-1.2)]:
        c.line_to(sx+dx*ss,sg+dy*ss)
    c.close_path()
    c.clip()
    K.paint_layer(c,'bencity','mid')
    c.restore()
    City.ice_machine(c,*City.BC_ICE,City.p(City.BC_ICE[1]))
    return x,y

def lookout(k):
    c=k.c
    N.asky(c,'day',340,111,sun=(796,195,45),clouds=[(610,260,380,92),(1330,200,340,90)])
    N.sea(c,340,940,'day',seed=31,sun_x=796)
    N.volcano(c,1250,900,1500,730,'day',6)
    oval(c,1250,180,178,24,'68504a',2)
    oval(c,1250,181,144,14,'3c3037',1)
    F.smoke(c,1250,184,k.t,42,260,True)
    for x in (805,905,1005):
        line(c,[(x,368),(x+150,495),(x+125,368)],'543728',13)
        line(c,[(x,368),(x+150,495)],'c48b49',8)
        oval(c,x+150,495,10,8,'4c4140',1)
    box(c,780,365,365,23,'a46b39',4,2)
    box(c,774,360,378,10,'efbe6f',3,2)
    for j,x in enumerate((829,914,1000,1092)):
        K.extra(k,j+2,x,360,K.kid_pose(k,j,1,'cheer'),.245)
    for x in (790,873,957,1041,1135):
        box(c,x,317,7,53,'a5743d',3,1)
    box(c,780,313,373,9,'f1c574',4,1.5)

def boat_work(k):
    c=k.c
    for x in (1110,1250):
        for d in (-1,1):
            line(c,[(x,1044),(x+d*44,1210)],'8e512c',22)
    poly(c,[(1060,1013),(1090,1029),(1280,1029),(1345,1000),(1310,1065),(1060,1065)],'cf8944')
    line(c,[(1070,1029),(1090,1041),(1280,1041),(1325,1020)],'ffcc7a',5)
    for w,x,d in [('OMAR',940,1),('KAI',1460,-1)]:
        lift=(.5+.5*d*cos(2*pi*k.u*1.07))**1.6
        arm,back=M.lead(d)
        h=K.hp(w,k.shot.stage,1210)
        r=person(k,w,x,d,'sad_sit','focused',1210,reach={arm:(d*124/h,(-164-16*lift)/h),back:(-d*.09,-.22)},look=(d*.62,.75))
        hx,hy=r['hands'][arm]
        tx,ty=1185-d*48,1004
        angle=atan2(ty-hy,d*(tx-hx))-.59*lift
        length=hypot(tx-hx,ty-hy)
        c.save();c.translate(hx,hy);c.scale(d,1);c.rotate(angle)
        line(c,[(-16,0),(length,0)],'d28a44',14)
        box(c,length-14,-26,28,52,'95a1aa',5,2)
        line(c,[(length-9,-18),(length-9,18)],'e2edf4',3)
        c.restore()
        rehand(k,w,r)

def speech_anchor(k,who):
    # Filmkit places the tail at .84 radii. Give it clearance outside the cheek.
    r=k.rigs[who]
    x,y,rad=r['head']
    dy,size=(.40,1.23) if who=='OMAR' else (.28,1.46)
    k.rigs[who]=dict(r,head=(x,y+dy*rad,size*rad))

def engine(k,n):
    c,t=k.c,k.t
    # Shaft runs through the engine block. A keyed hub replaces the painted L.
    box(c,1190,913,120,119,'56626b',13)
    oval(c,1250,977,49,49,'808d92',3)
    oval(c,1250,977,24,24,'374558',3)
    angle=-1.22+.63*sin(5*t) if n in ('radio','engine') else -1.22
    end=(1250+72*cos(angle),977+72*sin(angle))
    line(c,[(1250,977),end],'75271b',18)
    line(c,[(1250,977),end],'ef5734',12)
    oval(c,1250,977,9,9,'c2cdd2',2)
    line(c,[end,(end[0]+27,end[1])],'862b20',14)
    if n in ('announce','lift'):return
    if n in ('radio','engine'):
        x=1395
        h=K.hp('BEN',R,1150)
        r=person(k,'BEN',x,-1,e='focused',motion_yaw=-.14,reach={'l':((end[0]+15-x)/h,(end[1]-1150)/h),
                 'r':(.18+.04*cos(5*t),-.55+.045*sin(5*t))},look=(-.7,.7))
        hx,hy=r['hands']['r']
        line(c,[(1495,954),(1512,hy+33),(hx,hy),(1580,hy-18),(1620,837)],'6a3421',8)
        line(c,[(1495,954),(1512,hy+33),(hx,hy),(1580,hy-18),(1620,837)],'f69c50',4)
        rehand(k,'BEN',r)
    elif n=='look':
        person(k,'BEN',1140,-1,'idle','sad',look=(-.9,.65),lean=-.09)
    elif n=='lie':
        person(k,'BEN',1130,1,'think','sad',look=(.7,.26))
    else:
        person(k,'BEN',1140,1,'idle','sad',look=(.8,-.35),reach={'l':(-.13,-.35),'r':(.05,-.56)})

def classmates(k,laugh):
    # Stagger faces between the shoulders of the row ahead. Keep the projector aisle open.
    rows=[
        (904,[228,373,518,663,808,953,1098,1510,1655,1800,1945,2090,2235]),
        (1058,[165,350,535,720,905,1090,1510,1690,1870,2050,2230]),
        (1222,[220,456,690,1545,1781,2017,2253])]
    if laugh:
        rows=[(904,[175,310,445,580,715,850,1110,1510,1645,1780,1915,2050,2185]),
              (1050,[236,412,588,764,1540,1716,1892,2068,2244]),
              (1205,[115,325,535,745,1580,1810,2040,2270])]
    j=0
    for floor,xs in rows:
        for x in xs:
            d=1 if x<1350 else -1
            a,b=M.lead(d)
            phase=k.t*(9+j%3)+j*2.28
            u,v=sin(phase),cos(phase)
            pose=M.idle(k.t,d,'BEN','happy')
            pose.update(mouth=.55+.31*u,look=(d*.85,.07),motion_yaw=d*(.64 if laugh else .13))
            if laugh:
                pose.update(lean=d*(.095+.055*v),shrug=.018*u,
                    reach={a:(d*.29,-.58-.04*v) if j%3==0 else (d*.16,-.55+.04*v),
                           b:(d*.065,-.47+.025*u) if j%3!=1 else (-d*.16,-.34)})
            else:
                pose.update(lean=.13*u,root_y=.025*(1+v),
                    reach={a:(d*(.22+.06*v),-.68-.18*u),
                           b:(-d*(.19+.07*u),-.56+.19*v)},
                    ankles={'l':(-.11-.055*max(0,u),-.04-.065*max(0,u)),
                            'r':(.11+.055*max(0,-u),-.04-.065*max(0,-u))})
            K.extra(k,j+floor//40+(4 if floor==1222 else 0),x,floor,pose,sc_at(D,floor)*.88)
            j+=1
