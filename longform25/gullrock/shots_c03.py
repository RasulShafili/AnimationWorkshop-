"""Night deliveries. Numbers follow the storyboard from the gallery to the queue."""
from math import sin,cos,pi
import gr_kit as q, gr_town as town
from gr_kit import Frame,T,M,K,A,oval,line,rect,box,poly,halo,ramp
def banana(c):
    # the inflatable banana boat, bow up, behind Omar
    pts=[(70,-150),(135,-168),(186,-214),(214,-290),(226,-318),(246,-312),(243,-282),(236,-205),(196,-138),(120,-104),(70,-104)]
    poly(c,pts,'ffcd25',5)
    line(c,[(92,-126),(150,-140),(200,-186),(228,-262)],'e0a417',5)
    poly(c,[(214,-290),(226,-318),(246,-312),(243,-284)],'6b4a2b',4)
B,O,H,N='BEN','OMAR','ARTHUR','TINA'
G,F,S,D,L,C='gr_home+garden','gr_home+front','gr_sea+moon','gr_corridor:night','gr_hall+breakfast','gr_night+tina'
# The two cropped portraits have no feet on the ground plane. Rosie is
# upstairs inside the window. The officer sits inside the raised car.
WAIVE={'FEET_OFF_FLOOR':{'c03_n3_05','c03_n8_02'}}
CUTS=[]
AIR={'c03_2','c03_15'}
def row(lid,cues,*shots):
    beats=[]
    for key,cam in shots:
        i=sum(len(b) for _,b,_ in CUTS)+len(beats)+1
        name='c03_'+str(i)
        globals()[name]=lambda s,i=i:act(s,i)
        beats.append(q.cut(key,name,cam,push=True,dlg=lid in ('o1','t1')))
    CUTS.append(('c03_'+lid,beats,[(w,(j+1)/len(shots)) for j,w in enumerate(cues)]))
row('n1',['down','there\'s'],(D+'+gallery',(1200,640,.87)),('gr_rock:night+cliff',(850,690,1.32)),(S,(1410,635,1.79)))
row('n2',['your','you asked','nobody'],(S,(1325,874,4)),(S,q.VIEWS['SWAN']),('gr_rock:night+landing',(1200,675,.83)),(S,(1240,645,1.86)))
row('o1',[],(S,(1360,522,1.81)))
row('n3',['but','so','mom\'s','your sister','she thinks'],(G,(1100,668,.92)),(G,(542,680,8.2)),(G,(574,792,1.77)),(G,(1006,608,2.69)),(G,(1500,608,1.97)),(G,(1529,595,2.61)))
row('n5',['the car','so you carry','then'],(F,(1260,239,2.84)),('gr_home:day+front',(1380,842,1.67)),('gr_night+garage',(1200,683,.84)),(F,(1200,665,.85)))
row('n6',['the first','he just','for about'],('gr_night+bakery',(1250,780,1.36)),(S,(1180,679,1.52)),('gr_cell:night',(1540,717,1.79)),('gr_cell:night',(1774,653,3.53)))
row('n7',['smell','on monday'],(D,(1010,612,1.67)),(D,(1220,526,2.39)),(L,(868,752,2.48)))
row('t1',[],(L,(1515,676,1.86)))
row('n8',['she once','the cat\'s','she keeps'],(L,(1200,753,1.54)),(C,(1200,674,.83)),(C,'cat'),(L,(1567,1025,4)))
row('n9',['if the','and arthur','so you say'],(L,(1180,709,1.48)),(D,(1200,687,.808)),('gr_hall','board'),(L,(925,723,2.28)))
row('n11',['kevin','she looks','porridge','and behind'],(L,(1190,745,1.48)),(C,'cat'),(L,(1530,675,2.59)),(L,(1420,845,4)),(L,(1200,702,.86)))

def held(kind,d=1,z=1):
    def paint(c,r):
        x,y=r['hands'][M.lead(d)[0]]
        T.prop(c,kind,x+d*16*z,y-12*z,z)
        skin='d79a70' if d<0 and kind=='photo' else 'f5cbaa' if d<0 else T.BEN
        oval(c,x,y,12*z,11*z,skin,2)
        for j in range(3):
            T.finger(c,[(x-d*5,y+j*5-5),(x+d*9,y+j*5-6)],5,skin)
        T.finger(c,[(x-d*8,y+2),(x-d*7,y-8),(x+d*1,y-12)],7,skin)
    return paint

