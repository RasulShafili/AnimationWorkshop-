"""Word-cued lunchchef unit c05."""
from math import sin,pi
import lc_kit as q
from lc_kit import Frame,cut,ramp,box,oval,line,grad,T,C,M,K,INK,INSERT as I
CUTS=[]
B,O,G,U,L,V='BEN','OMAR','GRUBB','GUS','BELL','VANCE'
X=C.CROWD
k,h,g,b,r,a,z,j='lc_kitchen','lc_cafeteria','lc_gate','lc_bus','lc_hill','lc_home','lc_town:night','lc_church'
index=0
def seq(lid,keys,views,*words):
    global index
    beats=[]
    for key,v in zip(keys,views):
        index+=1
        name='c05_'+str(index)
        globals()[name]=lambda s,n=index:draw(s,n,s.u,s.u/s.length)
        beats.append(cut(key,name,v,'close' if isinstance(v,tuple) and v[2]>2 else 'medium',lid[0]!='n',lock=name=='c05_37'))
    assert len(beats)==len(words)+1
    CUTS.append(('c05_'+lid,beats,[(w,(i+1)/len(beats)) if isinstance(w,str) else w for i,w in enumerate(words)]))

def invitation(c,t):
    grad(c,-600,-350,1200,700,'995a3e','593638')
    box(c,-354,-224,708,448,'fff6dd',8,6)
    box(c,-332,-201,664,402,'fff6dd',6,4)
    for y,msg,hue in [(-125,'OUR WEDDING','953647'),(-34,'BELL  &  GUS','362038'),(60,'TUE   NOV 24','553234'),(145,'3 PM','953647')]:
        T.text(c,0,y,msg,565,61,hue)
    q.finger(c,115+480*(1-ramp(t,.1,1.25)),148,.12,sleeve='aa5445')

FLOOR=(740,635,3.18)
seq('n1',[k]*3,[I,(1170,770,1.41),(1400,725,2.54)],'omar',"he's got")
seq('o1',[k],[(1150,660,1.29)])
seq('b1',[k],[FLOOR])
seq('o2',[k],[(1480,635,3.05)])
seq('n2',[k]*3,[I,I,FLOOR],'you learned','there are')
seq('b2',[k],[FLOOR])
seq('n3',[k]*3,[(1480,635,3.05),'wide',(926,788,1.8)],'and he goes','there are')
seq('n4',[k,h,h,h,h+'+gallery'],[(983,890,3.05),(1660,808,2.13),(1630,819,3.11),(1880,855,1.68),'wide'],'at ten','his chin','then the','then all')
seq('n5',[h]*3,[(1200,503,1.15),(890,900,1.52),(980,877,1.46)],'the football','the headmaster')
seq('n6',[k+'+sink']*2,[q.LENSES['MOP'],(784,652,2.75)],'you feel')
seq('n7',[g,b,b,'lc_bridge'],['wide',(669,795,1.91),(625,711,2.53),'wide'],'but gus',"he's driving",'so he')
seq('n8',['lc_bridge:dusk']*3,['wide','medic',I],"there's",'the man')
seq('n9',[j,h,j,j],['wide',(2110,847,2.22),(1345,804,1.48),(1005,648,3.26)],'she had','she looks','and today')
seq('n10',[j,j+':dusk',j+':dusk'],['ring',(1260,795,1.22),I],('when',.26,-.67),('five',.5,-.42))
seq('n11',[k],[(824,726,2.12)])

def album(c,t):
    grad(c,-600,-350,1200,700,'a0b2b0','3d464f')
    box(c,-382,-241,764,482,'fff3d8',10)
    box(c,-348,-211,696,352,'f5b956',4)
    c.save();c.rectangle(-345,-208,690,346);c.clip()
    for d,w in ((1,B),(-1,O)):
        M.draw(c,'wave',w,-116*d,442,.36,d,1.23,over={'emo':'laugh'})
    c.restore()
    T.text(c,0,191,'AGE 4',354,52)
    q.finger(c,294,160,.19)

def mash(c,t,n,rig):
    box(c,509,928,999,402,'929ba3')
    box(c,841,855,348,191,'919aa8',40,7)
    oval(c,1015,854,173,38,'e1e8e0',6)
    if n==38:
        oval(c,1015,854,166,31,'525368',4)
        return
    for i in range(9):oval(c,884+33*i,848-16*sin(i*2),37,22,'ffe4a6',0)
    x,y=rig['hands']['r']
    q.stroke(c,[(x-19,y-20),(x+65,852+19*sin(t*7))],'563932',19)
    oval(c,x,y,16,16,'ffd4ad',3)
    T.steam(c,1060,834,'sad',1,t,scale=1.56)

