"""The last mark."""
import gr_kit as q
from gr_kit import Frame,T,P,box,oval,line,ramp,sin,pi
CUTS=[]
B,A,W='BEN','ARTHUR','WARDEN'
H,Y,R,C='gr_hall','gr_yard:sunrise','gr_rock:sunrise+cliff','gr_cell'
S=H+'+stairs'
def seq(lid,keys,views,*words):
    beats=[]
    for i,(key,v) in enumerate(zip(keys,views)):
        name='c07_'+lid+'_%02d'%(i+1)
        globals()[name]=play
        if isinstance(v,str) and v.isupper():b=q.reprise(key,name,v)
        else:b=q.cut(key,name,v,'close' if lid in ('a1','w3') else 'medium',lid in ('a1','w3'),push=True)
        beats.append(b)
    CUTS.append(('c07_'+lid,beats,[(w,(i+1)/len(beats)) for i,w in enumerate(words)]))

def parcel(c,x,y,u):
    # Looking down past the lip of the table, case on the floor to its right.
    box(c,400,350,1600,900,'796b61')
    for j in range(9):line(c,[(400,420+j*99),(2000,420+j*99)],'675953',5)
    for a in (750,1120):box(c,a,640,49,458,'623826',6,6)
    box(c,697,460,540,290,'975939',12,8)
    box(c,722,601,490,144,'442d27',9,6)
    box(c,738,629,458,283,'bc8151',7,7)
    box(c,755,644,424,226,'67412e',5,6)
    box(c,722,850,490,122,'ac6943',9,7)
    oval(c,967,911,25,17,'edbc68',5)
    box(c,664,365,606,281,'b77b50',10,8)
    box(c,664,594,606,52,'8e5238',7,6)
    for a in (801,1080):
        oval(c,a+52,489,28,33,'ffefcd',5)
        oval(c,a,488,54,55,'f9e5bf',5)
        oval(c,a,488,41,41,'734531')
    T.suitcase(c,1490,734,2.84,True,False)
    def pair(j,v):
        z=ramp(v,0,.68)
        return 1376+76*j-523*z,824-71*z-163*sin(pi*z)
    for j in range(4):T.socks(c,*pair(j,4*u-j),1.54)
    j=min(3,int(4*u));v=4*u-j
    a,b=pair(j,v)
    a+=599*ramp(v,.68,1)*(j<3)
    b+=71*ramp(v,.68,1)+257*ramp(v,.68,1)*(j==3)
    line(c,[(a-130,b+420),(a-30,b+80)],'655951',87)
    for k in range(3):
        c.save();c.translate(a-36-21*k,b+101+70*k);c.rotate(.286);box(c,-39,0,78,33,'eee0bd');c.restore()
    oval(c,a-19,b+41,48,42,'e7b08b',5)
    for k in range(4):
        T.finger(c,[(a-52+16*k,b+28),(a-48+16*k,b-5),(a-41+16*k,b-14)],16,'efbc96')
    T.finger(c,[(a+10,b+49),(a+30,b+22),(a+32,b+5)],21,'efbc96')

def cliff(f,s):
    words=s.shot.line['words']
    t=s.t-words[0][0]
    f.put(520,lambda c:P.clock(c,1510,332,85,6,50))
    def hide(c):
        y=740+5*sin(t*1.7)+11*ramp(s.t,*words[-2][:2])
        p=f.pose(B,-1,'worried')
        p.update(look=(-1,.3),face_yaw=-.28,no_shadow=True)
        r=q.K.draw(c,B,1540,y+337,p,f.t,1)
        q.poly(c,[(1200,1150),(1280,857),(1420,747),(1660,747),(1830,865),(1990,1150)],'35404e',7)
        q.poly(c,[(1280,857),(1420,747),(1660,747),(1830,865),(1610,796),(1430,784)],'79828a',0)
        q.poly(c,[(1200,1150),(1280,857),(1430,784),(1380,1010)],'515b68',0)
        for x in (1430,1607):
            for k in range(4):
                a=x+13*k
                T.finger(c,[(a,743),(a-2,752),(a,767-3*abs(k-1))],13,T.BEN)
    f.put(1190,hide)
    z=((s.t-words[20][0])/3.1+.2)%1
    pull=ramp(z,.16,.57)-ramp(z,.68,1)
    def feed(c,r):
        x,y=r['hands']['r']
        a,b=r['hands']['l']
        box(c,x-92,y-47,164,54,'bc6c2e',26,4)
        box(c,x-86,y-44,153,38,'efac4c',18)
        for k in range(4):
            line(c,[(x-53+k*31,y-39),(x-43+k*31,y-24)],'ffe09a',8)
        for k in range(3):T.finger(c,[(x-13+k*13,y+10),(x-15+k*13,y-11)],13,'d59d71')
        fall=ramp(z,.51,.91)
        for j in (-1,1):T.finger(c,[(a+8,b+2+j*8),(a-7,b-5+j*5)],10,'d59d71')
        if z<.92:
            cx=a-15+34*fall;cy=b-5+220*fall
            q.poly(c,[(cx-8,cy-3),(cx-2,cy-9),(cx+8,cy-4),(cx+5,cy+6),(cx-6,cy+6)],'ffe598',2)
    f.on('GUARD1',at=(880,1080),d=-1,emo='soft smile',
         over=dict(face_yaw=-1.14,motion_yaw=-1.1,look=(-1,.8),
                   reach=dict(r=(-.075,-.49),l=(-.255-.092*pull,-.535+.04*pull))),after=feed)
    f.put(1110,lambda c:T.gull(c,769,1080,s=1.6,t=s.t,d=1))

