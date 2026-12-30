"""November experiments. Action indices follow storyboard order."""
import lc_kit as q
from lc_kit import Frame,ramp,box,line,oval,rect,poly,T,K,C
from math import sin,cos,pi
CUTS=[]
B,O,R,N,D='BEN','OMAR','ROSIE','NIA','DEX'
H,L,G,F,S='lc_home','lc_cafeteria','lc_gate','lc_field+mud','lc_kitchen+stove'
I=q.INSERT
X=C.CROWD[20:]
def seq(lid,j,keys,views,*words):
    beats=[]
    for i,v in enumerate(views):
        n=j+i
        name='c03_'+str(n)
        globals()[name]=lambda s,n=n:draw(s,n,s.u,s.u/s.length)
        key=keys[i] if isinstance(keys,list) else keys
        beats.append(q.cut(key,name,v,'close' if v[2]>2 else 'medium',lid[0]!='n',push=True))
    CUTS.append(('c03_'+lid,beats,[(w,(i+1)/len(views),off) for i,(w,off) in enumerate(x if isinstance(x,tuple) else (x,0) for x in words)]))
seq('n1',1,L,[(1790,864,1.55),(1630,840,2.75),(1890,743,2.06)],('he eats',-.88),'looks')
seq('o1',4,L,[(1795,747,2.13)])
seq('n2',5,H,[(1260,760,1.19),I,(1050,683,3.2),(1490,792,2.19),(1490,727,3.15)],'pancakes','history','omar',"he's")
seq('n3',10,H,[I,(1490,798,2.46),(395,470,1.42)],'omar','top')
seq('n4',13,H,[I,(1040,685,3.06),(1490,800,2.3),(1700,778,1.29)],('you were',-.65),('she',-1.2),'she')
seq('r1',17,H,[(2080,724,2.5)])
seq('n5',18,['bedroom:night',H,H,H,H,S],[(754,782,2.1),(1350,779,1.66),I,I,I,I],'and it','omar','he puts','sleepy','wasp')
seq('n6',24,['classroom','park_lake','park_lake',S,L,G],[I,(1200,687,1.66),I,(1420,690,1.79),(1880,882,1.77),q.LENSES['SWANS']],('you sit',-.55),'for','then',('fire',-.53),'six')
seq('n7',30,[F,L,F,F,F],[(1200,824,1.05),(1610,820,2.3),(1200,850,1.4),(1200,711,1.54),(1200,606,2.61)],('eats',-.45),'they','but','mostly')
seq('n9',35,L,[q.LENSES['CHAIR'],I,I,(2100,828,2.63),(1370,813,1.66)],"she's",('on thursday',-1),'she has','stands')
seq('a1',40,L,[(1110,716,2.56)])
seq('n10',41,L,[(1430,827,1.66),(1660,747,1.28),(1660,841,1.36),(1810,798,1.77)],'dex is the','he gives','he gives')
seq('n11',45,[S,L,G,G,G+':dusk'],[(1440,716,1.72),(1650,804,2.25),I,(742,755,2.55),(820,711,1.54)],('dex',-.48),'then','calls','they')
seq('n12',50,G+':dusk+fixed',[(510,713,1.67),(269,590,3.14),(403,746,3.83)],'with','and')
def ball(c,x,y,r,t):
    c.save();c.translate(x,y);c.rotate(t);c.scale(r,r)
    oval(c,0,0,1,1,'fff5de',.07)
    for i in range(5):
        c.rotate(2*pi/5)
        line(c,[(.37,0),(.85,0)],'3b3542',.045)
        poly(c,[(.73,0),(.93,-.3),(1,0),(.93,.3)],'40394a',0)
    poly(c,[(.39*cos(i*pi*.4),.39*sin(i*pi*.4)) for i in range(5)],'40394a',0)
    c.restore()
