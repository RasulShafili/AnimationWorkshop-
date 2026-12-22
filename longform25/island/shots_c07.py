"""One seat short. The breach, the fold and the crossing."""
from is_kit_c2 import *
C='climax:red+noraft'
S='sea_escape:red'
V='kai:red+flood'
rows=[
('n1',C,[('return',1200,675,.83),('mountain',930,320,1.75),('clock',520,820,2)],['one volcano','ninety']),
('n2',C,[('thirty',1470,693,1.3),('count',1370,710,1.39)],['with']),
('n3',C,[('math',1220,720,1.58),('short',1100,690,2.6)],['somebody']),
('t1',C,[('who',1440,705,1.85)],[]),
('b1',C,[('stay',1170,740,1.3)],[]),
('n4',C,[('still',1210,705,1.15),('step',1190,735,1.68)],['then']),
('r1',C,[('too',1080,795,1.95)],[]),
('n5','dam:red',[('lava',1100,620,1.45),('burst',1200,680,.97,'dam:red+broken'),('valley',1200,675,.84,V)],['it breaks','whole']),
('n6',V,[('flood',1200,680,.88),('ugly',1200,670,.83,S),('steer',806,820,2.32,S),('bail',1400,820,1.99,S)],['big','omar','kai']),
('o1',S,[('getin',810,797,2.6)],[]),
('n7',S,[('dip',1370,835,1.28),('solve',1110,760,1.92),('model',1380,815,2)],['you see','fix']),
('n8',S,[('fold',1260,803,1.55),('lift',1290,790,2.05),('hold',1290,790,2.13)],['paper','rosie']),
('n8b',S,[('zip',1200,675,.84),('zip2',1120,690,1.10)],['into']),
('t2',S,[('again',1600,803,2)],[]),
('n9',S,[('leave',1200,675,.82),('predict',1200,675,.86),('hit',1330,690,.94)],['every','exactly']),
('n10',S,[('rock',1200,680,.89),('rise',1200,640,1.05,'volcano'),('island',1200,675,.81,'volcano')],['surtsey','grew'])]
AIR={'c07_'+a for a in 'step stay zip zip2 flood dip leave predict hit'.split()}

def crew(k,mode='steer'):
    world=k.c.get_matrix()
    world.invert()
    def people(c,y,s):
        # Keep the grip parallel to the steering blade's 4:3 slope.
        reach=M.steer(k.t)['reach']
        front,back=M.lead(1)
        x0,y0=reach[front]
        reach[back]=(x0-.21,y0+.1575)
        r=mv(k,'steer','OMAR',-2.35*s,y,1,s/PPM,over={'reach':reach})
        if k.shot.action=='c07_getin':
            hx,hy,rad=r['head']
            r['head']=(*world.transform_point(*c.user_to_device(hx,hy)),rad)
        mv(k,'bail' if mode=='steer' else 'wave','KAI',1.25*s,y,-1,s/PPM)
        if mode=='escape':
            for i,x in zip((0,6,2,3),(-1.5,-.8,.48,2)):
                K.extra(k,i,x*s,y,K.kid_pose(k,i,1,'cheer'),s/PPM)
    return people

def beach(k,n):
    c,p,t=k.c,k.p,k.t
    F.volcano(c,900,150,t,.7);F.countdown(c,t-start_time()+1.5)
    F.raft(c,1500,905,t,163)
    if n in ('mountain','clock'):return
    for w,x,d in [('TANK',1490,-1),('PARK',1780,-1)]:
        person(k,w,x,d,'talk' if n=='who' and w=='TANK' else 'idle','sad',850,.66)
    if n not in ('clock','mountain'):
        for w,x,q,dx in [('BEN',1110,1 if n in ('still','step','too') else ease(seg(p,.05,.71)) if n=='stay' else 0,210),
                         ('ROSIE',1300,1 if n=='too' else ease(seg(p,.13,.83)) if n=='step' else 0,156)]:
            y=850+265*q-58*sin(pi*q)
            # Drop from deck to beach. Tuck the knees in flight, then plant both shoes.
            d=1 if w=='BEN' else -1
            pose=M.idle(t,d,w,'sad')
            if 0<q<1:
                tuck=sin(pi*q)
                pose.update(ankles={'l':(-.06-.10*tuck,-M.SOLE-.04*tuck),'r':(.06+.06*tuck,-M.SOLE-.14*tuck)})
            act(k,w,x-dx*q,y,pose,.66+.34*q,genius=.85 if w=='BEN' and n in ('math','short') else 0)
        if n in ('thirty','count','math'):
            K.glow_text(c,'RAFT = 30',1370,435,54)
            if n!='thirty':K.glow_text(c,'PEOPLE = 32',1370,503,54)
    F.ash(c,t,100)

