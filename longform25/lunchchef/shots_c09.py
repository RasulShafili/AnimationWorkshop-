"""Behind the flour. Saturday night."""
from math import sin,cos,pi
import lc_kit as q
from lc_kit import Frame,C,T,M,K,A,box,rect,oval,line,grad,ramp
B='BEN'
N='lc_kitchen:night'
S=N+'+sack'
H='lc_omar:night'
I=q.INSERT
K.add('TOOTH_OMAR','OMAR')
K.CAST['TOOTH_OMAR']['body']=K.CAST['LBEN']['body'].copy()
K.HEIGHT['TOOTH_OMAR']=K.HEIGHT['LBEN']
CUTS=[]
def sequence(lid,start,cameras,*words):
    beats=[]
    for j,cam in enumerate(cameras):
        n=start+j
        key={8:N+'+door',1:'lc_town:night',4:'lc_cafeteria+low+withsnow',17:'lc_home',18:'lc_home',
             19:'lc_cafeteria+snow'}.get(n,H if n>=24 else S if n in (14,15,20) else N)
        name=f'c09_{n}'
        globals()[name]=lambda s,n=n:scene(s,n)
        beats.append(q.cut(key,name,cam,push=True,**({'world':'amber'} if n in (4,17,18) else {})))
    CUTS.append((f'c09_n{lid}',beats,[(w,(i+1)/len(beats)) for i,w in enumerate(words)]))
sequence(1,1,['clock','wide'],"you're")
sequence(2,3,[(798,632,1.67),q.LENSES['WORM'],(740,672,3.16),I],'you think','you smile','then')
sequence(3,7,[(740,689,2.81)])
sequence(4,8,[(788,1005,2.28),I,I,(796,655,2.48)],'you open',"omar's",'wasp')
sequence(5,12,[I,(1200,778,2.42)],'the label')
sequence(6,14,[q.LENSES['SACK'],(300,432,3.98)],'and it')
sequence(7,16,[I,(1720,788,1.66),I,I],'the tooth','thirteen','the empty')
sequence(8,20,[(352,432,3.94),(770,672,1.63),I],'and when','make')
sequence(9,23,[I,'wide','cases','bell'],'you walk','there are','you put your')
sequence(10,27,[(1140,642,2.63),(1060,824,1.13)],'you put')
PAN={'c09_8':(372,-29),'c09_16':(0,55),'c09_28':(147,35)}

def cupboard(c,t,n):
    grad(c,-600,-360,1200,720,'26192b','995a33')
    for y in (-257,198):box(c,-590,y,1180,58,'c17c48',6,6)
    for i,word in enumerate(['BRAVE','SLEEPY','WASP']):
        x=-316+i*312
        T.prop(c,'box',x,126,3.34,label=word)
        if n==10:
            a=ramp(t,1.65+1.15*i,2.01+1.15*i)
            if a and (i==2 or t<2.8+i*1.15):
                q.finger(c,x+95,149,.46,s=.88)
    T.prop(c,'box',30,-13,3.34)
    x=-44+1090*ramp(t,2.21,3.78) if n==9 else 1055
    box(c,x-444,-171,918,360,'f6d6a5',66,8)
    box(c,x-430,-183,879,49,'af6042',12)
    T.text(c,x,0,'FLOUR',458,117)
    if n==9:
        q.finger(c,x-174,82,.18,s=1.5)
        w=1160*(1-ramp(t,.1,1.32))
        if w>3:
            box(c,-573,-321,w,654,'63868a',13,9)
            box(c,-541,-239,max(2,w-73),480,'577379',11,5)
            box(c,-581+.86*w,-98,37,218,'37495b',15,5)
            oval(c,-563+.86*w,19,30,30,'ffe195',4)

