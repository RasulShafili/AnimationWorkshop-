"""Tuesday to Thursday. All action clocks relative to word-cut shots."""
import math
import hv_kit as q
from hv_kit import Frame, ramp, bell, oval, line, box, A, M
CUTS, WAIVE, AIR, NEW_TIME = [], {}, set(), set()
B,O,R="BEN","OMAR","ROSIE"

def sequence(lid,stage,draw,views,cues=(),sweeps={}):
    beats=[]
    for i,view in enumerate(views):
        name='c03_'+lid+'_'+str(i+1)
        globals()[name]=lambda s,i=i:draw(s,i,s.u,s.u/s.shot.duration)
        key=stage[i] if isinstance(stage,list) else stage
        beats.append(q.cut(key,name,view,'full' if view=='wide' else 'medium',
                           lid[0]!='n',sweep=sweeps.get(i)))
    CUTS.append(('c03_'+lid,beats,[(word,(i+1)/len(views)) for i,word in enumerate(cues)]))

def reach(s,who,at,**targets):
    x,y=s.xy(at)
    return lambda p:A.touch(p,who,x,y,s.scale(y),**targets)

def bathroom(s,i,t,u):
    off=[0,ramp(u,.06,.72),1-ramp(u,0,.32)][i]
    state=['280','0' if off>.35 else '280','0' if off>.4 else '280' if u<.47 else 'Err' if u<.84 else 'dead'][i]
    with Frame(s,state=state) as f:
        def socks(c):
            for d in [-1,1]:
                with q.local(c,1200+d*(313+105*off),851+805*off,1,d*.09):
                    oval(c,10,22,133,263,'28303b',a=.22)
                    box(c,-122,-235,244,503,'fff4dd',117,9)
                    line(c,[(-111,-119),(0,-105),(111,-119)],'dd8053',19)
                    box(c,-128,61,256,566,'303851',51,8)
                    box(c,-137,54,274,77,'464a64',24,8)
        f.put(1200,socks)
sequence('n1','hv_scale:day',bathroom,[(1200,669,1.08),'wide',(1200,590,1.12)],['you get off','you get on'],{0:'forward'})

Y='hv_yard:day'
def yard(s,i,t,u):
    name=s.shot.line['id'][4:]
    pulse=bell(t,.4,.74)+bell(t,.86,1.2)
    opts={}
    if name=='n3':opts=dict(value=700 if i else 700,jump=(1.6*bell(t,0,.64)-.44*bell(t,.64,1.22)+.11*bell(t,1.22,1.72)) if not i else 0,tap=pulse if i==2 else 0)
    if name=='n2' and not i:opts=dict(value=140+140*ramp(t,.58,1.1))
    with Frame(s,**opts) as f:
        if name=='n3' and i==0:return
        if i==1:
            f.hand(1090,775,3.6,write=ramp(t,.06,min(1.25,s.shot.duration*.81)) if u<.86 else None)
            return
        if name=='n2': f.walk(B,(756,1090),'scale',0)
        else:f.on(B,'talk' if name=='b1' else 'idle','scale',emo='sad' if name!='n3' else 'shock')
        if i==2:
            f.on(O,at=(1750,1040),d=-1,emo='shock',over=reach(s,O,(1750,1040),l=(1635-36*pulse,650-56*pulse)))
        else:f.on(O,'point' if name=='n2' else 'talk' if name=='o1' else 'idle','omar',-1,emo='focused')
sequence('n2',Y,yard,['pair',(1160,706,1.09)],['he writes'])
sequence('o1',Y,yard,[(1210,802,2)])
sequence('b1',Y,yard,[(1150,862,1.37)])
sequence('n3',Y,yard,['dial',(1160,706,1.09),(1620,631,1.72)],['times','omar'])

H='hallway:day+lockers'
def bump(s,i,t,u):
    intro=s.shot.line['id']=='c03_n4'
    past=i==0 and not intro
    hit=Frame(s).said('bumps',0 if past else 1)
    k=t-hit
    rush=ramp(k,-.48,.05) if not intro else .26
    bounce=ramp(k,.06,.38) if not intro else 0
    bx=1040-192*bounce if past else 1040
    ox=1530-346*rush+(-141*bounce if past else 260*bounce)
    with Frame(s,memory=True,number=None if past else 5,dent=1 if i==2 else ramp(bounce,.79,1) if i==1 else 0) as f:
        if i==2:
            f.on('BROCK','lie',(1720,1150),1,seat=(1490,1150),emo='sad',over=dict(blink=.95))
            f.walk(B,(1040,1240),(1140,1240),.5,emo='happy')
        else:
            f.on(B,at=(bx,1070),emo='shock' if past or intro else 'happy',
                 over=dict(face_roll=-.2*bell(k,0,.52),look=(.7,0)))
            f.on('BROCK','idle',(ox,1060),-1,emo='shock' if not past and bounce else 'happy',
                 over=dict(lean=-.13*rush+.39*bounce,look=(-.65,0)))
