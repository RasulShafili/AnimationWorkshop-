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
seq('n5',[h,h+'+low',h],[(1200,835,1.22),(1200,945,.85),(980,877,1.46)],'the football','the headmaster')
seq('n6',[k+'+sink']*2,[q.LENSES['MOP'],(784,652,2.75)],'you feel')
seq('n7',[g,b,b,'lc_bridge'],['wide',(669,795,1.91),(625,711,2.53),'wide'],'but gus',"he's driving",'so he')
seq('n8',['lc_bridge:dusk']*3,['wide','medic',I],"there's",'the man')
seq('n9',[j,h,j,j],['wide',(2110,847,2.22),(1310,809,1.29),(1005,648,3.26)],'she had','she looks','and today')
seq('n10',[j,j+':dusk',j+':dusk'],['ring',(1260,795,1.22),I],('when',.26,-.67),('five',.5,-.42))
seq('n11',[k],[(824,726,2.12)])

def album(c,t):
    grad(c,-600,-350,1200,700,'a0b2b0','3d464f')
    box(c,-382,-241,764,482,'fff3d8',10)
    box(c,-348,-211,696,352,'f5b956',4)
    c.save();c.rectangle(-345,-208,690,346);c.clip()
    boys(c,t)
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
    q.stroke(c,[(-51,77),(26,151),(99,y+44)],'695979',52)
    c.translate(99,y+44);c.scale(.42,.42);c.translate(-114,-y-44)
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
                over=C.floor_look(drop)
                if n<=5:
                    beat=min(t,.88) if n==2 else .88
                    over.update(motion_yaw=.12,_quiet=True,look=(.4,.9) if beat<.7 else (1,0),reach={'r':(.16,-.35-.081*abs(sin(beat*7.14)))})
                    if n in (2,4):f.put(1380,lambda c:knife(c,s.rigs[B],beat))
                    if n!=5:over['mouth']=.09
                if n==9:over['mouth']=.11*abs(sin(t*1.52))
                f.on(B,at='left',emo='neutral',over=over)
        elif n==7:q.insert(f,album)
        elif n==8:q.insert(f,lambda c,t:boys(c,t,True))
        elif n in (13,14,38):
            f.on(B,at='left',over={'look':(.5,1),'reach':{'r':(.25,- .52+.066*sin(7*t))}} if n!=38 else C.floor_look())
            f.put(1390,lambda c:mash(c,t,n,s.rigs[B]))
        elif n in (15,16,17,32):
            f.opts.update(crowd=False)
            if n==32:f.taste(L,'sad',seat='right',kind='mash',start=-.58)
            else:
                if n==15:f.taste(X[2],'sad',seat='left',kind='mash',start=.62)
                else:f.seat(X[2],'left','table',eat=False,emo='cry',over={'tilt':.039*sin(26*t),'_weep':True})
                if n==17:f.taste(X[10],'sad',seat='right',kind='mash',start=-.7)
                else:f.seat(X[10],'right','table',eat=False)
            for x in ([2010] if n==32 else [1805,2010]):
                f.put(932,lambda c,x=x:T.steam(c,x,925,'sad',1,t,scale=1.29))
                f.put(1400,lambda c,x=x:T.food(c,'mash',x,961,1.29))
        elif n<=21:
            f.crowd('cry')
            if n in (18,19):
                for i,(x,y) in enumerate([(1040,975),(1390,990),(1170,1210)]):
                    pair=X[22+2*i:24+2*i]
                    s.pair("hug",pair,(x,y),k=.97,emo="cry",over={w:{"emo":"cry","_weep":True} for w in pair})
            if n==20:
                f.opts.update(crowd=False)
                f.put(1400,lambda c:team(c,t))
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
            pose.update(look=(.83,.97),mouth=.39*abs(sin(t*10)) if n==23 and p>.48 else 0)
            f.actor(B,1040,lambda c:T.carry(c,B,'mop',740,1040,t,1,s.scale(1040),p=pose))
        elif n==24:
            for i in range(5):f.on(X[[2,12,13,14,15][i]],at=(241+217*i,980+i%2*109),emo='cry',over={'_weep':True})
            f.put(1120,lambda c:box(c,-20,1110,2440,311,'747583',1,4))
            f.put(1240,lambda c:q.sets.final.schoolbus(c,1330+1390*p,1230,177,1390*p,riders=(U,)))
        elif n==25:
            f.opts.update(wheel=False)
            f.put(610,lambda c:T.steam(c,816,918,'sad',1,t,scale=1.42))
            f.put(1400,lambda c:T.food(c,'mash',816,956,1.42))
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
            f.put(1010,lambda c:guests(c,t))
            f.on(L,d=1,after=gown,emo='holding' if n==31 else 'cry',over={'look':(.83,.72 if n!=34 else .88-.99*sin(pi*p))})
        elif n==35:
            f.opts.update(ring=True)
            f.put(1500,lambda c:q.finger(c,1835+478*ramp(p,.31,.9),995-171*ramp(p,.31,.9),-.3,sleeve='fff6e3',s=.72))
        elif n==36:
            f.opts.update(ring=True)
            f.walk(U,(639,1110),'ring',gait='run',t0=0,emo='holding',after=lambda c,r:T.prop(c,'bag',*r['hands']['l'],.86))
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

