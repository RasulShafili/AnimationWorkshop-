"""The ask. Landward crowd, outward fall, escape by ferry."""
import gr_kit as q
from filmkit import core
import ifnlib as I
from gr_kit import Frame, K, C, T, S, P, M, rect, box, poly, oval, halo, line, pi, sin, cos, ramp
Y='gr_yard:storm'
H=Y+'+hole'
R='gr_rock:storm'
W='gr_sea+storm'
B='BEN'
CUTS=[]
def seq(lid,start,views,*words):
    beats=[]
    for i,(stage,cam) in enumerate(views,start):
        name='c10_'+str(i)
        if cam=='SWAN':beats.append(q.reprise(stage,name,cam))
        else:beats.append(q.cut(stage,name,cam,dlg=lid in ('o1','f1')))
    CUTS.append(('c10_'+lid,beats,[(w,i/len(views)) for i,w in enumerate(words,1)]))
wide=(1200,675,.81)
close=(1200,624,2.38)
seq('n1',1,[('gr_corridor:storm',(1465,685,1.29)),(Y,wide),(Y,close)],'five','you open')
seq('b1',4,[(Y,(1130,598,1.92)),('gr_home:sunrise','table')],'i was at')
seq('b2',6,[(Y,(1200,655,1.4)),(Y,(1280,600,1.92))],"i didn't")
seq('n4',8,[(Y,(998,725,1.33)),(Y,(1200,636,2.14)),(Y,wide)],'you put',"it's been")
seq('n5',11,[(Y,wide)])
seq('n6',12,[(H,(1200,618,1.34)),(H,(1200,512,1.94))],'and behind')
seq('b3',14,[(H,(1210,719,1.58)),(H,close),(H,(1310,571,1.61))],'will','and i')
seq('n7',17,[(H,wide),(H,(1480,660,1.49)),(H,(1490,611,1.54))],'then','but')
seq('n8',20,[(H,close),(W,(1200,675,1.09))],'behind')
seq('f1',22,[(W,(1200,760,1.34))])
seq('n9',23,[(W,(1200,682,1.18)),(W,wide),(W,(1080,912,2.06)),(H,(1200,729,1.22)),(R+'+landing',(1460,817,.96))],'tied','it turns','the four','then')
seq('n10',28,[(W,(1200,704,1.08)),(W,'SWAN')],"there's a swan")
seq('o1',30,[(W,(1200,685,1.91))])
seq('n11',31,[(W,(1200,754,1.05)),(R,(1200,631,.92)),(R,(1240,676,1.13))],'high','its motor')
def word(s,token):
    return next(t for t,_,w in s.shot.line['words'] if w.lower().strip('.,!?')==token)
def c10_1(s):
    with Frame(s,doors=True,removed=[0,1,2]) as f:
        for i,x in enumerate((215,645)):
            who=('TINA','BORIS','ARTHUR')[i]
            f.actor(who,932,lambda c,x=x,who=who:q.finish(c,K.draw(c,who,x,930,C.pose(who,f.t,1,'worried',state='wet'),f.t,.71),q.cast.clothes(who,f.id),f.t))
        q.unhinge(f,index=3)
def c10_2(s):
    with Frame(s) as f:
        f.crowd('listen',[211])
        f.actor(B,1330,lambda c:K.draw(c,B,1200,1330,C.pose(B,f.t,1,state='wet'),f.t,1.11,view='back'))
def phrase(f,i):
    # A shot-local balloon, sized to just the words in this reverse angle.
    s=f.s
    words=s.shot.line['words']
    lo,hi={4:(0,5),5:(5,16),6:(0,7),7:(7,16),14:(0,9),15:(9,17),16:(17,24)}[i]
    portion=words[lo:hi]
    def paint(c):
        x,y,r=s.rigs[B]['head']
        d=1 if i in (5,6,7,14,15,16) else -1
        a=sum(t<=s.t for t,_,_ in portion)
        if a:
            z=s.shot.camera[2]
            c.save();c.translate(x+d*.91*r,y+.51*r);c.scale(1/z,1/z)
            I.bubble(c,' '.join(w for _,_,w in portion),a,d*(76 if i in (4,7,16) else 318),(-492 if i in (4,7,16) else -262),(0,0),max(0,(s.t-portion[0][0])*30),43,550)
            c.restore()
    f.put(2070,paint)
