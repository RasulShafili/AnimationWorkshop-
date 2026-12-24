"""Sunday queue through Tuesday's unanswered request."""
import math
import sm_kit as q
import sm_memes as G
from sm_kit import Frame,ramp,K,P
from sm_places import oval,line,box,poly
CUTS,WAIVE,AIR,NEW_TIME=[],{},set(),set()
S,H,D='sm_street:day','sm_harbour:day','sm_kitchen:dusk'
B,M,O='BEN','MOM','OMAR'
def seq(lid,j,keys,views,*words):
    beats=[]
    for i,cam in enumerate(views):
        n=j+i
        name='service_'+str(n)
        globals()[name]=lambda s,n=n:draw(s,n,s.u,s.u/s.length)
        beats.append(q.cut(keys[i] if isinstance(keys,list) else keys,name,cam,'close' if cam[2]>2 else 'medium',lid[0]!='n',tear=n==76))
    CUTS.append(('c04_'+lid,beats,[(w,(i+1)/len(views),-.34 if w in ('and you','you look') else -.6 if w=='click' else 0) for i,w in enumerate(words)]))
seq('n1',70,S,[(1100,810,1.98),(1200,675,.8)],"there's")
seq('n2',72,S,[(723,832,1.39),(690,756,2.02),(1250,855,1.47)],'so','omar')
seq('n3',75,[S,S,'sm_street:dusk'],[(1200,675,.86),(1220,674,.89),(1200,675,.94)],'by','four')
def draw(s,j,t,u):
    if j<75:
        with Frame(s,length=0 if j in (72,73) else 3,neighbor=False) as f:
            if j==70:
                def door(c):
                    x=520-718*ramp(u,.01,.65)
                    box(c,x,40,682,1400,'97452d')
                    box(c,x+66,166,550,1070,'bc6640')
                    oval(c,x+601,855,32,32,'ffb637')
                f.put(1400,door)
            if j==71:
                def goose(c,r):
                    x,y=r['hands']['r']
                    G.E4(c,x+46,y,u,.37)
                f.on('FISHER',at=(1560,1250),over=dict(reach={'r':(.31,-.36)}),after=goose)
            if j in (72,73):
                f.put(1030,lambda c:(c.set_source_surface(P.queue(3),1020,642),c.paint()))
                def dolly(c,r):
                    x,y=r['hands']['l']
                    line(c,[(x,y),(x-32,1098),(x+78,1098)],'445452',13)
                    oval(c,x-35,1113,34,22,'333041',3)
                    oval(c,x-35,1113,14,12,'df9254',2)
                f.on('PIANO',at=(874,1142),d=-1,emo='sad',after=dolly,over=dict(reach={'l':(-.31,-.48)}))
                f.on(B,at=(491,1080),emo='smile',over=dict(arms_front=True,reach={'r':(.3,-.54+.15*ramp(u,.2,.7))}),
                     after=(lambda c,r:q.ticket(c,*r['hands']['r'],.135,1)) if j==72 else None)
            if j==74:
                def red(c,r):
                    x,y=r['hands']['l']
                    poly(c,[(x-34,y),(x+47,y),(x+65,y+132),(x-60,y+122)],'fff0ca')
                    P.machine(c,x-27,y,1.17)
                f.walk(O,(1460,1150),(1030,1150),t0=0,emo='happy',over=dict(arms_front=True,reach={'l':(-.26,-.34)}),after=red)
    elif j<=77:
        with Frame(s,neighbor=False) as f:
            def paper(c):
                box(c,-10,818,2450,555,'b76a45')
                P.machine(c,576,900,3.15)
                k=min(5,int(u*6))
                n=1 if j==75 else 412 if j==77 else (58,127,196,249,318,387)[k]
                y=649+65*(1-ramp(u,0,.28)) if j==75 else 640 if j==76 else 640
                x=1460
                skin,sleeve,rot='eec09a','81365a',0
                if j==76:
                    # A new customer every beat: the ticket is snatched up and away.
                    v=u*6-k
                    pull=ramp(v,.62,1)
                    skin,sleeve=[('8a5636','669542'),('f3c9a5','d16933'),('5f3a28','f8b638'),('eec09a','914576'),('b87850','246a53')][k%5]
                    x,y,rot=1460+900*pull,640+130*(1-ramp(v,0,.3))-420*pull,.35*pull
                if j==77:
                    x,rot=1500+30*ramp(u,.4,1),.05
                with q.local(c,x,y,1,rot):
                    q.ticket(c,0,0,.94,n,None if j==75 and t>=f.said('heavy')+.35 else ('','',''))
                    q.point(c,390,182,3,skin=skin,sleeve=sleeve,facing=-1)
                if j==77:
                    # The roll is empty: a bare cardboard core swings out of the slot.
                    with q.local(c,576,655,1,.12*math.sin(5*t)):
                        oval(c,0,0,64,64,'b98553',7)
                        oval(c,0,0,30,30,'5b3a2c',5)
                return
                q.ticket(c,x,y,.94,n)
                # Keep the two scheduling fields as labels. Only the load is a question.
                with q.local(c,x,y,.94):
                    for a,title in ((82,"Helper"),(266,"Day")):
                        c.set_source_rgb(1,234/255,201/255)
                        c.rectangle(-415,a-52,441,60);c.fill()
                        P.label(c,title,-394,a,51,P.ink,True,"Nunito","l")
                q.point(c,x+390,y+182,3,skin='eec09a',sleeve='81365a',facing=-1)
            f.put(1900,paper)
    elif j<82:loads(s,j,t,u)
    elif j<87:office(s,j,t,u)
    elif j<93:requests(s,j,t,u)
    else:kitchen(s,j,t,u)