def patient(c,t):
    grad(c,-650,-350,1300,720,'8fabac','daebe7')
    box(c,-388,-264,776,530,'fbfaf0',60,15)
    box(c,-355,-225,710,451,'a6cccb',34,12)
    c.save();c.rectangle(-350,-216,700,430);c.clip()
    box(c,-345,-123,472,410,'fcf5dd',93)
    M.draw(c,'idle',X[33],-130,372,t,1,1.32,over={'emo':'hurt','look':(1,0)})
    box(c,-450,99,940,209,'81aaa2',61)
    y=139-115*(ramp(t,.34,1.18)-ramp(t,2.31,3.18))
    q.stroke(c,[(-51,77),(26,151),(99,y+44)],'695979',68)
    c.translate(-30,0)
    box(c,106,y-106,42,135,'ffcf9c',18,5)
    box(c,34,y-32,144,112,'ffcf9c',32,6)
    for i in range(3):line(c,[(42,y-2+i*23),(99,y-2+i*23)],'9b5a4e',4)
    c.restore()

def draw(s,n,t,p):
    with Frame(s,set_live=n not in (1,7,8,30,37)) as f:
        if n in (2,3,4,5,6,9,10,11,12,13,14,38):f.opts.update(crowd=False)
        if n in (15,16,17,32):f.put(920,lambda c:clockface(c,1390,706,12,10))
        if n in (31,33,34,36):f.put(918,lambda c:clockface(c,703,496,5 if n==36 else 3,0))
        if n==1:q.insert(f,invitation)
        elif n in (2,3,4,5,6,9,10,11,12):
            if n==12:
                def lunches(c):
                    box(c,621,165,558,123,'723d2e')
                    box(c,633,174,534,105,'214e49')
                    T.text(c,900,204,'LUNCHES TODAY',485,42,'fff3d4')
                    T.text(c,900,253,'2,000',402,48,'ffbb44')
                f.put(919,lunches)
                step=q.A.Walk(O,1560,2070,s.scale(1040),0)
                x,pose,_=step.at(t)
                f.actor(O,1040,lambda c:T.carry(c,O,'maker',x,1040,t,1,s.scale(1040),p=dict(pose,emo='hurt')))
            elif n in (2,3,4,6,11):
                pose=C.pose(O,t,-1,'holding' if n in (4,6,11) else 'hurt')
                pose.update(s._face(O,{})(pose))
                if n==11:pose.update(tilt=-.18*sin(pi*ramp(p,.43,.88)),look=(-1,ramp(p,.33,.7)))
                f.actor(O,1040,lambda c:T.carry(c,O,'maker',1560,1040,t,-1,s.scale(1040),p=pose))
            if n in (2,4,5,9,10,12):
                drop=ramp(p,.54,.94) if n==9 else float(n>=10)
                f.on(B,at='left',emo='surprise' if n<=5 else 'neutral',over={'look':(1-drop,drop),'tilt':.08*drop,'mouth':.11*abs(sin(t*1.52)) if n==9 else 0} if n not in (5,10) else {'look':(1-drop,drop),'tilt':.08*drop})
        elif n==7:q.insert(f,album)
        elif n==8:q.SWIM(f)
        elif n in (13,14,38):
            f.on(B,at='left',over={'look':(.5,1),'reach':{'r':(.25,- .52+.066*sin(7*t))}} if n!=38 else {'look':(0,1)})
            f.put(1390,lambda c:mash(c,t,n,s.rigs[B]))
        elif n in (15,16,17,32):
            f.opts.update(crowd=False)
            if n==32:f.taste(L,'sad',seat='right',kind='mash',start=-.58)
            else:
                if n==15:f.taste(X[2],'sad',seat='left',kind='mash',start=.62)
                else:f.seat(X[2],'left','table',eat=False,emo='cry',over={'tilt':.025*sin(26*t)})
                if n==17:f.taste(X[10],'sad',seat='right',kind='mash',start=-.7)
                else:f.seat(X[10],'right','table',eat=False)
            for x in ([2010] if n==32 else [1805,2010]):f.put(1400,lambda c,x=x:T.dish(c,'mash',x,961,'sad',t,1.29))
        elif n<=21:
            f.crowd('cry')
            if n==20:s.pair('hold_hands',(X[14],X[12]),(906,1190),over={X[14]:{'emo':'cry'},X[12]:{'emo':'cry'}})
            if n==21:
                f.on('HEADMASTER',at=(893,1180),emo='cry',over={'reach':{'l':(.21,-.49),'r':(.21,-.57)}})
                def rack(c):
                    box(c,985,598,29,561,'794438',11,5)
                    box(c,898,1142,209,35,'794438',16,6)
                    for d in (-1,1):q.stroke(c,[(1000,752),(1000+d*110,679),(1000+d*110,620)],'93543a',21)
                f.put(1160,rack)
        elif n<=23:
            f.opts.update(mood='cry')
            pose=C.pose(B,t,1,'neutral',f.version(B))
            pose.update(look=(1,.21),mouth=.39*abs(sin(t*10)) if n==23 and p>.48 else 0)
            f.actor(B,1040,lambda c:T.carry(c,B,'mop',740,1040,t,1,s.scale(1040),p=pose))
        elif n==24:
            for i in range(5):f.on(X[[2,12,13,14,15][i]],at=(241+217*i,980+i%2*109),emo='cry')
            f.put(1120,lambda c:box(c,-20,1110,2440,311,'747583',1,4))
            f.put(1240,lambda c:q.sets.final.schoolbus(c,1330+1390*p,1230,177,1390*p,riders=(U,)))
        elif n==25:
            f.opts.update(wheel=False)
            f.put(1400,lambda c:T.dish(c,'mash',816,956,'sad',t,1.42))
            f.put(1370,lambda c:box(c,912,977,42,384,'666674',7))
            f.put(1380,lambda c:box(c,635,954,354,49,'906957',14))
            f.taste(U,'sad',seat='driver',kind='mash',start=-.46)
        elif n==26:
            f.opts.update(distance=700*t)
            f.seat(U,'driver',emo='cry',over={'reach':{'l':(-.195,-.42+.021*sin(4*t)),'r':(.195,-.42-.021*sin(4*t))}})
        elif n==27:f.opts.update(bus=370+1340*(1-(1-p)**3),jam=False)
        elif n in (28,29):f.opts.update(jam=True)
        elif n==30:q.insert(f,patient)
        elif n in (31,33,34):
            f.on(L,d=1,emo='holding' if n==31 else 'cry',over={'look':(.83,.72 if n!=34 else .88-.99*sin(pi*p))})
        elif n==35:
            f.opts.update(ring=True)
            f.put(1500,lambda c:q.finger(c,1835+478*ramp(p,.31,.9),995-171*ramp(p,.31,.9),-.3,sleeve='fff6e3',s=.72))
        elif n==36:
            f.opts.update(ring=True)
            f.walk(U,(639,1110),'ring',gait='run',t0=0,emo='surprise',after=lambda c,r:T.prop(c,'bag',*r['hands']['l'],.86))
        elif n==37:q.RING(f)


