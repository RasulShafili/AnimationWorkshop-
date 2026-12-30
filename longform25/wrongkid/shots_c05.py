"""Friday through the notebook discovery."""
from wk_kit import *
G=globals()
def room(n,view,**kw):
    def paint(f):
        u=f.u(.18,.83)
        rise=(0,u,1,1-u)[n]
        x=[501,670,810,910][n]+[169,140,100,138][n]*f.p
        def draw(c):
            grad(c,0,0,2400,1350,'bb759a','ffe1b3')
            for a in range(0,2400,86):rect(c,a,0,22,1050,'fff1d6',.16)
            B.window(c,1570,350,422,502,'day',f.t,1)
            B.photo(c,'boat',882,557,232)
            rect(c,0,1030,2400,31,'fff6eb');grad(c,0,1060,2400,290,'b98256','864535')
            oval(c,1300,1134,680,71,'d79287',4)
            r=P.person(c,'ROSIE',1220,1110,f.t,1,1,'idle',cape=True,emo='sad' if n==0 else 'smile',
                motion_yaw=.68,arms_front=True,look=(-.9,.2) if n==0 else (.6,.75),
                reach={'r':(.265,-.32-.23*rise),'l':(-.04,-.44)} if n else {'l':(-.07,-.415),'r':(.078,-.415)})
            a,b=r['hands']['r'] if n else (1314,980)
            c.save();c.translate(2130,1110);c.rotate(.118*rise);c.translate(-2130,-1110)
            for j in (1330,2090):box(c,j,970,32,140,'875241',4,4)
            box(c,1310,943,838,46,'bb704e',9,5)
            box(c,1310,853,828,92,'fff6da',18,5)
            box(c,1890,803,240,64,'fff6ef',25,5)
            box(c,1304,832,560,123,'ad4170',20,5)
            for i in range(6):rect(c,1345+i*88,838,14,110,'fc9baa')
            c.restore()
            if n:grasp(c,'ROSIE',r,'r')
            q=0 if n<2 else u if n==2 else 1
            # A stocking hooked by the toe comes out from under the footboard.
            X=1352-88*q;Y=1100
            stroke(c,[(X+32,Y-42),(X+20,Y-5),(X-45,Y-5)],'723c55',27)
            stroke(c,[(X+32,Y-42),(X+20,Y-5),(X-45,Y-5)],'fff4e5',19)
            stroke(c,[(X+18,Y-37),(X+42,Y-30)],'ed6080',8)
            for j in (395,2220):box(c,j,0,97,1200,'874847',5,6);rect(c,j+61,0,21,1200,'e3a36e')
            P.person(c,'BEN',x,1205,(x-505)/365,1,1.16,'walk',motion_yaw=1.15,reach={'r':(.15,-.53)})
        f.put(1500,draw)
    return S('wk_stairs:day',view,paint,flat=True,**kw)
line(G,'c05_n1',room(0,V(974,829,1110)),room(1,V(1200,905,1260),pan=(85,0,1.07)),
 room(2,V(1296,1000,540),pan=(-26,8,1.05)),room(3,V(1270,907,1170),tilt=-77),
 cues=['you walk','to find','it works'])
def broadcast(f,c):
    rect(c,0,0,1920,1080,'171320')
    B.tv_picture(c,110,62,1700,956,'show',f.t)
    for x in (-55-635*f.u(0,.58),1325+640*f.u(0,.58)):
        for j in range(7):box(c,x+91*j,-80,106,1240,'8e1939' if j%2 else 'b72246',45,4)
    box(c,1130,120,618,103,'371f45',28,5)
    label(c,'5,000,000 watching',1439,173,53,'fff5ea')
def stage(v,**kw):
    def go(f):
        fail=f.id!='c05_n2'
        if f.id=='c05_n3':
            f.put(1100,lambda c:T.try_lift(c,560,1090,f.t,k=f.k(1090),lean=.29+.115*f.u()))
        else:
            f.on('ROSIE','lift',cape=True,emo='sad' if fail else 'focused',look=(-.9,.1) if not fail else (0,.8),mouth=0 if fail else .43*(1-f.u()))
            f.put(1089,lambda c:T.car(c,560+1.555*K.height('ROSIE',f.k(1090)),1090,2.7*K.height('ROSIE',f.k(1090))))
        j=f.u()
        f.on('HOST','host',d=-1,after=lambda c,r:T.held(c,r,'mic',d=-1),
             arms_front=True,reach={'r':(-.156,-.58),'l':(-.28,-.48-.09*sin(4*pi*j))} if fail else {'r':(-.15,-.54),'l':(-.22,-.86+.06*sin(j*11))})
    return S('wk_tv',v,go,live=dict(car=False,screen='title',arms=1,applause=lambda f:float(f.id=='c05_n2'),laugh=lambda f:f.u() if f.id=='c05_n5' else 0),**kw)
