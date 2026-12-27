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
seq('n2','because|you broke it',(J,q.INSERT,sentence),(R+'+hole',(1400,603,.94),lambda f:f.opts.update(dust=.35*(1-f.p))),
    (I,(1070,714,1.37),lambda f:f.opts.update(dust=.18)))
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
    for i in range(4):
        x=[245,561,1875,2200][i]
        f.on('TRAM'+str(i+1),at=(x,1260),d=1 if i<2 else -1,emo='worried',over={'root_y':.24,'motion_yaw':.12 if i<2 else -.12,'face_yaw':.16 if i<2 else -.16,'reach':{'l':(-.2,-.34),'r':(.2,-.34)}})
    f.on('BOY',at=(773,1260),emo='worried')
    f.put(1330,lambda c:oval(c,1310-435*f.p,1191,33,35,'cc4324'))
def impact(f):
    inside=f.s.stage==I
    p=.73+.27*ramp(f.p,0,.43) if inside else .22+.51*f.p
    f.opts.update(push=p,dust=.48*ramp(p,.38,.66)*(1-ramp(p,.82,1)),bag=False)
    front=856+568*p if inside else 972+980*p
    x=front+(132 if inside else 161)
    y=1012 if inside else 842+.132*front+18
    def brace(c):
        pose=f.pose(B,-1,'worried')
        pose.update(lean=-.19,ankles={'l':(-.11,-.038),'r':(.19,-.038)},look=(-.6,0))
        pose=q.A.touch(pose,B,x,y,1,l=(front+5 if inside else front+35,y-262),r=(front+3 if inside else front+24,y-179))
        return q.K.draw(c,B,x,y,pose,f.t,1)
    f.actor(B,1080,brace)
seq('n3','its brakes|there were|you stood|it stopped',(R,'wide',lambda f:f.opts.update(push=.22*f.p)),
    (R+'+aisle',q.INSERT,brake),(R+'+aisle','wide',aisle),(R,(1460,798,1.11),impact),(I,(1220,711,1.03),impact))
def clean(f):
    f.opts.update(dust=.28*(1-f.p))
    def bag(c):
        p=f.pose(B,-1,"worried")
        p.update(lean=-.18,look=(-.45,.42))
        k=f.s.scale(1150)
        lift=48*(1-ramp(f.p,.1,.78)) if f.s.shot.action=="promise_n44" else 0
        p=q.A.touch(p,B,1870,1150,k,l=(1715,946-lift))
        return q.K.draw(c,B,1870,1150,p,f.t,k)
    f.actor(B,1150,bag)
def flight(f):
    clean(f)
    for j in range(3):
        f.walk('TRAM'+str(j+1),(1580-j*345,1220),(60,1220),gait='run',t0=0,emo='worried',over={'reach':{'l':(-.21,-.55)}} if j==1 else {})
def cash(f):
    clean(f)
    def note(c):
        x,y=f.s.rigs[B]["hands"]["l"]
        p=ramp(f.p,.08,.72)
        T.place(c,x,y,1,.36-.93*p)
        box(c,-108,-26,116,52,"95c485")
        T.text(c,-50,0,"$",70,42)
        T.finger(c,[(0,0),(-18,3)],16)
        c.restore()
    f.put(1250,note)
seq('n4','so the|and you|you were',(I,(1260,810,1.06),flight),(I,(1130,714,.92),clean),
    (I,(1750,832,1.56),clean),(I,(1635,994,3.5),cash))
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
        for who,x,d in [(A,-149,1),('ELSIE',137,-1)]:
            q.K.draw(c,who,x,373,q.C.pose(who,0,d,'smile'),0,1.29)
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
        h=118*ramp(f.p)
        pts=[(-100+178*q.sin(i*q.pi/30),h-30-154*q.cos(i*q.pi/30)) for i in range(61)]
        pts.extend([(183,-174+h),(670,-330+h)])
        for color,width in [("523327",42),("d99b57",29)]:line(c,pts,color,width)
        for j in range(3):
            x=246+j*47
            T.finger(c,[(x+60,-436+h),(x,-225+h),(x+6,-148+h)],52)
    q.insert(f,loop)
seq('n7','seventy|so he|without|he got one',(C,(1830,721,2.13),old),(C,q.INSERT,photo),
    (S,(1200,807,1.02),rowing),(S,q.INSERT,rope),(J,q.INSERT,lambda f:sentence(f,'1 YEAR')))
seq('n8','somebody',(C,(1893,633,3.12),old),(H,'BOARD',q.BOARD))
def light(f):
    f.opts.update(lamp=f.s.t>=next(a for a,b,w in f.s.shot.line["words"] if w=="lights"))
    f.on('ELSIE',at=(675,924),emo='smile')
    if f.opts['lamp']:f.lantern(810,715,226)
    else:f.put(956,lambda c:unlit(c))
seq('n9','a lamp|so he',(V,'LAMP',q.LAMP),('gr_elsie+window','pane',light),(C,(1900,632,3.86),old))
seq('n10',"there's|next to|he packed",(H,'LINE',q.LINE),(H,(1230,386,1.45),q.LINE),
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
    # The aisle walk polygon excludes the two rows of benches. The riders
    # are hiding beneath those benches. The child is peeking around the end.
    'FEET_OFF_FLOOR':{'promise_n33'},
    # The speeding tram drives both planted shoes backwards until it stops.
    'SLIDE_NO_STEPS':{'promise_n34','promise_n35'},
    # Ben descends from the table under the window to stand beside the bed.
    'CUT_LEVEL':{'promise_n112'},
    # "I tripped" is addressed to the judge on the right, beyond this crop.
    # The visible witnesses on the left are listening from behind him.
    'EYELINE':{'promise_b11'},
}

def unlit(c):
    box(c,786,672,48,94,'907859')
    for y in (663,752):box(c,776,y,68,14,'40323a')
    line(c,[(810,751),(810,733)],'392b2d',6)

def case_leaf(f):
    def leaf(c):
        T.place(c,1894,1026,1,.28+.065*q.sin(6*f.t))
        q.poly(c,[(0,0),(13,8),(6,14),(20,16),(31,32),(33,17),(45,16),(36,7),(40,1),(24,4),(18,-4)],'e99b30',2)
        line(c,[(0,0),(27,13)],'9a512f',2)
        c.restore()
    f.put(1160,leaf)