def move(camera,shot,u):
    if shot.action=='c07_w1_01':
        dt=shot.start/30+u-shot.line['words'][-1][0]-.15
        if dt>=0:
            x,y,z=q.VIEWS['GAP']
            return dict(camera,cx=x,cy=y,z=z*(1+.012*dt))
    return camera

class RaceFrame(Frame):
    def pose(self,who,d=1,emo='neutral',move='idle'):
        if self.id=='c07_n2' and emo=='holding':emo='focused'
        return super().pose(who,d,emo,move)

def play(s):
    with RaceFrame(s) as f:
        l=f.id[4:];i=int(s.shot.action[-2:]);u=f.p
        def person(w,x,y=1100,d=1,e='focused',**over):
            f.on(w,at=(x,y),d=d,emo=e,over=over)
        if l=='n1':
            if i==1:
                f.opts.update(sun=1)
                def drop(c):
                    z=ramp(u,.2,.48)
                    line(c,[(1320,592),(1480,469+70*z),(1540,428+90*z)],'2879dc',72)
                    oval(c,1540,428+90*z,37,33,T.BEN,4)
                    T.toast(c,1590,397+640*max(0,u-.35)**2,1.4)
                    oval(c,1560-37*z,421+88*z,27,12,T.BEN,3)
                f.put(1300,drop)
            else:q.SWAN(f,(B,'OMAR'),rate=16,scale=.45 if i==2 else 1)
        elif l=='n2':
            # Align each phase with its spoken verb.
            w=s.shot.line['words']
            knots=[(w[0][0],0),(w[6][0],.105),(w[9][0],.18),(w[15][0],.36),(w[24][0],.55),(w[28][0],.79),(w[-1][1],1)]
            p=next((a+(b-a)*max(0,(s.t-x)/(y-x)) for (x,a),(y,b) in zip(knots,knots[1:]) if s.t<y),1)
            q.race(f,p)
            if i==5:
                def shout(c,x,y,t,k):
                    q.M.draw(c,'sit','OMAR',x,y+110*k,t,1,k,seat=(x,y),
                             over=dict(emo='worried',face_yaw=.34,mouth=.25+.73*sin(pi*u),look=(1,-.7)))
                f.opts['ride']['crew'][1]=shout
        elif l=='n3':
            cliff(f,s)
        elif l=='n5' or l=='n7' and i==1:
            if l=='n7' or i==1:
                f.put(901,lambda c:q._edge(c,1328))
                z=1-ramp(u,.08,.7) if l=='n7' else 0
                person(B,1120,1002,1,'worried',motion_yaw=1.15,face_yaw=1.13 if i==1 and l=='n5' else 1.13*z-.6*(1-z),
                       lean=.36*z,reach=dict(r=(.24+.17*z,-.56+.06*z),l=(-.14+.54*z,-.34-.23*z)))
            else:q.push_wall(f,u if i==2 else 1,emo='focused')
        elif l=='n6':
            q.LINE(f,[211])
            if i==2:
                def grit(c):
                    for j in range(12):
                        v=(u*1.4+j*.31)%1
                        oval(c,1690+27*j+9*sin(v*4),612+208*v,3,4,'e5c696',0,sin(pi*v))
                f.put(1140,grit)
        elif l=='n7':
            def linen_row(c):
                line(c,[(180,308),(2330,308)],'523c35',9)
                for x in range(330,2200,295):
                    box(c,x,300,270,535,'eee4ce',8,5)
                    for a in (30,240):
                        box(c,x+a,288,16,51,'bc884e',3)
                        line(c,[(x+a,345),(x+a-11,730)],'d6cbb7',6)
                    line(c,[(x,798),(x+270,798)],'b5a791',6)
            f.put(901,linen_row)
            if u<.49:
                f.put(1150,lambda c:box(c,1070,304+260*ramp(u,.40,.49),245,355-150*ramp(u,.40,.49),'fffae6',12,6))
            run=q.A.Walk(B,2200,415,s.scale(1120),0,'run','idle')
            f.on(B,'run',travel=False,at=(2200-1785*u,1120),d=-1,t=u*run.t1,emo='worried',
                   over=dict(head_overlay=q.C.pillowcase) if u>.49 else {})
        elif l in ('w1','w2'):
            if l=='w1' and s.t>=s.shot.line['words'][-1][0]+.15:q.GAP(f)
            else:q.CLICK(f)
        elif l=='n8':q.GAP(f)
        elif l=='n9':
            if i<=3:
                q.LINE(f,[211])
                if i==1:f.walk(W,(1730,1270),(610,1270),t0=0,emo='worried')
                else:person(W,610,1270,-1,'worried',look=(1 if i==2 else -1,-.35),face_yaw=.71 if i==2 else -.65)
            if i==4:f.stairs(B,True,seconds=s.length/9,over=dict(head_overlay=q.C.pillowcase))
        elif l=='n10':
            f.opts.update(door_open=ramp(u,0,.15) if i==1 else 1)
            # He bursts in THROUGH the opening door, stumbles to the count line and drops on his knees.
            def cloth(c):
                c.save();c.translate(0,-3*ramp(u,0,.55));q.C.pillowcase(c);c.restore()
            knees=q.M.kneel(-1,B,'worried')
            t0=.06*s.length
            there=q.A.Walk(B,1400,1140,s.scale(1060),t0,'run','idle').t1
            z=ramp(f.t,there,there+.4) if i==1 else 1
            if i==1 and f.t<there:
                if f.t>=t0:f.walk(B,(1400,1060),(1140,1060),t0=t0,gait='run',emo='worried',over=dict(head_overlay=q.C.pillowcase))
            else:person(B,1140,1060,-1,'worried',root_y=knees['root_y']*z,
                   ankles={k:(x*z+(.06 if k=='r' else -.06)*(1-z),y) for k,(x,y) in knees['ankles'].items()},
                   head_overlay=q.C.pillowcase if i==1 else cloth if u<.55 else None)
        elif l=='n11':
            if i==1:
                person(B,1140,1060,-1)
                def linen(c):
                    q.poly(c,[(1250,1056),(1290,1000),(1390,1028),(1430,1005),(1470,1058)],'fff6de',5)
                    line(c,[(1270,1045),(1310,1026),(1360,1043)],'c1b79f',6)
                f.put(1100,linen)
            elif i==2:
                take=ramp(s.t,*s.shot.line['words'][15][:2])
                def bucket(c):
                    for x in (1230,1400):box(c,x,960,23,170,'6f4730')
                    box(c,1210,920,230,46,'80503b')
                    box(c,1250,838,131,82,'72797b')
                    oval(c,1315,838,68,17,'353b43',4)
                    if take==0:T.sponge(c,1315,828,1.45)
                f.put(903,bucket)
                def sponge(c,r):
                    if take:
                        x,y=r['hands']['r']
                        T.sponge(c,x,y,1.45)
                h=q.K.height(W,s.scale(1135))
                f.walk(W,(510,1135),(1170,1135),t0=0,emo='focused',after=sponge,
                       over=dict(reach=dict(r=(145/h,(-307-72*take)/h))) if u>.42 else {})
            else:
                z=ramp(u,.52,.73)
                q.BOARD(f,float(z))
                f.put(106,lambda c:T.wipe_hand(c,1550+170*z,148+540*(1-ramp(u,.36,.51)+ramp(u,.75,.94)),4.3))
        elif l=='w3':
            q.BOARD(f,'blank');person(W,1170,1135,-1,'worried' if .48<u<.68 else 'focused')
        elif l=='n12':
            if i==1:
                q.LINE(f,[211]);person(B,2210,1270,-1,"holding")
            elif i==2:f.walk(A,(1600,1080),(685,1080),t0=0,emo='holding')
            else:
                f.opts.update(suitcase=False,drawer=u)
                if i==3:
                    z=ramp(u,.08,.76)
                    h=q.K.height(A,s.scale(1070))
                    def open_case(c):
                        c.save()
                        c.rectangle(1460,918,480,270);c.clip()
                        T.suitcase(c,1700,920,2,True,False)
                        for j in range(4):T.socks(c,1620+j*50,979,1.14)
                        c.restore()
                        # Hinge stays on the back edge while the lid turns over.
                        length=143*max(.04,abs(1-2*z))
                        top=920 if z<.5 else 920-length
                        box(c,1562,top,276,length,'975232',12,6)
                        if length>30:
                            box(c,1573,top+8,254,length-16,'ce9059',8)
                            if z<.5:
                                for x in (1610,1770):box(c,x,top,21,length,'623629')
                        x,y=f.s.rigs[A]['hands']['r']
                        oval(c,x,y,20,19,'f5cbaa',4)
                        if u>.4:
                            a=ramp(u,.4,.96)
                            c.save();c.translate(1810+99*a,908-50*sin(pi*a)+156*a)
                            c.rotate(5*a)
                            q.poly(c,[(-19,0),(-7,-11),(10,-7),(24,0),(5,9),(-8,8)],'c68736',2)
                            line(c,[(-24,0),(16,0)],'69412a',2)
                            c.restore()
                    person(A,1450,1070,reach=dict(r=(129/h,(-150-81*z)/h)),look=(.7,.8))
                    f.put(1122,open_case)
                else:f.put(1400,lambda c:parcel(c,990,898,max(0,min(1,(u-.02)/.96))))
        elif l=='a1':
            f.opts.update(suitcase=False,drawer=1)
            person(A,1450,1070,-1,'holding' if u<.52 else 'soft smile',look=(-1,0))