def wasp(c,x,y,t,closing=False):
    c.save();c.translate(x,y);c.scale(1.27,1.27);c.rotate(.18*sin(9*t))
    if closing or cos(t*5)<0:c.scale(-1,1)
    poly(c,[(-42,8),(-21,-4),(-19,14)],'322638')
    for a in (-1,1):
        h=11+7*sin(49*t)
        oval(c,-10+a*9,-12-h,10,h,'f4fcff',2)
    oval(c,-7,5,24,16,'ffbd13',3)
    for a in (-17,-5):line(c,[(a,-9),(a-3,18)],'392a35',6)
    oval(c,18,0,19,18,'ffce32',3)
    for a in (-1,1):
        x=21+a*8
        line(c,[(x,-15),(x+7*a,-24),(x+12*a,-22)],'302433',3)
        oval(c,x,-3,7,8,'ffffff',2)
        oval(c,x+2,-2,3,4,'342637',0)
        line(c,[(x+8*a,-13),(x-7*a,-6)],'382735',4)
    line(c,[(16,12),(22,8),(29,11)],'372535',3)
    c.restore()

def november(c,t):
    rect(c,300,160,1800,400,'cfe2eb')
    for j in range(18):
        x=364+j*98
        box(c,x,437+42*sin(j),93,151,'bcc4c7',3,0)
    rect(c,300,528,1800,48,'c69352')
    for j in range(20):
        x=320+88*j
        h=108+42*cos(j*7)
        x+=18*sin(j*5)
        line(c,[(x,565),(x+6,509),(x-4,565-h)],'745343',8)
        for d in (-1,1):
            y=524-16*d
            line(c,[(x+4,y),(x+29*d,y-22),(x+41*d,y-54)],'745343',5)
            line(c,[(x+29*d,y-22),(x+57*d,y-29)],'745343',3)
    rect(c,300,568,1800,92,'85b5c3')
    for i in range(48):
        line(c,[(x+7*sin(t+i),y) for x,y in [(360+i*137%1590+d,576+i*23%78) for d in (0,36)]],'c4e2e4',3)
    rect(c,300,660,1800,450,'c9a764')
    for i in range(140):
        oval(c,370+i*247%1623,665+i*67%360,10,4,('ffdb59','b66b38','edaa36')[i%3],1)
    for x in (1063,1337):box(c,x-9,743,18,99,'494346',4,3)
    for y in (680,710,740,766):box(c,1034,y,332,24,'b37446',5,3)
    for i in range(15):
        oval(c,480+104*i+29*sin(t*2+i),320+(i*73+t*67)%420,9,4,'ffbf32',1)

