"""Friday. The last false fine, the accident and the beam."""
import math
import hv_kit as q
from hv_kit import Frame, ramp, bell, oval, line, box, A, M
CUTS, WAIVE, AIR, NEW_TIME = [], {}, set(), set()
B,O,R="BEN","OMAR","ROSIE"

def sequence(lid,stage,draw,views,cues=(),sweeps={}):
    beats=[]
    for i,view in enumerate(views):
        name='c04_'+lid+'_'+str(i+1)
        globals()[name]=lambda s,i=i:draw(s,i,s.u,s.u/s.shot.duration)
        key=stage[i] if isinstance(stage,list) else stage
        beats.append(q.cut(key,name,view,'full' if view=='wide' else 'medium',
                           lid[0]!='n',sweep=sweeps.get(i)))
    CUTS.append(('c04_'+lid,beats,[(word,(i+1)/len(views)) for i,word in enumerate(cues)]))

def reach(s,who,at,**targets):
    x,y=s.xy(at)
    return lambda p:A.touch(p,who,x,y,s.scale(y),**targets)

F='hv_field:day'
K='hv_kitchen:day'
TEAM=q.cast.TEAM
def fans(s,mood):
    s.crowd(646,2250,766,822,2,5,states=mood,seed=42,people=q.cast.PUPILS)

def tumble(c,t):
    # Team flies into the hedge in order, feet turning up as heads disappear.
    for j,w in enumerate(TEAM):
        a=ramp(t,.04*j,.04*j+.83)
        x=(222+124*j)*(1-a)+(48+49*j)*a
        y=(984+j*8)*(1-a)+912*a-(195+11*j+116*(j%2))*math.sin(math.pi*a)
        with q.local(c,x,y):
            c.translate(0,-207)
            c.rotate(-a*(2.75+.58*math.sin(3*j)))
            M.draw(c,'pull',w,0,207,t+j*.13,1,.89,over=dict(emo='shock',no_shadow=True,_mq_air=True))
    q.P.hedge(c,-95,566,963,317,'45794c')
    for j in range(33):
        k=ramp(t,.55+.016*j,1.4+.02*j)
        if 0<k<1:
            oval(c,67+j*22+82*k*math.sin(j),780-226*math.sin(math.pi*k),9,4,'79ae50')

def tug(s,i,t,u):
    n=s.shot.line['id']
    now=s.t-s.shot.line['t0']
    release=n=='c04_n3' and i==2
    sneeze=n=='c04_n3' and i==1
    with Frame(s,sink=.6) as f:
        fans(s,'gasp' if release else 'watch')
        if release:
            f.put(920,lambda c:tumble(c,t))
        else:
            for j,w in enumerate(TEAM):
                x,y=222+124*j,984+j*8
                h=q.K.height(w,s.scale(y))
                f.on(w,'pull',(x,y),1,t=now+j*.13,over=reach(s,w,(x,y),l=(x+.055*h,783+x*.024),r=(x+.157*h,785+x*.024)))
        a=bell(t,f.said('sneeze')-.12,f.said('sneeze')+.46) if sneeze else 0
        b=bell(t,f.said('with')-.22,f.said('sandwich')+.78) if n=='c04_n1' and i==2 else 0
        def bite(p):
            return A.touch(dict(p,emo='neutral',blink=max(.32,a),face_roll=-.24*a,mouth=.65*a+.24*b,
                                motion_yaw=-.22,face_yaw=-.47),B,1940,1100,s.scale(1100),
                           l=(1820,829+105*a),r=(1935+100*a,836-33*b))
        f.on(B,'idle','ben',-1,over=bite)
        def grips(c):
            r=s.rigs[B]
            pts=[(w,l) for w in TEAM if w in s.rigs for l in ('l','r')]+[(B,'l')]
            if release:
                k=ramp(t,0,.72)
                q.rope(c,[(110+j*84,790+5*j*k+93*math.sin(.42*j+6*t)*(1-k)+214*k) for j in range(21)],16)
            else:
                q.rope(c,[(-20,782),*sorted(s.rigs[w]['hands'][l] for w,l in pts)],17)
            for w,l in pts:q.fist(c,w,s.rigs[w],l)
            f.mark(c,r)
            x,y=r['hands']['r']
            q.sandwich(c,x-24,y-23,.92,int(n!='c04_n1' or (i==2 and t>f.said('sandwich')+.09)),-.11)
            q.grasp(c,B,r,'r',-1)
        f.put(1150,grips)
