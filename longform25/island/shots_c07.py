"""One seat short. The breach, the fold and the crossing."""
from is_kit_c2 import *
C='climax:red+noraft'
S='sea_escape:red'
V='kai:red+dryflood'
rows=[
('n1',C,[('return',1200,675,.83),('mountain',930,320,1.75),('clock',520,820,2)],['one volcano','ninety']),
('n2',C,[('thirty',1150,650,1.02),('count',1140,650,1.05)],['with']),
('n3',C,[('math',1110,645,1.07),('short',858,682,1.59)],['somebody']),
('t1',C,[('who',1130,645,1.01)],[]),
('b1',C,[('stay',900,692,1.19)],[]),
('n4',C,[('still',1110,705,1.04),('step',1110,735,1.04)],['then']),
('r1',C,[('too',1100,795,1.03)],[]),
('n5','dam:red',[('lava',1100,620,1.45),('burst',1200,680,.97,'dam:red+broken'),('valley',1200,675,.84,V)],['it breaks','whole']),
('n6',V,[('flood',1200,680,.88),('ugly',1200,670,.83,S),('steer',772,905,1.98,S),('bail',1400,820,1.99,S)],['big','omar','kai']),
('o1',S,[('getin',635,885,1.64)],[]),
('n7',S,[('dip',1120,850,1.04),('solve',1100,785,.95),('model',1100,795,1.31)],['you see','fix']),
('n8',S,[('fold',1100,795,1.25),('lift',1100,795,1.45),('hold',1100,795,1.39)],['paper','rosie']),
('n8b',S,[('zip',1200,675,.84),('zip2',1120,690,1.10)],['into']),
('t2',S,[('again',1365,790,1.24)],[]),
('n9',S,[('leave',1200,675,.82),('predict',1200,675,.86),('hit',1330,690,.94)],['every','exactly']),
('n10',S,[('rock',1200,680,.89),('rise',1200,640,1.05,S),('island',1200,675,.85,S)],['surtsey','grew'])]
AIR={'c07_'+a for a in 'step stay zip zip2 flood dip leave predict hit'.split()}

# The same 16 + 16 board both vessels at escape and rescue.
BOAT=('OMAR','KAI','TANK','MIA',*range(12))
RAFT=('BEN','ROSIE','PARK',*range(12),3)

def tiers(c,x,y,width,s):
    for i in range(2):
        z=y-(.78-.43*i)*s
        box(c,x,z,width,(.43 if not i else .35)*s,'ac7347',2)
        line(c,[(x,z),(x+width,z)],'ddad68',.06*s)
        for j in range(1,7):
            dx=x+j*width/7
            line(c,[(dx,z+.06*s),(dx,z+.29*s)],'885936',.024*s)

def passengers(k,ids,y,s,width):
    count=(len(ids)+1)//2
    for i,j in enumerate(ids):
        row,col=divmod(i,count)
        dx=(col-(count-1)/2+(.18 if row else -.18))*width/count
        K.extra(k,j,dx*s,y-(.78-.43*row)*s,K.kid_pose(k,j,1),s/PPM*.94)

def wave(k,w,x,y,s,d=1):
    return mv(k,'wave',w,x,y,d,s/PPM,props=False,over={'emo':'happy','book':False})

def raft_crew(k):
    def draw(c,y,s):
        # A second row of bamboo behind the near deck supports the rear ranks.
        tiers(c,-2.67*s,y,5.34*s,s)
        passengers(k,RAFT[3:],y,s,4.99)
        wave(k,RAFT[0],-1.85*s,y,s)
        wave(k,RAFT[1],-.76*s,y,s)
        mv(k,'sit_crate',RAFT[2],1.62*s,y,-1,s/PPM)
    return draw