def clockface(c,x,y,h,m):
    oval(c,x,y,83,83,'783b35',6)
    oval(c,x,y,74,74,'fffae1',3)
    for i in range(12):
        a=i*pi/6
        oval(c,x+61*sin(a),y-61*q.cos(a),3,3,INK,1)
    for a,length in (((h+m/60)*pi/6,38),(m*pi/30,55)):
        line(c,[(x,y),(x+length*sin(a),y-length*q.cos(a))],INK,8)
    oval(c,x,y,7,7,'c64536',3)

# Gus travels as a clipped rider, attached to the driver's seat in
# schoolbus(). His projected feet are not meant to touch the gate path.
# The headmaster's glasses, bow tie and suit distinguish him from the
# small lunch pupil, despite their similar hair and shirt RGB.
# The driver's head crosses the frame edge as the bus exits right.
WAIVE={'HEAD_EDGE':{'c05_24'},'SLIDE_NO_STEPS':{'c05_24'},'FEET_OFF_FLOOR':{'c05_24'},
       'LOOKALIKE':{'c05_21'}}

def move(camera,shot,u):
    # Hold both faces in the two-shot and keep the maker insert centred.
    if shot.action in {'c05_3','c05_4','c05_6','c05_10','c05_11','c05_12'}:
        return dict(camera,cx=shot.camera[0],z=shot.camera[2]*(1+.013*u))
    return camera
