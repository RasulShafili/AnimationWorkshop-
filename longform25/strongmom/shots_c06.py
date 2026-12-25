from math import sin,cos,pi
import sm_kit as q
import sm_memes as G
from sm_kit import Frame,ramp,local,oval,line,text,box,P
CUTS,AIR,WAIVE,NEW_TIME=[],set(),{},set()
B,M,R='BEN','MOM','ROSIE'
ink='293046'
def seq(lid,start,keys,views,*words):
    beats=[]
    for i,v in enumerate(views):
        j=start+i
        name='sc_'+str(j)
        globals()[name]=lambda s,j=j:draw(s,j,s.u,s.u/s.length)
        key=keys[i] if isinstance(keys,list) else keys
        beats.append(q.cut(key,name,v,'close' if v[2]>2 else 'medium',lid[0]!='n' and len(views)==1))
    CUTS.append(('c06_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))

D='bedroom:night'
H='sm_kitchen:dusk'
A='sm_kitchen:sunrise'
seq('n1',122,D,[(925,768,1.35),(1200,675,1.01),(1200,690,1.28)],'you count','a sofa')
seq('n2',125,D,[(754,867,1.86),(765,762,3.6)],'but')
seq('n4',127,D,[(1200,675,.94),(1220,374,1.47),(1200,680,1.05)],'one more',"there's no")
seq('n5',130,D,[(1200,619,1.8),(1220,938,1.63),(1200,925,1.75)],'who','i can')
seq('n6',133,D,[(790,780,4.4)])
seq('n7',134,[H,H,'bedroom:sunrise'],[(1115,749,1.5),(1130,834,2.51),(769,783,3.84)],'in her','for you')
seq('n8',137,A,[(1770,740,1.33),(2060,985,2.65),(1200,690,1.37)],'her shoes','a note')
NEW_TIME={'c06_n7_01','c06_n7_03'}
def quilt(c):
    box(c,-10,-10,2420,1370,'434577')
    for i in range(16):
        line(c,[(i*175,0),(i*175-220,1350)],'676288',6)
        line(c,[(0,i*154),(2400,i*154-180)],'676288',6)
    P.halo(c,1200,648,1150,1000,'ffd977',.51)
def papers(c,j,f,u):
    quilt(c)
    if j==127:
        # The open cardboard box from above: four flaps, four walls, and one last sheet at the bottom.
        with local(c,1200,680,1,-.03+.05*u):
            W,H2,w,h=640,400,560,330
            for pts,col in (([(-W,-H2),(W,-H2),(W+40,-H2-190),(-W-40,-H2-190)],'dba06a'),([(-W,H2),(W,H2),(W+40,H2+190),(-W-40,H2+190)],'e3ab75'),
                            ([(-W,-H2),(-W,H2),(-W-230,H2+30),(-W-230,-H2-30)],'d2935c'),([(W,-H2),(W,H2),(W+230,H2+30),(W+230,-H2-30)],'d2935c')):
                P.poly(c,pts,col,6)
            for pts,col in (([(-W,-H2),(W,-H2),(w,-h),(-w,-h)],'a86c3f'),([(-W,H2),(W,H2),(w,h),(-w,h)],'c2834f'),
                            ([(-W,-H2),(-W,H2),(-w,h),(-w,-h)],'b47646'),([(W,-H2),(W,H2),(w,h),(w,-h)],'9a6038')):
                P.poly(c,pts,col,4)
            P.rect(c,-w,-h,2*w,2*h,'8a5533')
            line(c,[(-w,0),(w,0)],'764527',5)
            box(c,-w,-46,2*w,92,'c9a368',0,0,.55)
            up=ramp(u,.42,.95)
            with local(c,60-20*up,10-60*up,.56+.10*up,.22-.20*up):
                box(c,-470+18*up,-455+30*up,970,940,'4a2a1a',8,0,.35)
                box(c,-485,-470,970,940,'fff6db',16,5)              # face down: only blank paper
                line(c,[(-440,150),(440,142)],'eadfb9',4)
            with local(c,60-20*up-275-55*up,10-60*up+150+10*up):q.point(c,0,0,2.1,angle=.39)
        return
    if j<=124:
        change=ramp(f.t,f.said('boat')-.32,f.said('boat')) if j==123 else ramp(f.t,f.said('same')-.3,f.said('same'))
        for i in range(2):
            n=(107 if i else 106) if j==124 else (9 if i else 1)
            with local(c,1200+(i-change)*1310,675,1,.05*sin(u*4+i)):
                q.ticket(c,0,0,1,n,('The same sofa.','','') if n==107 else None,True)
                if n==107:P.sofa(c,-110,150,150)
        q.point(c,883+232*u,723,1.64,angle=.46)
        return
    q.ticket(c,1200,675)
    if j==130:
        box(c,715,155,970,349,'eed2a0',6)
        box(c,717,711,965,522,'eed2a0',6)
    if j==128:
        box(c,711,502,978,651,'eed2a0',9)
    if j==129:q.point(c,1560-75*sin(u*pi),885,1.45,angle=-.65)
    if j==130:
        q.jar(c,1380,686,.91)
        q.point(c,855+285*ramp(u,.46,.94),718,1,angle=.3)
    if j==131:
        y=885+274*ramp(f.t,f.said('when')-.14,f.said('when')+.45)
        box(c,710,y,980,350,'eed2a0')
        q.point(c,1420,905+185*ramp(u,.54,.9),1.15,angle=-.4)
    if j==132:q.point(c,1330+210*u,1102,1.3,angle=-.34)

def lying(c,note):
    c.save();c.translate(1530,928);c.scale(1,.30);c.rotate(-.05);note(c,0,0,.24);c.restore()

def draw(s,j,t,u):
    with Frame(s,set_live=j in (134,135,137,138,139)) as f:
        if j in (123,124) or 127<=j<=132:
            f.put(2100,lambda c:papers(c,j,f,u))
        elif j in (122,125,126,133,136):
            def pile(c):
                for i in range(6 if j==122 else 13):
                    left=i%2==0
                    q.flat(c,(548 if left else 872)+(i*47)%(92 if left else 86),918+(i*29)%44,82,27+i,.7*sin(i*2.6),stamped=True,squash=.36)
            def carton(c):
                x,g=432,1172
                P.halo(c,x,g,150,20,'3a2030',.35)
                P.poly(c,[(x-104,g-128),(x+104,g-128),(x+84,g-164),(x-84,g-164)],'6d4024',3)
                P.poly(c,[(x-84,g-164),(x+84,g-164),(x+98,g-196),(x-98,g-196)],'c58650',3)
                P.poly(c,[(x-104,g-128),(x-84,g-164),(x-146,g-150),(x-158,g-118)],'d79a62',3)
                P.poly(c,[(x+104,g-128),(x+84,g-164),(x+146,g-150),(x+158,g-118)],'d79a62',3)
                box(c,x-104,g-128,208,128,'cf9059',3,3)
                P.rect(c,x-13,g-126,26,60,'e3bd83')
                P.poly(c,[(x-104,g-128),(x+104,g-128),(x+116,g-98),(x-116,g-98)],'e0a66e',3)
            def lamp(c):
                line(c,[(1269,862),(1269,720)],ink,10)
                oval(c,1269,853,56,10,'664357')
                P.poly(c,[(1224,688),(1314,688),(1350,770),(1190,770)],'ffbb62',4)
                P.halo(c,1269,771,316,264,'ffcd6a',.43)
            f.put(1090,pile)
            f.put(1172,carton)
            if j!=136:f.put(981,lamp)
            else:f.put(1520,lambda c:P.halo(c,940,685,478,377,'ffca80',.35))
            a=ramp(u,.15,.78)
            def slip(c,r):
                if j in (133,136):q.held_slip(c,r,'r',B,116,413,1.,.05,d=1)
                if j==122:q.held_slip(c,r,'r',B,88,27,1.,.05,d=1)
                if j==126:
                    x,y=r['hands']['r']
                    q.fingers(c,x,y,.27,opened=a*5,cuff=False)
            f.seat(B,'bed',d=1,after=slip,feeling='understanding',amount=a if j==126 else .94,
                   over={'reach':{'r':(.205,-.47+.053*sin(t*7) if j==125 else -.47-.05*a),'l':(-.16,-.35)},'look':(.44,.82),'blink':.32*a if j in (133,136) else .08,'lean':.017*sin(2*t)})
        elif j<136:
            a=ramp(t,f.said('took'),f.said('number')+.52) if j==134 else ramp(u,.45,.94)
            # 134: a fresh ticket comes out of the machine. 135: it lies on the table and she writes on it.
            x=1040+58*a if j==134 else 1118+14*sin(t*4)
            y=858+18*a if j==134 else 926+3*sin(t*21)
            blank=('','','')
            def table(c):
                q.machine(c,968,944,1.12)
                c.save();c.rectangle(1399,800,94,157);c.clip()
                q.jar(c,1450,950,.91,1);c.restore()
                box(c,1508,932,74,18,'efb338')
                oval(c,1545,932,37,6,'ffd566',ink)
                if j==134:q.held_slip(c,s.rigs[M],'l',M,104,413,1.,-.08,handwriting=blank)
                else:
                    q.flat(c,1098,930,176,413,-.06)
                    q.pen_hand(c,x-14,y,.92,wag=sin(t*21))
            f.put(1250,table)
            f.seat(M,'middle','table',-1,feeling='exhausted',over=lambda p:q.A.touch(p,M,1195,1090,s.scale(1090),l=(x,y) if j==134 else (x+30,y-14),r=(1322,930)))
        elif j<139:
            def carried(c,r):q.held_slip(c,r,'l',B,96,413,1.,-.08)
            def mat(c):                                      # the shoe mat by the stairs: her place is empty
                P.poly(c,[(1902,1040),(2262,1040),(2230,962),(1934,962)],'7c3f33',4)
                P.poly(c,[(1922,1030),(2242,1030),(2216,971),(1948,971)],'b9604a',2)
                for i in range(19):line(c,[(1906+i*19.6,1041),(1905+i*19.8,1051)],'e8c08a',4)
                for d in (-1,1):                             # clean prints of two soles
                    oval(c,2016+d*23,990,14,15,'dd9a78',0)
                    oval(c,2016+d*25,1012,10,8,'dd9a78',0)
                for i,(sx,sg) in enumerate(((2132,1004),(2176,1016))):   # Rosie's pink boots stay
                    with local(c,sx,sg,.92):
                        q._ink_shape(c,'ef79b4','6d2f4f',(-13,-46),(-13,-14),(-20,-12,-22,0,-18,1),(18,1),(24,-8,20,-18,12,-20),(12,-46),(4,-50,-6,-50,-13,-46),lw=3)
                        oval(c,0,-46,12,4,'8d3f66',ink)
                        box(c,-20,-2,42,6,'fff1dd',3,2)
                text(c,2076,1002,"MOM",15,'ffe3a0')
            f.put(973,mat)
            f.put(1260,lambda c:lying(c,q.note))
            if j==137:f.walk(B,(2290,1000),(1620,1000),t0=max(0,f.said('run')-.16),gait='run',after=carried)
            else:
                f.on(B,at=(1620,1000),d=-1,after=carried,feeling='jaw_drop')
        else:
            def note(c):
                box(c,0,0,2400,1350,'d99a65')
                for y in range(120,1400,226):line(c,[(0,y),(2400,y)],'a06149',5)
                oval(c,401,704,397,400,'fbf6db',ink,6)
                oval(c,401,704,307,312,'dfeddd',ink,4)
                q.note(c,1253,680,1.23)
                q.point(c,905+620*ramp(t,f.said('gone'),f.said('tower')+.3),911,1.45)
            f.put(1600,note)
# Same for the tickets lying on the quilt and the table.
WAIVE.setdefault('TEXT_OUT',set()).update({'c06_n1_01','c06_n2_01','c06_n7_03'})