seq('n4',78,[S,H,H+'+bridge',H+'+bridge'],[(1130,675,.83),(1200,660,.84),(1200,675,.8),(526,809,2.23)],'number nine','number thirty','and omar')
def post(f,x,y,n,k=1):
    def paint(c):
        box(c,x-11,y,22,1050-y,'865032')
        q.sign(c,x,y,k,n)
    f.put(903,paint)

def loads(s,j,t,u):
    n=(1,9,30,30)[j-78]
    with Frame(s,set_live=False,sign=n) as f:
        post(f,380 if j==78 else 265,442 if j>=80 else 508,n,.89 if j==79 else 1.06)
        if j==78:
            f.lift('piano',x=1270,h=494,g=1140,lift=ramp(t,0,.8),feeling='delighted')
            f.on('PIANO',at=(665,1090),emo='happy')
        elif j==79:
            def vessel(c,x,y):
                P.boat(c,0,-86,250)
                G.E5(c,300,-118,u,.44)
                for i in range(8):
                    oval(c,416+i*8,((i*43+t*293)%295)-32,5,12,'71d4eb',1)
            f.lift(vessel,h=389,g=1120,x=1250,feeling='delighted')
        else:
            a=ramp(t,f.said('she')-.66,f.said('up')) if j==80 else 1
            lift=.81+.19*a
            f.put(937,lambda c:P.bridge(c,lift))
            if j==80:
                y=940-1218*math.sin(.31*lift)+36
                f.lift('bridge',x=1890,g=1020,h=376,paint=False,contacts=[(1810,y)],d=1)
            def oil(c,r):
                x,y=r['hands']['r']
                box(c,x-24,y-44,64,73,'f48825',11)
                line(c,[(x+19,y-41),(x+69,y-66),(632,911)],'372c38',9)
                if j==81:oval(c,632,911+32*((t*3)%1),6,9,'643820',1)
            f.on(O,at=(418,1000),emo='focused',over=dict(arms_front=True,reach={'r':(.28,-.32)}),after=oil)

