"""Two broken panes, two rules, two secrets."""
from math import sin,cos,pi
import lc_kit as q
from lc_kit import Frame,T,INSERT,box,grad,line,oval,poly,rect,ramp
B,G='BEN','GRUBB'
K='lc_kitchen+snow'
S,P,D,U=['lc_kitchen+'+k+'+withsnow' for k in ('sink','stove','door','sack')]
F='lc_gate'  # October flashback before the first snowfall
H='lc_cafeteria+snow'
W='lc_kitchen+cold'
CUTS=[]
pair=(1110,717,1.83)
cook=(1310,639,2.65)
pan=(805,821,2.84)
def seq(lid,keys,views,*words):
    beats=[]
    for key,v in zip(keys,views):
        n=1+sum(len(row[1]) for row in CUTS)+len(beats)
        name=f'c02_{n}'
        globals()[name]=lambda s,n=n:draw(s,n)
        beats.append(q.reprise(key,name,'HOT',True) if v=='HOT' else
                     q.cut(key,name,v,dlg=lid[0]!='n',push=v!='wide'))
    CUTS.append(('c02_'+lid,beats,[(w,(i+1)/len(beats)) for i,w in enumerate(words)]))
seq('n1',[D,F,F,F],[(782,714,1.7),(574,751,1.56),(588,800,1.84),(544,751,1.60)],'kicked','then','and')
seq('n2',[S,K,S,S],[(948,797,1.61),INSERT,(1310,707,2.15),pair],'every','mrs','two')
seq('g1',[P],[(1020,662,1.58)])
seq('n3',[U,U,P,K,P,P],[(375,468,2.25),q.LENSES['SACK'],pan,(1500,313,3.17),(1040,628,2.73),(959,711,1.89)],'asleep','beans','snowing','so','spoon')
seq('n4',[H,'lc_cafeteria+six+withsnow'],[(1250,215,1.48),(1220,762,1.16)],'six')
seq('n5',[U,K,P,P,P],[(359,502,2.86),(906,380,2.96),(758,843,3.73),(1115,704,2.76),pair],'she','she','she','you')
seq('b1',[K],['HOT'])
seq('g2',[K],['HOT'])
seq('n6',[K,S,S,K],[(1135,565,1.56),(1080,692,2.12),(1245,730,2.86),INSERT],'you','milk','date')
seq('n7',[W]*6,[cook,pair,(863,642,3.01),cook,(1243,686,3.12),cook],'either','really','four','the cold','took')
seq('n8',[W]*4,[INSERT,INSERT,pair,(1322,749,2.7)],'clock',"she's never",'a cook')
seq('g3',[P],[(1020,662,1.58)])
seq('n9',[K,D,S],[INSERT,INSERT,pair],'locks','gives')
def cue(s,w):
    return next(a for a,b,v in s.shot.line['words'] if v.lower().strip('.,?!')==w)-s.shot.start/30
def move(cam,shot,u):
    if shot.action=="c02_34":
        a=ramp(u,0,1.6)
        return dict(cam,cx=1270-62*a,cy=695+62*a,z=2.72+.54*a)
    if shot.action=="c02_1":
        a=ramp(u,0,2.6)
        return dict(cam,cx=669-25*a,cy=575+39*a,z=2.96-1.39*a)
    if shot.action=='c02_24':return dict(cam,cx=1045,cy=730,z=3.81+.06*u)
    if shot.action=='c02_42' and u>=1.07:return dict(cam,cx=913,cy=714,z=2.93+.04*u)
    if shot.action in ('c02_9','c02_39'):
        at=next(a for a,b,w in shot.line['words'] if w.lower()=='and')-shot.start/30
        if u>=at-.15:return dict(cam,cx=1190,cy=695,z=3.18+.05*(u-at))
    return cam
def ball(c,x,y,r,t):
    oval(c,x,y,r,r,'fff7e4',3)
    for k in range(6):
        a=t+k*pi*.4
        X=x+(.73*r*cos(a) if k else 0)
        Y=y+(.73*r*sin(a) if k else 0)
        if k:line(c,[(x,y),(X,Y)],q.INK,1)
        poly(c,[(X+.23*r*cos(a+i*pi*.4),Y+.23*r*sin(a+i*pi*.4)) for i in range(5)],q.INK)
