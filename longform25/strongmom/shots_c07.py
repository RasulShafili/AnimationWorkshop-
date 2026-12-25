"""Saturday in the square. Storyboard numbers 140–190."""
from math import sin, cos
import sm_kit as q
import sm_memes as G
from sm_kit import Frame, P, ramp, bell, local

CUTS, PAN, WAIVE, AIR, NEW_TIME = [], {'sat_150':(-10,150,1.45,'ease'),'sat_154':(30,70,1.5,'ease'),'sat_148':(260,0,1.,'')}, {}, set(), set()
B,M='BEN','MOM'
W='sm_square:day'
E=W+'+empty'
U=W+'+under+empty'
F=W+'+face+empty'
R=W+'+back+empty'

def sequence(lid,start,draw,views,*words):
    beats=[]
    for i,(stage,x,y,z) in enumerate(views):
        j=start+i
        key='sat_'+str(j)
        globals()[key]=lambda s,j=j:draw(s,j,s.u,s.u/s.length)
        beats.append(q.cut(stage,key,(x,y,z),'close' if z>=2 else 'wide' if z<1 else 'medium',lid[0]!='n' and lid not in ('b3','m2')))
    CUTS.append(('c07_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))

def bird(f,k):
    f.put(801,lambda c:G.E7(c,1085,1080,.5,lean=k))

SHOPPERS=tuple(q.K.extra(6080+i,'adult') if who.startswith('X5553:') else who for i,who in enumerate(q.cast.CROWD[:24]))
DINERS=tuple(q.K.crowd(40,seed=83,ages=('adult','teen','elder')))
def shoppers(f,fear=0):
    for i,who in enumerate(SHOPPERS):
        x=60+i%12*204+(i//12)*92+36*sin(i*7)
        y=1162+i//12*78+i*37%36
        if fear:                                             # all heads turn to the tower, hands up, a step back
            d=1 if x<1090 else -1
            a=ramp(fear,.04+.03*(i%6),.2+.03*(i%6))
            f.on(who,'idle',(x-d*46*ramp(fear,.3+.04*(i%5),.75+.04*(i%5)),y),d,t=f.t+i*.4,
                 over=dict(emo='shock' if a>.4 else 'neutral',mouth=.6*a,look=(d*.6,-.9*a),arms_front=True,
                           reach={'l':(-.15-.03*(1-a),-.40-.17*a),'r':(.15+.03*(1-a),-.40-.17*a)}))
            continue
        f.on(who,('idle','talk','idle','wave')[i%4],(x,y),1 if i%2==0 else -1,t=f.t+i*.4)

def market(s,j,t,u):
    with Frame(s,state='moved') as f:
        bird(f,0)
        shoppers(f)
        f.on(M,'idle',(840,1162))
        if j==140:return
        runner(f,j,t,u)

sequence('n1',140,market,[(E,1200,675,.8),(E,2040,1140,2.55),(E,1320,1245,5.2)],'you run','and then')

def runner(f,j,t,u):
    def slip(c,r):
        a,b=r['hands']['l']
        with local(c,a,b,.039,.23*sin(16*t)):
            q.ticket(c,-416,0)
    if j==142:
        a=ramp(t,f.said("crack")-.24,f.said("crack")+.15)
        def split(c):
            pts=[(1085,1092),(1112,1129),(1106,1146),(1150,1177),(1143,1196),(1192,1231),(1184,1248),(1226,1281),(1221,1296),(1262,1327),(1291,1331)]
            P.crack(c,pts,15,a,((3,(38,-6)),(5,(-44,16)),(7,(46,-3))))
        f.put(805,split)
    if j==141:
        f.walk(B,(2340,1310),(1320,1310),-.1,gait='run',after=slip,feeling='understanding')
    else:
        f.on(B,'idle',(1320,1310),-1,feeling='jaw_drop',after=slip)
def move(camera,shot,u):
    if shot.action=="sat_141":
        camera=dict(camera,cx=max(1320,2040-440*u))
    if shot.action in ('sat_167','sat_172','sat_175','sat_176'):camera=dict(camera,cx=shot.camera[0])
    return camera

def collapse(s,j,t,u):
    k=.58*ramp(u,.03,.98) if j==144 else 0 if j==143 else .58
    with Frame(s,state='moved' if j==143 else 'open',lean=k) as f:
        bird(f,k)
        if j==143:
            a=ramp(t,f.said('opens')-.45,f.said('opens')+.45)
            def cave(c):
                P.pit(c,a,1085,1072,238,40)
                for i in range(13):                          # paving slabs tip in from the rim
                    b=ramp(a,.1+i%5*.12,.55+i%5*.11)
                    x=1085+(i-6)*36
                    if 0<b<1:
                        with local(c,x,1100-6*abs(i-6)+34*b,1-.45*b,(-1)**i*1.2*b):
                            P.poly(c,[(-17,-7),(12,-9),(19,4),(-11,8)],'d9a878',2)
            f.put(790,cave)
        elif j==144:
            shoppers(f,max(u,.01))
            f.on(M,'idle',(840,1162),feeling='jaw_drop')
            f.on(B,'idle',(1320,1310),-1,feeling='jaw_drop')
        else: cafe(f,j,t,u)

sequence('n2',143,collapse,[(E,1120,1060,3.3),(E,1200,675,.8),(E,1708,1005,9),(E,1540,1016,6)],'the clock','there are','and the stones')
from functools import lru_cache

@lru_cache(maxsize=2)
def window(phase):
    surface=q.cairo.ImageSurface(q.cairo.FORMAT_ARGB32,1650,680)
    c=q.cairo.Context(surface)
    u=phase/32
    t=u*1.7
    c.scale(10,10)
    c.translate(-1626,-971)
    c.save()
    c.rectangle(1626,971,165,68)
    c.clip()
    P.rect(c,1626,971,165,68,"60454b")
    for i in range(40):
        row,col=divmod(i,8)
        a=ramp(u,.03*col,.03*col+.3)
        x=1637+20*col+3*sin(i*7)
        y=1013+13*row+2*sin(i*4)
        with local(c,x,y,.093+.002*row):
            p=q.M.pose('idle',t+i,-1,DINERS[i])
            p.update(emo='shock',motion_yaw=.6-1.4*a,look=(-a,-a))
            q.K.draw(c,DINERS[i],0,0,p)
    P.rect(c,1626,971,165,68,'a6e2ea',.15)
    for x in [1681,1736]:P.rect(c,x,971,2,68,P.cream)
    c.restore()
    return surface

def cafe(f,j,t,u):
    def glass(c):
        with local(c,1626,971,.1):
            c.set_source_surface(q.cafe_window(round(t*12)/12))
            c.paint()
        with local(c,1569,991,1,-.42*abs(sin(10*t))):
            P.line(c,[(0,0),(-21,0)],P.ink,7)
            P.line(c,[(0,0),(-21,0)],P.gold,4.5)
            P.oval(c,0,0,4.5,4.5,P.gold,1)
    f.put(799,glass)

def scatter(s,j,t,u):
    k=.58+.17*u if j==147 else .75+.21*u
    with Frame(s,state='open',lean=k) as f:
        bird(f,k)
        for i,who in enumerate(SHOPPERS):
            x=60+i%12*204+(i//12)*92+36*sin(i*7)
            y=1162+i//12*78+i*37%36
            d=1 if x>1190 else -1
            if j==148 and d>0:continue
            f.walk(who,(x,y),(x+d*2100,y),-.3-.025*(i%6)-(2 if j==148 else 0),gait='run_scared')
        if j==147:f.on(B,'idle',(1320,1310),-1,feeling='jaw_drop')
        if j==147:f.walk(M,(330,1190),(1010,1190),max(.3,s.length-1.3),gait='sprint',emo='focused')
        else:f.walk(M,(450,1162),(1900,1162),-.05,gait='sprint',emo='focused')
sequence('n3',147,scatter,[(E,1200,881,1.13),(E,860,1085,3.0)],'one person')


def brace(f,j,t,u):
    a=ramp(t,f.said('catches')-.18,f.said('catches')+.13)
    f.lift('tower',x=1100,g=1230,h=865,lift=1-.34*a+.02*sin(31*t)*(1-ramp(t,.2,1.6)),feeling='effort',amount=.35+.65*a,paint=False)
    def falling(c):
        y=1230-865*1.07+865*.12*.34*a-195*(1-a)
        with local(c,1100,y,865/418,.09*.65):P.corner(c,0,0,scale=.52)
    f.put(900,falling)
    if a>.6:
        f.put(1300,lambda c:grit(c,t-f.said("catches")))

def catch(s,j,t,u):
    with Frame(s,set_live=False) as f:brace(f,j,t,u)
sequence('n4',149,catch,[(U,1160,675,.84)])


def grit(c,t):
    a=ramp(t,0,.7)
    for i in range(42):
        d=(-1)**i
        x=1100+d*(95+a*(70+i*7))
        y=1230-sin(a*3.14)*(15+i*37%52)
        q.oval(c,x,y,4+i%8,2+i%4,'97664d',a=.56*(1-a))

def trapped(f):
    # the forty stay visible behind the cafe window until they are out
    def glass(c):
        with local(c,1626,971,.1):
            c.set_source_surface(q.cafe_window(round(f.t*4)/4));c.paint()
    f.put(799,glass)

def wide(f,k=1,ben=True,late=False,glow=False):
    bird(f,k)
    x=1180
    pts=[(a,P.edge(k,'wide',a)) for a in (1162,1198)]
    f.lift('tower',x=x,g=1093,h=79,contacts=pts,paint=False)
    trapped(f)
    if glow:f.put(1080,lambda c:P.halo(c,x,1052,120,95,'fff3b8',.62))
    if ben:f.on(B,'idle',(1280 if late else 1460,1093 if late else 1180),-1,feeling='understanding' if late else 'jaw_drop')

def rescue(s,j,t,u):
    with Frame(s,hole=.65+.35*ramp(u,.08,.95) if j==153 else 1) as f:
        if j==150:wide(f,glow=True)
        elif j==151:abyss(f,t,u)
        elif j==152:crew(f,t,u)
        else:rear(f,j,t,u)
sequence('n5',150,rescue,[(W,1200,675,.8),(E,1090,1080,4),(E,1670,1020,2.35),(R,1200,715,1.2)],"she can't",'so she','cut a hole')

def abyss(f,t,u):
    wide(f)
    def sink(c):
        a=ramp(u,0,.69)
        if a<1:
            with local(c,1030+40*a,988+101*a*a,1-.97*a,4*a):
                P.box(c,-27,-18,54,36,'bd7951',4)
        v=bell(u,.63,.98)
        if v:
            for i in range(12):
                q.oval(c,1070+(i-6)*8*v,1080-v*(15+i*13%34),2,4,'84dad6',a=v)
    f.put(960,sink)

def crew(f,t,u):
    wide(f)
    for i in range(3):
        y=1116+i*17                                          # they pass behind Ben, never over him
        f.walk('FIRE'+str(i+1),(1200-310*i,y),(2250,y),-.24+i*.12,gait='run')


def rear(f,j,t,u):
    opening=.65+.35*ramp(u,.08,.95) if j==153 else 1
    if j!=186:
        def waiting(c):
            c.save()
            with local(c,1190,900,opening):
                c.new_path()
                for q_ in P.WALL_HOLE:c.line_to(*q_)
                c.close_path()
            c.clip()
            for i in range(3):                               # full-size people: the hole is low, so we see them from the knees up
                who=DINERS[i+1]
                q.M.draw(c,'idle',who,1190+(i-1)*138,968,t+i,1-2*(i==2),scale=.94*f.s.scale(976),
                         over=dict(emo='happy' if j!=153 else 'scared',look=(0,0)))
            c.restore()
            with local(c,1190,900,opening):
                for i in range(11):P.box(c,-324+59*i,-16+i%3*8,61,39,'e1ae7b')
        f.put(975.5,waiting)
    def saw(c,r):
        x,y=r['hands']['r']
        P.line(c,[(x-6,y+4),(x+96,y)],'5b6470',20)
        P.box(c,x-86,y-34,92,58,P.gold,12,4);P.box(c,x-70,y-20,34,30,'5b6470',5,3)
        P.line(c,[(x-10,y-32),(x+6,y-58),(x+46,y-52),(x+52,y-12)],P.ink,10)
        for radius,col in [(66,P.ink),(58,'c9d0d0'),(20,P.red)]:P.oval(c,x+114,y,radius,radius,col)
        for i in range(7):
            a=(t*4+i*.17)%1
            P.line(c,[(x+162+a*70,y+36+a*i*9),(x+177+a*70,y+36+a*i*9)],P.gold,4)
        for lab,(hx,hy) in dict(l=r['hands']['l'],r=(x+24,y-54)).items():   # one hand on the grip, one on the front handle
            P.oval(c,hx,hy,17,16,q.K.spec('FIRE1')['skin'],3)
    f.on('FIRE1','idle' if j==153 else 'wave',(671,976),1,after=saw if j==153 else None,
         over=dict(arms_front=True,reach={'r':(.37,-.46+.132*cos(t*5)),'l':(.16,-.44+.132*cos(t*5))}) if j==153 else {})
    if j==153:f.on('FIRE2','idle',(1870,978),-1)
    else:                                                    # one firefighter waves them on: the way out stays free
        f.walk(DINERS[0 if j==170 else 39],(1180,990),(2390,990),.13)

def public(s,j,t,u):
    down=.4*u if j==184 else .4+.6*u if j==185 else 0
    with Frame(s,phones_down=down) as f:
        if j>=184:
            f.set_live=False
            load(f,1.5,-9*ramp(u,.3,.84) if j==187 else 0,1 if j==187 else down,j==187)
            f.on(B,'idle',(1241,1099),-1,emo='sad',over=dict(root_y=.15,ankles={'l':(-.13,-.038),'r':(.13,-.038)}))
        else:wide(f,ben=j!=155,glow=j==154)
        if j==155:
            f.on(B,'idle',(1460,1180),-1,over=dict(look=(-1,-1+1.3*ramp(u,.16,.76)),face_yaw=-.5,emo='sad'))
        if j in (155,184):phone(f,j,t,u)
        if j==185:f.put(1900,lambda c:ashamed_one(c,s,t,u))

def ashamed_one(c,s,t,u):
    # She films, looks past her phone at the two of them, and lets it sink.
    v=ramp(u,.30,.62)
    seen=ramp(u,.08,.26)
    p=q.M.pose('idle',t,1,'Q1')
    p.update(emo='shame' if u>.2 else 'neutral',mouth=.04,arms_front=True,face_yaw=.55,face_roll=.10*v,
             look=(.9-.6*ramp(u,.66,.9),.35-.55*seen+1.1*ramp(u,.66,.9)),blink=0,
             reach={'r':(.30-.10*v,-.66+.33*v),'l':(-.12,-.36)})
    r=q.K.draw(c,'Q1',640,1880,p,t,scale=2.75)
    x,y=r['hands']['r']
    with local(c,x+6,y-60,1,.10+.5*v):
        P.box(c,-46,-92,92,176,P.ink,14)
        P.box(c,-38,-82,76,150,'95cfee',6)
        P.rect(c,-12,-60,24,122,'e2b981')
        P.poly(c,[(-16,-60),(16,-60),(0,-78)],'1f8f84',2)
    q.oval(c,x-14,y-10,26,20,q.K.spec('Q1')['skin'],'6b3a26',3)

def news(s,j,t,u):
    if j==156:intimate(s,j,t,u)
    else:public(s,j,t,u)
sequence('n6',154,news,[(W,1150,960,1.2),(W,1340,1060,3.22),(U,1100,516,2.35)],"everybody's","her face")


def phone(f,j,t,u):
    def screen(c):
        with local(c,1120 if j==155 else 1190,1040+390*ramp(u,.14,.85)*(j==184),1,-.07):
            P.box(c,-73,-131,146,262,P.ink,16)
            c.save()
            c.rectangle(-64,-119,128,223)
            c.clip()
            P.rect(c,-64,-119,128,223,'95cfee')
            with local(c,-487,-143,.4):
                P.clocktower(c,'open',1,(9,5))
                G.E7(c,1085,1080,.5,lean=1)
            c.restore()
            P.oval(c,0,87,11,11,P.red)
            q.grip(c,-54,84,1.27,angle=2.08)
    f.put(1800,screen)


def intimate(s,j,t,u):
    if j==161:return plunge(s,j,t,u)
    if j in (170,186):return rescue(s,j,t,u)
    if j>=169:return shelter(s,j,t,u)
    if 166<=j<=168:return scratch(s,j,t,u)
    if j==165:
        with Frame(s,set_live=False) as f:
            f.lift("jolt",x=1100,g=1230,h=865,t=1.5,feeling="itch")
            v=ramp(t,.05*s.length,.9*s.length)
            f.put(1900,lambda c:q.point(c,1420+330*(1-v)+6*sin(9*t),668+520*(1-v),2.3,angle=-.95))
        return
    if j==164:
        with Frame(s,set_live=False) as f:
            load(f,1.5,1.8*sin(32*t))
            f.walk(B,(1460,1180),(1220,1180),f.said("run")-.14,gait="sprint",emo="focused")
        return
    with Frame(s,set_live=False) as f:
        if j in (157,159):
            f.set_live=True
            bird(f,1)
            face='delighted' if j==159 and t<f.said("isn't") else 'understanding'
            f.on(B,'talk' if j==157 else 'idle',(1460,1180),-1,feeling=face,
                 over=dict(face_yaw=-.47,look=(-.86,.12)))
            return
        feeling='itch'
        amount=.42+.44*u+.12*sin(12*t)
        over=dict(face_yaw=.4,nose_big=True)
        if s.shot.dialogue:over.update(mouth=f.voice(M))
        if j>=162:
            clock=.56+.95*ramp(t,0,f.said("back")+.29) if j==162 else 1.5
            dy=7*sin(t*35) if j==163 else 0
            f.lift("jolt",x=1100,g=1230,h=865,t=clock,feeling=feeling,amount=amount,over=over,
                   contacts=[(a,1230-865*1.07+.059*(a-1100)+dy) for a in (906,1294)])
            return
        if j==160:
            f.lift('jolt',x=1100,g=1230,h=865,t=.34*ramp(t,.25,f.said('second')+.36),feeling='itch',amount=amount,over=over)
            return
        f.lift('tower',x=1100,g=1230,h=865,feeling=feeling,amount=amount,over=over)

sequence('b1',157,intimate,[(E,1415,1060,6)])
sequence('m1',158,intimate,[(U,1150,496,2.1)])
sequence('n7',159,intimate,[(E,1460,1045,8),(U,1160,635,1),(W,1200,675,.8)],'she tries','and the tower')


def plunge(s,j,t,u):
    with Frame(s,set_live=False) as f:
        clock=.34+.22*ramp(t,f.said('drops')-.13,f.said('drops')+.13)
        load(f,clock)
        f.on(B,'idle',(1460,1180),-1,feeling='jaw_drop')
        a=ramp(t,f.said('drops')-.02,f.said('drops')+.3)     # and everybody screams
        for i,(x,y) in enumerate(((210,1236),(470,1270),(730,1232),(1700,1262),(1960,1236),(2220,1268))):
            d=1 if x<1100 else -1
            f.on(SHOPPERS[(5,9,2,14,7,17)[i]],'idle',(x-d*70*ramp(a,.1,1),y),d,
                 over=dict(emo='shock' if a>.2 else 'neutral',mouth=a*(.65+.3*abs(sin(17*t+i))),look=(d*.6,-.8*a),arms_front=True,lean=-d*.10*a,
                           reach={'l':(-.17-.05*a,-.40-.42*a),'r':(.17+.05*a,-.40-.42*a)}))

def load(f,clock,wobble=0,down=0,crane=False):
    drop=ramp(clock,.34,.52)+.13*bell(clock,.49,.65)
    y=79*(.145*drop+.008*sin(42*clock)*bell(clock,.5,1.35))+wobble
    def leaning(c):
        c.save()
        c.translate(0,65);c.scale(1,.936)
        with local(c,0,y):
            c.transform(q.cairo.Matrix(1,0,-.085*drop,1,85*drop,0))
            P.clocktower(c,'cranes' if crane else 'open',1,(9,45 if crane else 5))
            G.E7(c,1085,1080,.5,lean=1)
        c.restore()
    f.put(800,leaning)
    f.put(850,lambda c:q.phones(c,1-down))
    pts=[(a,P.edge(1,'wide',a)+wobble) for a in (1162,1198)]
    f.lift('jolt',x=1180,g=1093,h=79,contacts=pts,paint=False,t=clock)
    if not crane:trapped(f)

sequence('n8',162,intimate,[(U,1170,499,1.87),(U,1085,603,2.46),(W,1260,896,1.16),(U,1520,724,1.52),(F,1200,675,.85)],'but now','the tower','right under','and you put')

def scratch(s,j,t,u):
    with Frame(s,set_live=False) as f:
        approach=ramp(u,.02,.69) if j==166 else 1
        left=ramp(t,f.said('left')-.71,f.said('left')+.13) if j==168 else 0
        relief=ramp(t,f.said('breathes')-.17,f.said('out')+.29) if j==168 else 0
        feeling='relief' if relief else 'itch'
        amount=relief or .7+.09*sin(t*6)
        face=dict(face_yaw=.43,nose_big=True,nose_insert=True,face_roll=0)
        if j==167:face.update(mouth=f.voice(M))
        f.lift('jolt',x=900,g=2370,h=2350,t=1.5,feeling=feeling,amount=amount,over=face)
        def rub(c):
            x,y,r=s.rigs[M]['head']
            nx,ny=q._nose_center(dict(face,mom_face=feeling,mom_amount=amount))
            with local(c,x,y,r):
                q.point(c,nx+.058-.083*left+1.55*(1-approach),ny+.02+.31*(1-approach),.0053,angle=-1.22)
        f.put(2600,rub)

sequence('m2',167,intimate,[(F,1150,700,1.05)])
sequence('n9',168,intimate,[(F,1200,675,.81),(U,1270,637,1.15),(R,1200,742,1.13)],'the tower','and the first')

def shelter(s,j,t,u):
    with Frame(s,set_live=False) as f:
        dy=7*sin(34*t)*(1-ramp(t,0,f.said('stops')+.15)) if j==169 else 0
        mood='relief'
        face=dict(face_yaw=.45,nose_big=True)
        if j>=171:
            mood='understanding'
            if j in (178,179):mood='quiet_cry'
            if j in (182,183):mood='tired_proud'
            if j in (173,177,179):face.update(mouth=0)
            face.update(look=(.95,-.08),emo="sad",blink=1. if abs(t-.47*s.length)<.075 else 0.)
            if s.shot.dialogue and s.shot.line["who"]==M:face["mouth"]=f.voice(M)
        if j==183:
            face.update(emo='smile',mouth=.35*bell(u,.12,.7),blink=1. if abs(t-.8)<.075 else 0.)
        if j==182:face.update(mouth=.15+.14*sin(t*12))
        if j==181:
            face.update(blink=1. if .22<u<.78 else 0.,mouth=0)
            mood='quiet_cry' if u<.5 else 'tired_proud'
            def wipe(c):
                a=1-ramp(u,.02,.30)+ramp(u,.74,.98)
                x,y,r=s.rigs[M]['head']
                q.dry_face(c,x+.02*r+420*a+7*sin(7*t),y+.37*r+250*a-24*ramp(u,.3,.7),.0036*r,t)
            f.put(2020,wipe)
        if mood in ('quiet_cry','tired_proud'):
            for k in ('emo','blink','look'):
                if not(j==181 and k=='blink'):face.pop(k,None)
        f.lift('jolt',x=1100,g=1230,h=865,t=1.5,feeling=mood,amount=u if mood=='quiet_cry' else .85,over=face,
               contacts=[(a,1230-865*1.07+.059*(a-1100)+dy) for a in (906,1294)])
        beside(f,j,t,u)

def beside(f,j,t,u):
    pose=dict(root_y=.14,ankles={'l':(-.12,-.038),'r':(.12,-.038)},
              face_yaw=-.5,look=(-1,.08),emo='sad')
    if j==169:
        a=ramp(u,0,.48)
        pose['reach']={'l':(-.31+.13*a,-.59+.35*a)}
    if j in (172,173):
        pose.update(emo='smile',reach={'l':(-.244,-.497)},arms_front=True)
    if 174<=j<=180:
        a=ramp(u,.10,.62) if j==174 else 1 if j==175 else 1-.52*ramp(u,.02,.52) if j==176 else .48*(1-ramp(u,.36,.74)) if j==180 else .48
        pose.update(reach={"l":(-.10-.13*a,-.29-.21*a)},arms_front=True)
        if j==174:pose.update(look=(-.54,1))
    if j==179:
        pose.update(look=(-1,.68-.6*ramp(u,.23,.64)))
    if j in (175,176):pose['mouth']=f.voice(B)
    if j in (182,183):pose={k:v for k,v in pose.items() if k not in ('emo','look')}
    if j==183:pose.update(emo="smile",mouth=.42*ramp(u,.43,.81))
    def gesture(c,r):
        if 174<=j<=180 and j!=179 and a>.16:
            fold=ramp(u,.50,.86) if j==174 else 1-ramp(u,.03,.34) if j==180 else 1
            q.held_slip(c,r,'l',fold=fold,angle=-.08)
        if j in (172,173):
            x,y=r['hands']['l']
            q.point(c,x-6,y-93,.74,angle=-.16,show_sleeve=False)
    f.on(B,'idle',(1595,1230),-1,over=pose,after=gesture,**(dict(feeling='listening',amount=u) if j in (182,183) else dict(feeling='tearful_smile',amount=u) if j==179 else {}))

sequence('m3',171,intimate,[(U,1010,627,2.48)])
sequence('b2',172,intimate,[(U,1350,646,1.44)])
sequence('n10',173,intimate,[(U,1345,600,1.75),(U,1470,796,2.49)],'and you')

# A dialogue spanning two storyboard cuts cannot use two whole-line locks.
sequence('b3',175,intimate,[(U,1360,692,3.25),(U,1340,625,1.45)],'how are')
sequence('n11',177,intimate,[(U,1350,630,1.84)])
sequence('m4',178,intimate,[(U,1060,640,2.75)])
sequence('b4',179,intimate,[(U,1510,638,2.41)])

def overlay(c,shot,u,t,camera):
    if shot.action not in ('sat_167','sat_175','sat_176'):return
    from filmkit import core
    import camera as cam
    text='Number four hundred and thirteen.' if shot.action=='sat_175' else 'How are you, Mom?'
    visible,_=core._aligned_visible(shot.line,t)
    if shot.action=='sat_167':
        x,y=cam.world_to_screen(camera,742,905)
        if visible:q.I.bubble(c,shot.line['text'],visible,262,905,(x,y),u*30,40,475)
        return
    if shot.action=='sat_176':visible=max(0,visible-5)
    if visible:
        x,y=cam.world_to_screen(camera,1476,684)
        q.I.bubble(c,text,min(visible,len(text.split())),max(315,x-407),160,(x,y),u*30,40,475)

sequence('n12',180,intimate,[(U,1320,678,.93),(U,1040,632,2.9),(U,1550,605,2.28),(U,1330,640,1.73)],'you dry','you ask','the whale')

sequence('n14',184,public,[(W,1200,1030,2.6),(W,1200,913,1.16)],'all over')
sequence('n15',186,lambda s,j,t,u:(rescue if j==186 else public)(s,j,t,u),[(R,1200,706,1.08),(W,1200,675,.8)],'and three')

def release(s,j,t,u):
    with Frame(s,set_live=False) as f:
        a=0 if j==188 else .58*ramp(u,0,1) if j==189 else .58+.42*ramp(u,0,.79)
        f.put(2100,lambda c:q.ten(c,1200,607,3.05,a))
sequence('n16',188,release,[(F,1200,644,1.19),(U,1130,675,.85),(F,1220,725,1.04)],'so you','one by one')


# Each cached crowd is drawn in its own 2400x300 surface, then composited
# at y=895. The rig recorder sees surface-local feet and a fresh cast on
# cache misses. In 184 the banks are outside the tight phone crop entirely.
banks={'sat_'+str(i) for i in (150,154,155,161,164,184,185,187)}
WAIVE={
    'POP':banks|{'sat_145','sat_146'}, # cached window reuses all forty diners
    'FEET_OFF_FLOOR':banks|{'sat_145','sat_146', # diners clipped to their own pane
                            'sat_153','sat_170', # (feet) inside
                            'sat_151','sat_152'}, # cached bank + rescuers beside the crack. inside the building, behind the sill
    'SLIDE_NO_STEPS':{'sat_185','sat_150','sat_154','sat_161','sat_164'},
    'CUT_SIZE':{'sat_152','sat_155','sat_185'}, # same cached bank, other zoom
    # # cache measured against pan. Feet baked in place.
    'FACE_COVER':{'sat_184'}, # offscreen banks only
    'FLOATING':{'sat_164'}, # single airborne sprint frame
    'HEAD_EDGE':{'sat_174','sat_175'}, # inserts crop at the ticket, deliberately
    'EDGE_CUT':{'sat_174','sat_175'},
    'ELBOW':{'sat_145','sat_144','sat_161'}, # hands on their heads (scream); # diners press their palms against the pane
    'TEXT_OUT':{'sat_141','sat_142'}, # small rotated ticket, ink inside local paper
    'FROZEN':{'sat_150','sat_151','sat_161','sat_171'}, # held breath, moving stone / face
}