def auto(c,x,y,d=1,police=False):
    c.save();c.translate(x,y);c.translate(-1380,-1110)
    with town.cam.on():
        town.P.car_side(c,*town.cam.world(1380,1110),col='eee9db' if police else 'dea54c',d=d)
    c.restore()
    if police or y==1110:
        who='GUARD2' if police else 'MOM'
        c.save()
        c.rectangle(x-91,y-443,175,131);c.clip()
        K.draw(c,who,x,y-383+K.height(who,.83)*.84,q.C.pose(who,0,1,'worried'),0,.83)
        c.restore()
    if police:
        box(c,x-50,y-488,100,34,'d44145')
        T.text(c,x,y-136,'POLICE',230,48)

def voyage(f,i):
    p=f.p
    def rider(w):
        def draw(c,x,y,t,k):
            pose=q.C.wardrobe(w,None,"dry")
            pose.update(f.s._face(w,{} )({}))
            pose.update(emo='worried' if i==7 else 'smile')
            if i==7:x+=-32 if w==B else 24
            if w==O and i==8 and f.s.t>=next((a for a,b,z in f.s.shot.line['words'] if z.lower().startswith('banana')),f.s.shot.line['t1']-.64):
                banana(c)
            if w==B:
                if i==5:y-=89*(1-ramp(p,.09,.48))
                pose.update(look=(.91,0),face_yaw=.23,lean=.035*ramp(p) if i==7 else 0)
                if i==20:pose.update(reach={'r':(.18,-.48),'l':(-.1,-.35)})
            if i==8 and w==O:pose.update(motion_yaw=.09,face_yaw=.08,look=(-.82,0))
            if i==5 and w==O:pose.update(motion_yaw=-.21,reach={'l':(-.23,-.42),'r':(.14,-.29)})
            r=M.draw(c,'sit',w,x,y+110*k,t,-1 if w==O and i in (5,7,8) else 1,k,seat=(x,y),over=pose)
            if i==20 and w==B:held('bread')(c,r)
            hx,hy,h=r['head']
            X,Y,a=q.S.afloat(1200,982,t,dict(height=16,phase=0,wind=1),180)
            f.s.rigs[w]=dict(r,d=-1 if w==O and i in (5,7) else 1,head=(X+hx*cos(a)-hy*sin(a),Y+hy*cos(a)+hx*sin(a),h))
        return draw
    q.SWAN(f,(None if i<5 else rider(B),rider(O)),rate=5)
    if i==4:
        def pedals(c):
            t=f.s.t
            x,y,a=q.S.afloat(1200,982,t,dict(height=16,phase=0,wind=1),180)
            T.place(c,x,y,1,a)
            for k in (-1,1):
                X,Y=127+k*51*cos(5*t),-95+k*51*sin(5*t)
                line(c,[(68+25*k,-208),(X-11,Y-28)],'23324a',29)
                box(c,X-24,Y-32,53,24,'e4ece9',10)
            c.restore()
        f.put(811,pedals)
    if i==3:
        f.put(1420,lambda c:q.P.crag(c,465-339*ramp(p),1165,594,731))
        def shade(c):
            rect(c,0,0,2400,1350,'061329',.89*(1-ramp(p,.18,.67)))
        f.put(1350,shade)

def qMouth(f):
    from filmkit import core
    return core.speaking(f.s.shot,f.s.t)

