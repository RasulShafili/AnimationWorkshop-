"""Day 23. The room falls quiet."""
from bg_kit import *
from filmkit import core
G=globals()
ROOM='bg_cafe+grey'
def room(view,fn,mood='freeze',**kw):
    return S(ROOM,V(*view),fn,live=dict(tables='long',mood=mood,target=(1890,662)),**kw)
def brock(f,reading=False,quiet=False):
    def up(c):
        x,y=1226,1130
        k=f.k(y)
        if f.id=='c05_n1':
            # Right foot planted on the chair. The left foot pushes off last.
            m=k*K.PPM
            rise=f.u(.02,.36)
            step=f.u(.15,.43)
            T.chair(c,x,y,k)
            foot=y-.43*m*rise
            r=P.person(c,'BROCK',x,foot,f.t,1,k,emo='smile',arms_front=True,
                       motion_yaw=.15,face_yaw=.26,look=(.35,.86),
                       reach=T.arms(1,(.145,-.581),(-.043,-.581)),
                       elbows=T.arms(1,(.18,-.494),(-.141,-.494)),
                       ankles={'l':(-.18+.106*step,-.04+.43*(rise-step)/1.84),
                               'r':(.072,-.04-.43*(1-rise)/1.84)})
            T.receipt(c,x+.094*m,foot-1.07*m,m)
            for lab in 'lr':T.grasp(c,'BROCK',r,lab)
            return
        r=T.brock_receipt(c,x,y,f.t,1,k,emo='sad' if quiet else 'smile',
            mouth=core.speaking(f.s.shot,f.T) if reading else 0,look=(.77,.38) if quiet else (.36,.83))
        if reading:
            # The second half of this speech is seen on the actual paper.
            n=core._aligned_visible(f.s.shot.line,f.T)[0]
            if n:speech(c,f.s.shot,f.T,r,{})
    f.put(1130,up)
def greta(f,**pose):
    f.put(1190,lambda c:T.coat_arm(c,1890,1190,f.t,-1,f.k(1190),'idle',**pose))
def reverse(c,x,y,m,rot):
    # Blank back until Brock turns it over. Save the signature for the reveal.
    with P.at(c,x,y,m/1000,rot):
        box(c,-139,-177,278,354,'ffe78b',4,3)
        for j in range(11):stroke(c,[(-135,-136+j*28),(135,-136+j*28)],'ceaa66',1.3)
        stroke(c,[(121,-174),(121,173)],'df8359',2)
def remove(f):
    q=f.u(.09,.96)
    f.on('BEN',(1510,1190),look=(.74,.55),emo='surprise')
    greta(f,emo='neutral')
    f.put(1191,lambda c:reverse(c,1804-176*q+31*sin(3*pi*q),930+196*q,319,rot=.27*sin(3*pi*q)))
def jacket(f):
    f.on('GRETA',(1890,1190),d=-1,look=(-.5,.77),reach={'l':(-.07,-.579+.115*f.u()),'r':(.12,-.54)},arms_front=True)
    f.on('BEN',(1510,1190),look=(.81,-.59))
def snatch(f,c):
    grad(c,0,0,1920,1080,'d8c9ac','aba48a')
    for i in range(4):stroke(c,[(0,300*i),(1920,300*i-118)],'948879',9)
    q=f.u(.05,.42);b=f.u(.44,.93);a=f.u(.02,.66)
    x=275+411*q-666*b;y=240+230*q-366*b
    reverse(c,945-666*b,531-366*b,2070,rot=.024-.05*b)
    arm(c,-120,110,x,y,'fff5de',260);palm(c,x,y,6,skin='BROCK')
    arm(c,2100,980,1860-658*a,889-230*a,'2879dc',245);palm(c,1860-658*a,889-230*a,6,skin='BEN')
def audience(f,quiet=False):
    brock(f,quiet=quiet)
    f.on('BEN',(1510,1190),d=1 if quiet else -1,emo='sad' if quiet else 'surprise',look=(.79,-.45) if quiet else (-.65,-.8))
    greta(f,look=(-.81,.4 if quiet else -.5))