def parcel(c,t,n):
    grad(c,-630,-372,1260,744,'432b34','cf8c56')
    for i in range(8):line(c,[(-615,i*88-314),(610,i*88-314)],'704434',4,.55)
    opened=n==13 or (t>1.29 if n==12 else t<1.53)
    if n==23 and opened:T.steam(c,-95,20,'sad',.9,t,scale=2)
    T.prop(c,'box',0,93,6.28,opened=opened,label=q.cast.EMPTY,contents='cheese' if n==23 and opened else None)
    if n!=13:q.finger(c,249,22,.23,s=1.5)

def spoon(c,t):
    grad(c,-600,-380,1200,760,'5b4540','c3cbcc')
    oval(c,0,151,605,257,'bbcbd5',9)
    oval(c,0,161,578,232,'b56938',4)
    for j in range(34):oval(c,480*sin(7*j),155+158*cos(4*j),17,10,'e6ad62',2)
    a=ramp(t,.13,1.26)
    T.prop(c,'spoon',195,-84-117*a,4.45,angle=-2.14)
    q.finger(c,174,-88-117*a,-.25,s=1.5)

def summers(c,t):
    grad(c,-670,-370,1340,740,'492b28','be8055')
    for j in range(13):
        a=ramp(t,j*.096,j*.096+.36)
        if not a:continue
        c.save();c.translate(-322+53*j,540*(1-a)+1.7*(j-6)**2);c.rotate(.062*(j-6))
        box(c,-150,-203,300,406,'fff9e4',6,4)
        grad(c,-135,-186,270,347,'58c1e8','fff2ae')
        rect(c,-135,69,270,92,'85a34b')
        for who,x,d in [(B,-62,1),('OMAR',62,-1)]:
            M.draw(c,'idle',who,x,135,.3,d,.39+.023*j,over=dict(emo='laugh'))
        c.restore()
    q.finger(c,-344,165,pi-.15)
    q.finger(c,342,166,.25,skin='bb7755')

def seated(f,n):
    def box_in_lap(c,r):
        x,y=[sum(v)/2 for v in zip(*r['hands'].values())]
        T.prop(c,'box',x,y-9,r['h']/390,label=q.cast.EMPTY,opened=True)
        M._hands(c,dict(who=B,r=r))
    emotion='holding' if n==14 or n==15 and f.t<.48 else 'sob'
    f.seat(B,'sack','sit',hands='lap',yaw=.45,slump=.18+.12*sin(19*f.t)*(n!=14),emo=emotion,after=box_in_lap,
           over=dict(look=(0,.9),tilt=.067*sin(f.t*16) if n!=14 else .04))

def leaving(f):
    s,t=f.s,f.t
    y=1040
    k=s.scale(y)
    run=next(a for a,b,w in s.shot.line['words'] if w.lower()=='run.')-s.shot.start/30
    walk=A.Walk(B,1190,-370,k,run-.16,'run',stand_from='idle')
    x,p,moving=walk.at(t)
    p.update(C.wardrobe(B,f.version(B)))
    p.update(emo='holding')
    def paint(c):
        land=ramp(t,.13,1.35)
        bx,by=1361+6*land,803+115*land
        for j in range(9):
            oval(c,bx,by,188-j*15,105-j*9,'ffd279',0,.058,False)
        if x<0:
            T.prop(c,'box',bx,by,1.34,label=q.cast.EMPTY)
            return {}
        if not moving:
            p.update(face_yaw=.5,look=(.35,1))
            p.update(A.touch(p,B,x,y,k,r=(bx-55,by)) if t<1.55 else {})
        elif t<run+.12:
            p.update(A.touch(p,B,x,y,k,l=(x-83,y-236)))
        if moving:
            flutter=22*sin(19*t)
            q.poly(c,[(x,y-326),(x+116,y-291),(x+195,y-158+flutter),(x+47,y-187)],'214c95',5)
            line(c,[(x+48,y-320),(x+149,y-342+flutter),(x+232,y-319-flutter)],'eee8da',23)
        r=M.draw(c,'run' if moving else 'idle',B,x,y,t,-1 if moving else 1,k,p=p,travel=False)
        T.prop(c,'box',bx,by,1.34,label=q.cast.EMPTY)
        if t<1.55:M._hands(c,dict(who=B,r=r))
        return r
    if x<0:f.put(y,paint)
    else:f.actor(B,y,paint)

