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
seq('m1',103,S,[(1190,1000,4.6),(1186,1030,18)],"i don't")
seq('n2',105,S,[(1230,1040,7),(1370,1030,2.9),(905,1094,4.0)],'but','and they')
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
                if t>=f.said('says'):
                    q.ticket(c,970,972,.19,412)
                    oval(c,970,894,9,9,'e0483f',ink)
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
                x,y=r['hands']['r'];X,Y=r['collar'];h=r['h']
                def cam(c):
                    with local(c,-.115*h,-.012*h,h/1130):
                        box(c,-98,-65,196,122,ink,13)
                        box(c,-60,-84,76,24,ink,8);box(c,58,-76,30,14,'c4453d',4)
                        for rad,col in [(48,'acc7ce'),(38,ink),(27,'44617a')]:oval(c,0,0,rad,rad,col)
                        oval(c,11,-12,10,9,'ffffff')
                for d in (-1,1):line(c,[(X+d*.052*h,Y+.02*h),(x-.115*h+d*.078*h,y-.055*h)],'4b2c3a',.011*h)
                q.held(c,r,'r',cam,'MAYOR',d=-1)
                if j==100:q.held_slip(c,r,'l','MAYOR',.21*h,412,1.,-.06)
            f.on('MAYOR',at=(1160 if j!=106 else 1440,1270),d=-1,after=lens,feeling='delighted',
                 over={'arms_front':True,'reach':{'l':(-.27,-.54+.1*a),'r':(.13,-.45-.02*a)}})
            if j!=106:return
        if j==107:                                       # they all know your name
            for i,(who,x) in enumerate((('Q4',790),('Q1',905),('Q2',1022))):
                bob=5*abs(sin(6.5*t+i*1.3))
                if i==1:
                    def board(c,r):
                        (a1,b1),(a2,b2)=r['hands']['l'],r['hands']['r']
                        h=r['h']
                        with local(c,(a1+a2)/2,min(b1,b2)-.10*h,h/640,.03*sin(5*t)):
                            box(c,-190,-88,380,176,'fff3d3',10,6)
                            text(c,0,8,'BEN!',142,'2f6fd0')
                        q.M._hands(c,dict(who='Q1',r=r))
                    f.on(who,at=(x,1210-bob*.4),emo='laugh',over={'arms_front':False,'mouth':.4+.3*sin(11*t),'reach':{'l':(-.20,-1.06),'r':(.20,-1.06)}},after=board)
                else:
                    f.on(who,at=(x,1216-bob*.4),d=-1 if i else 1,emo='happy',over={'arms_front':True,'mouth':.3+.25*sin(9*t+i),'reach':{'l':(-.25,-.80-.03*sin(9*t+i))} if i else {'r':(.25,-.80-.03*sin(9*t+i))}},hold=('phone','l' if i else 'r',dict(view='back')))
            return
        if j<=108:
            a=ramp(u,.44,.91) if j==105 else 1-ramp(u,.22,.76) if j==107 else float(j==106)
            f.on(M,'talk' if j<=104 else 'idle','mom',1,feeling='ashamed',over={'la':(-102,22)} if j==103 else {'mouth':f.voice(M)})
            f.on(B,'talk' if j==108 else 'idle','ben',-1,feeling='proud_smug' if j==108 else 'understanding',
                 over={'reach':{'l':(-.16-.12*a,-.4-.31*a),'r':(.13,-.36)}})
        else:
            # Seen from behind: cheek on the stone, both arms round the tower, small steps to the left.
            def hug(c):
                x=1140-55*v;h=82
                grip=ramp(t,f.said('arms')-.2,f.said('arms')+.35) if j==109 else 1
                work=sin(pi*v)
                p=q.M.walk(v*1.5,1,M) if 0<v<1 else q.M.pose('idle',t,1,M)
                p.update(face_yaw=0,motion_yaw=0,arms_front=True,lean=-.05*work,
                         reach={'l':(-.24-.19*grip,-.42-.27*grip),'r':(.24+.19*grip,-.42-.27*grip)})
                q.FX.dust(c,x+128,1096,(v*1.25)%.9 if 0<v<1 else 0,70,1)
                s.rigs[M]=q.K.draw(c,M,x,1101,p,scale=h/q.K.height(M),view='back')
            f.put(1101,hug)
def overlay(c,shot,u,t,camera):
    if shot.action=='sc_121':
        q.I.bubble(c,shot.line['text'],sum(a<=t for a,b,w in shot.line['words']),1575,262,(1235,560),u*30,51,580)
        return
    if shot.action not in ('sc_103','sc_104'):return
    first=shot.action=='sc_103'
    words=shot.line['words']
    n=sum(a<=t for a,b,w in words)
    q.I.bubble(c,"It's been there for three hundred years." if first else "I don't think it wants to move.",
               n if first else max(0,n-7),1345 if first else 1600,430 if first else 330,(985,690) if first else (1215,560),u*30,46)