sequence('n1',F,tug,[q.FIRST_CAM,(1510,894,1.49),(1920,761,1.82)],['one rope','and you'],{0:'forward'})
def breakfast(s,i,t,u):
    if not i:return tug(s,i,t,u)
    with Frame(s,memory=True,number=50,fine=False if i==1 else None) as f:
        f.on('MOM','point' if i==1 else 'idle',(1000,1290),emo='sad')
        f.on(B,at=(1470,1280),d=-1,emo='sad',over=dict(blink=.24+.7*bell(u,.2,.92),face_roll=.17*bell(u,.2,.92)))
sequence('n2',[F,K,K],breakfast,[(1830,833,9.2),(1220,927,1.63),(1320,1010,1.19)],['it happened','mom'],{1:'back'})
sequence('n3',F,tug,[q.FIRST_CAM,(1885,792,2.38),'wide'],['then','eleven'],{0:'forward'})

def friends(s,i,t,u):
    n=s.shot.line['id']
    cheer=n=='c04_n4' and i==0
    hug=n=='c04_n4' and i==1
    laugh=n=='c04_n5'
    speak=n=='c04_o1'
    with Frame(s,sink=.6) as f:
        # Low sightline clears the spectators above the dialogue tail.
        if not (cheer or hug):f.put(0,lambda c:(c.save(),c.translate(0,-78)))
        fans(s,'cheer' if cheer or hug else 'watch')
        if not (cheer or hug):f.put(899,lambda c:c.restore())
        drop=ramp(t,.18,.84) if cheer else 1
        a=0 if cheer else ramp(t,f.said('throw')-.26,f.said('arm')+.18) if hug else 1
        release=ramp(t,f.said('get')-.06,f.said('off')+.25) if speak else 0
        a*=1-release
        wince=bell(t,f.said('sound')-.1,f.said('sound')+.24) if n=='c04_n6' else 0
        # His friend notices half a second later.
        stop=f.said('stops') if laugh else 0
        def reaction(w):
            smiling=cheer or hug or (laugh and t<stop+(.5 if w==B else 0))
            if smiling:
                return q.own_mouth(dict(emo='laugh',mouth=.8+.2*math.sin(t*10+(w==B)),
                            face_roll=(.08 if w==O else -.08)*a),1,.98,width=1.42,tongue=.6)
            pose=dict(emo='cry' if w==O else 'sad',
                      look=(.6,.44) if w==O else (-.85,.25),
                      blink=wince if w==O else 0,face_roll=.14*wince if w==O else -.08)
            if w==O:
                pose['mouth']=f.voice(O) if speak else .29+.32*wince
            else:
                pose['mouth']=.34 if laugh else .13
            return q.own_mouth(pose,-.72,pose['mouth'],width=.91)
        if cheer:
            f.walk(O,(585,1100),(1790,1100),.06,gait='run',over=reaction(O))
            def celebrate(p):
                return A.touch(dict(p,**reaction(B)),B,1940,1100,s.scale(1100),
                               l=(1820+63*drop,829+130*drop))
            f.on(B,'idle','ben',-1,over=celebrate)
        else:
            f.arm_around(B,O,(1865,1100),-1,amount=a,over={w:lambda p,w=w:q.seal(w,p,reaction(w)) for w in (B,O)})
        def lunch(c):
            if drop<1:
                x,y=s.rigs[B]['hands']['r']
                q.sandwich(c,x+(2110-x)*drop,y+(1104-y)*drop,.92,1,-.11)
            else:q.sandwich(c,2110,1104,.92,1,-.11)
            q.rope(c,[(942,1024),(1395,1086),(1670,1130),(1750,1160)],15)
        f.put(1152,lunch)