def clock(c,x,y,words):
    box(c,x-100,y-43,200,86,'332634',14,6)
    T.text(c,x,y,words,164,57,'ffcb69')

def scene(s,n):
    t=s.u
    with Frame(s,set_live=n not in (6,9,10,12,13,16,18,19,22,23)) as f:
        if f.key=='lc_kitchen':f.opts.update(shutter=.62,crowd=False)
        if n in (2,3,5,7):
            def pot(c):
                box(c,867,795,318,192,'899bab',26,7)
                rect(c,902,809,26,163,'c3d3d9')
                oval(c,1026,799,162,33,'d6dcdb',6)
                oval(c,1026,801,148,25,'ad6037',3)
            f.put(1330,pot)
        if n==1:f.opts.update(flip=max(.001,ramp(t,2.61,3)),winter=True)
        elif n==2:f.carry(B,'spoon','left',emo='holding')
        elif n==3:
            f.carry(B,'phone','left',emo='hurt')
            def music(c):
                x,y=s.rigs[B]['prop']
                for j in range(4):
                    a=(t-1.91-.32*j)
                    if 0<a<1.19:
                        u,v=x+59+43*a,y-60-122*a
                        oval(c,u,v,14,9,'ffd667',3)
                        line(c,[(u+10,v),(u+10,v-43),(u+32,v-35)],'ffd667',7)
            f.put(1200,music)
        elif n==4:q.WORM(f)
        elif n==5:f.on(B,at='left',emo='smile' if t<1.32 else 'hurt',over=dict(look=(0,1),tilt=.034*sin(30*t)*ramp(t,1,2)))
        elif n==6:q.insert(f,spoon)
        elif n==7:f.taste(B,'nothing','left',kind='cold_soup')
        elif n==8:
            f.on(B,at='left',over=dict(look=(0,1)))
            def tiles(c):
                for j in range(9):
                    line(c,[(510+j*148,911),(205+j*239,1350)],'535162',4,.6)
                for y in (985,1105,1260):line(c,[(220,y),(2180,y)],'535162',4,.6)
                box(c,1200,596,600,339,'597178',8,6)
                rect(c,1214,936,568,47,'292338')
                line(c,[(1480,610),(1480,929)],'302838',6)
            f.put(700,tiles)
        elif n in (9,10):q.insert(f,lambda c,t:cupboard(c,t,n))
        elif n==11:
            f.on(B,at='left',emo='sad' if t>.51 else 'neutral',over=dict(look=(1,.57)))
            def door(c):
                x=1028-91*ramp(t,0,.54)+37*ramp(t,.54,.77)
                box(c,x,112,456,858,'69868b',17,7)
                box(c,x-77,774,373,21,'b08050',4,4)
                T.prop(c,'box',x+15,737,1.87,label='WASP')
            f.put(1150,door)
        elif n in (12,13,23):q.insert(f,lambda c,t:parcel(c,t,n))
        elif n in (14,15,20):seated(f,n)
        elif n==16:q.SWIM(f)
        if n==20:
            def pans(c):
                line(c,[(397,248),(720,248)],'aaaab0',9)
                for i in range(2):
                    c.save();c.translate(496+i*125,247)
                    c.rotate(.145*sin(26*t+i))
                    oval(c,0,6,9,15,'b3bec8',4)
                    box(c,-9,17,18,70,'788195',6,4)
                    oval(c,0,121,56,57,'b5bbc2',5)
                    oval(c,0,121,43,43,'65687a',3)
                    oval(c,-12,106,17,8,'a6acb3',0)
                    c.restore()
            f.put(1,pans)
        elif n==17:
            f.opts.update(table=True)
            f.seat('LBEN','left',emo='sad',over=dict(tilt=.14*ramp(t,0,.8),look=(.2,1),reach={'l':(-.14,-.31),'r':(.19,-.34-.14*ramp(t,.5,1.29))}))
            f.seat('TOOTH_OMAR','right',emo='laugh')
            def tooth(c):
                T.food(c,'cheese',1490,962,1.81,plate=False)
                for x in (1484,1496):oval(c,x,891,10,13,'fffef4',2)
            f.put(1220,tooth)
        elif n==18:q.insert(f,summers)
        elif n==19:
            def monday(c,t):
                grad(c,-650,-380,1300,760,'76848c','d7caba')
                box(c,-630,-302,663,271,'365660',8,9)
                box(c,64,-250,575,73,'946148',6,5)
                for x,col in [(174,'489554'),(408,'935954')]:
                    box(c,x-30,-249,60,68,col,7,3)
                    oval(c,x,-204,11,11,'e3ccb5',3)
                box(c,337,-173,155,259,'83364b',42,6)
                line(c,[(410,-197),(410,61)],'d6997e',6)
                rect(c,-650,123,1300,250,'826354')
                for x,name in [(-251,'BEN'),(185,'OMAR')]:
                    for dx in (-102,102):box(c,x+dx-9,-48,18,280,'454558',5,4)
                    box(c,x-123,-106,246,126,'bb7542',22,6)
                    box(c,x-129,87,258,40,'975831',9,6)
                    for dx in (-169,169):box(c,x+dx-13,132,26,213,'4c4953',4,5)
                    box(c,x-185,102,370,105,'915335',7,5)
                    box(c,x-194,46,388,81,'e0a25e',12,5)
                    box(c,x-85,138,170,53,'f9edc8',5,3)
                    T.text(c,x,164,name,143,38)
                box(c,-367,55,213,45,'284d96',6,4)
                line(c,[(-333,66),(-205,66)],'fbcb71',7)
            q.insert(f,monday)
        elif n==21:
            f.on(B,at='left',emo='holding',over=dict(look=(.4,1),reach={'r':(.16,-.46-.24*(1-ramp(t,.12,1.1)))}))
            def board(c):
                box(c,882,937,386,76,'bc7541',12,5)
                box(c,914,925,129,49,'e39a48',9,3)
                box(c,922,922,114,44,'ffeab3',8,2)
                box(c,1061,926,101,48,'ffb833',6,2)
                rect(c,1108,826,36,84,'3c3542')
                box(c,1051,900,150,24,'3c3542',5,3)
                clock(c,1126,796,'21:10')
            f.put(1400,board)
        elif n==22:
            q.CHEESE(f)
            f.put(2040,lambda c:clock(c,1490,485,'23:10'))
        elif n>=24:
            f.put(1360,lambda c:q.FX.snow(c,0,0,t,1350,2400,.39,night=1))
            f.opts.update(tracks=12 if n>24 else int(12*ramp(t,0,3.5)))
            if n==24:
                k=s.scale(1040)
                x,p,_=A.Walk(B,155,1140,k,0).at(t)
                p.update(C.wardrobe(B,f.version(B)))
                f.actor(B,1040,lambda c:T.carry(c,B,'box',x,1040,t,1,k,p=p,label=q.cast.EMPTY))
            elif n==26:f.put(1030,lambda c:q.finger(c,1118-132*ramp(t,.05,.96),633,.16,s=.86))
            elif n==27:
                f.on(B,at=(1190,1040),d=-1,emo='holding',over=dict(look=(-1,.7),reach={'l':(-.28,-.67+.37*ramp(t,.43,1.32))}))
            elif n==28:leaving(f)

# Each of thirteen hand-held summer prints contains the same two boys.
# Their scale, floor and image edges belong to each print, not the room.
WAIVE={k:{'c09_18'} for k in ('DOUBLE_DRAW','EXTRA_TWICE','DEPTH_SCALE','FEET_OFF_FLOOR','HEAD_EDGE','CUT_JUMP')}
# The final hold belongs to the box left on the step after Ben runs away.
WAIVE['EMPTY_EDGE']={'c09_28'}
# The headmaster does the worm: the body travels along the floor without steps, as the dance does.
WAIVE.setdefault('SLIDE_NO_STEPS',set()).add('c09_4')