def speak(s):
    with Frame(s) as f:
        i=int(s.shot.action[4:])
        a=ramp(f.p,.03,.38)*(1-ramp(f.p,.67,.96))
        gesture={}
        if i==3:gesture=dict(mouth=max(0,sin(f.t*2.1))*.52,look=(.4*sin(f.t),.25))
        if i in (6,14):gesture=dict(face_yaw=.3-.76*a,motion_yaw=.22-.52*a,reach={'l':(-.14-.24*a,-.31-.43*a)},look=(-.75*a,-.6*a))
        if i==16:gesture=dict(look=(.8,-.38))
        if i!=3:
            phrase(f,i)
            gesture['mouth']=core.speaking(s.shot,s.t)
        if i==6:
            def grille(c):
                box(c,733,306,246,168,P.ink,7,7)
                for x in range(762,973,45):box(c,x,307,14,164,P.light,5,3)
            f.put(70,grille)
        f.on(B,at=(1200,1070),d=-1 if i==4 else 1,emo='worried' if i in (3,6,14,15) else 'focused',over=gesture)
        if i in (4,6,7,16):
            other={4:'ARTHUR',6:'FINCH',7:'FINCH',16:'TINA'}[i]
            f.on(other,at=(1535,1072) if i!=4 else (867,1072),d=1 if i==4 else -1,emo='worried')
        if i in (3,6,14,15):
            for j,x in enumerate((777,1655)):
                f.put(1300,lambda c,x=x,j=j:K.draw(c,'GR00'+str(j+2),x,1310,C.pose('GR00'+str(j+2),f.t,1,state='wet'),f.t,1.38,view='back'))
c10_3=c10_4=c10_6=c10_7=c10_14=c10_15=c10_16=speak
def c10_5(s):
    with Frame(s,set_live=False) as f:
        q.sets.live(s,minutes=400,sun=.96)
        phrase(f,5)
        for who,d in ((B,1),('ROSIE',-1)):
            s.seat(who,'sofa',who.lower(),d=d,over=dict(emo='smile',mouth=core.speaking(s.shot,s.t) if d==1 else 0,reach={'l':(-.23-.12*ramp(f.p,.1,.7),-.38-.055*ramp(f.p,.1,.7))} if d<0 else {}),
                   after=(lambda c,r:T.toast(c,*r['hands']['l'],1.3)) if d<0 else None)
def c10_8(s):
    with Frame(s) as f:f.walk(B,(690,979),(1200,979),t0=0,emo='worried')
def rear(f,amount):
    def draw(c):
        p=C.pose(B,f.t,1,'worried',state='wet')
        p.update(motion_yaw=0,lean=.046*amount+.012*sin(f.t*4),root_y=.03+.006*sin(f.t*4),reach={k:(d*(.17+.04*amount),-.34-.3*amount) for d,k in ((-1,'l'),(1,'r'))})
        r=K.draw(c,B,1200,981,p,f.t,1,view='back')
        if amount>.06:
            for hand,(x,y) in r['hands'].items():
                for j in range(4):
                    a=j-1.5
                    T.finger(c,[(x+a*6,y-5),(x+a*7,y-14),(x+a*9,y-27+abs(a)*4)],6)
        return r
    f.actor(B,981,draw)
def c10_9(s):
    with Frame(s) as f:
        rear(f,ramp(s.t-word(s,'hands'),-.48,.18))
def push(f,release=None):
    t=f.t
    a=ramp(t-word(f.s,'push'),-.62,.33) if release is None else 1
    b=release or 0
    def draw(c):
        c.save()
        if release is not None:
            c.translate(1200,675);c.scale(3.25,3.25);c.translate(-1160,-700)
            q.grad(c,600,360,1200,750,'13283b','7194a0')
        c.save();c.translate(1328,1002);c.rotate(.34*b);c.translate(-1328,-1002)
        q._edge(c,1328)
        c.restore()
        for i in range(16):
            u=(a*1.25+b*.85-i*.048)
            if 0<u<1:
                x=1320-(23+i*19%113)*u;y=391+i*73%356
                y+=(1002-y)*u*u
                poly(c,[(x-8,y),(x-4,y-12),(x+9,y-7),(x+6,y+4)],'9aadb2',2)
        r=q.brace(c,B,1328,1002,1.17,t,a+.055*sin(t*5),57*a,view='side',state='wet',emo='angry')
        for x,y in r['hands'].values():
            T.finger(c,[(x-4,y+4),(x+6,y-6),(x+7,y-32)],9)
        if release is not None:
            x,y,h=r['head']
            halo(c,x+h,y,240,260,'ffecae',.57*b)
            c.save();c.arc(x,y,h,0,2*pi);c.clip()
            line(c,[(x+h-85*b,y-h),(x+1.14*h-85*b,y+h)],'fff6cf',6+58*b,.42)
            c.restore()
        c.restore()
    f.put(1002,draw)