sequence('n4',F,friends,[(1650,849,1.36),(1860,772,2.9)],['when'])
sequence('n5',F,friends,[(1860,738,4.1)])
sequence('n6',F,friends,[(1850,731,4.65)])
sequence('o1',F,friends,[(1842,718,4.02)])

def ambulance(s,i,t,u):
    from types import SimpleNamespace
    opening=1 if i<2 else 1-ramp(t,0,.64)
    load=bell(u,.07,.95) if i==1 else 0
    depart=ramp(t,.73,s.shot.duration+.13) if i==2 else 0
    def vehicle(c):
        q.P.asphalt(c,dict(tod='day'))
        c.save()
        c.translate(1200+650*depart,1100-273*depart)
        k=1-.74*depart
        c.scale(k,k*(1-.075*load))
        c.translate(-1200,-1100)
        q.P.ambulance(SimpleNamespace(ctx={'mid':c}),{},background=False)
    with Frame(s,opening=opening,flash=1) as f:
        f.put(0,vehicle)
        # the same size as his friend, a step further away
        f.put(930,lambda c:(c.save(),c.translate(1350,1044),c.scale(1.33,1.33),c.translate(-1350,-1010)))
        f.put(1051,lambda c:c.restore())
        f.seat(O,'bench',d=-1,emo='sad',over=dict(reach={'l':(.035,-.51),'r':(.09,-.43)}))
        f.put(1052,lambda c:c.restore())
        def board(p):
            p=A.touch(p,B,910,1180,s.scale(1180),r=(1040-66*depart,913+153*depart))
            return dict(p,ankles={'l':(-.1,-.039),'r':(.104,-.039-.23*load)})
        f.on(B,at=(910,1180),emo='sad',over=board)
sequence('n7','hv_ambulance:day',ambulance,[(1190,838,1.29),(1150,885,1.42),'wide'],['you want','but'])

H='hv_hall:dusk'
C='hv_cellar:dusk'
def parked(c):
    q.plank(c,576,1160,.87,-1)
    q.plank(c,637,1164,.87,1)

def stairs(s,i,t,u):
    with Frame(s) as f:
        f.put(1120,parked)
        if not i:
            f.walk(B,(650,1110),(1200,1110),.1,gait='sad_walk',emo='sad')
            return
        first=ramp(u,0,.74) if i==1 else 1
        second=0 if i==1 else ramp(t,0,f.said('fine',1))
        third=0 if i==1 else ramp(t,f.said('third')-.49,f.said('third')+.05)
        drop=0 if i==1 else ramp(t,f.said('third'),f.said('third')+.41)
        if drop:f.options['state']='hole'
        def climb(c):
            c.save()
            c.rectangle(785,0,830,959 if drop else 1116)
            c.clip()
            scale=s.scale(1110)
            h=q.K.height(B,scale)
            y=1110-42*first-74*second-69*third
            left=1110-151*second-19*bell(second,0,1)
            right=1110-82*first-138*third-16*bell(first,0,1)-24*bell(third,0,1)
            def feet(p):
                return dict(ankles={'l':(-.104,(left-y)/h-.039),'r':(.104,(right-y)/h-.039)},
                            emo='shock' if drop else 'sad',look=(.12,.75),no_shadow=True,
                            lean=.083*(first-2*second+2*third),_mq_air=True)
            rig=M.draw(c,'idle',B,1200,y+590*drop,t,-1,scale,wear=dict(view='back'),over=feet)
            f.mark(c,rig)
            c.restore()
        f.put(1180,climb)
sequence('n8',H,stairs,[(1010,839,1.18),(1200,1050,2.9),(1200,819,1.26)],['the first','the second'])