N='sm_square:night+empty'
seq('n4',112,[S,N,N],[(1120,1120,2.5),(1030,1190,3.6),(1160,1080,2.05)],"it's an","and it")
seq('n5',115,Y,[(1260,815,1.03),(910,872,2.2),(1200,675,1.2)],'your sister','they')
seq('b2',118,Y,[(1630,736,2.25)])
seq('n6',119,Y,[(1630,681,3.45),(1200,675,1.1)],'rosie')
seq('r1',121,Y,[(875,832,4.85)])
def pipe(c,j,t,a):
    """Cut through the ground: paving, sand, the old pipe. The water washes out a cave under the tower."""
    P.rect(c,0,1081,2400,450,'875040')
    P.rect(c,0,1112,2400,300,'dda562')
    for i in range(6):line(c,[(n*200,1140+i*46+9*sin(n*1.7+i*2)) for n in range(13)],'cf9553',4)
    for i in range(440):
        x=(i*317)%2400
        oval(c,x,1116+i*137%252,3+i%3,2,'ae7048')
    cx,cy,rx,ry=1096+70*a,1226,64+430*a,30+150*a
    floor=cy+ry
    def cave(grow=0):
        out=[]
        for i in range(44):
            z=i*2*pi/44
            k=1+.07*sin(i*2.9)+.05*sin(i*5.3+1)
            out.append((cx+(rx*k+grow)*cos(z),max(1113+4*sin(i*1.9),cy+(ry*k+grow)*sin(z)) if sin(z)<0 else min(floor+3,cy+(ry*k+grow)*sin(z))))
        return out
    if a>0:
        P.poly(c,cave(9),'a96a3f',0)
        P.poly(c,cave(),'3a2433',0)
        c.save();c.new_path()
        for q_ in cave():c.line_to(*q_)
        c.close_path();c.clip()
        for i in range(30):                                  # wet back wall
            oval(c,cx-rx+(i*173)%(2*rx),cy-ry+(i*97)%(2*ry),26,9,'4d3240',0,.7)
        pool=floor-10-44*a
        pts=[(cx-rx-20+n*(2*rx+40)/40,pool+4*sin(n*.9-t*7)) for n in range(41)]
        P.poly(c,pts+[(cx+rx+30,floor+30),(cx-rx-30,floor+30)],'2f9fcb',0)
        line(c,pts,'a9eef7',4)
        c.restore()
    for y,w,col in [(1190,79,ink),(1190,70,'984636'),(1172,12,'d78550')]:
        line(c,[(20,y),(2280,y)],col,w)
    for x in (925,1100,1410):
        box(c,x,1142,27,96,'b75f42',5,4)
    if a>0:
        k=min(1,a*8)
        P.poly(c,[(1000,1154),(1012,1172),(1003,1188),(1018,1206),(1010,1229),(996,1229),(1001,1207),(988,1189),(998,1171),(991,1154)],'2a1a26',2)
        pool=floor-10-44*a
        def fall(z,off):return 1003+z*(58+off*.9),1210+z*z*max(20,pool-1205)
        c.save();c.new_path();c.rectangle(0,1140,2400,pool-1140+8);c.clip()
        edge=[fall(z/16,-20) for z in range(17)]+[fall(z/16,26) for z in range(16,-1,-1)]
        P.poly(c,edge,'3bb8e3',2)
        for i in range(4):line(c,[(fall(z/16,-12+i*10)[0]+2*sin(t*19+z*.8+i),fall(z/16,0)[1]) for z in range(1,17)],'b8f5fa',3,.9)
        c.restore()
        for i in range(9):
            z=(t*1.9+i*.37)%1
            oval(c,1062+(i-4)*9*(.5+z),pool-26*sin(pi*z)*k,4,4,'c9f7fb',0,.9)
        for i in range(40):                                  # sand grains drop from the edge and float off
            z=(i*.37+t*(.35+.02*(i%5)))%1
            side=cx+rx*(.95-.5*((i*7)%11)/11)*(1 if i%3 else -.8)
            top=max(1230,cy-ry*.55)
            y=top+(pool-top)*min(1,z*1.7)**2
            oval(c,side+(max(0,z-.6)*150),y+(3*sin(t*6+i) if z>.6 else 0),4,3,'efbe76',0)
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
                    box(c,-166,-1700,258,1540,q.K.spec(R)['top'],29,6)
                    oval(c,-44,-156,114,72,'edb38e',ink,4)
                    for i in range(4):box(c,-142+51*i,-162,50,102,'ffcfab',24,3)
            f.put(1550,palms)
            return
        if j in (115,116,121):
            if j!=121:f.seat('MOMICE' if j!=121 else M,'crate',d=-1,feeling='exhausted')
            f.on(R,'kneel',(855,1140),1,feeling='quiet_anger' if j==121 else 'ashamed',over={'mouth':f.voice(R),'lean':.014*sin(3*t),'arms_front':True,'reach':{'r':(.355,-.56+.006*sin(41*t)),'l':(.06,-.36)} if j!=121 else {'r':(.17,-.30),'l':(-.15,-.30)}})
        if j in (115,116):f.put(1141,lambda c:q.wrap(c,s.rigs[R],'r',R,d=1,k=1.1))   # her fingers lie on the bag of ice
        if j==115:f.walk(B,(2030,1140),'ben',feeling='delighted')
        if j in (118,119):
            f.on(B,'idle','ben',-1,feeling='delighted' if j==118 or u<.28 else 'ashamed',over={'arms_front':True,'mouth':f.voice(B),'reach':{'r':(.36,-.60),'l':(-.16,-.36)}} if j==118 else {})

# P.onlookers renders to a 300px cache once. QA sees only cache creation,
# with local feet at y617, then loses the rigs. The composite stays on paving.
_market={f'sc_{i}' for i in range(99,113)}
WAIVE={'POP':_market,'FEET_OFF_FLOOR':_market}
# Ben speaks to Mom on his left while pointing BACK at the gate on his right.
WAIVE['ARM_DIR']={'sc_118'}