def move(camera,shot,u):
    if shot.action=='c10_2':return dict(camera,cx=1200,cy=675,z=.802+.006*u)
    if shot.action=='c10_10':return dict(camera,cx=1140,cy=760,z=1.54+.033*u)
    if shot.action=='c10_11':
        dt=shot.start/30+u-next(t for t,_,w in core.registry().lines['c10_n4']['words'] if w=='been')
        return dict(camera,cx=1200,cy=675,z=.805+.009*dt)
    if shot.action.startswith('c10_') and shot.action not in ('c10_8','c10_1'):
        return dict(camera,cx=shot.camera[0],cy=shot.camera[1])
    return camera
def shore(f,amount):
    rear(f,amount)
    for i in range(11):
        x=261+188*i
        who=('TINA' if i==10 else 'GR%03d'%(i+1))
        f.put(1400,lambda c,x=x,who=who,i=i:K.draw(c,who,x,1490+i%3*22,C.pose(who,f.t,1,state='wet'),f.t,1,view='back'))
def c10_10(s):
    with Frame(s) as f:push(f)
def c10_11(s):
    with Frame(s) as f:
        u=(s.t-s.shot.line['t0'])/(word(s,'sea')-s.shot.line['t0']+.55)
        f.opts['fall']=min(1,max(0,u))
        if s.t<word(s,'somebody'):
            push(f,ramp(s.t,word(s,'leans')-.2,word(s,'somebody')))
        elif s.t>=word(s,'sea')+.17:
            gust=ramp(s.t-word(s,'sea'),.13,.55)
            def reaction(c):
                c.save();c.translate(1200,708);c.scale(2.07,2.07);c.translate(-1200,-692)
                for i,who in enumerate(('GR004','BORIS','TINA','GR007')):
                    x=810+260*i
                    p=C.pose(who,f.t,1 if i<2 else -1,'worried',state='wet')
                    p.update(lean=(1.5-i)*gust*.094,look=(.25*(1.5-i),-.64),lid=.6*gust,mouth=.24)
                    K.draw(c,who,x,1050,p,f.t,1)
                c.restore()
                for i in range(49):
                    x=(71*i+f.t*1450)%2500
                    y=(i*173-f.t*466)%1350
                    line(c,[(x,y),(x-55,y+17)],'c7e7ec',4,.58)
            f.put(1450,reaction)
        else:shore(f,1-ramp(u,.25,.51))
def c10_12(s):
    with Frame(s) as f:rear(f,.029*(1+sin(f.t*1.5)))
def c10_13(s):
    with Frame(s) as f:
        def hills(c):
            pts=[(420,531),(704,395),(875,430),(1200,289),(1490,419),(1640,318),(1870,522)]
            poly(c,pts,'182d40',0)
            line(c,pts,'d1ffff',6,max(.11,.9-abs(s.t-word(s,'hills'))))
            for i in range(17):
                x=630+i*67;y=478-i*19%50
                rect(c,x,y,61,528-y,'0b1c2a')
                poly(c,[(x-4,y),(x+31,y-25),(x+65,y)],'0b1c2a',0)
        f.put(60,hills)
        f.opts['flash']=max(0,.45-abs(s.t-word(s,'hills'))*2)
def silence(s):
    with Frame(s) as f:
        def ranks(c):
            for i in range(25,211):
                x,y=P.spot(i)
                P.simple(c,x,y-252,i,'listen',f.t)
            for i in range(13):
                c.save();c.translate(104+i*182,739+21*(i%3));c.scale(1.52,1.52)
                P.simple(c,0,0,i+12,'listen',f.t);c.restore()
        f.put(930,ranks)
        for i,x in enumerate((299,542,817,1050,1290,1704,1936,2160)):
            who=('ARTHUR','GR003','GR004','GR005','BORIS','TINA','GR007','GR008')[i]
            d=1 if x<1500 else -1
            a=ramp(s.t-word(s,'then')-abs(i-4)*.19,0,.48)
            f.on(who,at=(x,1080+i%3*35),d=d,emo='worried',over=dict(face_yaw=d*(.18+.64*a),look=(d*.91*a,.27*a)))
        f.actor(B,1300,lambda c:K.draw(c,B,540,1300,C.pose(B,f.t,1,state='wet'),f.t,1.39,view='back'))
c10_17=c10_18=c10_19=silence
def c10_20(s):
    with Frame(s) as f:f.on(B,at=(1200,1070),d=-1,emo='worried',over=dict(closed=f.p<.45,blink=1-ramp(f.p,.4,.49),lid=1-ramp(f.p,.4,.49),look=(-.95,.12)))