def football(f,n):
    t=f.t
    if n==1:
        f.put(920,lambda c:placard(c,619,454,'STAFF ONLY'))
        f.on(B,at=(769,1040),d=-1,emo='hurt',over={'look':(-.25-.75*ramp(t,.5,1.7),1-1.75*ramp(t,.5,1.7)),
             'reach':{'l':(-.2,-.72+.27*ramp(t,.25,2.4)),'r':(.17,-.35)}},
             after=lambda c,r:ball(c,*r['hands']['l'],49,t*.12))
        return
    X,Y=779,1040
    u=0 if n==3 else ramp(t,.42,1.09)
    k=n-2
    f.opts['broken']=int(n>2)+int(u==1)
    if n==3:
        f.s.on(B,at=(X,Y),d=-1,over={'emo':'hurt','reach':{'l':(-.24,-.52),'r':(-.18,-.54)},'look':(-1,1)})
        x=449+202*ramp(t,0,f.s.length); y=990-96*(1-ramp(t,0,f.s.length))**2
    else:
        f.s.on(B,'kick',(X,Y),-1,t=min(.95,t),over={'emo':'surprise' if t>.45 else 'proud','look':(-1,-u)})
        x=651+(75+173*(n==4)-651)*u;y=990-409*u-186*sin(pi*u)
    if u<1:f.put(1110,lambda c:ball(c,x,y,49-22*u,-t*5))
    elif t<1.46:
        def shards(c):
            a=t-1.09
            for i in range(10):
                X=x+230*a*cos(i*4);Y=y+250*a*sin(i*4)+950*a*a
                poly(c,[(X,Y),(X+9,Y+12),(X-6,Y+15)],'c9f7ff',1)
        f.put(756,shards)
def placard(c,x,y,words):
    box(c,x-154,y-40,308,80,'ffe6b9',9,4)
    T.text(c,x,y,words,277,39)
def clock(c,x,y,r,t):
    oval(c,x,y,r,r,'944735',4)
    oval(c,x,y,r*.87,r*.87,'fff5dc',2)
    for i in range(12):
        a=i*pi/6
        oval(c,x+.74*r*sin(a),y-.74*r*cos(a),r*.035,r*.035,q.INK,0)
    for a,m in [(2*pi*t,.67),((t-1)*pi/6,.47)]:
        line(c,[(x,y),(x+r*m*sin(a),y-r*m*cos(a))],q.INK,r*.063)
    oval(c,x,y,r*.09,r*.09,'cf523a',1)
def carton(c,x,y,s):
    c.save();c.translate(x,y);c.scale(s,s)
    box(c,-44,-72,88,144,'fffbdb',4,3)
    poly(c,[(-44,-72),(-14,-105),(39,-92),(44,-72)],'a1c6a5',3)
    box(c,-44,-48,88,46,'457f61',2,1)
    T.text(c,0,-24,'MILK',77,26,'ffffff')
    T.text(c,0,19,'USE BY',74,16)
    T.text(c,0,44,'NOV 4',74,21)
    c.restore()