sequence('n4',H,bump,[(1220,855,1.65)])
sequence('n5',H,bump,[(1140,795,1.46),(1230,806,1.54),(1370,957,1.26)],['today','then'],{0:'back',1:'forward'})

D='hv_bedroom:dusk'
def hoodie(c,x,y,k,rot):
    with q.local(c,x,y,k,rot):
        oval(c,0,-46,65,56,'2265c5',q.INK,5)
        oval(c,0,-48,46,34,'1a417d')
        box(c,-77,-41,154,124,'3886ef',19,5)
        for d in [-1,1]:
            line(c,[(d*72,-18),(d*82,34),(d*31,59)],q.INK,47)
            line(c,[(d*72,-18),(d*82,34),(d*31,59)],'2871d7',38)
            line(c,[(d*13,-37),(d*18,2)],'ffffff',4)
def laundry(s,i,t,u):
    a=ramp(t,Frame(s).said('throws')-.13,Frame(s).said('throws')+.62) if i==0 else 1
    with Frame(s) as f:
        f.on(B,at=(1120,1190),over=reach(s,B,(1120,1190),r=(1250,974)),emo='sad' if i else 'happy')
        if i==2 and u>.45:
            f.walk(R,(1620,1130),(1910,1130),s.shot.duration*.45,emo='sad')
        else:
            f.on(R,at=(1620,1130),d=-1,emo='happy' if not i and a<.5 else 'sad',
                 over=reach(s,R,(1620,1130),l=(1490,923+134*a)))
        def toss(c):
            x,y=s.rigs[B]['hands']['r']
            rx,ry=s.rigs[R]['hands']['l']
            hoodie(c,x*a+rx*(1-a)+61*(2*a-1),y*a+ry*(1-a)+20-195*math.sin(math.pi*a),.94,.4*math.sin(6.28*a))
            q.grasp(c,B if a>.5 else R,s.rigs[B if a>.5 else R],'r' if a>.5 else 'l',1 if a>.5 else -1)
        f.put(1300,toss)
def desk(s,i,t,u):
    with Frame(s) as f:
        if i:
            f.on(B,at=(1080,1100),emo='sad',over=reach(s,B,(1080,1100),r=(1190+29*bell(u,0,.75),825)))
sequence('n13',D,laundry,[(1370,908,1.49),(1400,852,2.64),(1655,836,2.12)],['she looks','and she'])
sequence('n14',D,desk,['letter',(1195,812,2.12)],["you don't"])

K='hv_kitchen:day'
S='hv_hill:storm'
def storm(s,i,t,u):
    with Frame(s,fine=None if i==1 else False,memory=True,number=5 if i==0 else 20) as f:
        if i<2:
            f.on('MOM','point' if i==0 else 'idle',(1000,1290),1,emo='sad')
            f.on(B,at=(1470,1280),d=-1,emo='sad',
                 after=lambda c,r:q.envelope(c,1470,1091,.46,'pocket'))
        elif i==2:
            f.hand(1130,785,3.15)
            f.put(1220,lambda c:q.spoon(c,1715,981,1.15,0))
        else:
            f.on(B,at='stop',emo='shock',over=dict(la=(-.82,-.3),ra=(.82,.3)))
            for j,w in enumerate(q.cast.GRANS):
                x,y=[(1450,1060),(1850,1100),(1254,1180)][j]
                d=1 if j!=1 else -1
                k=ramp(u,.05+j*.18,.33+j*.18) if i==4 else 0
                px=x-d*110*(1-k)
                f.on(w,at=(px,y),d=d,emo='shock',over=reach(s,w,(px,y),**{('r' if d>0 else 'l'):(px+d*152,900+25*(j==2))}))
sequence('n6',[K]*3+[S]*2,storm,[(1220,985,1.22),(1320,1035,1.21),(1170,724,1.26),'wide',(1560,869,1.85)],["you're",'times','a storm','three'],{0:'forward'})

P='hv_park:day'
def boards(s,i,t,u):
    n=s.shot.line['id']
    holes=n=='c03_n8' and not i
    with Frame(s,prints=7+int(u>.49) if holes else 8,doors=not holes,memory=True) as f:
        if holes:
            f.walk(B,(1350,1201),(1590,1201),.63,emo='sad')
        elif n=='c03_n9':
            if i:
                f.on(O,'idle',(905,1140),1,emo='smile')
                f.on(B,at=(1820,1190),d=-1,emo='happy')
            else:
                f.walk(B,(1220,1190),(1820,1190),0,emo='happy')
                f.on(O,'point',(905,1140),1,emo='focused')
        else:
            f.on(B,at=(1260,1150),d=-1,emo='sad')
            if i:f.on(O,'kneel',(1075,1165),1,over=reach(s,O,(1075,1165),r=(1210,1135-28*bell(u,.31,.64))),after=lambda c,r:q.rope(c,[r['hands']['r'],(1207,1154)],7))
            else:f.on(O,'talk',(905,1140),over=dict(la=(-.84,-.6),ra=(.88,.51)),emo='happy')