def crew(k,mode='steer'):
    world=k.c.get_matrix()
    world.invert()
    def people(c,y,s):
        if mode in ('escape','ladder'):
            tiers(c,-3.45*s,y,5.72*s,s)
            with F._at(c,-.55*s,0):
                passengers(k,BOAT[4:],y,s,5.35)
            for w,x in zip(BOAT[2:4],(1.15,.31)):
                wave(k,w,x*s,y,s,-1)
        reach=M.steer(k.t)['reach']
        front,back=M.lead(1)
        x0,y0=reach[front]
        reach[back]=(x0-.16,y0+.19)
        r=mv(k,'steer',BOAT[0],-2.45*s,y,1,s/PPM,props=False,over={'reach':reach})
        a,b=[r['hands'][i] for i in (front,back)]
        depth=(.15+.96*getattr(k,'dip',0))*s
        blade=(b[0]-(.16/.19)*(depth-b[1]),depth)
        line(c,[a,blade],'573419',.067*s)
        line(c,[a,blade],'e5b163',.036*s)
        line(c,[lerp(b,blade,.77),blade],'a87540',.14*s)
        oval(c,blade[0],depth,.26*s,.033*s,'b6dfda',0)
        rehand(k,BOAT[0],r)
        if k.shot.action=='c07_getin':
            hx,hy,rad=r['head']
            r['head']=(*world.transform_point(*c.user_to_device(hx,hy)),rad)
        if mode=='steer':
            mv(k,'bail',BOAT[1],1.25*s,y,-1,s/PPM)
        elif mode=='repair':
            mv(k,'bail',BOAT[1],-1.39*s,y,1,s/PPM)
        elif mode!='ladder':
            r=wave(k,BOAT[1],-1.26*s,y,s,-1)
            M.chair_on_back(c,r,BOAT[1],-1)
    return people

def beach(k,n):
    c,p,t=k.c,k.p,k.t
    F.volcano(c,900,150,t,.7);F.countdown(c,t-start_time()+1.5)
    if n in ('mountain','clock'):
        F.raft(c,1500,905,t,163)
        return
    c.save();c.push_group()
    K1.shore(k,C)
    F.waves(c,t,[(1045,846),(1955,846)],5,1)
    c.pop_group_to_source()
    fade=F.cairo.LinearGradient(1108,0,1290,0)
    fade.add_color_stop_rgba(0,1,1,1,0)
    fade.add_color_stop_rgba(1,1,1,1,1)
    c.mask(fade);c.restore()
    F.Sea.raft_draw(c,1500,846,165)
    tiers(c,1055,783,890,140)
    for row in range(2):
        for j in range(8):
            i=(j+5*row)%12
            x=(1075,1178,1281,1510,1615,1710,1810,1910)[j]+row*22
            K.extra(k,i,x,674+row*58,K.kid_pose(k,i,-1),.57)
    for j,x in enumerate([95,238,1980,2100,2220,2340,162,2040,2210]):
        K.extra(k,j,x,969+105*(j>=6)+98*(x<900),K.kid_pose(k,j,1 if x<900 else -1),.82 if j<6 else .946)
    tank=person(k,'TANK',1490,-1,'talk' if n=='who' else 'idle','sad',783,.66)
    if n=='who':tail(tank)
    person(k,'MIA',1620,-1,'idle','sad',783,.62,book=False)
    mv(k,'sit_crate','PARK',1830,783,-1,.66,over={'emo':'sad'})
    for w,x,q,dx in [('BEN',1110,1 if n in ('still','step','too') else ease(seg(p,.05,.71)) if n=='stay' else 0,210),
                     ('ROSIE',1300,1 if n=='too' else ease(seg(p,.13,.83)) if n=='step' else 0,156)]:
        y=783+332*q-58*sin(pi*q)
        d=1 if w=='BEN' else -1
        pose=M.idle(t,d,w,'sad')
        if 0<q<1:
            tuck=sin(pi*q)
            pose.update(ankles={'l':(-.06-.10*tuck,-M.SOLE-.04*tuck),'r':(.06+.06*tuck,-M.SOLE-.14*tuck)})
        if w=='BEN' and n in ('math','short'):pose['genius']=.85
        r=act(k,w,x-dx*q,y,pose,.66+.34*seg(y,905,1115))
        if (n=='stay' and w=='BEN') or (n=='too' and w=='ROSIE'):tail(r)
    if n in ('thirty','count','math'):
        K.glow_text(c,'RAFT = 30',1370,316,49)
        if n!='thirty':K.glow_text(c,'PEOPLE = 32',1370,372,49)
    F.ash(c,t,100)

def tail(r):
    x,y,rad=r['head']
    r['head']=(x,y-.44*rad,rad*1.28)