seq('n5',82,S,[(601,666,1.24),(684,660,1.45),(593,683,1.2),(1650,795,1.36),(561,653,1.36)],'somebody','mom','you look','and you')
def office(s,j,t,u):
    cue=Frame(s).said("stamp",int(j==86)) if j in (82,86) else s.length+1
    press=ramp(t,cue-.21,cue+.03)
    n=32 if j==86 and press>.92 else 31
    with Frame(s,length=3,number=n,neighbor=False,stamped=False) as f:
        if j==85:
            f.on("FISHER",at=(1081,1150),d=-1,emo="smile")
            def leave(c):
                with q.local(c,1300+1750*ramp(u,.02,.86),1190,.89):
                    P.bus(c,0,0)
            f.put(1450,leave)
            return
        if j==83:
            f.put(1043,lambda c:G.M9(c,490,884,u,.59))
        if j in (82,83,84,86):
            f.on('FISHER',at=(1081,1150),d=-1,emo='happy' if j==83 else 'smile',over=dict(reach={'l':(-.33,-.72)} if j==83 else {}))
        if j>=84:
            def food(c,r):
                x,y=r['hands']['r']
                for i,col in enumerate(('ae572b','a7cd52','ac3949','ffdb91')):
                    box(c,x-43,y-11*i,86,14,col,5,2)
            f.seat(M,'lunch','table',1,emo='sad' if j==86 else 'smile',over=dict(arms_front=True,reach={'r':(.21,-.46-.06*ramp(u,0,.55))}),after=food)
        def stamp(c):
            x,y=s.rigs[B]['hands']['r']
            q.ticket(c,x,941,.135,32 if j==86 else 31,stamped=press>.94)
            P.stamp(c,x,y+69,1)
        f.seat(B,'boss','table',1,emo='confident' if j==83 else 'focused',
               over=dict(arms_front=True,reach={'r':(.14,-.51+.072*press)}))
        f.put(1170,stamp)

# P.queue draws 13 people once into an offscreen surface at local y=452.
# Cache misses alone emit their feet and presence. The line remains onscreen.
for code in ('FEET_OFF_FLOOR','POP'):
    WAIVE[code]={'c04_n1_','c04_n2_','c04_n5_'}
# Q3 has a close green tee, different skin and stature, and stands
# behind the bespectacled Omar with his red dispenser.
WAIVE['LOOKALIKE']={'c04_n2_03'}

seq('n6',87,H+'+room',[(1200,675,.8),(1460,779,1.18),(1200,676,.81)],'then','where')
seq('n7',90,S,[(1200,675,.81),(1200,675,.81),(1350,650,1.17)],'so','he meant')
def requests(s,j,t,u):
    if j<90:
        with Frame(s,set_live=False,sign=106) as f:
            post(f,315,474,106)
            f.put(985,lambda c:P.piano(c,432,1000,230))
            w=q.A.Walk(M,665,1071,s.scale(1120))
            clock=w.t1*(ramp(u,.08,.82) if j==87 else 1 if j==88 else 1-ramp(u,.03,.8))
            x=w.at(clock)[0]+425
            y=1090-225*(ramp(u,0,.21) if j==87 else 1 if j==88 else 1-ramp(u,.77,.96))
            def dents(c):
                for a in (-290,290):
                    for b in (0,21):oval(c,1090+a,1084+b,27,9,'9a664f',1)
            f.put(992,dents)
            f.put(1091,lambda c:P.sofa(c,x,y,284))
            if j==88:f.put(1092,lambda c:G.M10(c,x,y-171,u,.78))
            def grip(p):
                return q.A.touch(dict(p,arms_front=True),M,x-425,1120,s.scale(1120),r=(x-332,y-58))
            f.put(1120,lambda c:s._keep(M,lambda:w.draw(c,1120,clock,over=q.acting(M,'exhausted',t,grip)))())
            f.on('SOFA',at=(2090,1110),d=-1,emo='happy' if j==89 else 'focused',over=dict(face_roll=.21*math.sin(t*2),reach={'l':(-.32,-.58+.14*ramp(u,.2,.66))}))
    else:
        with Frame(s,neighbor=False,sign=200) as f:
            post(f,380,502,200)
            f.put(919,lambda c:P.car(c,956,919,202))
            if j==90:
                def watch(c,r):
                    x,y=r['hands']['l']
                    oval(c,x+15,y,23,23,'e7ae35',3)
                    line(c,[(x+7,y),(x+15,y),(x+15,y-14)],'321c2c',3)
                f.on('LATE',at=(1430,1130),d=-1,emo='scared',over=dict(arms_front=True,reach={'l':(-.29,-.56)}),after=watch)
                f.on(M,at=(1690,1130),d=-1,emo='surprise')
            else:
                def passenger(c,x,y):
                    p=q.M.sit(t,-1,'LATE',emo='shock',leg_out=.74+.52*math.sin(t*12))
                    p.update(reach={'l':(-.35,-.59 if j==91 else -.33)},arms_front=True)
                    K.draw(c,'LATE',3,K.height('LATE')*q.M.seat_top('LATE'),p,t)
                f.lift(passenger,feeling='understanding',contacts=[(1480,650),(1600,650)],x=1540,g=1145,h=466,d=-1,lift=ramp(t,.01,.66) if j==91 else 1,over=dict(emo='surprise' if j==92 else 'smile'))
                if j==91:f.put(1700,lambda c:G.M11(c,893,333,u,.74))