def closeup(f,n):
    def paint(c,t):
        grad(c,-700,-410,1400,820,'475469','d0dadd')
        if n==6:
            box(c,-420,-232,840,464,'fff2cd',19,6)
            T.text(c,0,-165,'LUNCH DUTY     NOV / DEC',718,48)
            for i in range(28):
                x=-324+108*(i%7);y=-72+77*(i//7)
                box(c,x-54,y-38,108,77,'fffcdf' if i<27 else 'bc4032',3,2)
                T.text(c,x,y,'BEN' if i<27 else 'DEC 25',96,28,q.INK if i<27 else 'ffffff')
            q.finger(c,-320+640*ramp(t,0,1.3),207,s=1.35)
        if n==28:
            carton(c,0,53,2.58)
            q.finger(c,106,178,-.24,'bc8156','795774',1.8)
        if n==35:
            box(c,-390,-204,780,408,'9d4433',24,6)
            for d in [-1,1]:
                box(c,178*d-173,-186,346,372,'ffedbd',12,3)
                T.text(c,d*178,-132,'BAKED BEANS' if d<0 else 'TOMATO SOUP',296,35)
                for j in range(6):line(c,[(178*d-137,-67+j*37),(178*d+112+18*sin(j),-67+j*37)],'a68256',6)
            q.finger(c,-120,-65+170*ramp(t,0,2),0,'bc8156','795774',1.6)
        if n==36:
            clock(c,-217,-8,186,ramp(t,0,1.1))
            box(c,18,-179,415,366,'323747',24,6)
            crust='ba6029' if t>1 else 'e79c46' if t>.54 else 'f9d690'
            oval(c,218,33,158,85,crust,5)
            for x in [135,213,291]:line(c,[(x-26,46),(x+24,-12)],'f3b76b',18)
            for i,col in enumerate(['f9d690','ba6029','562d26']):
                box(c,57+i*111,-142,102,64,col,6,3)
                if i==1 and t>1:line(c,[(196,-110),(212,-94),(244,-129)],'fffbe4',9)
        if n==40:
            y=32*sin(t*10)
            for d,col,skin in [(-1,'2064c6','ffdbb9'),(1,'865c80','bd865d')]:
                q.stroke(c,[(d*700,125),(d*158,y)],col,153)
                q.stroke(c,[(d*190,y),(d*90,y)],skin,112)
            from la_hands import ball
            ball(c,52,y,88,'bd865d',5);ball(c,-52,y,88,'ffdbb9',5)
        if n==41:
            rect(c,-610,-340,1220,680,'487876')
            box(c,71,-340,47,680,'34505a',4,4)
            box(c,-327,-95,646,190,'8a989e',21,6)
            x=-138+234*ramp(t,.14,.86)
            box(c,x-212,-43,424,86,'d9e2dd',15,5)
            oval(c,x,0,51,51,'756351',6)
            q.finger(c,x,9,.48,'bd865d','865c80',2.5)
    q.insert(f,paint)
def sniff(f,n):
    t=f.t
    a=ramp(t,.1,.7)
    if n==34:
        a=1-1.47*ramp(t,.05,1.08)
        def recipe(c):
            box(c,921,866,490,149,"60727b",6,3)
            box(c,950,810,224,97,"9d4433",6,3)
            for i,title in enumerate(("BAKED BEANS","TOMATO SOUP")):
                x=1009+107*i
                box(c,x-53,815,106,85,"ffedbd",4,2)
                T.text(c,x,831,title,96,13)
                for j in range(5):line(c,[(x-41,848+j*10),(x+34+5*sin(j),848+j*10)],"a68256",2)
        f.put(1290,recipe)
    if n==27:a*=.4+.04*cos(10*t)
    if n==39:a=-.25-.42*ramp(t,.5,1.5)
    x,y=1310,1040
    h=q.K.height(G,f.s.scale(y))
    def prop(c,r):
        X,Y=r['hands']['l']
        if n in (27,39):carton(c,X,Y-20,.75)
        elif n==32:
            poly(c,[(X-44,Y-68),(X+41,Y-87),(X+68,Y+19),(X-33,Y+34)],'fdf6e8',3)
        else:
            oval(c,X,Y-24,38,25,'ffcd27',3)
            oval(c,X-23,Y-47,16,7,'709647',2)
        q.M._hands(c,dict(who=G,r=r),labs='l')
    def pose(p):
        return q.A.touch(dict(p,emo='neutral' if n!=32 else 'surprise',look=(.28-1.28*ramp(t,.82,1.3),.86) if n==34 else (-.65,.65),blink=int(n==32 and .5<t<1.2)),G,x,y,f.s.scale(y),l=(x-h*.205,y-h*(.49+.152*a)))
    f.on(G,at=(x,y),d=-1,over=pose,after=prop)
def chorus(c,t):
    from lc_school import heads,plank,pupil
    heads(c,t,'hum')
    plank(c,0,714,2400,220)
    plank(c,0,1137,2400,170)
    sway=sin(4.6*t)
    for i in range(6):
        x=182+407*i
        rig=q.M.draw(c,'table',pupil(18+i),seat=(x,1137),scale=1.92,
                 t=t,d=1 if i<3 else -1,eat=False,
                 over=dict(emo='happy',face_yaw=.23 if i<3 else -.23,face=.15,blink=1,lean=.13*sway,face_roll=.14*sway,mouth=0))
        hx,hy,r=rig['head']
        x0=hx+r*(.2 if i<3 else -.2)
        line(c,[(x0+j*r*.06,hy+r*(.52-.007*j*j)) for j in range(-4,5)],'512435',4)
    plank(c,0,1055,2400,243)
    for i in range(6):
        x=182+407*i
        oval(c,x,1032,108,21,'fff7ee',3)
        oval(c,x,1028,85,15,'af4821',1)
        for j in range(9):oval(c,x+15*j-60,1025+5*sin(j*4),10,5,'efa34c',1)

def draw(s,n):
    t=s.u
    with Frame(s,set_live=n not in (6,28,35,36,40,41),crowd=n in (16,17,19,25),mood='dance' if n>=18 else 'eat',steam=False) as f:
        if n<5:football(f,n)
        elif n in (6,28,35,36,40,41):closeup(f,n)
        elif n==5:
            f.opts.update(water=True)
            def wash(c,r):
                x,y=r['hands']['r']
                oval(c,x,y,78,72,'fff7df',4)
                oval(c,x,y,59,55,'d4e1df',2)
                oval(c,x+12*sin(t*14),y+5,35,18,'ffc358',3)
                q.M._hands(c,dict(who=B,r=r))
            f.on(B,at=(913,1060),over={'look':(.56,1),'reach':{'l':(.024,-.42),'r':(.18,-.41+.034*sin(t*14))}},after=wash)
        elif n in (7,8,9,22,25,26,37,38,39,42):
            if n in (8,9,22,26,39) and (n not in (9,39) or t<cue(s,'and')-.15):
                f.on(B,at=(680 if n in (9,39) else 890,1040),emo='surprise' if n!=42 else 'proud',over={'look':(1,-.12),'lean':.06*sin(3*t)})
            if n==39:sniff(f,n)
            elif n==42:
                handoff(f)
            else:
                f.carry(G,'spoon',(1310,1040),-1,'furious' if n in (7,8,9) else 'neutral',angle=-.25-.83*ramp(t,1.6,2.3) if n==9 else -.26)
            if n==37:f.walk('BELL',(793,1000),(1018,1000))
            if n==38:f.put(1800,lambda c:placard(c,1309,891,'MRS. GRUBB'))
        elif n in (10,11,18):
            if n==10:f.put(901,lambda c:placard(c,340,294,'TUESDAY'))
            if n==11:q.SACK(f)
            else:f.seat(G,'sack','sit',hands='lap',slump=.18,over={'blink':int(n==10 or t<.49),'look':(1,-.33)})
        elif n in (12,14,15,20,21):
            if n in (14,15):
                stir(f,n)
            if n==21:spoonful(f)
            def beans(c):
                for i in range(31):
                    oval(c,645+i*11,825+6*sin(i*5),12,6,'623021' if i<6 else 'e88536',1)
                T.steam(c,715,813,'ordinary' if n<15 else 'joy',1,t,scale=3)
                if n==12:
                    for j in range(12):
                        v=(j/12+t*.62)%1
                        oval(c,676+30*sin(v*6+j*.22),810-224*v,10+38*v,13+45*v,'584539',0,.77*(1-v),False)
            f.put(1810,beans)
        elif n==13:
            def flakes(c):
                from lc_school import window
                window(c,1245,154,510,312,False,False)
                for i in range(45):
                    x=1260+(i*63)%470+10*sin(t*3+i)
                    y=167+(i*79+99*t)%282
                    if abs(x-1415)>12 and abs(x-1585)>12 and abs(y-291)>13:
                        oval(c,x,y,3+i%5,3+i%5,'ffffff',0)
            f.put(902,flakes)
        elif n==16:
            f.opts.update(mood='hum')
            f.put(920,lambda c:clock(c,1665,144,123,ramp(t,.05,1.03)))
        elif n==17:
            f.opts.update(crowd=False,mood='hum')
            f.put(915,lambda c:chorus(c,t))
        elif n==19:f.opts.update(mood='dance')
        elif n in (23,24):q.HOT(f)
        elif n in (27,29,30,31,32,33,34):
            if n==29 and t>=1.63:f.taste(G,'nothing',(1310,1040),-1,kind='soup',start=1.63)
            else:sniff(f,n)
            if n in (30,31):helper(f,n)

def stir(f,n):
    t=f.t
    lift=ramp(f.s.t-next(a for a,b,w in f.s.shot.line['words'] if w=='picked'),0,.52)
    a=t*6
    x=936-34*lift+32*sin(a)*lift
    y=829-86*lift+7*cos(a)*lift
    def utensil(c,r):
        X,Y=r['hands']['l']
        tip=(X-102+21*sin(a),823+5*cos(a))
        q.stroke(c,[(X+11,Y-11),(X,Y),tip],'becdd1',8)
        oval(c,*tip,24,9,'a8babd',3)
        q.M._hands(c,dict(who=B,r=r),labs='l')
    def pose(p):
        base=dict(p,emo='laugh' if n==15 else 'surprise',look=(-1,.6),lean=-.055+.03*sin(a)*lift)
        return q.A.touch(base,B,1050,1050,f.s.scale(1050),l=(x,y))
    f.on(B,at=(1050,1050),d=-1,over=pose,after=utensil)
def spoonful(f):
    t=f.t
    lift=ramp(t,0,.66)-ramp(t,.84,1.49)
    def spoon(c,r):
        x,y=r['hands']['l']
        hx,hy,R=r['head']
        X=935+(hx-R*.48-935)*lift
        Y=822+(hy+.48*R-822)*lift
        q.stroke(c,[(x,y),(X,Y)],'bd7134',9)
        oval(c,X,Y,23,10,'d28c42',3)
        if t<.67:
            for i in range(4):oval(c,X-12+i*8,Y-7-sin(i)*4,6,4,'e47c32',1)
        q.M._hands(c,dict(who=G,r=r),labs='l')
    def pose(p):
        return q.A.touch(dict(p,mouth=lift*.65,look=(-1,.62)),G,1170,1040,f.s.scale(1040),l=(1025,790-42*lift))
    f.on(G,at=(1170,1040),d=-1,over=pose,after=spoon)
def handoff(f):
    a=ramp(f.t,0,.85)
    if f.t<1.07:
        def cloth(c,r):
            x,y=r['hands']['l']
            u,v=f.s.rigs[B]['hands']['r']
            q.stroke(c,[(u,v),(u+27,v-38),(x-22,y-33),(x,y)],'fffcee',9)
            poly(c,[(u,v),(x,y),(x+18,y+175),(u-17,v+175)],'fffcef',4)
            box(c,u+21,v+70,max(10,x-u-42),42,'f6ebd9',3,2)
            q.M._hands(c,dict(who=B,r=f.s.rigs[B]),labs='r')
            q.M._hands(c,dict(who=G,r=r),labs='l')
        f.s.on(B,at=(890,1039),over=dict(q.C.wardrobe(B,'net'),reach={'r':(.26,-.53),'l':(-.15,-.37)},look=(1,.45)))
        f.on(G,at=(1310,1040),d=-1,emo='proud',over={'reach':{'l':(-.23-.07*a,-.53),'r':(.16,-.37)}},after=cloth)
    else:
        f.on(B,at=(890,1039),emo='proud',over={'look':(.24,1)})
        f.on(G,at=(1310,1040),d=-1,emo='proud')

def helper(f,n):
    # Keep the soup spoon in one hand while the other releases her nose.
    x,y=908,1040
    t=f.t
    release=ramp(t,0,.47) if n==31 else 0
    taste=ramp(t,.24,.86)-ramp(t,1.12,1.68) if n==30 else 0
    def pose(p):
        p=dict(p,emo='laugh' if release>.77 else 'neutral',blink=int(taste>.67),mouth=.52*taste)
        return q.A.touch(p,'BELL',x,y,f.s.scale(y),l=(x+12-107*release,681+150*release),r=(x+117,802-64*taste))
    def spoon(c,r):
        X,Y=r['hands']['r']
        hx,hy,R=r['head']
        tx=X+53+(hx+.36*R-X-53)*taste
        ty=Y-24+(hy+.48*R-Y+24)*taste
        q.stroke(c,[(X,Y),(tx,ty)],'c5d8dc',6)
        oval(c,tx,ty,17,7,'dce8e3',2)
        if n==30 and t<.89:oval(c,tx,ty-4,13,5,'d88940',0)
        q.M._hands(c,dict(who='BELL',r=r))
    f.on('BELL',at=(x,y),over=pose,after=spoon)

# The hatch is a miniature view into the other room. The dancers there
# stand on its dining tables, which are outside the kitchen walk polygon.
WAIVE={'FEET_OFF_FLOOR':{'c02_19','c02_25'}}
# Both "And" cues cut from the two-shot to Grubb alone, preserving
# one unbroken voice and bubble. Ben is beyond the left edge after the cut.
WAIVE['POP']={'c02_9','c02_39'}
# The tiny pupil beyond the serving window shares Grubb's colour family.
# She is four times larger, with white hairnet, apron, glasses and spoon.
WAIVE['LOOKALIKE']={'c02_25'}