def cellar(s,i,t,u):
    n=s.shot.line['id']
    peeking=n=='c04_r1' or (n=='c04_n9' and i) or (n=='c04_n10' and not i)
    crack=ramp(t,Frame(s).said("it's"),Frame(s).said('other')+.32) if n=='c04_n10' and not i else float(n=='c04_n10')
    with Frame(s,crack=0) as f:
        if peeking:
            def overhead(c):
                q.P.timber(c,0,0,2400,61,'bc7648')
                with q.local(c,0,31):
                    c.scale(1,.55)
                    c.translate(0,-448)
                    q.P.moves['hv_cellar'](lambda z,draw:draw(c),t,None,crack)
            f.put(600,overhead)
            def sister(c):
                reveal=ramp(t,f.said('rosie')-.45,f.said('rosie')+.23) if n=='c04_n9' else 1
                c.save()
                c.rectangle(1103,36,194,153)
                c.clip()
                y=518+232*(1-reveal)
                r=M.draw(c,'talk' if n=='c04_r1' else 'idle',R,1200,y,t,-1,1.46,
                         over=dict(emo='surprise',look=(0,.81),mouth=max(.21,f.voice(R)),_mq_air=True))
                s.rigs[R]=r
                c.restore()
            f.put(580,sister)
        else:
            def letter(c,r):
                q.envelope(c,1200,955,.48,'pocket')
            f.on(B,at='below',emo='shock' if n=='c04_n9' else 'cry',after=letter,
                 over=dict(look=(0,-.89),blink=bell(u,.43,.59),mouth=.12*(1-ramp(u,.2,.39))) if n=='c04_n9' else
                      q.own_mouth(dict(look=(0,-.89),blink=bell(u,.43,.59)),-.68,.6*bell(u,.08,.46)))
            if n=='c04_n9':
                for d in (-1,1):
                    f.put(1160,lambda c,d=d:haze(c,1200+d*(95+100*u),1138-55*u,t))
sequence('n9',C,cellar,[(1200,870,1.47),(1200,252,1.98)],["there's"])
sequence('r1',C,cellar,[(1200,181,3.52)])
sequence('n10',C,cellar,[(1060,352,1.32),(1200,751,4.62)],['and for'])
PAN={'c04_n10_1':(283,-55,1.01)}
def leaving(s,i,t,u):
    with Frame(s,envelope_on=False) if not i else Frame(s) as f:
        if not i:
            def seam(c):
                pts=[(824+j*53,1200-11*j+18*math.sin(3*j)) for j in range(22)]
                c.save();c.rectangle(0,0,2400,1350)        # the boards crack, the rug on top of them does not
                c.save();c.translate(1220,1240);c.scale(566,142);c.arc(0,0,1,0,math.tau);c.restore()
                c.set_fill_rule(q.cairo.FILL_RULE_EVEN_ODD);c.clip()
                line(c,pts[:2+int(20*ramp(u,.05,.86))],q.INK,7);c.restore()
            f.put(992,seam)
            f.on(R,at='door',d=-1,emo='sad',over=dict(look=(-.35,.8)))
        else:
            f.on(R,at='rosie',d=-1,emo='sad')
            walk=f.walk(B,(966,1160),(603,1160),.02,gait='walk',emo='sad',over=dict(look=(.85,-.4)))
            f.put(1120,parked)
sequence('n11',['hv_bedroom:dusk',H],leaving,['wide','wide'],['the next'])

def haze(c,x,y,t):
    with q.local(c,x,y):
        c.scale(2,.61)
        g=q.cairo.RadialGradient(0,0,0,0,0,111)
        g.add_color_stop_rgba(0,1,.83,.6,.52*(1-ramp(t,0,1.25)))
        g.add_color_stop_rgba(1,1,.8,.5,0)
        c.set_source(g)
        c.paint()
# Low shoe insert excludes the head. The fall takes Ben through the
# bottom of the frame behind the broken tread.
WAIVE['HEAD_EDGE']={'c04_n8_02','c04_n8_03'}
# This is a macro of the ink on the rope hand, below his chin.
WAIVE['HEAD_EDGE'].add('c04_n2_01')