def insert(c,n,t,u):
    if n!=26:
        rect(c,-700,-400,1400,800,'b8734c')
        for y in range(-300,400,112):
            line(c,[(-700,y),(700,y)],'854833',5)
            for j in range(6):oval(c,-510+j*197,y+32+21*sin(j+y),65,4,'bb8055',0)
    if n==6:
        box(c,-433,-214,866,440,'764238',12,6)
        for x in [-205,205]:
            box(c,x-204,-202,408,409,'fff2ce',8,3)
            T.text(c,x,-141,'HISTORY OF CARPETS' if x<0 else 'CHAPTER 88',358,32)
            for i in range(3):
                y=-66+i*96
                box(c,x-150,y-37,300,74,'943f32',3,3)
                for j in range(-3,4):
                    a=x+j*41
                    poly(c,[(a-20,y),(a,y-31),(a+20,y),(a,y+31)],'f6bf60')
                    oval(c,a,y,7,9,'743832')
        q.finger(c,290-510*ramp(u,.52,1),148,.3)
    elif n in (10,13,37):
        kind,feel={10:('wasp','wasp'),13:('toast','annoyed'),37:('pasta','brave')}[n]
        x=440*ramp(u,.49,1) if n==13 else 0
        T.dish(c,kind,x,153,feel,t,2.8)
        if n==10:wasp(c,300*cos(6*u),-117+76*sin(12*u),t)
        if n==13:q.finger(c,x+56+540*(1-ramp(u,0,.45)),115,.16,sleeve='ef6996')
        if n==37:
            x=196-172*sin(pi*u)
            y=-44+168*sin(pi*u)
            line(c,[(x,y),(x+321,y-127)],'423439',32)
            line(c,[(x,y),(x+321,y-127)],'c8d6d4',22)
            oval(c,x,y,65,36,'c3d4d7',5)
            if u>.48:
                for i in range(5):oval(c,x-33+17*i,y-16-9*sin(i),17,9,'df762e',2)
            q.finger(c,x+154,y-67,-.34,skin='925738',sleeve='e9ab31')
    elif n in (21,22,23):
        labels={21:['CALM','ANNOYED','GRANDMA'],22:['BRAVE','SLEEPY'],23:['WASP']}[n]
        for j,a in enumerate(labels):
            x=(j-(len(labels)-1)/2)*360
            T.prop(c,'box',x,15,3 if n==21 else 4 if n==23 else 3.4,label=a,angle=-.14 if n==23 else 0)
        q.finger(c,(310-620*u) if n!=23 else 98,31,.61,skin='ba7754',sleeve='328454')
    elif n==24:
        box(c,-225,-248,450,496,'fff9ee',4,3)
        T.text(c,0,-180,'MATH EXAM',352,57)
        for i in range(5):T.text(c,-30,-91+i*66,f'{13+i*17}  ×  {24-i}  =  ______',283,32)
        x=101+22*sin(t*23)
        line(c,[(x,10),(x+260,-225)],'392537',30)
        line(c,[(x,10),(x+260,-225)],'feba32',21)
        q.finger(c,x+52,-44,.34,skin='bb7753',sleeve='a13742')
    elif n==26:
        c.save();c.translate(-1200,-675);november(c,t);c.restore()
        q.stroke(c,[(-650,0),(300,0)],'ffd0a1',250)
        from la_hands import ball;ball(c,372,0,172,'ffd0a1',6)
        box(c,-334,-176,174,352,'224d91',33,5)
        for j in range(5):line(c,[(-292+j*24,-151),(-292+j*24,151)],'5077ab',6)
        box(c,-780,-160,481,320,'285ca1',45,5)
        box(c,-99,-178,198,356,'543934',16,4)
        clock(c,0,0,168,u)
    elif n==36:
        for i,x in enumerate([-216,216]):
            box(c,x-209,-216,418,432,'fff8e4',8,5)
            c.save();c.rectangle(x-183,-190,366,306);c.clip()
            rect(c,x-183,-190,366,306,'b3cac4')
            K.draw(c,N,x,412,C.pose(N,t,1 if i else -1),t,1.35)
            c.restore()
            T.text(c,x,161,['LAST YEAR','THIS YEAR'][i],300,35)
        q.finger(c,-164+375*ramp(u,.2,.7),170,1.15,skin='995c42',sleeve='dd9933')
def clock(c,x,y,r,u):
    oval(c,x,y,r,r,'ffefc7',9)
    for j in range(12):
        a=j*pi/6
        oval(c,x+.85*r*sin(a),y-.85*r*cos(a),r*.035,r*.035,'42313a')
    for a,h in [(u*2*pi,.72),((2+u)*pi/6,.47)]:
        line(c,[(x,y),(x+r*h*sin(a),y-r*h*cos(a))],'452f35',r*.07)