def board(k):
    c,t=k.c,k.t
    k.dip=ease(seg(k.p,.06,.95))
    deck=[]
    def aboard(c,y,s):
        crew(k,'repair')(c,y,s)
        deck.append(c.get_matrix())
    if k.p>=.95:fold(k,'solve')
    else:F.boat(c,990,1130,t,157,sink=k.dip,rail_first=True,crew=aboard)
    # The near lip of sand is in front of the hull. Jump to the actual rotated rail.
    shore=[(0,1090),(700,1165),(1375,1220),(1510,1350)]
    poly(c,[*shore,(0,1350)],'b2784d')
    F.waves(c,t,shore,5,1)
    for x,y in [(710,1250),(1230,1280),(860,1300)]:
        oval(c,x,y,25,6,'915f42',0)
    if not deck:return
    for w,x,d,start,delay in [('BEN',.53,1,1050,.04),('ROSIE',2.12,-1,1320,.21)]:
        u=seg(k.p,delay,delay+.68)
        h=sin(pi*u)
        with F._at(c):
            dx,dy=c.device_to_user(*deck[0].transform_point(x*157,-1.51*157))
            c.translate(lerp(start,dx,u),lerp(1250,dy,u)-(135 if w=='BEN' else 185)*h)
            c.rotate((.29*k.dip+.028*sin(t*3))*u)
            pose=M.idle(t,d,w,'focused')
            pose.update(ankles={'l':(-.07-.1*h,-M.SOLE-.06*h),'r':(.07+.07*h,-M.SOLE-.15*h)},
                        reach={a:(d*b,-.36-.25*h) for a,b in zip(M.lead(d),(.27,.1))})
            pose["no_shadow"]=h>.01
            act(k,w,0,0,pose,lerp(.78,157/PPM,ease(seg(u,0,.48))))

def fold(k,n):
    c,t,p=k.c,k.t,k.p
    q={'solve':0,'model':0,'fold':.42*p,'lift':.42+.48*p,'hold':.9+.1*p}[n]
    k.dip=1-q
    def aboard(c,y,s):
        crew(k,'repair')(c,y,s)
        y-=.21*s
        rigs=[]
        for w,x,d in [('BEN',.53,1),('ROSIE',2.12,-1)]:
            h=H(w,s/PPM)
            r=mv(k,'fold_boat',w,x*s,y,d,s/PPM,props=False,genius=0,
                 over={'emo':'focused' if q<.75 else 'smile','reach':{a:(d*b,-(.36+.30*q)*s/h) for a,b in zip(M.lead(d),(.29,.11))}})
            rigs.append((w,r))
        pts=sorted(v for w,r in rigs for v in r['hands'].values())
        tip=((4.26-.53*q)*s,(-1.51-1.08*q)*s)
        hinge=(2.37*s,y-.03*s)
        poly(c,[(.28*s,y),*pts,tip,hinge],'e3b465')
        for j in range(7):
            z=j/6
            line(c,[lerp(pts[0],pts[-1],z),lerp((.28*s,y),hinge,z)],'fbd883',.064*s)
        poly(c,[pts[-1],tip,hinge],'ffe1a1')
        line(c,[*pts,tip],'774322',.092*s);line(c,[*pts,tip],'ffda79',.056*s)
        for w,r in rigs:rehand(k,w,r)
        if n=='model':
            F.paper_boat(c,2.98*s,y-2.32*s,width=161,progress=p)
            K.glow_arc(c,[(2.36*s,y-2.22*s),(2.98*s,y-2.75*s),(3.6*s,y-2.22*s)])
    F.boat(c,990,1130,t,157,sink=1,fold=q,rail_first=True,crew=aboard)

def zipride(k,n):
    c,t,p=k.c,k.t,k.p
    deck=[]
    def remember(c,y,s):deck.append((c.get_matrix(),y,s))
    F.boat(c,1450,1170,t,184,fold=1,rail_first=True,crew=remember)
    riders(k,n)
    with F._at(c):
        matrix,y,s=deck[0]
        c.set_matrix(matrix)
        crew(k,'zip')(c,y,s)

def riders(k,n):
    c,t=k.c,k.t
    # Rider shoes follow the same sloping, rocking gunwale through touchdown.
    def landing(x):
        return 1170+(.09+.035*sin(4*t)-1.30)*184+(x-1450)*.028*sin(3*t)-.24*(x-1450+3.74*184)/6.09
    line(c,[(1860,landing(1860)),(1840,351),(1420,235)],'9b6832',18)
    line(c,[(0,76),(1840,351)],'3b2d26',10)
    if n=='again':
        tail(wave(k,'TANK',1600,landing(1600),184,-1))
        wave(k,'MIA',1430,landing(1430),184,-1)
        K.extra(k,2,1320,landing(1320),K.kid_pose(k,2,-1),.72)
        return
    for i,w in enumerate(['TANK','MIA','X2']):
        u=clamp((k.lp-i*.19)/.57)
        x=[1600,1430,1320][i]
        y=landing(x)
        if u==1:
            wave(k,w,x,y,184,-1)
            continue
        xx=lerp(830-i*266,x,u)
        yy=76+275*xx/1840
        r=mv(k,'zipline',w,xx,lerp(yy+H(w,.74)*1.42,y,seg(u,.85,1)**2),1,.74,props=False,over={"no_shadow":True})
        a,b=r['hands'].values()
        line(c,[(xx,yy),lerp(a,b,.5)],'453226',7)
        oval(c,xx,yy,16,16,'ffb736')
        line(c,[a,b],'301e1b',19);line(c,[a,b],'b34512',11);rehand(k,w,r)
    K.speed(k,1500,820,.4)