def wheel(c,x,y,r):
    for i in range(6):
        a=i*pi/3
        line(c,[(x,y),(x+r*cos(a),y+r*sin(a))],P.gold,9)
    c.arc(x,y,r,0,2*pi);c.set_source_rgb(.14,.09,.09);c.set_line_width(15);c.stroke()
    oval(c,x,y,14,14,P.light,4)
def ferry(f,x,k,deck=0,tail=0):
    def helm(c,X,Y,t,scale):
        box(c,91,-496,277,144,'203949',6,4)
        K.draw(c,'FINCH',226,-363,C.pose('FINCH',t,1,'worried',state='wet'),t,.30)
        wheel(c,239,-392,26)
        box(c,64,-366,326,57,'fff2d3',4,4)
        T.text(c,227,-337,'WARDEN',300,49)
    f.opts.update(x=x,boat='ferry',ride=dict(crew=[helm],deck=deck,scale=k,tail=tail),height=32)
def c10_21(s):
    with Frame(s) as f:
        ferry(f,269+893*ramp(f.p,.12,.87),1.12)
        f.put(1020,lambda c:P.crag(c,50,1150,735,670))
def c10_22(s):
    with Frame(s,y=1270) as f:
        _,y,_=S.afloat(1162,982,s.t,dict(height=32,wind=1,phase=0),201.6)
        y+=51
        def cab(c):
            box(c,677,y-692,1046,634,'e5dabc',18,10)
            box(c,718,y-646,966,553,'213844',13,7)
        f.put(820,cab)
        h=K.height('FINCH',s.scale(y))
        f.on('FINCH',at=(1200,y),emo='worried',
             over=dict(reach={'l':(-93/h,-176/h),'r':(93/h,-176/h)}))
        def rim(c):
            wheel(c,1200,y-176,93)
            for d in (-1,1):
                for j in range(3):
                    x=1200+93*d
                    T.finger(c,[(x-10,y-184+j*8),(x+10,y-184+j*8)],8,K.CAST['FINCH']['skin'])
            box(c,640,y-111,1120,210,'fff2d3',15,9)
            T.text(c,1200,y-23,'WARDEN',813,134)
        f.put(1170,rim)
def c10_23(s):
    with Frame(s) as f:ferry(f,1160+100*f.p,1.24,12)
def tow(s):
    with Frame(s) as f:ferry(f,1850+32*(s.t-s.shot.line['t0']),.59,10,10)
c10_24=c10_25=tow
def guards(s):
    with Frame(s,cover=False) as f:
        for i,x in enumerate((686,1010,1335,1640)):
            who='GUARD'+str(i+1)
            d=1 if i<2 else -1
            if f.id=='c10_n9' and f.key=='gr_yard':
                a=ramp(s.t-word(s,'each')-(.51 if not i else 0),-.33,.12)
                f.on(who,at=(x,1040+i%2*40),d=d,emo='worried',over=dict(look=(a*d,-.65*(1-a)),face_yaw=d*a))
            else:
                floor=1060+56*(i%2)
                def pail(c,r,who=who):
                    x,y=r['hands']['r']
                    line(c,[(x-39,y+44),(x-11,y),(x+11,y),(x+39,y+44)],P.ink,6)
                    T.prop(c,'bucket',x,y+71,1.38)
                    oval(c,x,y,10,10,K.CAST[who]['skin'],2)
                f.walk(who,(x+50,floor),(x+526,floor),t0=.36+.22*(3-i),gait='run',emo='worried',
                       over=dict(reach={'r':(.29,-.49+.021*sin(12*f.t+i))}),after=pail)
c10_26=c10_27=guards
def c10_28(s):
    with Frame(s,cover=False) as f:
        f.opts.update(x=610+685*f.p,height=31)
        q.SWAN(f,scale=.79)
        f.put(1100,lambda c:P.crag(c,623,1150,710,788))
def receiver(c,x,y,t,k):
    box(c,x-50,y-95,127,98,P.ink,9,6)
    line(c,[(x+49,y-95),(x+58,y-222)],P.light,8)
    rect(c,x-34,y-81,88,26,'bdde82')
    for i in range(3):line(c,[(x-31,y-39+i*12),(x+43,y-39+i*12)],P.light,4)
def c10_29(s):
    with Frame(s,height=25) as f:
        q.SWAN(f,(receiver,'OMAR'))