sea='gr_sea+gold'
seq('n1',['gr_home:day',sea,sea],['clock','wide',(1360,653,1.83)],"it's two","and you've")
seq('n2',[sea]*5,[(1340,889,3.6),(960,687,1.32),(710,861,1.97),'SWAN',(1230,556,2.10)],'so you','and you push','the swan goes','omar says')
seq('n3',[R]*5,[(1200,675,.81),(660,538,1.4),(1120,819,1.43),(808,835,4.65),(1530,704,3.5)],'the cliff',"and there's","he's breaking",'very small')
seq('n5',[Y]*3,[(1200,675,.805),(1180,730,1.75),(1350,749,6.0)],'you put','you could')
seq('n6',[H,H],['LINE',(1940,890,1.85)],'two hundred')
seq('n7',[Y,S],[(1170,656,2.77),(1200,685,.82)],'and you run')
seq('w1',[H],['CLICK'])
seq('n8',[H],['GAP'])
seq('n9',[H,H,H,S,S],[(1250,815,1.24),(615,650,2.4),(230,888,3.1),(577,479,1.39),(545,325,1.79)],'she goes','and she counts',"you're on",'and the clock')
seq('w2',[H],['CLICK'])
seq('n10',[S,S],[(1010,629,1),(1140,706,2.78)],"you're one")
seq('n11',[S,H,H],[(1190,1003,3.3),(964,729,1.44),'BOARD'],'then she',"arthur's")
seq('w3',[H],[(1170,595,2.86)])
seq('n12',[H,'gr_corridor+gallery',C,C],[(1880,785,1.78),(1200,755,1.14),(1580,792,1.58),(1200,793,1.73)],'arthur goes','he opens','and he puts')
seq('a1',[C],[(1370,657,3.04)])