def breakfast(f,i):
    p=f.p
    if i==39:
        for j in range(9):
            f.on(q.C.LINE[j+4],at=(385+j*201,960+48*(j%3)),emo=('smile','worried','focused')[j%3])
    f.seat(B,'bench_l',emo='worried' if i<34 else 'smile',over=dict(lean=.045*sin(f.t*2) if i in (25,35) else 0,reach={'r':(.26,-.51+.104*cos(3*p) if i==35 else -.51+.024*sin(5*p) if i in (31,34) else -.39),'l':(-.12,-.32)},look=(.8,.1),mouth=0),after=held('photo') if i==35 else None)
    if i!=25:
        f.seat(N,'bench_r',emo='smile' if i>=37 else 'focused',over=dict(reach={'l':(-.23,-.53),'r':(.16,-.31)},mouth=qMouth(f) if i==26 else 0,look=(-.78,.4 if i>=37 else 0),_held='photo'),after=held('photo',-1) if i in (26,27,31,34,37,38,39) else None)
    def bowls(c):
        for x in (940,1430):
            y=876
            oval(c,x,y,78,36,'ffc550',5)
            oval(c,x,y-18,77,19,'fff2be',4)
            if i==38 and x>1200:
                for d in (-1,1):
                    u=ramp(p,.56,.84)
                    line(c,[(x,y-19),(x+d*23*u,y-12),(x+d*48*u,y-21)],'bb8852',3,u)
            a=.03 if i==38 else .69
            if i in (31,34) and x==940:
                hx,hy=f.s.rigs[B]['hands']['r']
                tip=(x+22*sin(5*p),y-19)
                for col,width in [('435064',13),('d9dddd',7)]:
                    line(c,[tip,(hx,hy),(hx-6,hy-12)],col,width)
                oval(c,hx,hy,17,17,T.BEN,2)
                for j in (-1,0,1):
                    T.finger(c,[(hx+9,hy+8*j),(hx-6,hy+8*j)],7)
                T.finger(c,[(hx-11,hy+8),(hx-14,hy-7),(hx-4,hy-12)],10)
                continue
            line(c,[(x,y-20),(x+104*sin(a),y-20-104*cos(a))],'435064',13)
            line(c,[(x,y-20),(x+104*sin(a),y-20-104*cos(a))],'d9dddd',7)
        if i==25:oval(c,1510-640*ramp(p),900,420,290,'201731',0,.51)
        if i==30:
            y=986+61*ramp(p)
            T.prop(c,'photo',1485,y,1.38)
            line(c,[(1300,920),(1435,y-41)],'ae7158',34)
            T.finger(c,[(1435,y-41),(1466,y-28),(1473,y-20)],22,'b67859')
            box(c,1449,1038,91,43,'67524f',9)
            for x in range(1460,1535,12):line(c,[(x,1042),(x,1075)],'a79179',4)
    f.put(1190,bowls)

