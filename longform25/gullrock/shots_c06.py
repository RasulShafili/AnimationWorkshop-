"""Sunday. Quiet reactions stay on the same axis as the breakfast two-shot."""
import gr_kit as q,gr_town as town
from gr_kit import Frame,T,M,A,K,line,oval,box,rect,halo,poly,ramp
from math import sin,pi
B,R,H,G='BEN','ROSIE','gr_home','gr_home+garden'
CUTS=[]
def row(lid,cues,*views):
    beats=[]
    for v in views:
        i=sum(len(b) for _,b,_ in CUTS)+len(beats)+1
        name='c06_'+str(i)
        globals()[name]=lambda s,i=i:act(s,i)
        key,view=v if len(v)==2 else (H,v)
        beats.append(q.reprise(H,name,'TOAST') if i==22 else q.cut(key,name,view,dlg=lid[0]!='n' and lid!='r1',push=True))
    CUTS.append(('c06_'+lid,beats,[(w,(j+1)/len(views)) for j,w in enumerate(cues)]))
row('n1',["it's five","you only"],('gr_night+bakery',(1190,732,1.82)),(G,(840,723,1.15)),(G,(480,812,2.12)))
row('n3',["she's","pan"],(1220,676,1.23),(1460,797,2.34),(G,(493,816,2.20)))
row('r1',['now','who'],(1410,733,1.72),(1430,796,1.98),(1495,726,2.18))
row('b1',[],(G,(520,665,1.86)))
row('r2',[],(1520,804,1.97))
row('n4',['the hill',"she doesn't",'so you pick'],(1190,751,1.71),('gr_tram','nose'),(1475,754,2.84),(1836,638,1.19))
row('n5',['she takes',"she's been"],(1780,670,1.44),(2060,905,3.94),(1570,728,1.56))
row('r3',[],(1475,722,2.41))
row('b2',[],(915,693,2.41))
row('n6',['she puts','she gives'],(1610,807,3.36),q.INSERT,(1200,758,1.69))
row('r4',[],(1465,722,2.41))
row('n7',['you tell','you both'],(1200,663,1.12),(1195,727,1.79),(1200,757,1.61))
row('n8',["the jam's",'the whole'],(971,940,4.27),(1190,895,4.15),(1200,752,1.45))
row('n9',[],(1200,628,1.04))
row('r5',[],(1190,694,2.07))

def grip(kind,arm='l',angle=0):
    def paint(c,r):
        x,y=r['hands'][arm]
        T.prop(c,kind,x,y,1.25,angle)
        oval(c,x,y,12,11,'ffcd9b',3)
    return paint

def doorway(f,i):
    p=f.p
    def cue(word):
        return next(t for t,_,w in f.s.shot.line['words'] if w.lower()==word)
    hit=ramp(f.s.t,cue('fix')-.28,cue('fix')+.08) if i==3 else 1
    f.opts.update(step=ramp(f.s.t,cue('loose'),cue('step')) if i==2 else 1-hit,lamp=int(i>3))
    if i==2:
        f.put(930,lambda c:town.clock(c,965,553,96,300))
        f.walk(B,(998,1020),(500,1020),emo='worried')
    elif i==10:
        f.on(B,at=(483,1030),emo='worried',over=dict(reach={'l':(-.26,-.54),'r':(.26,-.54)}))
    else:
        def hammer(c,r):
            x,y=r['hands']['l']
            tip=(x-80,933-118*(1-hit))
            line(c,[(x+15,y-10),tip],'ae7444',15)
            line(c,[(tip[0]-16,tip[1]-21),(tip[0]+13,tip[1]+18)],'353841',28)
            line(c,[(tip[0]-16,tip[1]-21),(tip[0]+13,tip[1]+18)],'9ba9af',19)
            T.finger(c,[(x+9,y),(x,y+7),(x-7,y-4)],11)
        f.on(B,at=(552,1024),d=-1,emo='worried' if i==6 else 'focused',after=hammer,
             over=dict(M.kneel(-1,B),knees={'l':(-.065,-.04),'r':(.036,-.04)},
                       ankles={'l':(.13,-.043),'r':(.23,-.043)},foot_roll={'l':0,'r':0},
                       lean=-.23,look=(.7,-.42) if i==6 else (-.55,.7),
                       reach={'l':(-.245,-.46+.21*hit),'r':(.12,-.26)}))

def lift(f,i):
    p=f.p
    u=ramp(p,.21,.72) if i==15 else 1-ramp(p,.29,.85) if i==18 else 1
    f.opts.update(lift=196*u,horse=i<17,toast=-.28)
    def hoist(c):
        k=f.s.scale(1006)
        pose=f.pose(B,1,'focused')
        pose.update(motion_yaw=.18,root_y=.245*(1-u),look=(.69,.35),lean=.11*(1-u))
        pose=A.touch(pose,B,1830,1006,k,r=(1929,937-196*u))
        r=K.draw(c,B,1830,1006,pose,f.t,k)
        x,y=r['hands']['r']
        oval(c,x,y,17,12,'ffcd9b',3)
        return r
    f.actor(B,1006,hoist)
    if i==17:
        def retrieve(c):
            x=2110-347*ramp(p,.45,.96)
            line(c,[(1450,1220),(x-45,903)],'b14869',63)
            T.prop(c,'horse',x,897,1.52)
            T.finger(c,[(x-50,901),(x-12,896),(x,909)],32)
        f.put(1140,retrieve)
    else:
        f.seat(R,'rosie',d=1,emo='smile' if i==18 else 'worried',over=dict(mouth=0,look=(.77,.58*p if i==16 else .1),lean=.14*p if i==16 else 0,reach={'r':(.19,-.55),'l':(-.1,-.29)}),after=grip('horse','r') if i==18 else None)

