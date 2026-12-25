from functools import lru_cache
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
    CUTS.append(('c08_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))

H='sm_kitchen:dusk'
D='sm_kitchen:day'
S='sm_street:day'
E='sm_street:dusk'
seq('n1',191,H,[q.JAR_CAM])
seq('m1',192,H,[(1020,765,1.93)])
seq('n2',193,H,[(1130,772,3.19)])
seq('n3',194,[H,H,D],[(1200,675,.8),(824,755,2.4),(1000,782,1.97)],'you try','but')
seq('m2',197,[D,H],[(1200,675,.8),(1150,737,3.85)],'just')
seq('n4',199,H,[(1200,675,.8),(1200,675,.8),(990,733,1.78),(948,714,1.42)],'you try hot','you tell','it takes')
seq('n5',203,H,[(1200,795,1.5),(1275,785,1.69)],'with')
seq('n6',205,S,[(1160,823,.98),(1210,935,1.01),(1200,675,.8)],'but',"they've")
seq('n7',208,H,[(530,649,1.69),(1195,763,1.44)],'and everybody')
seq('n8',210,H,[(887,680,1.87),(1200,675,.8)],'of the cupboard')
seq('m3',212,H,[(1007,793,1.96),(1152,731,3.96)],'i must')
seq('n9',214,E,[(867,831,1.42),(663,704,3.18)],'or')
NEW_TIME={'c08_n3_03','c08_m2_02','c08_n5_01','c08_n7_02','c08_n8_01','c08_m3_01'}
rest=q.jar_shot('c08_n1')
def lid(c,x,y,k=1,rot=0):
    with local(c,x,y,k,rot):
        box(c,-42,-8,84,18,'d88a21',3,1.6)
        for i in range(14):P.rect(c,-41+i*5.9,-5,2,12,'ffdc77')
        oval(c,0,-8,41,6,'ffcf4f',ink,1)

def opened(c,x,y,k=1,empty=False):
    c.save()
    c.rectangle(x-50*k,y-130*k,100*k,135*k);c.clip()
    q.jar(c,x,y,k,1)
    c.restore()
    if empty:
        with local(c,x,y,k):
            box(c,-41,-96,82,91,'f4e2ca',13,1)
            oval(c,0,-113,31,5,'efd5ba')
            oval(c,0,-10,33,4,'bb1647')
            text(c,0,-56,'JAM',18,'ac1739')

def insert(c,j,t,u):
    box(c,-100,983,2600,500,'ecae72',12)
    x,y,k=1120,1065,4.4
    if j==200:
        box(c,251,945,1880,310,'96b4bf',59,9)
        oval(c,1173,1029,774,106,'416473',ink,6)
        for col,w in [(ink,128),('afc8d1',111),('edfaff',26)]:
            line(c,[(515,955),(515,368),(1120,368),(1120,429)],col,w)
        oval(c,1120,1082,520,54,'7fdcf0',None,a=.75)         # the jar stands in hot water on the floor of the sink
        q.jar(c,x,1090,k)
        line(c,[(1120,435),(1120,573)],'b5f4ff',66)
        for d in (-1,1):
            for i in range(7):
                z=(i/7+t*2)%1
                line(c,[(1120+d*278*z,585+443*z**3),(1120+d*278*(z+.07),585+443*(z+.07)**3)],'91edfd',23,.86)
        for i in range(3):
            line(c,[(1350+i*88+22*sin(t*7+n*.33),720-12*n) for n in range(30)],'ffffff',23,.53)
        return
    a=ramp(u,.12,.4)*(1-ramp(u,.46,.76))
    if j in (197,211):
        a=ramp(u,.19,.48)
        x+=88*ramp(u,.59,.96)*(1 if j==211 else -1)
    q.jar(c,x,y,k,.23*a if j in (197,211) else 0)
    if j==199:
        with local(c,x,570,1,-.09*a):
            box(c,-273,-116,573,203,'fcf3cd',62,6)
            box(c,204,-67,248,707,'fff2c0',32,6)
            for i in range(3):box(c,208,489+i*38,238,22,'dd6353',3,1)
    q.grip(c,x+31*a,530,k,M if j==197 else B,-.22*a)
    if j==194:
        for i in range(4):
            with local(c,x+31*a,530,1,-.22*a):line(c,[(360+77*i,-82),(396+77*i,34)],'1858a4',12)

def seated(f,w,pos,d,feeling=None,after=None,**over):
    pose={'arms_front':True}
    pose.update(over)
    f.seat(w,pos,'table',d,feeling=feeling,after=after,over=pose)

def draw(s,j,t,u):
    if j==191:return rest(s)
    if j>=203:return later(s,j,t,u)
    with Frame(s) as f:
        if j in (194,197,199,200):
            f.put(2110,lambda c:insert(c,j,t,u))
            return
        if j in (192,193,198):
            if j==192:seated(f,B,'left',1,'understanding',lean=.024*sin(t*2))
            a=sin(u*pi)*.055+.004*sin(t*41) if j==193 else 0
            seated(f,M,'middle',-1,'sweet_helpless' if j==192 else 'exhausted' if j==193 else 'delighted',
                   mouth=f.voice(M),reach={'l':(-.292,-.375-a)},look=(-.8,.42 if j==193 else .03))
            def table(c):
                q.jar(c,975,948,.94)
                if j!=198:q.wrap(c,s.rigs[M],'l',M)
            f.put(1300,table)
            return
        if j==196:
            seated(f,'LBEN','left',1,'delighted',reach={'l':(-.34,-.79),'r':(.3,-.51)})
            seated(f,M,'middle',-1,'delighted')
            f.put(1290,lambda c:(opened(c,956,948,.78),lid(c,1052,938)))
            return
        def both(p,jx,top,turn=0.):
            """right hand on the lid, left hand round the glass"""
            return q.A.touch(dict(p,arms_front=True),B,840,1081,s.scale(1090),r=(jx+3+7*turn,top-15),l=(jx-44,top+60))
        def grips(c,jx,turn=0.,hands='rl'):
            r=s.rigs[B]
            if 'l' in hands:q.wrap(c,r,'l',B,d=1,k=.92)
            if 'r' in hands:
                X,Y=r['hands']['r']
                with local(c,X,Y,1,1.52+.10*turn):q.wrap(c,dict(hands=dict(r=(0,0)),h=r['h']),'r',B,d=1,k=.95)
        if j==195:
            turn=sin(t*13)
            f.seat(B,'left','table',1,feeling='jaw_drop',over=lambda p:dict(both(p,930,838,turn),lean=.03*turn))
            f.put(1290,lambda c:(q.jar(c,930,948,.92),grips(c,930,turn)))
            return
        if j==201:                                       # he leans over the jar and shouts at it
            seated(f,B,'left',1,None,emo='angry',mouth=.5+.32*sin(23*t),lean=.05+.012*sin(23*t))
            f.put(1290,lambda c:q.jar(c,1010+2*sin(41*t),948,.95))
            return
        click=f.said('click')
        a=ramp(t,click,click+.58)
        def triumph(c,r):
            if t>=click:
                x,y,h=r['head']
                lid(c,929+(x-929)*a+74*sin(pi*a),832+(y-h-841)*a-164*sin(pi*a),1.04,4*pi*a)
        turn=sin(t*11)
        def work(p):
            if t<click:return dict(both(p,929,828,turn),lean=.018*turn)
            z=both(p,929,828,0)                              # one fist goes up, the other hand stays on the jar
            x0,y0=z['reach']['r'];z['reach']=dict(z['reach'],r=(x0+(.36-x0)*a,y0+(-.86-y0)*a))
            return z
        f.seat(B,'left','table',1,feeling='delighted' if t>click else 'understanding',after=triumph,over=work)
        def glass(c):
            if t<click:q.jar(c,929,948,1.02);grips(c,929,turn)
            else:opened(c,929,948,1.02);grips(c,929,0,'l')
        f.put(1290,glass)
        def clock(c):                                    # the kitchen timer on the table
            X,Y=1300,882
            for d in (-1,1):
                line(c,[(X+d*34,Y+42),(X+d*46,Y+64)],ink,9)
                oval(c,X+d*32,Y-52,20,14,'d9483f',ink)
            box(c,X-5,Y-70,10,16,ink,3)
            oval(c,X,Y,60,60,'d9483f',ink,4);oval(c,X,Y,48,48,'fff3d3',ink,2.5)
            for i in range(12):
                z=i*pi/6;oval(c,X+39*sin(z),Y-39*cos(z),2.6,2.6,ink)
            z=1.152*ramp(t,f.said('eleven')-.3,click-.5)
            line(c,[(X-20,Y+13),(X,Y)],ink,6);line(c,[(X,Y),(X+34*sin(z),Y-34*cos(z))],ink,4);oval(c,X,Y,4,4,'d9483f')
        f.put(1285,clock)

def overlay(c,shot,u,t,camera):
    if not shot.action.startswith('sc_'):return
    j=int(shot.action[3:])
    if not 191<=j<=215:return
    ws=shot.line['words']
    if j in (194,199,200,201,202):
        hit=(194,199,200,201,202).index(j)
        word=('turn','towel','hot','old','click')[hit]
        age=t-next(a for a,b,w in ws if w.strip('.,!?').lower()==word)
        phase=(age+(.6 if hit==4 else .14 if hit in (1,2,3) else 0))/(1.7,1.16,1.15,1.42,1.8)[hit]
        if 0<=phase<=1:
            with local(c,0,0,.8):G.M12(c,1200,171,phase,hit=hit)
        if j==201 and age>=-.28:
            q.I.bubble(c,"I'm seventeen!",2,1230,375,(893,628),u*30,60)
    if j in (198,212,213):
        start={197:0,198:6,212:0,213:4}[j]
        phrase={197:'I always loosened it for you.',198:'Just a little.',212:'Oh! Look at that.',213:'I must be getting stronger.'}[j]
        n=sum(a<=t for a,b,w in ws)-start
        if n>0:q.I.bubble(c,phrase,n,453 if j!=212 else 944,320 if j!=212 else 136,
                          (640,612) if j!=212 else (1070,418),u*30,49)

def spoon(c,x,y,d,a):
    end=x+68*d,y-21-42*a
    line(c,[(x-18*d,y+9),end],ink,11)
    line(c,[(x-18*d,y+9),end],'c7d9de',7)
    oval(c,*end,22,11,'d6e7ea',ink,3)
    oval(c,end[0],end[1]-6,14,6,'bd1640')
    for i in range(3):                               # fingers over the handle
        with local(c,x-3*d+6*d*(i-1),y-3,1,-.5*d):box(c,-4,-10,8,19,'ffdbb7',4,1.4)

HOME=('Math homework.','','')
def supper(f,j,t,u):
    if j==209:
        f.options['tickets']=False
        f.put(935,lambda c:q.machine(c,322,641,.94))
        seated(f,B,'left',1,'sweet_helpless',lean=.022*sin(t*3))
        seated(f,M,'middle',1,'delighted',look=(.93,.02))
        seated(f,R,'right',-1,None,mouth=.3+.28*sin(t*13),lean=-.02*sin(4*t),
               after=lambda c,r:q.held_slip(c,r,'l',R,104,7,1.,-.08,handwriting=HOME),reach={'l':(-.20,-.47)})
        return
    for i,(w,pos,d) in enumerate([(B,'left',1),(M,'middle',-1),(R,'right',-1)]):
        a=.5+.5*sin(6*t+i*2.2)
        hand='r' if d>0 else 'l'
        def eat(c,r,d=d,a=a,hand=hand):
            x,y=r['hands'][hand]
            spoon(c,x,y,-d,a)
        seated(f,w,pos,d,'delighted',eat,reach={hand:(d*(.26-.085*a),-.38-.13*a),
            'l' if d>0 else 'r':(-d*.105,-.34)},mouth=.14+.36*a)
    f.put(1250,lambda c:(opened(c,1010,951,.9,j==204),lid(c,1430,942,.93),oval(c,1430,934,18,5,'b6184d')))

def soup(c,t,u):
    a=ramp(u,.07,.47)
    box(c,0,1040,2400,440,'d2976b')
    q.pot(c,1170,1140,5.9,t)
    for i in range(6):
        line(c,[(913+i*97+35*sin(n*.34+i+t*5),534-11*n*a) for n in range(28)],'fffee5',28,.6*a)
    with local(c,1170+129*a,517-277*a,1,.22*a):
        oval(c,0,0,458,113,'798b9e',ink,8)
        oval(c,0,-26,438,106,'dce5ef',ink,7)
        box(c,-70,-181,140,124,ink,24)
        q.grip(c,0,-146,2.3,B)

def later(s,j,t,u):
    with Frame(s) as f:
        if j in (203,204,209):
            f.options['tickets']=j==209
            return supper(f,j,t,u)
        if j in (205,206,207):
            f.options.update(neighbor=False)
            def queue(c):
                c.save()
                c.set_source_surface(neighbours(),0,0);c.paint()
                c.restore()
                for i in range(6):
                    x,y,h=queue_mark(i)
                    for off in (-1,1):
                        line(c,[(x+off*22+7*sin(n*.72+3*t+i),y-.56*h-n*4) for n in range(12)],'fff6df',4,.52)
            f.put(1050,queue)
            if j==207:f.put(1780,lambda c:soup(c,t,u))
            else:
                f.on(B,at='door',feeling='jaw_drop' if j==205 else 'understanding',amount=u,over={'lean':.02*sin(t*4)})
                if j==205:
                    def door(c):
                        a=1-ramp(u,0,.42)
                        if a>.001:
                            with local(c,1000*(a-1),0):
                                box(c,-20,-20,1020,1400,P.teal,6,6)
                                for y0,h0 in ((130,470),(690,560)):
                                    box(c,110,y0,760,h0,'1b6f6b',14,5);box(c,142,y0+32,696,h0-64,P.teal,10,3)
                                oval(c,936,700,34,34,'ffb637',ink,4)
                    f.put(1520,door)
            return
        if j==208:
            f.put(935,lambda c:q.machine(c,322,641,.94))
            a=ramp(t,f.said('takes')-.54,f.said('ticket')+.15)
            def paper(c,r):
                q.held_slip(c,r,'l',R,120,7,1.,-.08+.10*sin(3*t)*a,handwriting=HOME)
            f.on(R,at=(520,980),d=-1,feeling='delighted',after=paper,over={'reach':{'l':(-.31,-.84+.31*a+.018*sin(4*t)),'r':(.12,-.37)}})
            return
        if j==210:
            a=ramp(t,f.said('take')-.25,f.said('jar')+.44)
            def pantry(c):                                   # the lower cupboard stands open
                box(c,723,640,190,250,'5a3038',4,5)
                P.rect(c,732,800,172,9,'c98b55')
                for i in range(2):
                    with local(c,762+i*52,800,.62):box(c,-30,-92,60,92,('7aa05a','d9a441')[i],10,3);box(c,-31,-104,62,16,'b98a4a',4,3)
                for i in range(3):q.jar(c,764+i*52,886,.52)
                P.poly(c,[(723,640),(723,890),(664,908),(664,626)],'439783',5)
                P.poly(c,[(713,662),(713,868),(675,880),(675,650)],'50a598',3)
                oval(c,676,770,8,10,'ffcf68',ink)
            f.put(920,pantry)
            def pull(c,r):
                x,y=r['hands']['l']
                q.jar(c,x-37,y+44,.79)
                q.wrap(c,r,'l',B,k=1.0)
            f.on(B,at=(965,972),d=-1,feeling='proud_smug',after=pull,
                 over={'arms_front':True,'reach':{'l':(-.32+.10*a,-.52-.05*a),'r':(.127,-.38)},'lean':.02*sin(t*2),'look':(.8-1.6*ramp(u,.22,.49),.39)})
            return
        if j==211:
            f.put(2030,lambda c:insert(c,j,t,u))
            return
        if j in (212,213):
            a=ramp(u,.06,.57) if j==212 else 1
            if j==212:seated(f,B,'left',1,'delighted')
            def jar(c,r):q.held(c,r,'l',lambda c:lid(c,-38,-16,.9,.32*a),M,d=-1)
            f.put(1290,lambda c:opened(c,1000,948,.89))
            seated(f,M,'middle',-1,'jaw_drop' if j==212 else 'sweet_helpless',jar,
                   reach={'l':(-.23,-.51-.068*a)},mouth=f.voice(M),look=(-.91,.67-.6*a),blink=.38*ramp(u,.5,.95) if j==213 else 0)
            return
        def window(c):
            c.save()
            c.rectangle(683,567,177,153);c.clip()
            P.rect(c,683,567,177,153,'ab6a50')
            p=q.M.pose('wave',t,1,M)
            p.update(emo='smile',look=(-.56,.76))
            if j==215 and .61<u<.85:
                _,ex,ey,rx,ry,_=q.I.eye_geom(p)[1][0]
                def wink(c):
                    oval(c,ex,ey,rx*1.42,ry*1.33,q.K.spec(M)['skin'])
                    line(c,[(ex-rx,ey+.04),(ex,ey-.05),(ex+rx,ey+.06)],ink,.067)
                p['head_overlay']=wink
            q.K.draw(c,M,752,846,p,t,scale=.595)
            c.restore()
            box(c,669,719,203,14,'fff2bd')
        f.put(850,window)
        if j==214:
            f.on(B,at=(589,1130),feeling='proud_smug',over={'reach':{'r':(.21,-.723),'l':(-.132,-.38)},'lean':.025*sin(t*3)})
        else:
            # Pinch the air immediately below the lips and draw across them.
            a=ramp(u,.16,.37)
            zip_u=ramp(u,.38,.64)
            drop=ramp(u,.68,.93)
            def pinch(c,r):
                x,y=r['hands']['l']
                if a>0:
                    line(c,[(x-5,y-4),(x-6,y-26*a)],'a76343',14)
                    line(c,[(x-5,y-4),(x-6,y-26*a)],'ffdbb7',11)
                    oval(c,x+5,y-11*a,7,10,'ffdbb7','a76343',1.4)
            f.on(B,at=(589,1130),feeling='sweet_helpless',after=pinch,
                 over={'reach':{'l':(-.1+.125*a+.078*zip_u-.23*drop,-.54-.17*a+.31*drop),
                                'r':(.21-.08*a,-.723+.36*a)},'mouth':.22*(1-a),'arms_front':True,'look':(.8,-.13)})
        def magic(c,r):
            x,y=r['hands']['l']
            X,Y=r['hands']['r']
            G.E8(c,(x+X)/2,(y+Y)/2+64,.5,abs(X-x)/401)
            for a,b in ((x,y),(X,Y)):oval(c,a,b,17,15,'bf835f',ink,2)
        f.on('OMAR',at=(1102,1130),d=-1,after=magic,feeling='delighted',
             over={'reach':{'l':(-.155,-.44),'r':(.155,-.44)},'lean':-.024*sin(3*t)})


# Keep the automatic push but reduce sideways travel past the window and table.
def move(camera,shot,u):
    if shot.action in {f'sc_{i}' for i in range(191,216)}:
        return dict(camera,cx=camera['cx']-46*shot.drift*u/shot.camera[2])
    return camera

def queue_mark(i):
    y=1120-i%2*94-i*5
    who=__import__('cast').QUEUE[i] if i<6 else q.K.extra(353+i,'adult')
    return 850+i*138,y,q.K.height(who)*(y-515)/1.85/q.K.PPM

@lru_cache(maxsize=1)
def neighbours():
    surface=q.cairo.ImageSurface(q.cairo.FORMAT_ARGB32,2400,1350)
    c=q.cairo.Context(surface)
    for i in reversed(range(12)):
        P.citizen(c,32+i,*queue_mark(i),soup=True)
    return surface

# Static queue painted once into its own transparent surface. Rigs register
# only on creation. Parked neighbours stand on the drive outside walk lanes.
queue_shots={'sc_205','sc_206','sc_207'}
WAIVE={'POP':queue_shots,'FEET_OFF_FLOOR':queue_shots|{'sc_214','sc_215'}}
# 214/215 Mom is inside behind the kitchen window, cropped to the sill.
# Her indoor floor is not the drive. M12's towel copy is within the black HUD
# throughout; TEXT_OUT associates it with a background panel during the pop.
WAIVE['TEXT_OUT']={'sc_199'}
