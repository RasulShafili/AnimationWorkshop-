"""How a runaway tram and a stolen boat brought two cellmates together."""
import gr_kit as q
from gr_kit import T,P,oval,box,line,ramp
CUTS=[]
B,A='BEN','ARTHUR'
C='gr_cell:night'
V=C+'+window'
H='gr_hall'
Y='gr_yard:sunrise'
S='gr_sea+gold'
R='gr_tram'
I=R+'+inside'
J=R+'+court'
def seq(lid,words,*shots):
    beats=[]
    for i,(key,view,fn) in enumerate(shots,1):
        name='promise_'+lid+str(i)
        def act(s,fn=fn):
            with q.Frame(s) as f:fn(f)
        globals()[name]=act
        beats.append(q.reprise(key,name,view) if isinstance(view,str) and view in q.VIEWS else q.cut(key,name,view,dlg=lid=='b1',push=True))
    CUTS.append(('c02_'+lid,beats,[(w,i/len(beats)) for i,w in enumerate(words.split('|') if words else [],1)]))

def guards(f):
    for i in range(4):
        f.on('GUARD'+str(i+1),at=(1120+(-1)**i*((i+1)//2)*369,1140-i*49),d=1 if i!=2 else -1,emo='worried')
    f.put(1470,lambda c:[T.gull(c,(137*j+f.t*127)%2600,230+103*q.sin(j*4)+j%3*82,'fly',1.5,f.t+j) for j in range(24)])
def sandwich(f):
    f.carry('GUARD1','bread',(1120,1140),emo='worried')
    def steal(c):
        x,y=f.s.rigs['GUARD1']['prop']
        t=ramp(f.p,.2,.75)
        away=ramp(f.p,.75,1)
        bx,by=x+364-210*t+111*away,y-163+165*t-95*away
        T.gull(c,bx,by,'fly',2.35,f.t,-1)
        a,b=(bx-95,by-22) if f.p>=.75 else (x+59,y-20)
        line(c,[(a-15,b-4),(a+15,b+3)],'a44c33',16)
        line(c,[(a-15,b-6),(a+15,b+1)],'ffdf63',7)
    f.put(1470,steal)
seq('n1',"it's two|it's got|the gulls",('gr_rock:sunrise+landing','wide',lambda f:landing(f)),(S,'wide',lambda f:f.opts.update(boat='ferry',x=779+735*f.p,y=790,ride=dict(scale=.31,wake=.75))),
    (Y,'wide',guards),(Y,(1250,740,2.5),sandwich))

def sentence(f,term='90 DAYS'):
    def page(c,t):
        T.place(c,0,18-38*ramp(f.p),1,-.085+.08*ramp(f.p))
        box(c,-374,-245,748,490,'fff0c8')
        T.text(c,0,-149,'GULL ROCK   •   COURT ORDER',615,34)
        line(c,[(-320,-103),(320,-103)],'734432',4)
        T.text(c,0,-36,'BEN' if term=='90 DAYS' else 'ARTHUR',500,55)
        T.text(c,0,87,term,586,117,'a33538')
        T.text(c,0,174,'BANK DAMAGE' if term=='90 DAYS' else 'BOAT THEFT',500,33)
        T.finger(c,[(-521,320),(-365,165),(-327,144)],67)
        c.restore()
    q.insert(f,page)
# Keep the vehicle out of the flash-forward until the brake breaks.
TRAVEL={
    'promise_n92':(12,20,1.32),
    'promise_n101':(461,0,1.07),
    'promise_n22':(55,28,1.16),
    'promise_n23':(154,24,1.09),
}
def move(camera,shot,u):
    if shot.action in TRAVEL:
        dx,dy,zoom=TRAVEL[shot.action]
        x,y,z=shot.camera
        hold=1 if shot.action=="promise_n92" else 0
        k=ramp(u/(shot.duration+hold-1/30))
        return dict(camera,cx=x+dx*k,cy=y+dy*k,z=z*(1+(zoom-1)*k))
    return camera

def damage(f):
    f.opts.update(car=False,bag=False,dust=.42-.31*f.p)
    def chips(c):
        for i in range(14):
            a=(f.p*1.4+i*.381)%1
            x=(717 if f.s.stage==I else 1739)+(i*197%720)-350
            T.place(c,x+38*a*q.sin(i),325+680*a*a,(1-a**9)*(.6+i%4*.24),i+5*a)
            q.poly(c,[(-10,-5),(7,-9),(12,6),(-6,9)],'ffdfaa',2)
            c.restore()
    f.put(1050,chips)
    if f.s.stage==I:
        def coin(c):
            x=749+409*(1-(1-f.p)**1.6)
            oval(c,x,1120,44,7,'996246')
            T.place(c,x,1080,1,(x-749)/40)
            oval(c,0,0,40,40,'ffb631',5)
            oval(c,0,0,31,31,'ffe382',3)
            T.text(c,0,0,'$',43,43,'93501c')
            c.restore()
        f.put(1121,coin)
seq('n2','because|you broke it',(J,q.INSERT,sentence),(R+'+hole',(1630,405,1.43),damage),
    (I,(808,943,2.23),damage))
def brake(f):
    def snap(c,t):
        p=ramp(f.p,.14,.55)
        oval(c,0,260,152,54,'483937')
        oval(c,0,240,93,28,'191926')
        x=84+78*p
        line(c,[(0,238-173*p),(x,-42-123*p)],'544349',48)
        box(c,x-148,-69-123*p,296,55,'b44129',26)
        T.finger(c,[(780,302-95*p),(x+87,-19-123*p),(x+47,-72-123*p),(x+20,-15-123*p)],83)
    q.insert(f,snap)
def aisle(f):
    def hide(c):
        for j,x in enumerate((258,508,1885,2130)):
            d=1 if j<2 else -1
            c.save()
            c.rectangle(x-110,1024,220,270);c.clip()
            pose=q.C.pose('TRAM'+str(j+1),f.t,d,'scared')
            pose.update(look=(.63*d,-.57),no_shadow=True,root_y=.18)
            q.K.draw(c,'TRAM'+str(j+1),x,1412+9*q.sin(f.t*6+j),pose,f.t,.97)
            c.restore()
            for a in (-1,1):
                oval(c,x+55*a,1249,37,23,'453639',4)
                line(c,[(x+55*a-31,1261),(x+55*a+31,1261)],'d6ba91',6)
                T.finger(c,[(x+82*a,1183),(x+93*a,1204),(x+76*a,1206)],18)
        T.place(c,1480-425*f.p,1202,1,-6*f.p)
        oval(c,0,0,68,68,'6a3833',5)
        oval(c,0,0,50,50,'e59844',4)
        oval(c,9,-6,40,41,'8f4536',3)
        c.restore()
    f.put(1310,hide)
    f.on('BOY',at=(873,1260),emo='scared')
def impact(f):
    inside=f.s.stage==I
    p=.73+.27*ramp(f.p,0,.43) if inside else .22+.51*f.p
    f.opts.update(push=p,dust=.48*ramp(p,.38,.66)*(1-ramp(p,.82,1)),bag=False)
    front=856+568*p if inside else 972+980*p
    x=front+(132 if inside else 119)
    y=1012 if inside else 842+.132*front+18
    def brace(c):
        pose=f.pose(B,-1,'worried')
        pose.update(lean=-.19,ankles={'l':(-.11,-.038),'r':(.19,-.038)},look=(-.6,0))
        if inside:
            left,right=(front+5,y-262),(front+3,y-179)
        else:
            angle=.132*(1-p*.3)
            def edge(h):
                return front-6+h*q.sin(angle),y-18-h*q.cos(angle)
            left,right=edge(249),edge(183)
        pose=q.A.touch(pose,B,x,y,1,l=left,r=right)
        return q.K.draw(c,B,x,y,pose,f.t,1)
    f.actor(B,1080,brace)
seq('n3','its brakes|there were|you stood|it stopped',(R,'wide',lambda f:f.opts.update(push=.22*f.p)),
    (R+'+aisle',q.INSERT,brake),(R+'+aisle','wide',aisle),(R,(1460,798,1.11),impact),(I,(1220,711,1.03),impact))
def bill(c,x,y,a):
    T.place(c,x,y,1,a)
    box(c,-53,-24,106,48,'90b87a',3,3)
    box(c,-44,-18,88,36,'c1d99b',2,1)
    T.text(c,0,0,'$',55,34)
    c.restore()

def clean(f):
    f.opts.update(dust=.18*(1-f.p))
    step=int(f.s.shot.action[-1])
    u=ramp(f.p,.08,.83)
    low=(0,u,1-u,0)[step-1]
    def bag(c):
        p=f.pose(B,-1,'focused')
        k=f.s.scale(1150)
        p.update(lean=-.21-.32*low,look=(-.63,.66),root_y=.24*low)
        p=q.A.touch(p,B,1870,1150,k,l=(1733-119*low,908+230*low),r=(1930,998+85*low))
        return q.K.draw(c,B,1870,1150,p,f.t,k)
    f.actor(B,1150,bag)
    def notes(c):
        for x,y,a in [(1460,1173,-.27),(1540,1100,.31),(1780,1192,-.1)]:
            bill(c,x,y,a)
        x,y=f.s.rigs[B]['hands']['l']
        if step<3:bill(c,1579,1153,-.2)
        else:
            drop=ramp(f.p,.22,.69) if step==4 else 0
            c.save();c.rectangle(1300,600,540,343 if step==4 else 610);c.clip()
            bill(c,x-38,y+4+73*drop,-.22+.81*drop)
            c.restore()
            T.finger(c,[(x+10,y-5),(x-8,y+4),(x-21,y+2-14*drop)],14)
        oval(c,1680,934,51,8,'604139',2)
        if step==2:
            box(c,0,0,330,1350,'443637')
            box(c,320,0,51,1350,'755243')
            box(c,207,1060,420,355,'252c37',44)
            oval(c,426,1061,230,169,'252c37')
            oval(c,412,782,143,150,'845645')
            oval(c,412,858,136,77,'362321')
            oval(c,541,812,19,29,'925c49')
            box(c,256,648,333,91,'283441',27)
            box(c,253,720,367,28,'131d2b',12)
            box(c,511,678,32,31,'e1b341',6)
    f.put(1250,notes)
def flight(f):
    clean(f)
    for j in range(3):
        f.walk('TRAM'+str(j+1),(1580-j*345,1220),(60,1220),gait='run',t0=0,emo='worried',over={'reach':{'l':(-.21,-.55)}} if j==1 else {})
seq('n4','so the|and you|you were',(I,(1260,810,1.06),flight),(I,(1130,714,.92),clean),
    (I,(1720,880,1.51),clean),(I,(1635,994,2.95),clean))
def court(f):
    f.seat('JUDGE','judge',d=-1,emo='worried')
    f.on(B,at=(823,1120),emo='worried',over={'look':(.35,.6*ramp(f.p))})
    for i in range(3):f.on('TRAM'+str(i+1),at=(116+i*208,1196+i*30),emo='worried')
seq('n5','but then|so you',(J,(1280,725,1.07),court),(J,(636,763,1.43),court),(J,(913,648,3.22),court))
seq('b1','',(J,(832,703,2.09),court))

def sill(f,p=.43):
    q.climb(f,p,out=True,jar=False)
    f.seat(A,'arthur',emo='worried')
seq('n6','one leg|and a voice',(V,'BARS',lambda f:q.BARS(f,jar=False)),(C,(1200,435,1.52),lambda f:sill(f,.06+.37*ramp(f.p))),
    (C,(1210,291,2.12),sill))
def warning(f):
    # Split speech across three views. Drive Arthur from the real VO on the two live shots.
    from dataclasses import replace
    f.s.shot=replace(f.s.shot,dialogue=True)
    sill(f)
    def watch(c):
        x,y=f.s.rigs[A]['hands']['l']
        P.clock(c,x-28,y+33,49)
    f.put(1400,watch)
def wipe(f):
    f.crowd(hide=[211])
    f.opts.update(wipe=ramp(f.p,.1,.9))
seq('a1','we all|even if',(C,(1590,571,1.06),warning),(H,'LINE',wipe),(C,(1891,635,3.45),warning))
def old(f):
    f.seat(A,'arthur',emo='smile' if f.id=='c02_n9' and f.p>.46 else 'worried',over={'look':(-.45,.42-.62*ramp(f.p)),'lean':-.052*ramp(f.p,.15,.8)})
def photo(f):
    def print_(c,t):
        T.place(c,0,17,1,-.08+.09*ramp(f.p))
        box(c,-408,-266,816,532,'fff6d5')
        c.save();c.rectangle(-377,-239,754,408);c.clip()
        q.grad(c,-377,-239,754,408,'dab88b','b06e40')
        for x in range(-340,360,82):line(c,[(x,-240),(x,170)],'bb854e',3)
        box(c,-380,121,760,54,'a1724c')
        ink='492d26'
        for x,d in [(-101,1),(101,-1)]:
            T.place(c,x,0,1,0)
            if d>0:
                for k in (-1,1):
                    box(c,k*31-23,9,46,131,'674739',7)
                    box(c,k*31-23,80 if k<0 else 97,46,54 if k<0 else 37,'382725',6)
                    oval(c,k*36,137,33,12,ink)
                    line(c,[(k*33,99),(k*33,122)],'b18a64',4)
                box(c,-67,-85,134,141,'50342b',25)
                q.poly(c,[(-45,-80),(0,8),(45,-80)],'fff2ca',3)
                for k in (-1,1):
                    q.poly(c,[(0,-57),(22*k,-70),(22*k,-42)],ink,3)
                    line(c,[(k*64,-53),(k*76,29)],ink,27)
                    oval(c,k*76,39,13,15,'efbc86')
            else:
                oval(c,0,-127,82,88,ink)
                oval(c,47,-200,32,30,ink)
                q.poly(c,[(-59,-80),(59,-80),(48,-7),(116,145),(-119,145),(-48,-7)],'fff1ce',4)
                for k in (-1,1):
                    line(c,[(k*59,-55),(k*72,-3),(-k*52,-26+10*k)],ink,31)
                    line(c,[(k*59,-55),(k*72,-3),(-k*52,-26+10*k)],'ecd2a7',25)
                    oval(c,-k*52,-26+10*k,17,12,'ecb587')
            oval(c,0,-137,76,78,ink)
            oval(c,0,-128,68,65,'efbc86',4)
            q.poly(c,[(-69,-133),(-66,-177),(-17,-207),(57,-184),(69,-146),(22,-172),(-33,-154),(-18,-177)],ink,2)
            for k in (-1,1):
                oval(c,k*26,-127,12,16,'fff8df',2)
                oval(c,k*26+4*d,-126,7,12,ink,1)
                oval(c,k*26+2*d,-131,3,4,'fff9e2',0)
                line(c,[(k*12,-149),(k*38,-148+6*k)],ink,5)
                if d>0:oval(c,k*13,-99,16,7,ink,1)
            line(c,[(-11,-87),(0,-88-5*d),(11,-87)],ink,3)
            c.restore()
        c.restore()
        T.text(c,0,211,'Wedding of Arthur & Elsie',576,48)
        T.finger(c,[(-464,321),(-361,132),(-306,100)],71)
        c.restore()
    q.insert(f,print_)
def rowing(f):
    f.opts.update(x=840+750*f.p)
    q.boat(f,'row',(A,),scale=1.12,wake=1)
def rope(f):
    def loop(c,t):
        a=ramp(f.p,.1,.84)
        x=-110+247*ramp(f.p,.54,.99)
        y=84-264*a
        def cord(pts):
            line(c,pts,'503324',44)
            line(c,pts,'dda55b',31)
            line(c,[(x,y-6) for x,y in pts],'ffe2a0',6)
        def arc(j):
            return [(x+154*q.cos(i*q.pi/32),y+63*q.sin(i*q.pi/32)) for i in range(j,j+33)]
        cord(arc(32))
        box(c,-200,-55,180,544,'895135',15,6)
        for j in range(5):
            u=-181+34*j
            line(c,[(u,-51),(u+7,123),(u,418)],'613a2b',7)
        oval(c,-110,-56,91,39,'ca915c',6)
        oval(c,-110,-56,54,21,'ab7545',3)
        if y<-98:cord(arc(32))
        cord(arc(0))
        cord([(x+154,y),(x+219,y-12),(760,y+82)])
        T.place(c,x+232,y-38,3.3,-1.19)
        T.palm(c,T.BEN,'614737')
        T.grip(c,T.BEN,-15,0)
        T.finger(c,[(18,4),(4,-13),(-9,-16)],11)
        c.restore()
    q.insert(f,loop)
seq('n7','seventy|so he|without|he got one',(C,(1830,721,2.13),old),(C,q.INSERT,photo),
    (S,(1200,807,1.02),rowing),(S,q.INSERT,rope),(J,q.INSERT,lambda f:sentence(f,'1 YEAR')))
seq('n8','somebody',(C,(1893,633,3.12),old),(H,'BOARD',q.BOARD))
def light(f):
    strike=next(a for a,b,w in f.s.shot.line["words"] if w=="lights")
    glow=ramp(f.s.t,strike,strike+.19)
    f.opts.update(lamp=False)
    f.on('ELSIE',at=(675,924),emo='smile')
    def wick(c):
        # Match the window table transform in gr_storm. Arthur’s cup is empty.
        oval(c,-8+.68*1385,209+.68*766,.68*43,.68*9,"ead8b3",2.72)
        if glow<1:unlit(c)
        if glow:
            c.push_group()
            q.S.lantern(c,810,719,1.1)
            c.pop_group_to_source()
            c.paint_with_alpha(glow)
    f.put(956,wick)
    f.put(1440,lambda c:q.halo(c,810,715,240,240,'ffc55c',glow*(.38+.04*q.sin(f.t*7))))

def overlay(c,shot,u,t,camera):
    # "Every evening" spills over the edit. Dissolve the live window into Arthur.
    if shot.action!='promise_n93' or u>=1:return
    import camera as cm
    from filmkit import core,chapters
    prev=core.registry().at(shot.start-1)
    view=move({},prev,prev.duration+u)
    c.save()
    c.push_group()
    cm.apply(c,view)
    c.set_source_surface(core.background(prev.stage,prev.size,prev.camera[2]))
    c.paint()
    chapters.play(c,prev,prev.duration+u,t,{})
    c.pop_group_to_source()
    c.paint_with_alpha(1-ramp(u,.71,1))
    c.restore()

seq('n9','a lamp|so he',(V,'LAMP',q.LAMP),('gr_elsie+window',(810,633,2.35),light),(C,(1900,632,3.86),old))
seq('n10',"there's|next to|he packed",(H,(1320,900,2.65),q.LINE),(H,(1230,386,1.45),q.LINE),
    (H,'BOARD',q.BOARD),('gr_cell:day',(1820,1030,2.56),lambda f:case_leaf(f)))
def vow(f):
    old(f)
    def seven(c,r):
        for side,n in [("l",5),("r",2)]:
            x,y=r["hands"][side]
            oval(c,x,y,20,18,T.BEN,2)
            for j in range(n):
                u=j-(n-1)/2
                T.finger(c,[(x+7*u,y-6),(x+14*u,y-41+abs(u)*6)],10)
    f.on(B,at=(1290,1070),emo="smile",after=seven,over=dict(motion_yaw=0,face_yaw=.14,reach={"l":(-.29,-.57),"r":(.29,-.57)},look=(.63,0)))
seq('n11','you can|but',(C,(1500,555,1.03),lambda f:sill(f,.43*(1-ramp(f.p)))),
    (C,(1290,663,2.45),vow),(H,'LINE',q.LINE))

def landing(f):
    def sign(c):
        for x in (894,1518):
            box(c,x,829,46,294,'684134')
        box(c,802,771,849,176,'593d39',10,7)
        box(c,818,787,817,144,'8f5942',8,4)
        T.text(c,1226,857,'GULL ROCK',731,103,'fff2cb')
        for x in (841,1610):oval(c,x,859,9,9,'efc680')
    f.put(1123,sign)

WAIVE={
    # The speeding tram drives both planted shoes backwards until it stops.
    'SLIDE_NO_STEPS':{'promise_n34','promise_n35'},
    # Ben descends from the table under the window to stand beside the bed.
    'CUT_LEVEL':{'promise_n112'},
    # "I tripped" is addressed to the judge on the right, beyond this crop.
    # The visible witnesses on the left are listening from behind him.
    'EYELINE':{'promise_b11'},
}

def unlit(c):
    box(c,785.8,671.7,48.4,94.6,"907859",7,5.5)
    for y in (668.4,756.4):box(c,775.9,y,68.2,14.3,"40323a",3,0)
    line(c,[(810,755),(810,733)],"392b2d",6)

def case_leaf(f):
    def leaf(c):
        T.place(c,1894,1026,1,.28+.065*q.sin(6*f.t))
        q.poly(c,[(0,0),(13,8),(6,14),(20,16),(31,32),(33,17),(45,16),(36,7),(40,1),(24,4),(18,-4)],'e99b30',2)
        line(c,[(0,0),(27,13)],'9a512f',2)
        c.restore()
    f.put(1160,leaf)

# c02_n10_01: the camera travels along the front row, so heads pass the picture's edge; c02_n9_03: Elsie's window dissolves into Arthur. Both looked at large.
for _k,_v in {'HEAD_EDGE':{'c02_n10_01'},'POP':{'c02_n9_03'}}.items():WAIVE.setdefault(_k,set()).update(_v)