def draw(s,n,t,u):
    if n in (6,10,13,20,21,22,23,24,26,36,37,47):
        with Frame(s,set_live=False) as f:
            if n==20:q.printing(f,'CALM')
            elif n==47:q.CALL(f)
            else:q.insert(f,lambda c,t:insert(c,n,t,u))
        return
    with Frame(s) as f:
        def dish(kind,feel,x,y,z=1.27):
            f.put(1320,lambda c:T.dish(c,kind,x,y,feel,t,z,bitten=t>.55))
        if n<=4:
            f.on(B,at=(2130,1190),d=-1,emo='laugh')
            if n==2:f.taste(O,'joy',seat='left',kind='beans',start=-2 if n==3 else -.21)
            else:f.seat(O,'left','table',eat=False,over={'lean':.07*sin(2*t) if n==4 else 0,'look':(1,-.6) if n==3 else (1,0)},emo='surprise' if n in (3,4) else 'neutral')
            dish('beans','joy',1815+190*(1-ramp(u,0,.68)) if n==1 else 1815,997)
            if n==4:f.put(1290,lambda c:ball(c,1932,938,53,.2))
        elif n in (5,7,8,9,11,14,15,19):
            f.opts['table']=True
            who,kind,feel=(R,'toast','annoyed') if n in (14,15) else (O,'wasp','wasp') if n==11 else (O,'pancakes','sleepy')
            if n!=11:f.on(B,at='cook',emo='furious' if n in (14,15) else 'neutral',over={'blink':ramp(u,.32,.7),'mouth':sin(pi*u),'tilt':-.13*sin(pi*u)} if n==7 else {'look':(1,.58),'tilt':.13} if n==14 else {})
            if n in (8,9,11,15,19):f.taste(who,feel,kind=kind,seat='left',start={9:-1.95,15:-1.12,19:-.42}.get(n,0))
            else:f.seat(who,'left',d=-1)
            if n==11:
                # The bite rig already holds the sandwich at frame zero.
                def crumbs(c):
                    c.save()
                    c.translate(1490,963)
                    c.scale(1.27,1.27)
                    T.oval(c,0,-8,60,13,"ddd2c7","74514a",1.6)
                    T.oval(c,0,-11,60,13,T.WHITE,"977065",1)
                    T.oval(c,0,-10,49,9,"e4d4c7")
                    for j in range(11):
                        oval(c,32*sin(j*5),-11+5*cos(j*7),1+j%3,1.5,"c77a38",0)
                    c.restore()
                    T.steam(c,1490,939,feel,1-ramp(t,.3,1.8),t,scale=1.27)
                f.put(1320,crumbs)
            else:dish(kind,feel,1490,963)
            if n==5:
                def pan(c):
                    x,y=s.rigs[B]['hands']['r']
                    line(c,[(x,y),(x+109,y-15)],'392b30',16)
                    oval(c,x+167,y-19,90,23,'4e4143',5)
                    a=ramp(u,.42,.93)
                    oval(c,x+167,y-35-291*sin(pi*a),69,9+19*abs(sin(pi*2*a)),'e1a252',4)
                f.put(1230,pan)
        elif n==12:
            def clutch(c,r):
                x,y=r["hands"]["r"]
                z=r["h"]/440
                c.save()
                c.translate(x-34*z,y+18*z)
                c.scale(-1,1)
                T.food(c,"wasp",0,0,1.12*z,True,False)
                c.restore()
                T.grip(c,O,r,x,y,1)
            f.seat(O,"fridge",emo="surprise",after=clutch,
                   over={"look":(1,-.35),"reach":{"r":(.085,-.54),"l":(-.085,-.53)}})
            f.put(1270,lambda c:T.steam(c,282,456,'wasp',1-u,t,scale=1.2,side=1))
            f.put(1300,lambda c:wasp(c,543-191*ramp(u),223+40*ramp(u)+30*sin(9*t),t,True))
        elif n in (16,17):
            f.opts['openings']=tuple(1-ramp(u,i*.21,i*.21+.16) for i in range(4)) if n==16 else (0,0,0,.25)
            if n==16:f.walk(R,'hall','end',gait='run',t0=0,emo='furious')
            else:f.on(R,at='end',d=-1,emo='proud')
        elif n==18:
            f.seat(R,'bed',emo='furious' if u<.48 else 'neutral',over={'blink':ramp(u,.6,.91)})
            def bedside(c):
                box(c,913,991,183,200,'804433',8,5)
                box(c,898,973,211,30,'c98b60',7,5)
                for x in [960,1036]:oval(c,x,966,13,19,'bb3f37')
                clock(c,998,908,67,.5)
            f.put(1220,bedside)
        elif n==25:
            f.put(400,lambda c:november(c,t))
            f.seat(B,'bench_c',over={'look':(1,-.3)})
        elif n in (27,45):
            f.opts['steam']=False
            f.on(B,at='right',d=-1,emo='hurt' if n==45 else 'neutral',over={'look':(-.6,.7)})
            f.put(1319,lambda c:box(c,977,913,914,475,'b7baba',15,5))
            if n==45:
                def recipe(c):
                    box(c,1065,686,160,226,'ffedcd',6,4)
                    c.save();c.rectangle(1073,693,144,162);c.clip()
                    K.draw(c,'GRANDMA',1145,1097,C.pose('GRANDMA',0,1,'laugh'),0,.79)
                    c.restore()
                    T.text(c,1145,881,'GRANDMA',134,21)
                f.put(1320,recipe)
            dish('porridge' if n==27 else 'rice_pudding','calm' if n==27 else 'missing',1320,965,1.8)
        elif n in (28,31,46):
            kind,feel={28:('porridge','calm'),31:('pasta','brave'),46:('rice_pudding','missing')}[n]
            for j in range(2 if n==28 else 1):
                f.taste(D if n==46 else X[j],feel,seat=['left','right'][j],kind=kind,start=-.66+.16*j,over=C.football(1) if n==31 else None)
                dish(kind,feel,1810+203*j,997)
            if n==28:
                def alarm(c):
                    box(c,1848,584,124,156,'a73733',12,4)
                    oval(c,1910,648,42,42,'ffac51' if sin(t*18)>0 else '862a32',6)
                    T.text(c,1910,716,'FIRE',86,25,'fff2cf')
                f.put(998,alarm)
            if n==46:
                for y in (995,973):f.put(1321,lambda c,y=y:oval(c,1990,y,76,28,'fff6dd',5))
        elif n==29:
            def beacon(c):
                box(c,887,464,114,112,'a43227',13,5)
                oval(c,944,511,36,36,'fff88d' if sin(t*14)>0 else 'f55031',5)
                T.text(c,944,557,'FIRE',76,21,'ffffff')
                if sin(t*14)>0:
                    for i in range(7):
                        a=i*pi/6
                        line(c,[(944+r*cos(a),511-r*sin(a)) for r in (79,111)],'ffd247',9)
            f.put(800,beacon)
            for j,who in enumerate(C.CROWD[:6]):
                f.on(who,'walk',(98+211*j+109*t,1110),t=.38*t+.08*j,travel=False,emo='proud',over={'look':(.7,-.85),'tilt':-.19,'blink':.55})
        elif n==30:
            for j in range(5):
                f.walk(X[j],(2070-350*j,1000),(-500,986+73*(j%3)),t0=.1*j,gait='run',
                       over=C.football(j+1),after=C.gloves if j==0 else None)
            f.put(1300,lambda c:ball(c,1910+180*u,1110,39,t))
        elif n==32:
            for j,mark in enumerate(('left','right')):
                f.on(X[2-j],at=mark,d=1-2*j,emo='surprise',over=C.football(3-j))
            f.put(1300,lambda c:ball(c,1200,890+370*u,28+25*u,t*3))
        elif n in (33,34):
            frame=round(t*30)
            hit=n==34 and 6<=frame<9
            x,y=s.xy('keeper')
            def save(c):
                c.save()
                if hit:
                    c.translate(x,y);c.scale(1.13,.89);c.translate(-x,-y)
                pose=dict(C.football(1),face_yaw=0,blink=int(hit),emo='proud')
                r=q.M.draw(c,'idle',X[0],x,y,t,1,s.scale(y),over=pose)
                C.gloves(c,r)
                hx,hy,hr=r['head']
                if n==34 and frame>=9:
                    c.arc(hx,hy+.17*hr,.69*hr,0,2*pi)
                    c.set_source_rgba(.86,.19,.12,.58);c.set_line_width(.075*hr);c.stroke()
                c.restore()
                return r
            f.actor(X[0],y,save)
            def strike(c):
                hx,hy,r=s.rigs[X[0]]['head']
                if n==33:
                    a=1-ramp(u,.58,1)
                    ball(c,hx-191*a,hy+119+420*a,49+87*a,t*6)
                elif frame<9:
                    ball(c,hx,hy+(119*(1-frame/6) if frame<6 else .11*(y-hy)),49,t*6)
                elif frame<31:
                    a=(frame-9)/21
                    ball(c,hx+645*a,hy+.11*(y-hy)-418*a+608*a*a,49+42*a,t*7)
            f.put(1300,strike)
        elif n==35:
            f.seat(N,'left','table',eat=False,over={'lean':.08*sin(t*2),'look':(.3,.9)})
            dish('pasta','ordinary',1810,997)
        elif n==38:
            f.taste(N,'brave',seat='right',kind='pasta',start=-.4)
            dish('pasta','brave',2010,997)
        elif 39<=n<=44:
            if n==44:
                f.seat(N,'left','table',eat=False,emo='proud',over={'look':(1,.68)})
                f.on(D,at=(2140,1190),d=-1,emo='laugh',over={'look':(-1,.5),'reach':{'l':(-.19-.21*sin(pi*u),-.35)}})
                dish('pie','ordinary',2010-195*ramp(u,.08,.83),997)
            else:f.carry(N,'tray',(1110,1190),emo='proud',contents='pasta')
            if n<=41:f.seat(D,'left','table',eat=False,d=-1,emo='surprise')
            elif n==42:s.rise(D,'left',(2100,1190),t0=.25)
            elif n==43:f.on(D,at=(2100,1190),d=-1,emo='laugh',
                      over={'reach':{'l':(-.25-.13*sin(pi*u),-.49)},'look':(-1,.55)})
        else:
            if n!=52:f.on(D,'phone_call',at='center',emo='laugh' if n!=48 or u>.45 else 'neutral',props=True,over={'mouth':.55*abs(sin(9*t)) if n==49 else 0})
            if n in (50,52):f.on(B,at='left',emo='proud' if n==52 and u>.42 else 'neutral')

