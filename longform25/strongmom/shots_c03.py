"""Friday's experiments, Saturday's rescue."""
import math
import sm_kit as q
import sm_memes as G
from sm_kit import Frame,ramp,P,K,FX
from sm_places import line,oval,box,poly
CUTS,WAIVE,AIR,NEW_TIME=[],{},set(),set()
S,R,H,D,E='sm_street:day','sm_road:day','sm_harbour:day','sm_kitchen:day','sm_beach:day'
B,M,O='BEN','MOM','OMAR'
def seq(lid,j,keys,views,*words):
    beats=[]
    for i,cam in enumerate(views):
        n=j+i
        name='friday_'+str(n)
        globals()[name]=lambda s,n=n:draw(s,n,s.u,s.u/s.length)
        beats.append(q.cut(keys[i] if isinstance(keys,list) else keys,name,cam,'close' if cam[2]>2 else 'medium',lid[0]!='n'))
    CUTS.append(('c03_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))

seq('n1',42,S,[(1750,701,1.43),(1600,685,2.45),(1790,568,1.01),(1990,355,4.3)],'mom','then','omar')
seq('o1',46,S,[(1895,309,2.05)])
def draw(s,j,t,u):
    if j>=57:return shore(s,j,t,u)
    if j<=46:
        lift=0 if j<44 else 235+45*ramp(t,0,1.36) if j==44 else 280
        with Frame(s,set_live=False) as f:
            f.put(510,lambda c:P.shed(c,1990,861,lift))
            if j<=43:
                v=ramp(u,.38,.86) if j==43 else 0
                def thumbs(c,r):                             # one proud thumb up, then it sinks
                    x,y=r['hands']['r'];k=r['h']/23*.040
                    with q.local(c,x,y,k,1.9*v):
                        q._ink_shape(c,'ffdbb7','854e3d',(-9,-9),(-12,-20,-13,-36,-5,-38),(4,-40,6,-28,5,-12),(-9,-9),lw=1.5)
                        box(c,-19,-14,38,34,'ffdbb7',12,1.5)
                        for i in range(1,4):line(c,[(2,-14+8.6*i),(18,-14+8.6*i)],'854e3d',1.3)
                f.on(B,at=(1410,1105),emo='happy' if v<.5 else 'shame',after=thumbs,
                     over=dict(arms_front=True,reach={'r':(.24,-.52+.18*v)}))
                if j==42:f.walk(O,(1870,839),(1990,839),emo='happy')
                f.on(M,at=(1730,1105),d=-1,emo='focused')
            else:
                if j==44:f.on(B,at=(1410,1105),emo='surprise')
                if j==44:f.lift("shed",x=1990,g=1040,h=429,paint=False,contacts=[(1894,861-lift),(2086,861-lift)])
                def leaves(c,r):
                    x,y,h=r['head']
                    for i,(a,b,w) in enumerate(((-.42,-.93,-.5),(.06,-1.06,.35),(.52,-.86,.8))):   # three real leaves stuck in his hair
                        with q.local(c,x+a*h,y+b*h,h/52,w):
                            poly(c,[(-13,0),(-5,-6.5),(5,-6),(14,0),(5,6),(-5,6.5)],'8fb53f',1.3)
                            line(c,[(-17,0),(9,0)],'55752a',1.2)
                f.put(870,lambda c:s._keep(O,lambda:q.M.draw(c,'talk' if j==46 else 'idle',O,1990,839-lift,t,-1,s.scale(839),over=s._face(O,dict(emo='laugh'))),after=leaves)())
                if j==46:f.put(2000,lambda c:G.M6(c,1695,435,u,.32))
    elif j<50:
        L=s.length
        a=ramp(t,.60*L,1.05*L) if j==49 else 0
        h=150*(ramp(t,.02*L,.24*L)-ramp(t,.52*L,.66*L)) if j==49 else 0
        with Frame(s,splash=int(j==47),lift=h,away=a) as f:
            if j==48:f.walk(M,'blind',(754,1130),emo='focused')
            if j==49:
                f.on(M,at=(754,1130),over=lambda p:q.A.touch(dict(p,arms_front=True,emo='focused'),M,754,1130,s.scale(1130),r=(880,1000-h+78*a)),after=lambda c,r:q.palm(c,*r['hands']['r'],.84,1))
    elif j==50:
        with Frame(s,set_live=False) as f:
            pat=math.sin(2*math.pi*ramp(t,f.said('he')-.25,f.said('wheel')+.24))**2
            def wheel(c,r):
                x,y=r['hands']['l']
                c.arc(x+133,y+68,149,0,math.tau)
                c.set_source_rgb(.14,.13,.18);c.set_line_width(22);c.stroke()
                oval(c,x+133,y+68,41,41,'343044')
                box(c,510,y+97,1300,342,'374056')
            def bus(c):
                with q.local(c,1200,667,.58):
                    c.translate(0,5*math.sin(t*11))
                    c.set_source_surface(q.bus_inside(t),-1200,-675);c.paint()
            f.put(700,bus)
            f.on('DRIVER',at=(1200,1150),emo='happy',over=dict(arms_front=True,motion_yaw=0,reach={'l':(-.22,-.44),'r':(.22,-.44-.20*pat)}),after=wheel)
    elif j<=54:
        # Same sweep in three locations. The grip and broom share a wrist.
        def brush(c,r):
            x,y=r['hands']['r']
            offset=160 if j==51 else 0
            a=x+133+113*math.cos(6*t)
            line(c,[(x,y),(a,1045+offset)],'855340',10)
            poly(c,[(a-30,1030+offset),(a+30,1030+offset),(a+58,1082+offset),(a-59,1082+offset)],'efb548')
            for i in range(7):line(c,[(a-29+i*10,1047+offset),(a-40+i*13,1080+offset)],'ac633b',3)
        with Frame(s,set_live=False) as f:
            def load(c,x,y):
                if j==51:P.fridge(c,0,0)
                elif j==52:P.piano(c,0,10,250)
                else:q.OB.car(c,0,40,232,colour='silver')
            f.lift(load,x=1140,g=1250 if j==51 else 1105,h=422,contacts=[(1042,803 if j==51 else 659)],feeling='delighted',
                   over=dict(emo='laugh' if j==54 else 'happy',reach={'l':(-.235,-1.04),'r':(.31+.065*math.cos(t*6),-.45)}))
            f.put(1260,lambda c:brush(c,s.rigs[M]))
            if j<54:
                cue=f.said(['fridge','piano','car'][j-51])
                f.put(1800,lambda c:G.M7(c,1660,500,(t-min(cue,s.length-1.13))/1.12,.76,j-50))
    elif j<=56:
        with Frame(s,neighbor=False) as f:
            f.put(919,lambda c:q.OB.car(c,1080,919,185,colour='silver'))
            for who,x,d in [(B,915,1),(M,1440,-1)]:
                act=(who==B)==(j==55)
                v=ramp(t,.24,1.1) if j==56 else .08*math.sin(t*9)
                def bag(c,r,d=d):
                    x,y=r['hands']['r' if d==1 else 'l']
                    q.groceries(c,x+25*d,y,.96)
                f.on(who,at=(x,1140),d=d,emo=('happy' if j==55 or v>=.55 else 'focused') if act else 'laugh',
                     over=dict(arms_front=True,reach={'r' if d==1 else 'l':(d*.32,-.28-v*.41)} if act else {}),
                     after=bag if act else None)
seq('n2',47,R,[(920,933,2.05),(1142,665,.92),(1050,790,1.73),(1200,671,1.56)],'mom','the bus','good')
seq('n3',51,[D,H+'+room',S],[(1200,675,.8),(1200,642,1.1),(1190,633,.93)],'then','then')
seq('n4',54,S,[(1140,768,3.55),(1160,862,1.57),(1190,820,1.69)],'it must','pretending')
# Omar stands on the raised shed floor at 839, outside the street polygon.
WAIVE['FEET_OFF_FLOOR']={'c03_n1_01','c03_n1_03','c03_o1_01','c03_n1_04'}

seq('n5',57,E,[(1200,675,.8),(1750,956,1.35),(460,851,2.05)],'thirty','two')
seq('n6',60,E,[(1490,632,2.33),(1200,1004,2.82),(1340,957,4.85)],'you','she')
seq('b1',63,E,[(1060,974,4.7)])
seq('n7',64,[E,E,E+'+behind'],[(1390,1140,3.4),(1200,1033,2.62),(1200,675,.8)],'she gives','and')
seq('n8',67,E,[(503,977,2.56),(1250,607,1.16),(1200,675,.8)],'the whale','then')
def shore(s,j,t,u):
    if j<61:
        with Frame(s,y=1150,mode='gone' if j==59 else 'sand') as f:
            if j==58:
                def book(c,r):
                    x,y=r['hands']['l']
                    G.E3(c,x-23,y,u,.23)
                f.on('Q1',at=(1950,1210),d=-1,over=dict(reach={'l':(-.27,-.46)}),after=book)
                f.put(1260,lambda c:pail(c,1660,1200))
            if j==59:
                give=.5+.5*math.sin(t*4.2)
                for i,(who,x,d) in enumerate([('Q4',205,1),('Q2',445,1),('Q5',690,-1)]):
                    def bucket(c,r,i=i,d=d):
                        a,b=r['hands']['r' if d==1 else 'l']
                        if i!=1:pail(c,a,b+128)
                    f.on(who,at=(x,1245),d=d,over=dict(arms_front=True,face_yaw=.4*d,
                         reach={('r' if d==1 else 'l'):(d*(.24+.09*give),-.44-.05*give)}),after=bucket)
            if j==60:
                def breath(c):                               # one slow breath: a soft cloud leaves the blowhole and drifts away
                    y=1150-545*(1+.024*math.sin(t*1.23))
                    line(c,[(1412,y+13),(1436,y+7),(1462,y+8),(1486,y+15)],'22354a',9)
                    v=(t-.35)/2.2
                    if 0<v<1:
                        for i in range(16):
                            w=min(1,v*1.5)*(.35+.65*((i*7)%16)/15)
                            side=math.sin(i*2.4)
                            oval(c,1450+side*(18+105*w*w)+34*v*w,y-12-150*w,17+46*w,15+36*w,'ffffff',0,.40*math.sin(math.pi*min(1,v*1.02))**.7)
                f.put(1200,breath)
    elif j<=65:
        with Frame(s,mode='gone') as f:
            def far(c):
                x,y,z=s.shot.camera
                k=1.25/z*(1 if j!=64 else 1.4)
                with q.local(c,x,y-90/z,k):
                    c.set_source_surface(q.beach_blur(t),-1200,-675);c.paint()
            f.put(1100,far)
            if j!=64:
                f.on(B,'talk' if j==63 else 'idle',(1110 if j==65 else 1060,1170),1,emo='sad',over=dict(arms_front=True,reach={'r':(.31,-.49)} if j==65 else {}))
            no=.34*math.sin(9*t)*math.sin(math.pi*u) if j==62 else 0
            def passbag(c,r):
                a,b=r['hands']['l']
                x,y=s.rigs[B]['hands']['r']
                v=ramp(u,.26,.7)
                q.groceries(c,a+(x-a)*v,b+(y-b)*v,.8)
            if j!=63:
                f.on(M if j<64 else 'MOMSEA',at=(1290 if j==65 else 1340,1180),d=-1,emo='sad',over=dict(face_yaw=-.46+no,arms_front=True,reach={'l':(-.31,-.49)} if j==65 else {}),after=passbag if j==65 else None)
            if j>=64:
                def flats(c):
                    q.shoes_flat(c,1470,1186,.62,d=1,lift=70*(1-ramp(u,0,.5))*(j==64))
                f.put(1210,flats)
    elif j==66:
        v=ramp(u,0,1)
        g=1150-238*v
        with Frame(s,mode='carry',x=1200,y=g,progress=1.57*v,who='MOMSEA') as f:
            f.put(581,inlet)
            if v>.53:
                def wade(c):                              # only her feet go under; rings run out from her legs
                    a=min(1,(v-.53)/.2)
                    oval(c,1200,g+4,58*a,13*a,'50c4c8',0)
                    for k in (0,.5):
                        w=(t*.8+k)%1
                        with q.local(c,1200,g+4):
                            c.scale(1,.24);c.arc(0,0,(58+60*w)*a,0,math.tau);c.set_source_rgba(1,1,.95,.8*(1-w));c.set_line_width(7);c.stroke()
                f.put(1200,wade)
    else:
        v=ramp(u,.02,.86)
        with Frame(s,mode='swim' if j==68 else 'gone',phones=float(round(ramp(u,.06,.8)*24)/24) if j==69 else False,x=1040+1090*v) as f:
            if j==67:
                def stop(c,r):
                    x,y=r['hands']['r']
                    pail(c,x,y+128)
                f.on('Q2',at=(386,1170),over=dict(arms_front=True,reach={'r':(.32,-.5)}),after=stop)
                f.on('Q3',at=(605,1170),d=-1,emo='surprise',over=dict(reach={'l':(-.32,-.5)}))
            if j>=68:f.put(581,inlet)
            if j==68:
                f.put(574,lambda c:FX.splash(c,585,602,t,size=300))
                f.on('MOMSEA',at=(1200,852),emo='sad')
                f.put(860,lambda c:oval(c,1200,844,160,26,'53bbb8',0,.94))
            if j==69:
                for i,x in enumerate((248,1880,585,2130,873,1630)):
                    z=ramp(u,.04+i*.075,.29+i*.075)
                    f.on('Q'+str(i+1),at=(x,1280+(i%2)*45),d=1 if x<1200 else -1,over=dict(arms_front=True,motion_yaw=.2 if x<1200 else -.2,reach={'r':(.28,-.41-.44*z)}),hold=('phone','r',dict(view='back')))
                f.put(1400,lambda c:K.draw(c,'MOMSEA',1350,1460,q.M.pose('idle',t,1,'MOMSEA'),scale=1.85,view='back'))
                f.put(1800,lambda c:G.M8(c,104,348,u,.71))
def pail(c,x,y):
    line(c,[(x-48,y-74),(x,y-128),(x+48,y-74)],'64463e',6)
    poly(c,[(x-55,y-80),(x+55,y-80),(x+38,y),(x-38,y)],'f05441')
    oval(c,x,y-80,56,12,'a13231',3)
def inlet(c):
    poly(c,[(630,622),(1770,622),(1460,874),(1290,930),(1100,926),(942,860)],'50c4c8',0)
    line(c,[(740,713),(944,860),(1100,926),(1290,930),(1460,874),(1660,714)],'faf6da',13)
    for i in range(11):
        x=990+i*37
        oval(c,x,723+133*(i*7%11)/11,36,4,'d5f7ed',0,.7)
# The 200 extras are cached offscreen by beach_crowd. Creation of a tile
# records a rig only on cache miss. The same painted people persist throughout.
WAIVE['POP']={'c03_n5_','c03_n6_','c03_b1_','c03_n7_','c03_n8_'}
# beach_tile and beach_crowd coordinates are relative to the surface at y=603.
WAIVE['FEET_OFF_FLOOR'].update({'c03_n5_','c03_n6_','c03_b1_','c03_n7_','c03_n8_'})
# Rear view: the walk recedes in depth (1150 to 912), not along world X.
WAIVE['WALK_IN_PLACE']={'c03_n7_03'}
# Two hundred thumb-sized extras lift their phones to film; one arm passes a face for a frame.
WAIVE['FACE_COVER']={'c03_n8_03'}
