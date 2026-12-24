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
seq('n8',137,A,[(1770,740,1.33),(2000,966,2.65),(1200,690,1.37)],'her shoes','a note')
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
        with local(c,1200,680,1,-.06+.12*u):
            for k,col in enumerate(('d88c5e','98523b','b66f45')):
                w=910-k*88
                box(c,-w,-580+65*k,w*2,1160-130*k,col,18,7)
            a=ramp(u,.46,.94)
            with local(c,144-116*a,38,.86,-.14*a):
                q.ticket(c,0,0)
                box(c,-534,-544,1070,1024-113*a,'c57d4f')
                line(c,[(-530,480-113*a),(535,480-113*a)],'794336',12)
            q.point(c,-213-59*a,446-112*a,2,angle=.39)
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

def draw(s,j,t,u):
    with Frame(s,set_live=j in (134,135,137,138,139)) as f:
        if j in (123,124) or 127<=j<=132:
            f.put(2100,lambda c:papers(c,j,f,u))
        elif j in (122,125,126,133,136):
            def pile(c):
                box(c,303,933,393,65,'51537c',18)
                for i in range(6):line(c,[(326+i*63,938),(318+i*63,990)],'7178a7',4)
                box(c,495,839,176,102,'b4674b',8)
                box(c,488,836,190,25,'e19c65',6)
                for i in range(5 if j==122 else 14):
                    with local(c,367+i*123%267,935+i*71%28,.062,.04*sin(33*i)):
                        q.ticket(c,0,0,1,27+i,stamped=True)
            def lamp(c):
                line(c,[(1269,862),(1269,720)],ink,10)
                oval(c,1269,853,56,10,'664357')
                P.poly(c,[(1224,688),(1314,688),(1350,770),(1190,770)],'ffbb62',4)
                P.halo(c,1269,771,316,264,'ffcd6a',.43)
            f.put(1090,pile)
            if j!=136:f.put(981,lamp)
            else:f.put(1520,lambda c:P.halo(c,940,685,478,377,'ffca80',.35))
            a=ramp(u,.15,.78)
            def slip(c,r):
                if j in (133,136):
                    x,y=r['hands']['r']
                    q.ticket(c,x+39,y-31,.112)
                    oval(c,x+5,y-1,11,7,'ffdbb7',ink,1)
                if j==122:q.ticket(c,*r['hands']['r'],.068,27,stamped=True)
                if j==126:
                    x,y=r['hands']['r']
                    q.fingers(c,x,y,.27,opened=a*5,cuff=False)
            f.seat(B,'bed',d=1,after=slip,feeling='understanding',amount=a if j==126 else .94,
                   over={'reach':{'r':(.205,-.47+.053*sin(t*7) if j==125 else -.47-.05*a),'l':(-.16,-.35)},'look':(.44,.82),'blink':.32*a if j in (133,136) else .08,'lean':.017*sin(2*t)})
        elif j<136:
            a=ramp(t,f.said('took'),f.said('number')+.52) if j==134 else ramp(u,.45,.94)
            x=1025+87*a if j==134 else 1112-93*a
            y=856+62*a if j==134 else 918
            def table(c):
                q.machine(c,990,952,1.12)
                c.save()
                c.rectangle(1349,800,94,157);c.clip()
                q.jar(c,1400,952,.91,1)
                c.restore()
                box(c,1458,934,74,18,'efb338')
                oval(c,1495,934,37,6,'ffd566',ink)
                
                q.ticket(c,x,y,.095,413,('','','') if j==134 else None)
                if j==135:
                    line(c,[(x-16,y+23+6*sin(t*22)),(x+32,y-54)],ink,7)
                oval(c,x,y-8,16,13,'f9c297',ink,2)
                for i in range(5):q.ticket(c,932+i*6,921-i*2,.079,81+i,stamped=True)
            f.put(1250,table)
            f.seat(M,'middle','table',-1,feeling='exhausted',over=lambda p:q.A.touch(p,M,1195,1090,s.scale(1090),l=(x+34,y-7),r=(1290,923)))
        elif j<139:
            def carried(c,r):q.ticket(c,*r["hands"]["l"],.084,413,("","",""))
            def mat(c):
                box(c,1825,945,345,91,'bd7051',19)
                for x in (1940,2048):
                    oval(c,x,990,37,24,'985747')
                    oval(c,x,978,47,19,'985747')
                text(c,1990,1017,"MOM",18,'ffdf91')
            f.put(973,mat)
            f.put(1260,lambda c:q.note(c,1515,947,.18))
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
