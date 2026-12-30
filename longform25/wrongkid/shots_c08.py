"""The missing place beside her."""
from wk_kit import *
G=globals()
def safe(f):
    f.town([(205+i*189+505*(i>3),985+41*(i%3)) for i in range(8)],move=['clap','cheer','idle'],emo='happy',d=lambda i:1 if i<4 else -1)
    f.on('BEN',(1040,1200),'cheer',outside=True,emo='happy')
    f.on('ROSIE',(1360,1200),'cheer',d=-1,t=f.t+.37,cape=True,emo='happy')
def exhibit(f,c):
    blur(c,'33647b','e5eeea')
    box(c,211,109,1498,828,'613644',41,13)
    box(c,234,130,1452,786,'f7ce80',31,6)
    grad(c,265,159,1390,719,'29405a','557084')
    label(c,'SNOWFORD   •   TOWN HALL',960,265,62,'ffedbd')
    box(c,416,656,1088,98,'cc9659',6,8)
    oval(c,960,647,488,29,'223142',0,.52)
    T.lunchbox(c,960,647,780,'flat')
    box(c,922,589,76,50,'389488',11,7)
    for x in (546,610,1320):
        x+=f.u()*85
        poly(c,[(x,159),(x+67,159),(x-270,878),(x-332,878)],'ffffff',0,.13)
line(G,'c08_n1',S('wk_rinkout:day+collapsed',V(1200,710,2230),safe,live=dict(flakes=0),push=1.15),
 ins(exhibit,pan=(0,0,.96)),cues=['the lunch'])
def street(v,**kw):
    def paint(f):
        yes=f.id=='c08_r1'
        f.on('BEN',(1250,1080),outside=True,emo='happy' if yes else 'smile',d=-1,look=(.8,.1) if yes else (-.85,0))
        f.on('ROSIE',(1522,1080),d=-1,cape=True,emo='smile',look=(-.88,-.14))
        q=f.u(.1,.7) if f.id=='c08_n2' else 1
        f.on('HOST',(879,1120),lean=.28*q,reach={'r':(.25+.09*q,-.58+.07*sin(f.p*7))},
            after=lambda c,r:T.held(c,r,'mic','r'),arms_front=True)
    return S('wk_street:day',v,paint,live=dict(flakes=0),**kw)
line(G,'c08_n2',street(V(1273,817,1134),whip=V(1118,800,1000)))
line(G,'c08_h1',street(V(1217,788,1140)))
line(G,'c08_r1',street(V(1390,732,776),push=1.06))
def letter(f,c):
    wood(c)
    box(c,295,304,664,464,'e8c299',21,6)
    stroke(c,[(298,318),(609,545),(939,321)],'b87c59',6)
    label(c,'Walter',576,601,51);label(c,'Harbour Road',582,670,46)
    box(c,818,120,772,835,'fff7df',14,6)
    for i in range(9):stroke(c,[(870,282+i*72),(1536,282+i*72)],'adcbd5',4)
    q=f.u(.05,.7)
    c.save();c.rectangle(851,171,570*q,119);c.clip();label(c,'Dear Walter,',1120,236,68,'48374b');c.restore()
    x=873+514*q;y=259+11*sin(62*q)
    arm(c,1980,915,x+193,y-88,'b486be',168);T.pencil(c,x+152,y-173,445);ball(c,x+157,y-154,94,'GRANDMA')
    T.knitting(c,338,942,240)