def boys(v,**kw):
    def paint(f):
        from filmkit import core
        from ifnlib import bubble
        voice=core.speaking(f.s.shot,f.T)
        book=f.id not in ('c05_n2','c05_n5')
        def notes(c,r):
            x,y=r['hands']['l']
            T.notebook(c,x-46,y+9,139,'Door' if f.id=='c05_n6' else 'Thursday')
            if f.id!='c05_n6':
                box(c,x-102,y-40,114,117,'fff8df',0,0)
                T.machine(c,x-48,y+22,32)
                for i in range(5):stroke(c,[(x-93,y+28+i*8),(x-13,y+28+i*8)],'96acc3',2)
            grasp(c,'OMAR',r,'l');T.held(c,r,'pencil','r')
        f.sit('BEN','sofa_l',d=1,over=dict(lean=.095*f.u(),mouth=voice if f.id=='c05_b1' else 0,emo='smile' if f.id=='c05_n5' and f.p<.36 else 'sad',
            look=(.8,.7) if book else (-.45,-.2),motion_yaw=.35 if book else -.3))
        f.sit('OMAR','sofa_r',d=-1,over=dict(mouth=voice if f.id in ('c05_o1','c05_o2') else 0,emo='focused',look=(-.8,.08 if f.id=='c05_o1' else .55),
            reach={'l':(-.19,-.43),'r':(.055,-.53)},arms_front=True) if book else dict(emo='sad',mouth=0),after=notes if book else None)
        # Protect both fragments of a split line without the whole-line dialogue lock.
        if f.id=='c05_o1':
            def ask(c):
                x,y,r=f.s.rigs['OMAR']['head']
                close=f.g.view[2]>2
                words=f.s.shot.line['words'][6:] if close else f.s.shot.line['words'][:6]
                n=sum(t<=f.T for t,b,w in words)
                if n:bubble(c,' '.join(w for a,b,w in words),n,1189 if close else 1195,687 if close else 667,
                    (x-.89*r,y+.46*r),f.p*40,17 if close else 26,222 if close else 310)
            f.put(2200,ask)
    return S('wk_living:night',v,paint,live=dict(tv='fail',steve=True),**kw)
line(G,'c05_n2',ins(broadcast),stage('wide',push=1.1),stage(V(507,762,598),pan=(-44,0,1.08)),
 boys(V(1200,855,1440)),boys(V(1084,1083,288),push=1.14),cues=['a big','and you','so','and steve'])
line(G,'c05_n3',stage(V(700,917,905),tilt=50),FACE('car',emo='focused'),FACE(),cues=['she pulls','you had'])
line(G,'c05_n4',FACE('car'))
line(G,'c05_h1',stage(V(1250,844,2020)))
line(G,'c05_n5',stage('wide',pan=(-110,0,1.08)),boys(V(1040,756,558),push=1.11),cues=['you waited'])
def page(f,c):
    wood(c,'683b46','ad6c51')
    eggs=f.g.mem
    final=f.id=='c05_n8'
    q=f.u(.1,.82)
    if eggs:
        T.notebook(c,941,569,865,'eggs',1)
        for x in [941,941+1470*(1-f.u(.24,.69))]:
            if x!=941 or q>.6:T.notebook(c,x,569,865,'Open a door')
            stroke(c,[(x+212,850),(x+272,808)],'347cde',39)
            ball(c,x+202,856,21,'BEN')
    else:
        car=final and f.g.push
        T.notebook(c,930,563,879,'Red car' if car else 'In pairs' if final else 'Train')
        box(c,573,245,716,636,'fff9e9',3,0)
        for y in range(298,876,62):stroke(c,[(580,y),(1286,y)],'bee0e4',3)
        T.stick(c,765,663,5,buns=True)
        if car:T.car(c,1084,537,388)
        else:
            c.save();c.rectangle(580,270,704,192);c.clip();T.train(c,607,448,322);c.restore()
        c.save();c.rectangle(930,503,360,340*q if car else 340);c.clip()
        T.stick(c,1110,682,5)
        stroke(c,[(1110,678),(1110,732)],'347cde',31)
        c.restore()
        if final:stroke(c,[(826,790),(827+218*q,790)],'455373',7)
    x,y=(1315,681) if eggs else (1110,516+315*q) if f.g.push else (822+222*q,790)
    arm(c,2040,1020,x+190,y-138,'338461' if not f.g.push else '2472de',142)
    T.pencil(c,x+153,y-174,445)
    ball(c,x+153,y-163,84,'BEN' if f.g.push else 'OMAR')
line(G,'c05_n6',boys(V(1200,834,1110),tilt=49),ins(page,mem=True),ins(page,pan=(60,20,1.1)),cues=['every egg','every train'])
line(G,'c05_o1',boys(V(1200,816,1126),pan=(122,0,1.12),dlg=False),boys(V(1342,749,614),dlg=False),cues=['where'])
line(G,'c05_b1',boys(V(1058,761,566)))
line(G,'c05_o2',boys(V(1244,828,982)))
line(G,'c05_n7',STEPS(30,mem=True))
def backs(f):
    for who,seat in [('BEN','sofa_l'),('OMAR','sofa_r')]:
        f.sit(who,seat,wear=dict(view='back'))
line(G,'c05_n8',ins(page),S('wk_living:night+tv','over',backs,live=dict(tv='fail'),push=1.15),
 ins(page,push=1.08),cues=['not once','it just'])

WAIVE={
 'BUBBLE_OVER_HEAD':{'c05_o1_01'},   # above the sofa between the two, looked at
 # Flat bedroom has its own rug at 1110, outside the physical staircase walk mesh.
 # Other reported feet belong to the framed boat portrait and Rosie's TV image.
 'FEET_OFF_FLOOR':{'c05_n1_0'+str(i) for i in range(1,5)} |
    {'c05_n2_04','c05_n6_01','c05_n8_02','c05_o1_01','c05_o1_02','c05_o2_01'},
 # Low cut to the sock, raised leg and passing shoes.
 'HEAD_EDGE':{'c05_n1_03'},
}