# Keep the insert fixed until the audio tail gives way to the matching floor camera.
q.RHYMES.pop('c07_w1_01',None)

# The end of the count continues outside both edges of each hall close-up.
# At reset Holt crosses IN FRONT of the background heads, a full row closer.
# Bread and palms are detail inserts. The upper body deliberately leaves frame.
# The swan shrinks for the aerial, then outruns the swimmer in its reprise.
# Stair ankles alternate fixed tread anchors. The flat-floor stride estimator
# treats the rise and the trailing toe clearing the previous step as slip.
WAIVE={
 # He comes out of the dark doorway while the door slides away.
 'POP':{'c07_n10_01'},
 # Ben and the swan share the airborne arc. The swimmer has no floor at the waterline.
 'CUT_LEVEL':{'c07_n2_04'},
 'CUT_SIZE':{'c07_n1_03'},
 'HEAD_EDGE':{'c07_n3_04','c07_n5_03','c07_n6_02','c07_n9_01','c07_n9_02','c07_n9_03','c07_n12_01'},
 'FACE_COVER':{'c07_n9_01'},
 'EDGE_CUT':{'c07_n2_04','c07_n5_03','c07_n6_02','c07_n9_01','c07_n9_02','c07_n9_03','c07_n12_01'},
 'FOOT_SLIDE':{'c07_n9_04'},
}