def kitchen(f,i):
    p=f.p
    sun={25:.14,26:.26,27:.37,28:.48,29:.62,30:.77,31:.94,32:1}.get(i,0)
    f.opts.update(lamp=ramp(p,.21,.34) if i==4 else 1,sun=min(1,sun+.1*p) if sun else 0,
                  toast=None if i<11 else  .57-.85*ramp(p) if i==11 else -.28+1.37*sin(pi*ramp(p,.08,.89)) if i==21 else -.28)
    if i in (15,16,17,18):lift(f,i)
    else:
        pan=i<=9
        horse=i in (19,20,24)
        up=.81 if i==4 else .81+.19*ramp(p,.15,.7) if i==5 else 1
        a=.8*up if i!=8 else -.52
        if i==7:a+=.29*sin(p*4*pi)
        mood='angry' if i<=11 else 'worried' if i<25 else 'laugh' if i==27 else 'smile'
        if 19<=i<=24:mood='holding'
        if i==32:mood='worried'
        left=(-.21,-.29-.25*up) if pan else (-.196,-.461) if horse else (-.29,-.39) if i==27 else (-.19,-.38)
        over=dict(lean=(.033*sin(f.t*9) if i==27 else .017*sin(f.t*2.14)),look=(-.74,0) if i!=32 else (.64,-.68),reach={'l':left,'r':(.21,-.41)},face_roll=.11*ramp(p) if i==9 else 0)
        if i in (7,8,9):
            from filmkit import core
            over['mouth']=core.speaking(f.s.shot,f.s.t)
        if i not in (7,8,9,11,19,24,27,32):over.update(mouth=0)
        def laughing(c,r):
            x,y,h=r['head']
            X,Y=r['hands']['l']
            poly(c,[(X-29,Y-23),(X+26,Y-30),(X+45,Y+91),(X-31,Y+108)],'fff2ce',4)
            line(c,[(X-27,Y+88),(X+39,Y+72)],'68a395',8)
            T.finger(c,[(X-6,Y+9),(X+12,Y+3),(X+16,Y+9)],13)
        if i==27:
            towel=next(t for t,_,w in f.s.shot.line['words'] if w.lower()=='tea')
            u=ramp(f.s.t,towel-.78,towel)
            over.update(mouth=0,face_roll=.21,lean=.12+.044*sin(f.t*17),root_y=.018*sin(f.t*17))
            over['reach']['l']=(-.25+.14*u,-.39-.32*u)
        f.seat(R,'rosie',d=-1,emo=mood,over=over,after=grip('pan',angle=a) if pan else grip('horse') if horse else laughing if i==27 else None)
        if i>=12:
            emo='holding' if i==20 else 'worried' if i<25 else 'laugh' if i==27 else 'smile'
            if i==31 and p>.45 or i==32:emo='worried'
            hand=(.25,-.44-.19*p) if i==12 else (.27,-.48) if i==26 else (.18,-.39)
            pose=dict(lean=.036*sin(f.t*9+.7) if i==27 else .016*sin(f.t*2),look=(.81,-.5 if i==32 else .04),reach={'l':(-.28,-.48 if i==26 else -.33),'r':hand})
            if i not in (20,26,27):pose.update(mouth=0)
            if i in (30,31):pose.update(mouth=.21+.2*sin(10*f.t))
            def hands(c,r):
                for arm,d in [('l',1),('r',-1)]:
                    x,y=r['hands'][arm]
                    T.place(c,x,y,.86)
                    c.scale(-d,1)
                    T.grip(c)
                    T.finger(c,[(7,1),(-4,-9),(-13,-8)],8)
                    c.restore()
            if i==27:pose.update(mouth=0,face_roll=-.24,lean=-.115+.04*sin(f.t*16),root_y=.018*sin(f.t*16))
            if i==32:pose.update(mouth=.57*(1-ramp(p,.07,.32)),look=(.85,0))
            f.seat(B,'ben',emo=emo,over=pose,after=hands if i in (28,29) else None)
    def table(c):
        if i>=11:T.prop(c,'pan',1142,954,.82)
        if i>=23:
            x=1300-375*ramp(p,.13,.78) if i==23 else 925
            if i==23:
                oval(c,x,948,95,13,'fff1ce',3)
            for X,z in [(x,1.1),(1450,.76)]:
                T.place(c,X,942,z);c.scale(1,.35);T.toast(c,0,0);c.restore()
        if i>=25:T.prop(c,'horse',1300,914,1.06)
        if i>=28:
            for j in range(2):
                h=ramp(p,.08+.45*j,.34+.45*j) if i==28 else 1
                if h:T.place(c,925,921-20*j-142*(1-h),1.37);c.scale(1,.41);T.toast(c,0,0);c.restore()
        if i>=29:halo(c,1180,879,152,135,'ffdb65',.22+.19*p)
    f.put(1162,table)

def act(s,i):
    with Frame(s) as f:
        if i==1:
            f.carry(B,'letter',(1050,1100),emo='smile')
            f.on('BAKER',at=(1330,1100),d=-1,emo='smile')
            def tally(c):
                box(c,1140,829,97,79,'fff3cc')
                T.text(c,1188,874,'43',75,48)
                line(c,[(1148,895),(1148+84*ramp(f.p),895-58*ramp(f.p))],'b83b33',6)
            f.put(1150,tally)
        elif i in (2,3,6,10):doorway(f,i)
        elif i==13:
            f.opts.update(push=.28*ramp(f.p))
            f.on(B,at=(1570,1050),d=-1,emo='shock',over=dict(reach={'l':(-.27,-.48),'r':(.21,-.47)}))
        elif i==22:q.TOAST(f)
        else:kitchen(f,i)