line(G,'c05_n1',room((1690,814,973),jacket,'eat',transition='in'),
     room((1760,992,491),remove,'eat',tilt=87,pan=(-82,0,1)),ins(snatch),
     room((1200,747,2110),audience,'look',parallax='seats',pan=(-86,-43,1)),cues=['coat','brock','he climbs'])
def paper(f,c):
    wood(c,'816259','b28768')
    k=f.id.endswith('k1');bottom=f.s.shot.action.endswith('2') and not k
    m=6240 if bottom else 4250
    y=540-m*.138 if bottom else 727-213*f.u() if k else 729-150*f.u()
    T.receipt(c,960-(182 if bottom else 0),y,m)
line(G,'c05_k1',room((1355,581,741),lambda f:brock(f,True),'look',dlg=False),
     ins(paper,dlg=False),cues=['paid'])
line(G,'c05_n2',ins(paper),ins(paper,push=1.08),cues=['very crooked'])
def flush(c,r):
    x,y,h=r['head']
    for d in (-1,1):
        oval(c,x+d*h*.75,y+h*.31,.17*h,.095*h,'ea4137',0,.37)
def blush(f):
    hot=f.id.endswith('4')
    f.on('BEN',(1510,1190),d=-1,emo='sad' if hot or f.p>.34 else 'surprise',look=(-.77,-.7+1.43*f.u(.18,.77)),after=flush if hot else None)
def toby(f):
    k=f.k(1220);m=k*K.PPM
    # Keep the original ankle targets. Set the seat one trouser radius above the rug.
    body=K.CAST['TOBY']['body']
    ry=body['leg_len_ratio']-.5*body['leg_thick']-.01
    def count(c,x,y,h):
        T.money(c,1497,1215,1.55*m,count=4)
        for value,start,offset in ((25,.25,.107),(10,.75,.133)):
            if value==10 and f.p<.5:continue
            show=f.u(.5,.56) if value==10 else 1
            u=f.u(start,start+.17)
            # Roll from the low point of each reach to the edge of the notes.
            cx=x+.029*h*show if not u else 1320+.289*h
            cy=y+.021*h*show if not u else 1220-.079*h
            T.coin(c,cx+(1497+offset*1.55*m-cx)*u,cy+(1226-cy)*u-19*sin(pi*u),
                   1.76*m,value)
    f.on('TOBY',(1320,1220),'sit_floor',root_y=ry,emo='happy',look=(.5,.88),
         reach={'r':(.26,-.1-.11*abs(cos(2*pi*f.p))),'l':(-.14,-.11)},after=held(count,'r'))
def ringing(f):
    audience(f)
    def spoon(c,r):
        x,y=r['hands']['r']
        with P.at(c,x,y,1,.24*sin(12*pi*f.p)):
            stroke(c,[(0,14),(0,-60)],'525260',10);stroke(c,[(0,14),(0,-60)],'dee9ed',6)
            oval(c,0,-72,14,23,'dee9ed',3)
            for d in (-1,1):stroke(c,[(d*23,-72),(d*36,-83)],'fff9d5',5)
        T.grasp(c,'KID37',r,'r')
    f.on('KID37',(849,1220),emo='happy',mouth=.58+.25*sin(11*pi*f.p),reach={'r':(.274,-.608),'l':(-.16,-.4)},after=spoon)
line(G,'c05_n3',room((1480,771,612),blush,'look'),S('bg_room',V(1391,1081,692),toby,mem=True),
     room((921,789,1800),ringing,'laugh',shake=.76),cues=["he's seven",'and four'])
def hot(f):
    blush(f)
    for j,x in enumerate((1305,1714)):
        f.on('KID'+str(38+j),(x,1085),d=1-2*j,emo='happy',mouth=.62+.2*sin(10*pi*f.p+j))