def draw(k,n):
    c,t,p=k.c,k.t,k.p
    if k.shot.stage==C:return beach(k,n)
    if n=='lava':
        F.lava(c,[(260,120),(630,280),(750,490),(1000,658)],t,clamp(p*1.55),69)
        F.smoke(c,1000,640,t,80,300,age=max(0,k.u-.9))
    elif n=='burst':
        F.burst(c,k.u); K1.flash(k,k.u,.15); K.speed(k,1210,720,.8)
    elif n in ('valley','flood'):
        F.river(c,t,flood=True,front=p if n=='valley' else 1)
        if n=='flood':
            y=800+470*p
            l,r=F._banks(y,True)
            F.boat(c,(l+r)/2,y,t,(r-l)/10.8,rail_first=True,crew=crew(k))
    elif n in ('rise','island'):
        k.near=None
        K1.open_sea(k,655)
        q=.12+.49*p if n=='rise' else .61+.39*p
        top=850-525*q
        base=820*q
        poly(c,[(1200-base,857),(1070,top),(1320,top+9),(1200+base,857)],'343444')
        for j in range(9):
            a=j/9
            poly(c,[(1070+250*a,top+6),(1200+base*(2*a-1),856),(1200+base*(2*a-.84),856)],'222331' if j%2 else '484754')
        oval(c,1195,top,122,15,'fc7743')
        F.smoke(c,1195,top,t,87,420)
        F.waves(c,t,[(1200-base-70,859),(1200+base+70,859)],6,2)
        box(c,850,981,700,95,'233341',12)
        K.text(c,'SURTSEY 1963',1200,1028,58)
    else:
        F.waves(c,t,920)
        if n=='dip':board(k)
        elif n in ('ugly','steer','bail','getin'):
            if n in ('ugly','getin'):
                poly(c,[(0,863),(405,965),(612,1200),(730,1350),(0,1350)],'b2784d')
                F.waves(c,t,[(0,863),(405,965),(612,1200),(730,1350)],5,1)
                for i,x in enumerate([45,140,228]):
                    K.extra(k,i,x,1030,K.kid_pose(k,i,1),.62)
                person(k,'BEN',280,1,'idle','focused',1150,.83)
                person(k,'ROSIE',416,1,'idle','sad',1180,.77)
            F.boat(c,1200,1150,t,155,rail_first=True,crew=crew(k))
        elif n in ('solve','model','fold','lift','hold'):fold(k,n)
        elif n in ('zip','zip2','again'):zipride(k,n)
        else:
            u=k.lp if n!='rock' else 1
            F.volcano(c,1500,80,t,.66)
            F.raft(c,450+170*u,1070+110*u,t,107,crew=raft_crew(k))
            F.boat(c,1540+295*u,990+144*u,t,105,fold=1,rail_first=True,crew=crew(k,'escape'))
            for i,end in enumerate([(100,742),(1030,771),(2300,731)]):
                F.bomb(c,(1500,95),end,153,k.lu-2.3-i*.97 if n!='rock' else k.u-.25*i,1.54,True,18)
CUTS,ACT=register('c07',rows,draw)
from shots_c01 import CLIMAX_CAM, CX, K1
CUTS[0][1][0]=B(CX,*CLIMAX_CAM,'c07_return','wide')

def start_time():
    from filmkit.core import registry
    return registry().lines['c07_n1']['t0']

def reprise(k):
    return K1.climax_frame(k,turn_t=None,g=.8,count_t=1.5+k.u)

ACT["c07_return"]=reprise

def move(cam,shot,u):
    if shot.action in ('c07_hit','c07_rock'):
        return dict(cam,cx=1200,cy=675,z=.812+.016*u)
    if shot.action in ('c07_thirty','c07_count','c07_math','c07_who','c07_still','c07_step','c07_too'):
        return dict(cam,cx=1120+8*sin(u),z=min(cam['z'],1.105+.008*u))
    if shot.action=='c07_return':
        from dataclasses import replace
        from shots_c01 import move as opening_move
        return opening_move(cam,replace(shot,action='c01_faces'),u)
    return cam