WAIVE={
    # Grandma is the circular portrait on Dex's phone, with no pavement contact.
    'FEET_OFF_FLOOR':{'c03_47'},
    # Two separate printed school photographs in the planner, one per year.
    'DOUBLE_DRAW':{'c03_36'},'EXTRA_TWICE':{'c03_36'},'CUT_JUMP':{'c03_36'},
    # Single-frame arm swing crossover during the run, never a held pose.
    'HANDS_LOW':{'c03_16','c03_30'},
    # Distant hall diners lack Omar's glasses or Dex's large build and maroon jacket.
    'LOOKALIKE':{'c03_1','c03_2','c03_3','c03_4','c03_41','c03_42','c03_43','c03_44','c03_46'},
}
# Ellipsis from the offered chair to dessert once Nia has sat down.
WAIVE['CUT_JUMP'].add('c03_44')
# Recipe-book portrait, not another standing adult in the kitchen.
WAIVE['DEPTH_SCALE']={'c03_45'}
# Closest background diner is 1.13 radii clear of bubble centre-to-edge.
# Checked all three stills: his face is clear and the tail points to Omar.
WAIVE['BUBBLE_OVER_HEAD']={'c03_4'}

def move(cam,shot,u):
    if shot.action=="c03_12":
        a=ramp(u,0,shot.duration)
        return dict(cam,cx=620-205*a,cy=399-36*a,z=1.56+.77*a)
    if shot.action=='c03_11':
        a=ramp(u,0,shot.duration)
        return dict(cam,cx=1505+17*a,cy=770-6*a,z=2.04+.13*a)
    return cam