def thought(f):
    m=f.k(1190)*K.PPM
    f.put(1188,lambda c:T.chair(c,1510,1190,f.k(1190)))
    def proud(c,r):
        import ifnlib as I
        x,y,h=r['head']
        if f.p<.87:I.bubble(c,'My brother!',2,x+280,y-50,(x+.92*h,y+.42*h),3,31,360)
        else:bang(c,x+280,y-50,96,f.u(.87,1))
    f.on('BEN',(1510,1190-.43*m),k=f.k(1190),emo='happy',motion_yaw=0,face_yaw=.3,mouth=.48*abs(sin(4*pi*f.p)),elbows={'l':(-.252,-.602),'r':(.233,-.585)},reach={'r':(.32,-.71),'l':(-.35,-.68)},after=proud)
def turn(f):
    q=f.u(.04,.56)
    f.on('BEN',(1510,1190),face_yaw=-.47+.91*q,look=(-.78+1.6*q,-.47),emo='sad',after=flush)
    greta(f,look=(-.88,.44))
line(G,'c05_n4',room((1510,787,650),hot,'laugh',push=1.08),
     room((1610,794,1160),thought,'laugh',mem=True),room((1620,786,968),turn,'laugh',pan=(110,0,1)),cues=['you could say','but you'])
def reject(f):
    f.on('BEN',(1510,1190),emo='angry' if f.p<.65 else 'sad',look=(.76,-.65),lean=.09*sin(pi*f.p),after=flush)
line(G,'c05_b1',room((1599,785,569),reject))
def aisle(f,opening=0):
    # The two pupils nearest the windows make room without meeting her eyes.
    for i,(who,x,y) in enumerate((('KID30',2102,1090),('KID32',2306,1138))):
        step=(139+75*i)*opening
        k=f.k(y)
        t=TFOR(who,step,K.height(who,k)) if step else f.t
        f.on(who,(x+step,y),'walk' if step else 'idle',d=1 if step else -1,
             t=t,face_yaw=-.32,look=(-.68,.51*opening-.28),emo='sad')
def quiet(f):
    audience(f,True)
    aisle(f)
def close(f):
    q=f.u(.1,.59)
    opts=dict(coat_off=True,look=(-.84,.46),emo='sad',face_yaw=-.29)
    if f.id=='c05_n5':opts.update(mouth=.19*q if f.s.shot.action.endswith('2') else .2)
    if f.id=='c05_n6':opts.update(mouth=.23*(1-q),face_roll=-.035*q)
    def wet(c,r):
        x,y,h=r['head'];a=f.u(.25,.79)
        if a:
            x+=.23*h;y+=(.19+.48*a)*h
            oval(c,x,y,4*a,7*a,'bdeded',.65);oval(c,x-1,y-2,1,2,'ffffff',0)
    f.on('GRETA',(1890,1190),d=-1,after=wet if f.s.shot.action=='c05_n7_a6' else None,**opts)
def count(f):
    close(f)
    def marks(c):
        for i,w in enumerate(('one','two','three','fourth')):
            a=clamp(f.word(w)/f.s.length*17)
            if a:
                x=1622+38*i+(4*sin(18*pi*f.p) if i==3 else 0)
                stroke(c,[(x,709),(x,709-a*52)],'71474a',9)
                stroke(c,[(x,709),(x,709-a*52)],'fff8dd',5)
    f.put(1300,marks)
line(G,'c05_n5',room((1200,735,2280),quiet,locked=True),
     room((1816,711,612),count),room((1816,711,612),count,pan=(0,0,.92)),cues=['greta','and then'])
line(G,'c05_g1',room((1820,687,415),close,locked=True))
def crack(f,c):
    wood(c);oval(c,955,875,561,102,'815044',0,.46)
    T.cocoa(c,906,554,5420)
    u=5*f.u(.15,.64)
    pts=[(936,358),(905,445),(983,529),(926,600),(962,707),(918,880)]
    for j,(a,b) in enumerate(zip(pts,pts[1:])):
        t=clamp(u-j)
        if t:stroke(c,[a,tuple(x+(y-x)*t for x,y in zip(a,b))],'42232a',13)