def act(s,i):
    with Frame(s) as f:
        p,t=f.p,f.t
        if i==1:
            f.put(1300,lambda c:q.P.clock(c,1198,331,146,10,0))
            for j in range(6):
                f.put(1400,lambda c,j=j:rect(c,j*400,0,400,1350,'04102b',.68*ramp(p,.2+j*.1,.32+j*.1)))
        elif i==2:
            y=666+524*p
            def steps(c):
                for j in range(12):
                    box(c,651,379+j*K.height(B,.87)*M.LADDER_STEP,92,18,'7e898e')
            f.put(1100,steps)
            f.actor(B,1200,lambda c:K.draw(c,B,802,y,dict(M.climb(-524*p/(K.height(B,.87)*M.LADDER_STEP),-1,B,rate=1),**q.C.wardrobe(B,None,'dry')),t,.87))
            f.put(1250,lambda c:q.P.crag(c,398,1340,871,590))
        elif i in (3,4,5,7,8,20):voyage(f,i)
        elif i==6:
            def moored(c):
                rect(c,0,889,2400,461,'194358')
                for j in range(24):
                    x=j*239%2240+15*sin(t+j);y=910+j*49%423
                    line(c,[(x,y),(x+83,y)],'83ccc5',4,.35)
                q.S.boat(c,s.t,'swan',1050,959,dict(height=16,phase=0,wind=1),crew=(B,O))
            f.put(1180,moored)
        elif 9<=i<=14:
            f.opts.update(step=1,gutter=1)
            if i==9:f.walk(B,(1220,1110),(609,1110),emo='smile')
            if i==10:
                def hesitate(c):
                    u=ramp(p,.02,.36)
                    curl=ramp(p,.48,.84)
                    x=612-45*u+17*curl
                    y=696-35*u+14*curl
                    # Knob centre is (502,658) on the garden plate.
                    oval(c,502,658,15,15,'b78845',2)
                    oval(c,498,653,5,4,'ffedac',0)
                    T.place(c,x,y,.79,-.16)
                    for col,w in [("222034",44),("2879dc",41)]:
                        line(c,[(70,75),(177,196)],col,w)
                    T.palm(c)
                    for j in reversed(range(4)):
                        b=-9+9*j
                        T.finger(c,[(3,b),(-24+6*curl,b-4),(-45+4*j+36*curl,b+8*curl)],10-j*.6)
                    T.finger(c,[(22,2),(5,-19),(-12,-24+13*curl)],13)
                    c.restore()
                f.put(1250,hesitate)
            if i==11:
                f.on(B,at=(609,1110),d=-1,emo='worried',
                     over=dict(look=(-.68,-.31),reach={'l':(-.16,-.74+.4*ramp(p)),'r':(.14,-.32)}))
            if i==12:f.seat('MOM','mom',emo='neutral',over=dict(lean=.42,blink=1))
            if i==13:
                f.put(990,lambda c:box(c,1452,730,340,28,'bd8a58'))
                def pane(c):
                    c.save();c.rectangle(1460,400,328,332);c.clip()
                    K.draw(c,'ROSIE',1532,876,q.C.pose('ROSIE',t,1,'worried'),t,.89)
                    c.restore()
                f.put(984,pane)
            if i==14:f.on(B,at=(1400,984),emo='focused' if p<.59 else 'smile',over=dict(look=(.82,-.2)))
        elif i==15:
            u=ramp(p,.54,.77)
            f.opts.update(gutter=1-u,car=False)
            f.actor(B,1000,lambda c:K.draw(c,B,1180,653-91*u,dict(f.pose(B,1,'smile'),reach={'r':(.25,-.66),'l':(-.15,-.31)}),t,1))
            def push(c):
                x,y=f.s.rigs[B]['hands']['r']
                oval(c,x,y,16,14,T.BEN,2)
                for j in (-1,0,1):
                    T.finger(c,[(x+9*j,y),(x+10*j+2,y-13),(x+10*j+3,y-18)],8)
                T.finger(c,[(x-10,y+4),(x-17,y-4),(x-15,y-12)],10)
            f.put(1002,push)
        elif i==16:
            f.opts.update(car=False)
            f.put(1110,lambda c:auto(c,1380+2*sin(t*14),1110))

        elif i in (17,18,28):
            w=N if i==28 else B
            d=-1 if i==18 else 1
            f.opts.update(car=False,shutter=ramp(p),cat=False)
            def lift(c,r):
                x,y=r['hands']['r']
                X,Y=r['hands']['l']
                auto(c,(x+X)/2,(y+Y)/2+73,d,i==28)
            kw=dict(emo='focused' if i==28 else 'smile',over=dict(reach={'l':(-.18,-.93),'r':(.18,-.93)},arms_back=True,motion_yaw=.01),after=lift)
            if i==28:f.on(w,at=(1200,1270),**kw)
            else:f.walk(w,(1200-d*346,1260),(1200+d*346,1260),**kw)
        elif i==19:
            f.carry('BAKER','bread',(1370,1090),-1,'smile')
            f.on(B,at=(1090,1090),emo='smile',over=dict(reach={'r':(.27,-.52),'l':(-.13,-.32)}))
        elif i in (21,22):
            f.seat(H,'arthur',emo='smile',over=dict(reach={'l':(-.10,-.54),'r':(.04,-.51)},blink=int(p>.31),mouth=0),after=held('bread',-1))
            if i==21:f.on(B,at=(1320,1100),emo='smile')
        elif i in (23,24):
            if i==23:f.walk(N,(660,1090),(1220,1090),emo='focused')
            else:f.on(N,at=(1220,1090),emo='smile',over=dict(look=(-.69,-.3),lean=-.09*p))
            def scent(c):
                for j in range(3):
                    line(c,[(920+5*k,745-1.1*k+j*12+7*sin(t*3+k*.18+j)) for k in range(63)],'fff4cf',5,.24)
            f.put(1130,scent)
        elif i in (29,36):f.opts.update(sleep=i==36)
        elif i==32:
            # Stagger starts so the back row is still in full stride on the cut.
            for j in range(7):
                w=q.C.LINE[5+j]
                y=1006+j%3*111
                start=260+j*147
                goal=1110+j*115
                k=f.s.scale(y)
                dt=(goal-start)/(K.height(w,k)*M.run(1,1,w)['travel'])
                f.walk(w,(start,y),(goal+50,y),t0=max(0,s.shot.duration-dt-.12),gait='run',emo='smile',
                       over=lambda pose,j=j:dict(reach={'l':(-.14+.036*sin(10*t+j),-.40),'r':(.21-.029*sin(10*t+j),-.56)}))
        elif i==33:
            q.BOARD(f,9)
            f.put(1150,lambda c:T.wipe_hand(c,1880-176*ramp(p),150,2.6))
        else:breakfast(f,i)