sequence('n8',P,boards,['prints',(1180,942,1.36)],['so omar'])
sequence('o2',P,boards,[(1125,916,1.29)])
sequence('n9',P,boards,[(1370,972,1.13),(1390,959,1.18)],['but'])

V='hv_hill:day'
Z='hv_zoo:day'
def crossing(s,i,t,u):
    lid=s.shot.line['id']
    moving=lid=='c03_n10'
    crowded=lid=='c03_b2' or (not moving and i==1)
    x=([80+765*u,845+447*u,1292+230*(1-(1-u)**2)][i] if moving else 1522)
    with Frame(s) as f:
        def van(c):
            with q.local(c,x,1065+(x-1522)*.18,1,.18-.04*(bell(t,0,.63) if not moving and i==0 and not crowded else 0)):
                q.OB.van(c,-527,0,211,view='side',wheel_angle=x/74)
        f.put(1057,van)
        if moving and i==0:f.walk('DRIVER',(-280,1079),(1220,1079),2.36,gait='run',emo='shock',over=lambda p:dict(reach={**p.get('reach',{}),'r':(.18,-.57)}))
        if moving and i<2:
            f.on(B,at=(1875,1080),d=-1,emo='shock')
        elif moving:
            f.walk(B,(1875,1080),'stop',0,emo='focused',over=dict(la=(-1.38,-.23)))
        else:
            def stop(p):
                k=bell(t,1,2.1) if not crowded else 0
                return A.touch(dict(p,lean=-.19*k,face_roll=-.15*k),B,1650,1080,s.scale(1080),l=(1520,905),r=(1542,953))
            f.on(B,'talk' if lid=='c03_b2' else 'idle','stop',-1,over=None if crowded else stop,emo='sad')
        for j,w in enumerate(q.cast.PUPILS[:2]):
            f.on(w,at=(2160+j*195,1140-j*42),d=-1,emo='shock')
        if crowded:
            # Keep the tall driver at bumper depth, clear of the door shoes.
            run=A.Walk("DRIVER",420,1190,.84*s.scale(1058),0,"run")
            def driver(c):
                asking=lid=="c03_b2"
                s.rigs["DRIVER"]=run.draw(c,1058,run.t1+t if asking else t,
                    over=dict(emo="sad" if asking else "surprise",look=(.74,.1)))
            f.put(1058,driver)
            w=q.cast.TOWN[3]
            if lid=="c03_b2":f.on(w,at=(1975,1060),d=-1,emo="sad")
            else:f.walk(w,(2645,1060),(1975,1060),.12,gait="run",emo="shock")
sequence('n10',V,crossing,['wide',(1535,836,1.15),(1610,894,1.26)],['straight','you step'],{0:'forward'})
sequence('n11',V,crossing,[(1390,850,1.25),(1630,858,1.34)],['everybody'])
sequence('b2',V,crossing,[(1620,858,1.61)])
def zoo(s,i,t,u):
    if not i:
        with Frame(s) as f:f.hand(1110,760+150*(1-ramp(u,0,.38)),3.52)
    else:
        with Frame(s,set_live=i==1,mode='idle') as f:
            if i==1:f.walk(B,(201,1190),'approach',.17)
            else:
                # Freeze the seesaw rig. The elephant glances down at Ben, then back.
                q.P.seesaw(s.put,0,'day','panic')
                def eyes(c):
                    glance=ramp(t,.76,.92)-ramp(t,2.36,2.51)
                    with q.local(c,2020,425,.59):
                        c.translate(-97,-388)
                        c.rotate(-.15)
                        for ex in (-83,83):
                            x,y=ex-18*glance,9+21*glance
                            q.P.oval(c,ex,12,38,47,'ffffff',4)
                            q.P.oval(c,x,y,15,21,q.INK,0)
                            q.P.oval(c,x-6,y-9,6,7,'ffffff',0)
                f.put(1161,eyes)
                f.seat(B,'low','table',t=0,emo='neutral',
                       over=dict(face_yaw=0,motion_yaw=0,blink=.43,look=(0,0),mouth=0))
sequence('n12',[V,Z,Z],zoo,[(1140,720,1.16),'wide','wide'],["there's","elephants"])

# Brock's shoulder charge knocks Ben sideways, then the same impact
# skids Brock backwards. The storm sweeps three pairs of planted shoes.
WAIVE["SLIDE_NO_STEPS"]={"c03_n5_01","c03_n5_02","c03_n6_05"}
# The sweep from an earlier morning resets the charge on Tuesday.
WAIVE["CUT_JUMP"]={"c03_n5_02"}

# Deliberate deadpan hold requested by the lead. Only the elephant looks down.
WAIVE["FROZEN"]={"c03_n12_03"}