seq('n8',93,D,[(1260,759,1.17),q.JAR_CAM],'down')
seq('m1',95,D,[(1530,751,3.25)])
seq('b1',96,D,[(865,795,2.59)])
seq('n9',97,D,[(1190,825,1.58),(1470,766,3.21)],'click')
offer=q.jar_shot('c04_n8')
def kitchen(s,j,t,u):
    if j==94:return offer(s)
    with Frame(s) as f:
        click=f.said('click')
        twist=ramp(t,click-.46,click+.05) if j>=97 else 0
        take=ramp(t,f.said('so')-.26,f.said('opens')) if j==97 else float(j==98)
        x=1363+53*take
        y=937-22*take
        release=ramp(t,click-.08,click+.24) if j>=97 else 0
        lid_x,lid_y=x-28*release,y-96-29*release
        f.seat(B,'left','table',1,over=dict(look=(.05,1),emo="focused",face_yaw=.65,face_roll=.27,arms_front=True,
               reach={'r':(.24+.056*math.sin(5*t),-.36)}))
        if j==93:
            def carry(c,r):
                a,b=r['hands']['l']
                P.jar(c,a-21,b+53,.83)
            f.walk(M,(1962,990),(1524,990),t0=.05,emo='smile',over=dict(arms_front=True,reach={'l':(-.28,-.5)}),after=carry)
        else:
            def hand(p):
                place=q.A.on_seat(q.SL,s.stage,'right',M,-1)
                pose=q.A.touch(dict(p,arms_front=True),M,1585,1090,place["scale"],l=(lid_x+31,lid_y),r=(x+48,y-36))
                sad=ramp(t,click+.65,click+1.25) if j==98 else 0
                pose.update(emo="sad" if sad>.41 else "smile",face_yaw=-.56,look=(-.77,.04+.86*sad),face_roll=-.16*sad,mouth=0)
                return pose
            f.seat(M,'right','table',-1,over=hand,feeling='sweet_helpless' if j<98 or u<.32 else None)
        def work(c):
            c.save();c.translate(0,567);c.scale(1,.4)
            for i in range(14):
                a=681+(i%3)*39+203*(i//7)
                q.ticket(c,a,943-7*(i%7),.153,11+i,stamped=i<6)
            q.ticket(c,990+23*math.sin(t*5),921,.19,9,handwriting=('Fishing boat.','',''))
            c.restore()
            if j!=93:
                for i in range(4):q.ticket(c,1343+i*8,951-i*4,.103,7+i)
                c.save();c.rectangle(x-50,y-100,100,110);c.clip()
                P.jar(c,x,y,.82,1);c.restore()
                with q.local(c,lid_x,lid_y,1,-.17*twist):
                    box(c,-35,-7,70,15,"db9021",3,2)
                    for i in range(12):line(c,[(-31+i*5+4*twist,-5),(-31+i*5+4*twist,5)],"ffe093",2)
                    for i in range(3):oval(c,9+9*i,-4,5,11,"efbe95",1)
        f.put(1221,work)
# Tickets are snatched away and rotate in flight; the checker compares their text with an unrotated panel.
WAIVE['TEXT_OUT']={'c04_n3_02'}