def c10_30(s):
    with Frame(s,height=25) as f:
        y=982
        x,y,a=S.afloat(1200,y,s.t,dict(height=25,wind=1,phase=0),180)
        def passenger(c,X,Y,t,k):
            p=f.pose('OMAR',1,'worried','sit')
            h=.34+.14*ramp(f.p,.08,.59)
            p.update(motion_yaw=0,face_yaw=.18,reach={'l':(-.28,-h),'r':(.28,-h)})
            r=M.draw(c,'sit','OMAR',X,Y+110*k,t,1,k,seat=(X,Y),p=p)
            for X,Y in r['hands'].values():T.prop(c,'sandwich',X,Y-22,1.25)
            hx,hy,hr=r['head']
            s.rigs['OMAR']=dict(r,head=(x+hx*cos(a)-hy*sin(a),y+hx*sin(a)+hy*cos(a),hr))
        q.SWAN(f,(receiver,passenger))
def c10_31(s):
    with Frame(s,beam=False) as f:
        f.put(1360,lambda c:rect(c,0,0,2400,1350,'061123',.68))
        if s.t>=word(s,'light')-.44:f.beam(phase=-s.t*2*pi/3+.25*sin((s.t-word(s,'light'))*4))
def c10_32(s):
    with Frame(s):pass
def c10_33(s):
    with Frame(s,weather=True) as f:
        def gear(c):
            q.grad(c,0,0,2400,1350,'1a293b','585459')
            for x in range(0,2400,222):box(c,x,0,18,1350,P.iron,4,3)
            halo(c,1390,486,910,732,'ffca66',.61)
            box(c,450,533,432,305,P.iron,35,12)
            for i in range(6):box(c,490+52*i,570,28,170,P.ink,7,4)
            for d in (-1,1):line(c,[(852+d*76,657),(856+d*61,990),(893,1094),(921,992)],P.ink,26)
            oval(c,851,656,95,95,P.light,12)
            oval(c,851,656,56,56,P.iron,7)
            x,y=1460,667
            c.save();c.translate(x,y);c.rotate(2*pi*s.t/3)
            for j in range(32):
                c.rotate(pi/16)
                box(c,319,-21,73,42,P.gold,4,6)
            for j in range(8):
                c.rotate(pi/4)
                box(c,0,-22,351,44,P.iron,7,6)
            c.restore()
            c.arc(x,y,330,0,2*pi);c.set_source_rgb(.67,.41,.19);c.set_line_width(54);c.stroke()
            oval(c,x,y,109,109,P.light,9)
            oval(c,x,y,52,52,P.ink,6)
            for i in range(2):
                # Alternate a quarter turn under load and a return outside the rim.
                phase=(s.t/.75+i)%2
                reset=max(0,phase-1)
                a=pi*(min(phase,1)-ramp(reset))/2-pi/4
                X=x+331*cos(a)+360*sin(pi*reset)**2;Y=y+331*sin(a)
                line(c,[(2650,Y+170),(X,Y)],P.ink,101)
                skin=K.CAST['WARDEN']['skin']
                line(c,[(2650,Y+170),(X,Y)],'203b32',86)
                line(c,[(X+86,Y-25),(X+70,Y+57)],'132b23',19)
                if i==0:
                    c.save();c.translate(X+81,Y+43);c.rotate(.36*sin(2*pi*s.t/.75))
                    for j in range(12):oval(c,0,j*10,5,7,'c6d1cf',2)
                    T.clicker(c,0,143,212,0,2.4)
                    c.restore()
                oval(c,X,Y,68,55,skin,6)
                for j in range(4):T.finger(c,[(X-9,Y-33+21*j),(X-50,Y-29+21*j),(X-67,Y-10+21*j)],19,skin)
        f.put(2000,gear)
        f.put(2001,S.beam(s.t,period=3))

AIR={'c10_21','c10_22','c10_23','c10_24','c10_25','c10_28','c10_29','c10_30'} # aboard moving craft

WAIVE={
    # Word-timed internal cuts from profile to wide and from wide to reverse faces.
    'POP':{'c10_11'},
    'BUBBLE_FLIP':{'c10_5'}, # Flashback, Ben is now seated opposite Rosie facing right.
    # The close wheelhouse is a new physical scale, with the deck hidden below the nameplate.
    'CUT_LEVEL':{'c10_22','c10_23'},
    # Stable, separate prisoner IDs, in matching striped pyjamas. The detector compares hoodie RGB.
    'LOOKALIKE':{'c10_25'},
    'FEET_OFF_FLOOR':{'c10_1'}, # Boris stands on the cell threshold, above the gallery floor.
    'CUT_GONE':{'c10_17', # Reverse to the crowd, revealing Boris and the neighbour behind the camera.
                'c10_8'}, # Reverse angle toward the wall leaves Finch behind on the land side.
}