def fold(k,n):
    c,t,p=k.c,k.t,k.p
    q={'solve':0,'model':0,'fold':.42*p,'lift':.42+.48*p,'hold':.9+.1*p}[n]
    F.boat(c,775,1150,t,175,1,q)
    # Lash the lifting crosspiece to the two longitudinal spars. Grip centres come from IK.
    box(c,960,1000,590,65,'b47b45')
    for x in (990,1140,1290,1440):line(c,[(x,1064),(x-30,1150)],'654228',24)
    hands=[]
    for w,x,d in [('BEN',1090,1),('ROSIE',1420,-1)]:
        r=mv(k,'fold_boat',w,x,1000,d,.94,props=False,genius=.9 if n=='solve' and w=='BEN' else 0,
             over={'reach':{a:(d*b,-(.43+.157*q)*(1.12 if w=='ROSIE' else 1)) for a,b in zip(M.lead(d),(.26,.09))}})
        hands.append((w,r))
    pts=sorted(v for w,r in hands for v in r['hands'].values())
    tip=(1520-90*q,999-180*q)
    poly(c,[(1020,1030),*pts,tip,(1390,1065)],'d9a355')
    for i in range(9):
        a=i/8;line(c,[lerp(pts[0],pts[-1],a),lerp((1080,1030),(1410,1060),a)],'f6ce70',12)
    line(c,[*pts,tip],'724126',31);line(c,[*pts,tip],'ffda79',22)
    for w,r in hands:rehand(k,w,r)
    if n=='model':
        F.paper_boat(c,1250,667,width=170,progress=p)
        K.glow_arc(c,[(1130,677),(1250,590),(1370,677)])

def zipride(k,n):
    c,t,p=k.c,k.t,k.p
    F.boat(c,1450,1170,t,184,fold=1)
    y=950
    if n=='again':
        person(k,'TANK',1600,-1,'wave','happy',y,.74)
        return
    line(c,[(1690,930),(1650,510),(1394,358)],'9b6832',18)
    line(c,[(0,130),(1650,510)],'3b2d26',10)
    for i,w in enumerate(['TANK','MIA','ROSIE']):
        u=clamp((k.lp-i*.19)/.57)
        x=1600-160*i
        if u==1:
            person(k,w,x,-1,'wave','happy',y,.74)
            continue
        xx=lerp(830-i*266,x,u)
        yy=130+380*xx/1650
        r=mv(k,'zipline',w,xx,lerp(yy+H(w,.74)*1.42,y+10,seg(u,.85,1)**2),1,.74,props=False)
        a,b=r['hands'].values()
        line(c,[(xx,yy),lerp(a,b,.5)],'453226',7)
        oval(c,xx,yy,16,16,'ffb736')
        line(c,[a,b],'ed7837',14);rehand(k,w,r)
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
        if n=='flood':F.flood_boat(c,t,p,crew(k))
    elif n in ('rise','island'):
        F.volcano(c,1250,170,t,.95);F.smoke(c,1250,190,t,117)
    else:
        F.waves(c,t,920)
        if n in ('ugly','steer','bail','getin','dip'):
            F.boat(c,1200,1150,t,155,p if n=='dip' else 0,crew=crew(k))
        elif n in ('solve','model','fold','lift','hold'):fold(k,n)
        elif n in ('zip','zip2','again'):zipride(k,n)
        else:
            u=k.lp if n!='rock' else 1
            F.volcano(c,1500,80,t,.66)
            F.raft(c,450+420*u,1070+110*u,t,107,crew=lambda c,y,s: [mv(k,'wave',w,x*s,y,1,s/PPM) for w,x in [('BEN',-1.7),('TANK',-.8),('ROSIE',1.4)]])
            F.boat(c,1420+415*u,990+144*u,t,105,fold=1,crew=crew(k,'escape'))
            for i,end in enumerate([(355,900),(1170,835),(2240,819)]):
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
    if shot.action=='c07_return':
        from dataclasses import replace
        from shots_c01 import move as opening_move
        return opening_move(cam,replace(shot,action='c01_faces'),u)
    return cam