def platform(v,beat,**kw):
    def paint(f):
        lift=f.u(.21,.79) if beat==3 else 0
        x=666+506*(1-f.u(0,.52)) if beat==0 else 666
        q=f.u(.55,.94) if beat==0 else 1
        # The grips are between the bogies. Both travel with the chassis.
        up=188*lift
        def rail(c):
            c.save();c.translate(0,-up)
            A.train(c,x)
            for a in (x+354,x+494):
                y=A.rail_y(a)-40
                stroke(c,[(a-23,y-81),(a-23,y),(a+23,y),(a+23,y-81)],'2f2c38',17)
                stroke(c,[(a-22,y),(a+22,y)],'f8b84f',12)
            c.save();c.translate(x+737,A.rail_y(x+737));c.rotate(-.13419)
            box(c,-97,-453,189,348,'223746',9,7)
            box(c,-97,-452,max(1,188*(1-f.u(.42,.6))) if beat==0 else 4,346,'39777c',4,3)
            for j in range(3):box(c,-93,-112+46*j,187,14,'d1be91',3,3)
            c.restore()
            c.restore()
        f.put(911,rail)
        def stack(c,r):
            X,Y=r['hands']['l']
            for i in range(4):T.sandwich(c,X,Y-28*i,106)
            grasp(c,'WALTER',r,'l')
        if beat or f.p>.54:
            f.on('WALTER',(1403+37*q,906+200*q),'walk' if q<1 else 'idle',d=-1,k=.87+.19*q,emo='smile',
                t=q*.58,look=(-.75,-.22),reach={'l':(-.17,-.41+.06*(f.u() if beat==2 else int(beat==3)))},arms_front=True,after=stack)
        hold=f.u(.74,1) if beat==2 else float(beat==3)
        h=K.height('GRANDMA',1.04)
        f.on('GRANDMA',(1090,1090),k=1.04,emo='happy' if lift>.38 else 'sad',
             motion_yaw=.44*(1-hold),look=(.8,-.43),arms_front=True,
             reach={side:((a-1090)/h,-.34*(1-hold)+hold*(A.rail_y(a)-40-up-1090)/h)
                    for side,a in [('l',1020),('r',1160)]})
    return S('wk_street:day+hill',v,paint,live=dict(train_x=None,flakes=0),**kw)
line(G,'c08_n3',ins(letter),platform(V(1250,780,1840),0,pan=(-135,0,1.03)),
 platform(V(1320,806,811),1),cues=['on sunday',"he's brought"])
line(G,'c08_n4',platform(V(1267,843,875),2),platform(V(1225,732,2010),3,tilt=-130,shake=.77),cues=['and then'])
def canteen(f):
    for w,s in [('OMAR','bench_l2'),(P.TOWN[6],'bench_r'),(P.TOWN[7],'bench_r2')]:
        f.sit(w,s,'table',d=1 if s.endswith('l') else -1,over=dict(emo='focused' if w=='OMAR' else 'smile',look=(.2,.67),**(dict(arms_front=True,reach={'l':(-.2+.012*sin(f.p*19),-.345+.008*sin(f.p*31)),'r':(.13,-.27)}) if w=='OMAR' else {})),after=(lambda c,r:T.held(c,r,'pencil')) if w=='OMAR' else None)
    def lunch(c):
        for x in (398,1970,2200):T.lunchbox(c,x,934,101,'open')
        c.save();c.translate(548,924);c.scale(1,.32);T.notebook(c,0,0,128,'list');c.restore()
    f.put(1131,lunch)
def roll(f,c):
    wood(c)
    grad(c,0,508,1920,585,'714543','a36849')
    rect(c,0,498,1920,48,'623639')
    T.bag(c,430,449,331)
    h=522+486*f.u()
    box(c,691,61,617,h-61,'fff7df',7,5)
    label(c,'LUNCH DUTY',999,151,59)
    names=['Ben    /    Rosie','Dad    /    Mom','Walter    /    Gran','Holly    /    Sam','May    /    Nell','Vic    /    Jo','Ali    /    Lia','Tim    /    Lee','Zoe    /    Kit','Will    /    Fay']
    c.save();c.rectangle(700,188,590,h-200);c.clip()
    for i,s in enumerate(names):
        label(c,s,991,241+i*76,45,'484055')
        stroke(c,[(722,276+i*76),(1273,276+i*76)],'afcfdb',3)
    c.restore()
    rect(c,693,498,610,49,'956859',.17)
