"""31 December, after breakfast. Numbers match storyboard.md."""
import mn_kit as q
from mn_kit import Frame, box, oval, line, local, ramp, bell, text, INK
CUTS,AIR,WAIVE,NEW_TIME=[],set(),{},set()
B,O,R,M='BEN','OMAR','ROSIE','MOM'
K='mn_kitchen:day'
V='mn_phone:day+towel'
P='mn_porch:day+out1'
wide=(1200,675,.81)

def sequence(lid,start,cues,views,draw):
    beats=[]
    for i,v in enumerate(views):
        key,cam=v if len(v)==2 else (K,v)
        name='mn%03d'%(i+start)
        globals()[name]=lambda s,n=start+i:dispatch(s,n,draw)
        beats.append(q.cut(key,name,cam))
    CUTS.append(('c02_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(cues)]))

def reach(s,who,at,pose,**hands):
    x,y=s.xy(at)
    return lambda p:q.A.touch(dict(p,**pose),who,x,y,s.scale(y),**hands)

def hoodie(c,x,y,k):
    with local(c,x,y,k):
        for d in (-1,1):
            line(c,[(d*48,38),(d*87,144)],INK,54)
            line(c,[(d*48,38),(d*87,144)],'2473bc',48)
        box(c,-64,14,128,170,'3985e4',25)
        oval(c,0,22,67,34,'469af4',INK,3)
        oval(c,0,19,43,20,'1a477b')
        for d in (-1,1):line(c,[(d*10,51),(d*15,93)],'fdf8ea',4)
        box(c,-41,122,82,41,'2873bd',12,2)

def hanging_hoodie(c,x,y,k):
    with local(c,x,y,k):
        # One wall hook through the loop at the crown.
        oval(c,0,-19,11,16,'b0c3c6',INK,3)
        line(c,[(0,-18),(0,-5),(9,-12)],INK,8)
        line(c,[(-6,7),(0,-10),(6,7)],'2262a9',5)
        oval(c,9,-13,5,5,'ffc278',INK,2)
        def cloth(col,*pts):
            q._ink_shape(c,col,INK,*pts,pts[0],lw=3)
        for d,h in ((-1,234),(1,222)):
            c.save();c.scale(d,1)
            cloth('2467b6',(17,53),(60,80,49,110,55,159),(52,h-35),
                  (56,h-26),(51,h-15),(29,h-16),(20,112))
            cloth('205799',(30,h-17),(52,h-17),(51,h),(31,h))
            line(c,[(49,h-46),(41,h-35),(51,h-39)],'194f92',3)
            c.restore()
        cloth('3788e6',(-18,47),(-45,78,-28,126,-36,192),
              (-31,202),(-33,213),(2,218),(33,211),(31,200),
              (36,192),(29,126,47,92,16,52))
        q.poly(c,[(-18,70),(-27,187),(-11,133),(-1,83)],'2266b5',0)
        q.poly(c,[(20,80),(9,199),(29,169)],'286ec4',0)
        line(c,[(-31,201),(1,206),(31,200)],'194f92',3)
        cloth('4898f4',(0,0),(-21,5,-36,46,-26,63),(-16,75),(6,85),
              (33,65,36,24,6,1))
        line(c,[(2,7),(-9,44),(-5,66),(6,83),(14,56),(12,31)],'2467b6',5)
        for d in (-1,1):
            line(c,[(d*10,71),(d*7,98),(d*9,124+6*d)],'fff8ea',3)

def playback(s,n,u):
    with Frame(s) as f:
        if n==21:
            x=1124-44*ramp(s.u,.18,f.said('phone'))
            f.on(B,at='ben',over=reach(s,B,'ben',dict(look=(.7,.8)),r=(x-18,751)))
            f.on(R,at=(1255,993),d=-1,emo='stranger',over=reach(s,R,(1255,993),dict(look=(-1,.4)),l=(x+22+60*ramp(u,.62,.92),750)))
            def slide(c):
                q.milk(c,899,793)
                q.phone(c,x,737,.63,rot=.19)
                for who,side in ((B,'r'),(R,'l')):q.grasp(c,who,s.rigs[who],side)
            f.put(1300,slide)
        elif n<=26:
            f.options.update(progress=(s.t-q.timeline()["c02_n1"]["words"][6][0])/9.2,
                over=dict(face_yaw=0,face_roll=.11*bell(u,0,1) if n==23 else 0,
                          emo='shock' if n==25 else 'smile',mouth=f.voice(B),look=(.85,.4) if n==26 else (0,0)))
            def video(c):
                hanging_hoodie(c,1740,420,2.55)
                if n in (22,26):box(c,300,161,356,104,'2d3747',20)
                if n in (22,26):text(c,478,212,'DEC 30',66,'ffffff')
                if n==25:
                    a=bell(s.u,f.said("don't"),f.said("and"))
                    with local(c,1700,1700-1080*a,.84+.33*a,-.17):
                        for i in range(4):box(c,-135+68*i,-211-32*(i%3),69,248,'f4d6b6',32)
                        box(c,-150,-92,300,356,'f4d6b6',105)
                        box(c,-207,-28,98,202,'f4d6b6',48)
                        box(c,-87,213,178,540,'f4d6b6',12,0)
                if n==24:
                    c.save();c.rectangle(180,80,2040,1190);c.clip()
                    y=1025-32*bell(u,.1,.9)
                    oval(c,1330,y,87,59,'f4d6b6',INK,6)
                    line(c,[(1390,y),(1417,1335)],INK,133)
                    line(c,[(1390,y),(1417,1335)],"f4d6b6",120)
                    c.restore()
            f.put(2240 if n in (24,25) else 2010,video)
        else:
            a=ramp(s.u,f.said('look'),f.said('down')+.42)
            at=(1070,1190)
            f.on(B,at=at,emo='shock',over=reach(s,B,at,dict(look=(.2,a),face_roll=.1*a),
                 r=(1137,935-34*bell(u,0,1)) if n==29 else
                 (1186-49*ramp(u,.4,1),967-32*ramp(u,.4,1)) if n==28 else (1186,967)))
            if n in (28,29):
                def clothes(c,r):
                    x,y=r['hands']['l']
                    hoodie(c,x,y,.83)
                    q.M.redraw_arm(c,R,r,'l')        # her sleeve lies over the collar she holds
                    q.grasp(c,R,r,'l')
                f.on(R,at=(1390,1190),d=-1,emo='stranger',after=clothes,
                     over=reach(s,R,(1390,1190),dict(look=(-.9,0)),l=(1250,963-96*(ramp(u,0,.55) if n==28 else 1))))
sequence('n1',21,["there's","it's"],[(1100,711,3.4),(V,wide),(V,(1200,611,1.36))],playback)
sequence('b1',25,['and'],[(V,(1200,649,1.29)),(V,wide)],playback)
sequence('n2',27,["you're"],[(1070,736,4.02),(1220,870,2.58)],playback)

# Filmkit enforces 48 frames per narration clip. Internal cuts retain the short reactions.
SHORT={36:('next',(1190,664,2.81)),23:("you're",(1200,842,1.13)),28:('towel',(1090,951,5.2))}
def pivot(shot,n):
    word=SHORT[n][0]
    t=next(t for t,e,w in shot.line['words'] if w.lower().strip('.,!?')==word)
    return t-shot.start/30 if n==36 else (round(t*30)-shot.start-.001)/30

def dispatch(s,n,draw):
    if n in SHORT:
        t=pivot(s.shot,n)
        if s.u>=t:
            n+=1
            s.u-=t
            s.length-=t
        else:s.length=t
    draw(s,n,s.u/s.length)

def move(camera,shot,u):
    for n,(_,cam) in SHORT.items():
        if shot.action=='mn%03d'%n and u>=pivot(shot,n):
            x,y,z=cam
            return dict(camera,cx=x,cy=y,z=z*(1+.025*(u-pivot(shot,n))))
    return camera

def family(s,n,u):
    with Frame(s,memory=n in (31,32,36,37)) as f:
        if n==30:
            for i,(who,x) in enumerate(((M,726),(B,973),(R,1254))):
                a=bell(u,.17*i,.17*i+.57)
                at=(x,993)
                f.on(who,at=at,d=-1 if i==2 else 1,emo='sad',over=reach(s,who,at,
                    dict(motion_yaw=0,face_roll=(i-1)*.17*a,look=(1-i,-.4)),r=(x+85+20*a,814+i*8-113*a)))
        if n==31:
            def dec(c):
                box(c,450,270,1500,700,'73b5a4',0,0)
                box(c,460,799,1500,370,'e4ad78',0,0)
                box(c,900,500,310,290,'fff6dc',12)
                box(c,900,500,310,75,'c53444',10)
                text(c,1055,539,'DECEMBER',43,'fff7db')
                text(c,1055,674,'1',157,INK)
                oval(c,1055,492,27,27,'ffb049',INK,4)
                q.cube(c,1390,868,4.6)
                # The red and green strips slide home on the last horizontal turn.
                with local(c,1390,868,4.6):
                    for i in range(3):
                        w=11*(1-ramp(u,.14+.09*i,.42+.09*i))
                        if w>.01:box(c,-38+13*i,-25,w,11,'479e65',.3,0)
                    a=bell(u,.56,.95)
                    for dx,dy in ((1,0),(0,1)):
                        line(c,[(27-dx*10*a,-54-dy*10*a),(27+dx*10*a,-54+dy*10*a)],'fffadd',2,a)
            f.put(1400,dec)
        if n==32:
            a=ramp(s.u,f.said('and'),f.said('very'))
            f.on(B,at='ben',emo='shock' if a>.55 else 'focused',over=dict(look=(.3+.68*a,1-a),face_yaw=.7*a))
            f.on(O,at=(1290,993),d=-1,emo='smile')
            f.put(1250,lambda c:(q.cube(c,1002,799,1.17),q.cake(c,1300,802,.67)))
        if n==33:
            a=ramp(u,.18,.7)
            f.on(M,at=(710,993),emo='happy',over=reach(s,M,(710,993),dict(mouth=.2),r=(784+46*a,698+42*a)))
            f.on(B,at='ben',d=-1,emo='happy',over=reach(s,B,'ben',dict(look=(-1,.2)),l=(883,774-77*a)))
            def kiss(c):
                with local(c,804+77*a,685-39*bell(u,.19,.7),max(.001,bell(u,.1,.95))):
                    q.poly(c,[(-19,0),(-18,-13),(-10,-18),(0,-10),(10,-18),(18,-13),(19,0),(0,18)],'f04060',2)
            f.put(1230,kiss)
        if n==34:
            f.pair('high_five',(B,R),(1190,993),over={B:dict(look=(-1,0)),R:dict(look=(-.8,-.3))})
        if n in (35,45):
            def fridge(c):
                box(c,540,230,1350,920,'83c2b0',24)
                if n==35:
                    q.photo(c,1190,663,3.28,True)
                    with local(c,1235,862,1,-.083):
                        box(c,-128,-29,256,58,'ffebb9',6)
                        text(c,0,0,'NOV 30',45,INK)
                else:school(c,u)
                oval(c,1164,459,34,34,'ffbe44',INK,4)
            f.put(1350,fridge)
        if n in (36,37):
            def cartons(c):
                for x,y in ((990,953),(1190,956),(1400,954),(983,811),(1404,812),(1190,815)):
                    box(c,x-99,y-141,198,141,'c28955',5)
                    box(c,x-20,y-140,40,57,'ffdda5',0,0)
                    line(c,[(x-95,y-128),(x+96,y-128)],'915c40',2)
                    if x==1190:text(c,x,y-37,'OMAR',33,INK)
                if n in (36,37):
                    c.save();c.translate(822,1000);c.scale(1.5,1.5);c.translate(-814,-995)   # a truck is taller than the door
                    box(c,405,609,409,322,'fff1d7',19)
                    box(c,267,737,195,194,'e85948',22)
                    box(c,290,749,113,86,'b4dce4',14)
                    for x in (380,711):
                        oval(c,x,933,62,62,INK)
                        oval(c,x,933,31,31,'99949e')
                    text(c,640,725,'MOVING',58,INK)
                    text(c,640,800,'DEC 1',48,'af3442')
                    c.restore()
            f.on(O,at='visitor',d=-1,emo='happy',over=dict(motion_yaw=0,root_y=.35*(1-ramp(u,.04,.54))-.13 if n==37 else .22,look=(-.7,0)))
            f.put(1300,cartons)
        if n==38:
            f.on(B,at='ben',emo='stranger',over=dict(look=(1,0),face_roll=-.12*ramp(u,.2,.69)))
sequence('n3',30,['on','you got'],[(991,667,2.1),(1190,689,2.22),(1123,709,3.12)],family)
sequence('n4',33,['you know rosie','you know everything','but'],[(836,662,3.49),(1190,671,3.42),(1200,673,2.06),(P,(931,667,1.09))],family)
sequence('n5',38,[],[(981,649,5.13)],family)

def school(c,u):
    with local(c,1200,674,1,-.043):
        box(c,-398,-209,796,448,'fff8db',10)
        box(c,-379,-190,758,354,'b0d6dc',4)
        c.save()
        c.rectangle(-379,-190,758,354);c.clip()
        for who,x in (('WEST',-242),('LEE',242),(O,0)):
            p=q.M.pose('idle',.1,1,who)
            p.update(face_yaw=0,emo='smile',blink=0)
            if who==O:p.update(q.acting(who,dict(coin=True),0)(p))
            k=1.33 if who==O else 1.08
            hx,hy,_=q.M.probe(who,0,0,p,.1,k)['head']
            q.M.draw(c,'idle',who,x-hx,-hy-14,.1,1,k,p=p,**q.cast.clothes(who,'c02_n7',look='red' if who=='LEE' else None))
        c.restore()
        line(c,[(-86,201),(86,201)],'d6974e',6)
        a=bell(u,.36,.8)
        for i in (-1,1):
            line(c,[(110+i*14,-11),(110+i*(14+29*a),-11)],'fffacc',6,a)

def nibble(c):
    with local(c,0,.47,.95):
        oval(c,0,.02,.164,.075,'9d5745','542e30',.019)
        box(c,-.093,-.045,.146,.086,'fffcde',.023,.012)

def clues(s,n,u):
    if n==45:return family(s,n,u)
    with Frame(s) as f:
        if n==39:
            a=ramp(u,.2,.62)
            for who,d in ((B,1),(O,-1)):
                f.on(who,at=(1200-d*121,993),d=d,emo='shock' if who==B else 'waiting',
                     over=dict(lean=d*a*.04,look=(d,.1)))
            at=(1200,928)
            f.on(R,at=at,emo='smile',over=reach(s,R,at,dict(motion_yaw=0,face_yaw=0,mouth=f.voice(R)),
                       l=(1115,754),r=(1285,754)))
        if n==40:
            at=(1200,928)
            def finger(c,r):
                x,y=r['hands']['r']
                q.index_up(c,x,y+4,.27,skin=q.K.spec(R)['skin'],angle=.42,wrist=True)
            f.on(R,at=at,emo='focused',after=finger,over=reach(s,R,at,dict(motion_yaw=0,face_yaw=0,mouth=f.voice(R)),
                 r=(1307,718-56*ramp(u,0,.31))))
        if n==41:
            q.LOCK(f)
            f.on(B,at='ben',emo='focused',over=dict(face_yaw=0,look=(.6*ramp(u,.58,.8),.5-.6*ramp(u,.65,.86))))
        if n==42:
            at=(1320,1190)
            def toast(c,r):                                  # the toast hangs from his fingers, jam side out
                x,y=r['hands']['r']
                with local(c,x+5,y+49,.9,.12):
                    box(c,-35,-61,70,78,'bf7542',15)
                    box(c,-28,-55,56,65,'ffd997',13,1)
                    oval(c,0,-25,23,24,'ad2245')
                q.grasp(c,O,r,'r',d=1)
            f.on(O,at=at,d=-1,over=reach(s,O,at,{},r=(1447,899)),after=toast)
        if n==43:
            def glint(c,r):
                x,y,k=r['head']
                x+=k*1.02;y-=k*.09
                a=bell(u,.13,.65)
                for dx,dy in ((1,0),(0,1)):
                    line(c,[(x-21*dx*a,y-21*dy*a),(x+21*dx*a,y+21*dy*a)],'ffffed',3,a)
            f.on(O,at='omar',d=-1,after=glint,over=dict(face_yaw=0,look=(-.8,0)))
        if n in (44,46):
            bite=bell(u,.03,.87)
            def lips(c):
                if bite>.19 and u<.74:nibble(c)
            f.on(O,at=(1295,993),d=-1,emo='smile',over=dict(look=(-.94,.18),face_yaw=0,
                head_overlay=lips if n==44 else None,mouth=.3*ramp(u,.85,1)))
            if n==46:
                f.on(B,at=(1060,993),emo='happy' if u>.74 else 'smile',
                     over=dict(look=(.91,.06),face_yaw=0,head_overlay=lips,mouth=.6*ramp(u,.81,1)))
sequence('r1',39,['give'],[(1200,667,3.55),(1232,675,4.91)],clues)
sequence('n6',41,["there's","and a","and he"],[(972,651,5),(1438,904,8.6),(1474,670,7.24),(1296,660,5.6)],clues)
sequence('n7',45,['you think'],[(1200,675,2.03),(1177,663,3.92)],clues)

def magic(s,n,u):
    with Frame(s) as f:
        if n in (47,48,53):
            def table(c):
                box(c,300,210,1800,1010,'e7a56c',0,0)
                for i in range(6):line(c,[(300,339+149*i),(2100,339+149*i)],'c08456',4)
                q.cards(c,1620,785,1.82,'missing')
                q.milk(c,806,807,3.42)
                opening=ramp(u,0,.31) if n==47 else 1
                q.magic_box(c,1200,797,3,opened=opening)
                if n!=53:
                    a=ramp(u,.22,.94) if n==47 else 1
                    if a>0 or n==47:
                        x,y=1200+211*a,493+361*a-191*bell(a,0,1)
                        # Reach down through the open lid, then release into the roll.
                        lift=1-ramp(u,.02,.22)+ramp(u,.53,.73)
                        hx,hy=x+34,y-19-665*lift
                        if n==47:
                            for width,col in ((77,INK),(68,'409951')):
                                line(c,[(hx,hy-24),(hx+124,hy-365)],col,width)
                            oval(c,hx,hy,39,38,'ac6540',INK,4)
                        oval(c,x,901,59,9,'91563d',a=.43*a)
                        if n==48 or u>.21:
                            k=1 if n==48 else ramp(u,.21,.28)
                            q.ear(c,x,y,2.66*max(.001,k),1.36-6.28*(1-a))
                        if n==47:oval(c,hx-23,hy+8,23,14,'bd784e',INK,3)
                else:
                    for i in range(12):
                        oval(c,1356+39*q.math.cos(i*.52),767+26*q.math.sin(i*.52),4+i%4,5,'fffbef')
                    y=736-135*(1-bell(u,.06,.89))
                    q.point(c,1356,y+30,2.1,skin=O,angle=-2.67)
            f.put(1550,table)
        if n in (49,50,51):
            for who,d in ((B,1),(O,-1)):
                at=(1200-110*d,1190)
                if who==B:
                    lift=0 if n==51 else 1-ramp(u,0,.42) if n==50 else ramp(u,.18,.86)
                    def held(c,r):
                        x,y=r['hands']['r']
                        q.ear(c,x,y-28,1.33,-.22)
                        q.grasp(c,B,r,'r')
                        x,y=r['hands']['l']
                        q.milk(c,x+28-17*lift,y+36-25*lift,1.37,.72)
                        q.grasp(c,B,r,'l')
                    f.on(B,at=at,emo='laughing' if n==51 else 'milk' if n==50 and s.u>=f.said('milk') else 'smile',
                         over=reach(s,B,at,dict(motion_yaw=0,elbows=dict(l=(-.193,-.55)),face_yaw=.18,look=(.9,.2)),r=(1224,846),l=(1046+43*lift,947-120*lift)),after=held)
                else:
                    f.on(O,at=at,d=-1,emo='laughing' if n>=50 else 'smile',
                         over=reach(s,O,at,dict(look=(-.82,.35),**(dict(mouth=.35+.25*q.math.sin(25*s.u)) if n==49 else {})),l=(1262,905 if n==49 else 952)))
        if n==51:
            a=ramp(u,0,.45)


            at=(801,1190)
            f.on(R,at=at,emo='shock',over=reach(s,R,at,dict(look=(1,0)),r=(939,973-126*a)))
            def catch(c):
                r=s.rigs[R]
                x,y=r['hands']['r']
                with local(c,x,y,1,-.19):
                    box(c,-25,-58,72,226,'fff6db',12)
                    for j in (111,125):line(c,[(-22,j),(44,j)],'dd695e',7)
                q.grasp(c,R,r,'r')
                for i in range(7):
                    b=min(1,u*2.55+i*.062)
                    dx=(i*17)%31-14
                    oval(c,1084+(954+dx-1084)*b,818+9*(i%3)+(42+7*i)*b*b,4+i%3,6,'d2eff5',a=1-ramp(u,.6,1))
            f.put(1400,catch)
        if n==52:
            f.on(O,at=(1310,1190),d=-1,emo='happy',over=dict(mouth=.18+.75*f.voice(O),face_roll=-.12*bell(u,0,.8)))
            def drops(c):
                for i in range(9):
                    oval(c,1160+21*i,865+i%3*12+u*u*170,4,6,'fffefa','b6d2d5',1)
            f.put(1420,drops)
NEW_TIME.add('c02_n7_02')  # Cut back from printed class portrait to kitchen.
sequence('n8',47,['it has','you hold'],[(1200,661,1.54),(1406,819,5.5),(1198,775,3.35)],magic)
sequence('n9',50,['nose'],[(1186,772,3.67),(1098,816,2.46)],magic)
sequence('o1',52,['of'],[(1301,752,4.13),(1357,752,5.04)],magic)

def nextdoor(s,n,u):
    with Frame(s) as f:
        if n==54:
            f.walk(O,(432,1060),(1290,1060),t0=f.said('runs')-.22,gait='run',over=dict(emo='happy'))
        if n==55:
            def videos(c):
                box(c,180,80,2040,1190,'27213c',0,0)
                a=ramp(u,.13,.57)
                with local(c,0,618*(1-a)):
                    for i in range(2):
                        y=146+538*i
                        box(c,382,y,1630,472,'514663',38)
                        box(c,488,y+54,559,359,'393352' if i else '90cbbd',25)
                        with local(c,488,y+54):
                            c.rectangle(0,0,559,359);c.clip()
                            if i:
                                box(c,310,0,249,359,'51637b',0,0)
                                for j in range(15):oval(c,326+j*43%221,14+j*67%328,5,5,'fff9df')
                                line(c,[(423,0),(423,359)],'302235',17)
                                q.poly(c,[(48,148),(88,68),(161,68),(196,148)],'ffbf65',0)
                                oval(c,122,157,23,19,'fff6c3')
                            else:
                                for j in range(6):line(c,[(j*96,0),(j*96,359)],'60a799',4)
                                box(c,30,36,145,274,'70b2be',25,10)
                                hoodie(c,438,86,1.34)
                        oval(c,766,y+219,81,81,'27213c',a=.9)
                        q.poly(c,[(748,y+179),(748,y+259),(804,y+219)],'ffffff',0)
                        text(c,1430,y+228,'VIDEO  %02d'%(1+i),92,'fff4d8')
                q.swipe(c,1840,1025-364*a+160*ramp(u,.73,.98),6.5,angle=-.16)
            f.put(2000,videos)
        if n==56:
            f.options.update(progress=0,over=dict(emo='sad',mouth=0,face_yaw=0))
            def hover(c):
                oval(c,1200,1019,106,106,INK,a=.71)
                q.poly(c,[(1170,966),(1170,1072),(1254,1019)],'ffffff',0)
                q.point(c,1620-210*ramp(u,0,.63)-93,881,4.1,angle=-.58)
            f.put(2290,hover)
sequence('n10',54,['and on',"it's called"],[('mn_porch:day+out31',(930,808,1.32)),('mn_phone:day+list',wide),('mn_phone:day+whisper',wide)],nextdoor)