line(G,'c05_n6',ins(crack),room((1877,710,501),close),cues=['middle'])
def memory(stage,x,y):
    def stare(f):
        k=f.k(y);m=k*K.PPM
        def tremble(c,r):
            a,b=r['hands']['r']
            for i in range(2):stroke(c,[(a+25+10*i,b-12),(a+28+10*i,b),(a+24+10*i,b+12)],'fff9d0',4)
        f.on('GRETA',(x,y),d=-1,look=(-.71,.56),emo='sad',after=tremble,
             arms_back=True,reach={'r':(.153+.013*sin(f.p*21*pi),-.385),'l':(.02,-.554)})
        if stage=='bg_gym':f.on('KID35',(x-.95*m,y),look=(.8,-.6),emo='scared')
    return S(stage,V(x-114,y-345,1064),stare,mem=True,live=dict(tables=False,mood='freeze',target=(x,y-380),team=True))
line(G,'c05_n7',room((1200,667,2350),quiet),room((1870,692,393),close),
     memory('bg_cafe',1540,1190),memory('bg_gym',1550,1190),memory('bg_cafe+sun',1350,1190),
     room((1867,710,494),close),cues=['after','she isn\'t',"she's never",'the scariest','is scared'])
def pocket(f,c):
    # The same garnet button row on the coat she took off.
    grad(c,0,0,1920,1080,'453e50','242331')
    stroke(c,[(444,0),(429,1080)],'191724',20)
    for i in range(4):
        oval(c,351,131+282*i,55,55,'9c3643',9)
        oval(c,334,111+282*i,19,9,'dd8184',0)
    q=f.u(.14,.87)
    x=1060+171*q;y=751-447*q
    for j in range(4):T.note(c,x+13*j,y-j*24,3950)
    T.coin(c,x-196,y-32,4230)
    T.coin(c,x-91,y-35,4230,10)
    arm(c,2080,12,x+211,y-104,'70606a',320)
    palm(c,x+211,y-104,9,skin='GRETA')
    box(c,545,687,1010,604,'373542',36,16)
    stroke(c,[(585,735),(1515,735)],'676176',9)
def refund(f,c):
    u=(6*f.p if f.s.shot.action.endswith('2') else 6+f.u(.19,.84))/7
    T.count_money(c,960,540,f.t,k=4330/K.PPM,u=u)
def exit_room(f):
    q=f.u(.02,.93);k=f.k(1190);x=1890+670*q
    aisle(f,f.u(0,.57))
    brock(f,quiet=True)
    f.on('BEN',(1510,1190),emo='sad',look=(.71,.83))
    f.put(1191,lambda c:T.coat_arm(c,x,1190,TFOR('GRETA',x-1890,K.height('GRETA',k)),1,k))
    def desk(c):
        T.table(c,1690,1190,317,1.48);T.money(c,1624,927,538)
    f.put(1192,desk)
line(G,'c05_n8',ins(pocket),ins(refund),ins(refund),
     room((1650,820,1570),exit_room,pan=(-78,0,1.02),transition='out'),
     cues=['out of','and then','she never'])

# Flashbacks and the imagined response leave real time.
NEW_TIME={'c05_n1_01','c05_n3_02','c05_n3_03','c05_n4_02','c05_n4_03',
          'c05_n7_03','c05_n7_04','c05_n7_05','c05_n7_06'}
# bg_placesA.bank bakes the distant tables in surface coordinates only on cache
# misses. Those KID records disappear on reuse, while their seated images remain.
_banks={'c05_n1_01','c05_n1_02','c05_n3_03','c05_n4_01','c05_n4_02','c05_n4_03'}
WAIVE={'POP':_banks,'SEAT_MISSING':_banks,
       # The two tiny bank pupils are distinct from jacketless Greta and Brock on the chair.
       'LOOKALIKE':{'c05_n1_01','c05_n1_02','c05_n3_03','c05_n4_01','c05_n4_02','c05_n4_03'},
       # Offscreen bank KID9 is measured before the actual crop. Bubble sits on bare wall.
       'BUBBLE_OVER_HEAD':{'c05_n4_02','c05_b1_01'}}