def egg(f,c):
    wood(c);T.notebook(c,843,306,1070,'list')
    box(c,1036,605,159,134,'fff9e9',0,0)
    q=f.u(.15,.82)
    x=1107+37*cos(2*pi*q);y=670+48*sin(2*pi*q)
    stroke(c,[(1107+37*cos(2*pi*q*i/40),670+48*sin(2*pi*q*i/40)) for i in range(41)],'573947',7)
    T.steve(c,1510,513,208)
    arm(c,1930,1001,x+168,y-155,'328861',154);T.pencil(c,x+156,y-176,451);ball(c,x+150,y-155,84,'OMAR')
line(G,'c08_n5',S('wk_school',V(542,818,898),canteen,live=dict(lunch=False)),ins(roll,pan=(0,28,1.02)),ins(egg),cues=["it's much",'next to'])
def climb(f):
    for who,start in [('ROSIE',3),('BEN',0)]:
        n=start+8*f.u()
        f.on(who,(665+90*n,1160-40*n),'walk',t=n*.29,cape=who=='ROSIE')
def watch(f):
    f.on('GRANDMA',(1620,720),view='back')
last=dict(last='new',plate=None)
line(G,'c08_n6',STAIRS(climb,live=last,pan=(932,-286,.83)),
 S('wk_stairs:day',V(1743,334,621),watch,live=last,pan=(94,-60,1.68)),
 S('wk_stairs:day',V(1850,262,368),lambda f:None,live=last,pan=(0,0,1.055)),cues=["it's a girl",'and right'])
line(G,'c08_n7',S('wk_kitchen:day+clear',V(690,330,486),lambda f:None,push=1.15),ANVIL(),cues=["somebody's"])
def kitchen(v,**kw):
    def paint(f):
        call=f.id=='c08_r2'
        q=f.u()
        f.on('DAD',(362,1080),emo='smile',reach={'r':(.245,-.525)},after=lambda c,r:T.held(c,r,'sandwich','r'),arms_front=True)
        f.on('MOM',(653,1070),d=-1,emo='happy',reach={'l':(-.22,-.5)})
        f.on('ROSIE',(1732,1130),cape=True,view='front' if call else 'back',emo='smile',motion_yaw=.6 if call else .17*sin(7*f.p))
        x=2190 if call else 1940+250*(1-q) if f.g.tilt else 1940
        f.on('BEN',(x,1080),'walk' if x>1940 and not call else 'idle',d=-1,t=(2190-x)/344,
             motion_yaw=1.13-2.1*q if call else -.76,lean=-.17 if x==1940 else 0,emo='smile',look=(-.7,.4))
    return S('wk_kitchen:day+clear',v,paint,**kw)
line(G,'c08_r2',kitchen(V(1860,785,1090)))
line(G,'c08_n8',kitchen(V(1867,847,1100),tilt=-47),kitchen(V(1807,812,904),pan=(-12,5,1.04)),cues=["she doesn't"])
line(G,'c08_n9',kitchen(V(1796,812,914),pan=(-596,-96,.394)),cues=[])
# Looked at every one: the second Ben and Rosie are the new photo on the wall; Walter steps down from the carriage door;
# the last shot opens onto the whole kitchen, so Mom and Dad come in from the edge.
WAIVE={'EXTRA_TWICE':{'c08_n1_01','c08_n6_01'},'DOUBLE_DRAW':{'c08_n6_01'},'FEET_OFF_FLOOR':{'c08_n3_02','c08_n6_01','c08_n6_02','c08_n6_03'},'POP':{'c08_n3_02'},
 'WALK_IN_PLACE':{'c08_n3_02'},'HEAD_EDGE':{'c08_n6_01','c08_n6_02','c08_n9_01'},'FROZEN':{'c08_n6_03'}}

# Looked at: the bubble hangs on the free side, away from the other face; the anvil on the homework is alone in its picture on purpose.
for _k,_v in {'TAIL_BEHIND':{'c08_r2_01'},'EMPTY_EDGE':{'c08_n7_02'}}.items():WAIVE.setdefault(_k,set()).update(_v)
