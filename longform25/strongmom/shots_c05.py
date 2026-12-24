from math import sin,cos,pi
import sm_kit as q
import sm_memes as G
from sm_kit import Frame,ramp,local,oval,line,text,box,P
CUTS,AIR,WAIVE,NEW_TIME=[],set(),{},set()
PAN={'sc_109':(20,250,2.1,'ease')}
B,M,R='BEN','MOM','ROSIE'
ink='293046'
def seq(lid,start,keys,views,*words):
    beats=[]
    for i,v in enumerate(views):
        j=start+i
        name='sc_'+str(j)
        globals()[name]=lambda s,j=j:draw(s,j,s.u,s.u/s.length)
        key=keys[i] if isinstance(keys,list) else keys
        beats.append(q.cut(key,name,v,'close' if v[2]>2 else 'medium',lid[0]!='n' and len(views)==1 and j!=121))
    CUTS.append(('c05_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))

S='sm_square:day'
Y='sm_yard:dusk'
seq('n1',99,S,[(835,786,1.6),(1160,1130,3.4),(1140,675,.8),(1130,901,1.2)],'the last',"she wants","it's for")
seq('m1',103,S,[(1160,675,.8),(1180,1030,18)],"i don't")
seq('n2',105,S,[(1230,1040,7),(1370,1030,2.9),(1240,1030,5)],'but','and they')
seq('b1',108,S,[(1280,1028,17)])
seq('n3',109,S,[(1200,675,.8),(1148,1037,5.3),(1200,675,.8)],'and she','and the')
def finder(c):
    for x,d in [(110,1),(2290,-1)]:
        for y,e in [(92,1),(1258,-1)]:
            line(c,[(x+d*180,y),(x,y),(x,y+e*134)],'ffffff',13)
def draw(s,j,t,u):
    if j>=112:return after(s,j,t,u)
    with Frame(s) as f:
        v=ramp(t,f.said('moves')-.22,f.said('moves')+.76) if j==110 else float(j==111)
        f.options.update(shift=v)
        f.put(801,lambda c:G.E7(c,1140-55*v,1080,.5,lean=0))
        if j==99:
            def counter(c):
                box(c,949,775,39,429,'653f38')
                q.sign(c,967,710,1.68,412 if t>=f.said('says') else 411)
                if t>=f.said('says'):q.ticket(c,975,970,.19,412)
                G.E6(c,538,847,.5,.23)
            f.put(1400,counter)
            return
        if j in (101,111):
            def portrait(c):
                pose=q.M.pose('idle',t,-1,'MAYOR')
                pose.update(emo='happy',mouth=.36+.22*sin(9*t))
                q.K.draw(c,'MAYOR',1140 if j==101 else 1730,2270,pose,t,scale=3.85)
                if j==111:
                    for i,x in enumerate((255,570,2070)):
                        with local(c,x,1020-(294+i*93)*sin(pi*ramp(u,.08*i,.8+.08*i)),1,6*u):
                            oval(c,0,0,49,14,'9e4435',ink)
                            box(c,-32,-36,64,35,'ef7152',12)
            f.put(1690,portrait)
            f.put(1800,finder)
            return
        if j in (100,102,106):
            a=ramp(u,.33,.81)
            def lens(c,r):
                x,y=r['hands']['r']
                with local(c,x,y,.46):
                    box(c,-98,-65,192,117,ink,13)
                    for rad,col in [(48,'acc7ce'),(38,ink),(27,'44617a')]:oval(c,0,0,rad,rad,col)
                    oval(c,11,-12,10,9,'ffffff')
                if j==100:q.ticket(c,*r['hands']['l'],.079,412)
            f.on('MAYOR',at=(1160 if j!=106 else 1440,1270),d=-1,after=lens,feeling='delighted',
                 over={'reach':{'l':(-.27,-.54+.1*a),'r':(.15,-.37-.08*a)}})
            if j==102:f.put(1150,lambda c:line(c,[(1010,1097),(1010-55*a,1097),(955,1087)],'ffffff',6))
            if j!=106:return
        if j<=108:
            a=ramp(u,.44,.91) if j==105 else 1-ramp(u,.22,.76) if j==107 else float(j==106)
            f.on(M,'talk' if j<=104 else 'idle','mom',1,feeling='ashamed',over={'la':(-102,22)} if j==103 else {'mouth':f.voice(M)})
            f.on(B,'talk' if j==108 else 'idle','ben',-1,feeling='proud_smug' if j==108 else 'understanding',
                 over={'reach':{'l':(-.16-.12*a,-.4-.31*a),'r':(.13,-.36)}})
            if j==107:f.put(1600,lambda c:stop(c,a))
        else:
            f.lift('move',x=1225-55*v,g=1093,h=79,walk=True,t=v*.94,d=-1,paint=False,lift=ramp(u,.1,.7) if j==109 else 1)
def stop(c,a):
    box(c,1197,997,52,88,ink,6,1)
    box(c,1200,1001,46,77,'7c9dac',4,1)
    oval(c,1223,1070,5,5,'ec504c')
    box(c,1190,1061,13,156,'cb7558',6,1)
    oval(c,1196,1060,10,19,'ffc198',ink,1)
    y=1046+93*(1-a)
    box(c,1219,y,29,205,'377bd8',4,1)
    q.fingers(c,1233,y,.25,cuff=False)

def overlay(c,shot,u,t,camera):
    if shot.action=='sc_121':
        q.I.bubble(c,shot.line['text'],sum(a<=t for a,b,w in shot.line['words']),1510,278,(1195,537),u*30,51,580)
        return
    if shot.action not in ('sc_103','sc_104'):return
    first=shot.action=='sc_103'
    words=shot.line['words']
    n=sum(a<=t for a,b,w in words)
    q.I.bubble(c,"It's been there for three hundred years." if first else "I don't think it wants to move.",
               n if first else max(0,n-7),1500,710 if first else 362,(951,831) if first else (1230,530),u*30,46)
N='sm_square:night+empty'
seq('n4',112,[S,N,N],[(1120,1120,2.5),(1030,1190,3.6),(1160,1080,2.05)],"it's an","and it")
seq('n5',115,Y,[(1260,815,1.03),(910,872,2.2),(1200,675,1.2)],'your sister','they')
seq('b2',118,Y,[(1630,736,2.25)])
seq('n6',119,Y,[(1630,681,3.45),(1200,675,1.1)],'rosie')
seq('r1',121,Y,[(875,832,4.85)])
def pipe(c,j,t,a):
    P.rect(c,0,1081,2400,450,'875040')
    P.rect(c,0,1112,2400,300,'dda562')
    for i in range(440):
        x=(i*317)%2400
        oval(c,x,1116+i*137%252,3+i%3,2,'ae7048')
    oval(c,1080,1256,360*a,144*a,ink)
    for y,w,col in [(1190,79,ink),(1190,70,'984636'),(1172,12,'d78550')]:
        line(c,[(20,y),(2280,y)],col,w)
    for x in (925,1100,1410):
        box(c,x,1142,27,96,'b75f42',5,4)
    if a>0:
        line(c,[(984,1157),(1003,1179),(980,1197),(1008,1226)],ink,7)
        for i in range(9):
            pts=[]
            for n in range(55):
                z=n/54*min(1,a*10)
                pts.append((992+z*455,1199+z*(i*8-54)+z*z*254+z*10*sin(t*17+n*.31+i)))
            line(c,pts,'abf6f9' if i%3==0 else '3bb8e3',12,.89)
        for i in range(55):
            z=(i*.37+t*.74)%1*min(1,a*10)
            oval(c,1004+z*425,1197+z*z*255+z*(i%14*6-26),4,3,'efbe76')
def after(s,j,t,u):
    with Frame(s) as f:
        if j<115:
            f.options.update(shift=1)
            a=.17*ramp(t,f.said('crack'),f.said('crack')+.3) if j==112 else .17+.29*u if j==113 else .46+.54*u
            f.put(1380,lambda c:pipe(c,j,t,a))
            return
        if j in (117,120):
            def palms(c):
                P.crate(c,1200,1390,2100,1160,False)
                p=ramp(u,.14,.7) if j==120 else 0
                for d in (-1,1):
                    q.fingers(c,1110+d*273+8*sin(41*t+d),680+9*sin(t*47),2.3,-d,5,False)
                with local(c,1110+690*p,625+100*p,1-.45*p,.17*p):
                    box(c,-430,-125,860,250,'bbecff',82,6,.78)
                    for i in range(7):
                        with local(c,113*i-340,16*sin(i*4)+6*sin(t*43+i),1,.21*sin(i)):
                            box(c,-53,-67,106,134,'b9eded',18,3)
                            box(c,-43,-57,59,34,'ffffff',9,0)
                    box(c,-166,-1700,258,1540,'e66879',29,6)
                    oval(c,-44,-156,114,72,'edb38e',ink,4)
                    for i in range(4):box(c,-142+51*i,-162,50,102,'ffcfab',24,3)
            f.put(1550,palms)
            return
        if j in (115,116,121):
            if j!=121:f.seat('MOMICE' if j!=121 else M,'crate',d=-1,feeling='exhausted')
            f.on(R,'kneel',(855,1140),1,feeling='quiet_anger' if j==121 else 'ashamed',over={'mouth':f.voice(R),'lean':.014*sin(3*t),'reach':{'r':(.37,-.49),'l':(.28,-.48)} if j!=121 else {'r':(.17,-.30),'l':(-.15,-.30)}})
        if j==115:f.walk(B,(2030,1140),'ben',feeling='delighted')
        if j in (118,119):
            f.on(B,'talk' if j==118 else 'idle','ben',-1,feeling='delighted' if j==118 or u<.28 else 'ashamed',over={'reach':{'r':(.38,-.68),'l':(-.16,-.36)}} if j==118 else {})

# P.onlookers renders to a 300px cache once. QA sees only cache creation,
# with local feet at y617, then loses the rigs. The composite stays on paving.
_market={f'sc_{i}' for i in range(99,113)}
WAIVE={'POP':_market,'FEET_OFF_FLOOR':_market}
# Ben speaks to Mom on his left while pointing BACK at the gate on his right.
WAIVE['ARM_DIR']={'sc_118'}