def boys(c,t,pool=False):
    if pool:
        grad(c,-665,-374,1330,748,'ffe6bb','9deadf')
        for i in range(-7,7):box(c,i*110,8,110,82,'7fb5c9',1,2)
    for d,w,skin,col in [(-1,'LBEN','f2c9a4','285bb8'),(1,O,'b57049','348657')]:
        x=d*(194 if pool else 146)
        # Match head sizes, with the proportions of preschool children.
        H=570 if pool else 476
        outfit=dict(costume='tee',top=skin if pool else col,glasses=False,hat=None)
        if pool:outfit.update(hair='slick',skin=skin)
        if pool:c.push_group()
        rig=M.draw(c,'idle' if pool else 'wave',w,x,H-182 if pool else H-154,
                   t if pool else .45,-d,H/K.height(w),
                   over=dict(emo='laugh',headk=1.43,_outfit=outfit,face_yaw=-.24*d))
        if pool:
            hx,hy,r=rig['head']
            portrait=c.pop_group()
            oval(c,x,155,117,118,skin,4)
            c.save()
            c.rectangle(hx-1.24*r,hy-1.2*r,2.48*r,1.66*r);c.new_sub_path();c.arc(hx,hy,r*1.018,0,2*pi);c.clip()
            c.set_source(portrait);c.paint()
            c.restore()
            oval(c,hx,hy-.73*r,1.03*r,.55*r,col,5)
            line(c,[(hx-.94*r,hy-.58*r),(hx,hy-.36*r),(hx+.94*r,hy-.58*r)],'fff6dd',8)
            for side in (-1,1):
                ax=x+side*91
                for i in range(2):
                    box(c,ax-42,75+36*i,84,43,'ff9636',18,4)
                    line(c,[(ax-22,86+36*i),(ax+13,86+36*i)],'ffdc77',5)
    if pool:
        grad(c,-665,155,1330,252,'63d6df','307bac')
        for i in range(6):
            line(c,[(x,154+33*i+7*sin(x/52+t*3+i)) for x in range(-660,681,16)],'d9fff7',5,.68)

def team(c,t):
    for i,w in enumerate(X[:8]):
        h=410+14*sin(i*7)
        reach={'l':(-122/h,-202/h),'r':(122/h,-202/h)}
        if i==0:del reach['l']
        if i==7:del reach['r']
        rig=M.draw(c,'idle',w,346+244*i,1220,t+i*.22,1,h/K.height(w),
                   over=dict(C.football(i+1),reach=reach,emo='cry',_weep=True,motion_yaw=0,
                             face_yaw=.1*sin(i*8),tilt=.041*sin(t*8+i)))
        if not i:C.gloves(c,rig)

def gown(c,r):
    x=1005
    y=1054
    h=r['h']
    c.save()
    c.translate(x,y)
    c.scale(h,h)
    c.move_to(-.096,-.49)
    c.curve_to(-.132,-.29,-.18,-.1,-.294,-.018)
    c.curve_to(-.17,.031,.17,.031,.294,-.018)
    c.curve_to(.18,-.1,.132,-.29,.096,-.49)
    c.close_path()
    K._rgb(c,'fff4db');c.fill_preserve()
    K._rgb(c,'714d47');c.set_line_width(.008);c.stroke()
    for side in (-1,1):
        for i in (1,2):
            K._poly(c,[(side*.037*i,-.388),(side*.09*i,-.01),(side*.113*i,-.018)],'f0dbbe')
    K._line(c,[(-.098,-.473),(0,-.46),(.098,-.473)],'dcae78',.023)
    c.restore()

def guests(c,t):
    for i,x in enumerate((158,392,615,1740,1960,2194)):
        w=K.extra(135 if i==4 else 105+i,'adult')
        M.draw(c,'sit',w,seat=(x,992),scale=401/K.height(w),d=1 if i<3 else -1,t=t+i*.4,
               over={'emo':'sad','look':(1 if i<3 else -1,-.34),'_outfit':dict(costume='suit',hat=None)})

def knife(c,rig,t):
    x,y=rig['hands']['r']
    y2=951-45*abs(sin(t*7.14))
    q.poly(c,[(x-31,y+2),(x-164,y2-28),(x-148,y2),(x-31,y+22)],'ccd6de',4)
    line(c,[(x+26,y-9),(x-32,y+13)],'553a35',19)
    T.grip(c,B,rig,x,y,1)
