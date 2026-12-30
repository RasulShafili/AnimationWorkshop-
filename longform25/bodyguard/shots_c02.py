"""First day. Behind the lockers, and inside Zadie's red book."""
from bg_kit import *
G=globals()
H='bg_hall'
quiet=dict(crowd=False)
def hall(view,fn,**opts):
    return S(H,view,fn,live=quiet,**opts)

def lineup(f):
    def rule(c):
        box(c,531,472,1338,735,'faf0cc',14,6)
        for i in range(14):
            yy=1190-(i+7)*31.8
            stroke(c,[(552,yy),(1848,yy)],'b88b70',2)
            if i%2==1: label(c,str((i+7)*10),608,yy-17,28,'7f4231')
    f.put(999,rule)
    for i,x in enumerate((803,1055,1315,1570,1784)):
        who=('BROCK','KID11','BEN','KID20','KID23')[i]
        d=1 if i<2 else -1
        f.on(who,(x,1190),d=d,emo='sad' if i==2 else 'smile',
             look=(.65*d,(-.7 if i==2 else .5)*f.u(.3,.62)),face_yaw=d*.26)

def fork(c,x,y,h):
    stroke(c,[(x,y),(x,y-57)],'46505b',7)
    for j in (-1,0,1):stroke(c,[(x,y-47),(x+j*8,y-54),(x+j*8,y-71)],'58677a',4)

def lunch(f):
    proud=f.g.size=='close'
    a=1 if proud else f.u(.03,.28)
    b=1 if proud else f.u(.29,.51)
    def desk(c,x,y,m):
        oval(c,x-138,y,88,17,'fff8df',4)
        xx=x-27+106*a
        T.tray(c,xx,y-13,m)
        if not b:T.sandwich(c,xx,y-30,m*1.5)
    def bite(c,x,y,h):
        if b:T.sandwich(c,x-29,y-11,h*.82,bite=proud or f.p>.58)
    SIDE(f,'BEN','BROCK',x=1760,gap=1.12,table=desk,
         L=dict(emo='sad' if proud else 'surprise',look=(.6,.45),after=held(fork,'l'),arms_front=True,reach={'l':(-.18,-.54)}),
         R=dict(emo='smile',mouth=.3*abs(sin(11*f.p)) if not proud else 0,
                look=(-.55,.55-a*.68),arms_front=True,after=held(bite,'l'),
                reach={'l':(-.26+.14*a+.049*b,-.327-.25*b)}))
line(G,'c02_n1',hall(V(1200,850,1490),lineup,transition='in',pan=(82,0,1.06)),
     S('bg_cafe',V(1760,836,1190),lunch,live=dict(crowd=False)),S('bg_cafe',V(1810,819,928),lunch,'close',live=dict(crowd=False),pan=(49,-7,1)),cues=['brock','he says'])

def enter(f):
    # Reverse angle from inside the utility room.
    a=f.u(.48,.94)
    def door(c):
        grad(c,720,930,1700,420,"654039","bf7751")
        A.floor_lines(c,930,1350,"53302a",380,rows=(997,1120,1290),a=.45)
        box(c,949,358,474,682,'5c3730',9,9)
        grad(c,972,382,428,641,'ffe6b6','fffbe1')
        for i in range(4):
            x=974+i*106
            box(c,x,505,105,416,'81baa5',3,3)
            for j in range(3):rect(c,x+26,546+12*j,56,5,'476e65')
        w=65+364*a
        box(c,973,380,w,644,'9f5136',3,6)
        box(c,981,405,w-18,590,'bf7447',6,4)
        oval(c,958+w,811,13,16,'fac057',4)
    f.put(1080,door)
    h=K.height('BEN',f.k(1100))
    knob=1023+364*a
    x=1215+306*a
    f.on('BEN',(x,1100),'walk' if 0<a<1 else 'idle',t=TFOR('BEN',x-1215,h),
         emo='sad',look=(-.6,0),motion_yaw=0,face_yaw=-.3,arms_front=True,
         reach={'l':((knob-x)/h,-289/h)},after=lambda c,r:T.grasp(c,'BEN',r,'l'))
def rest(f):
    happy=f.id.endswith('3')
    wipe=0 if happy else sin(pi*f.u(.08,.55))
    f.sit('BEN','crate','sit',d=1,over=dict(emo='smile' if happy else 'sad',
        look=(.7,-.65) if happy else (.4,.45-1.1*f.u(.57,.94)),face_yaw=.44,
        blink=max(0,1-abs(f.p-.55)/.03) if happy else 0,lean=.012*sin(2*pi*f.p),elbows={'r':(-.012,-.296-.076*wipe)},arms_front=True,reach={'r':(.16-.091*wipe,-.36-.205*wipe)}))
def writing(f):
    def draw(c):
        u=f.u(.012,.52)
        # Same thin chalk as the wall. Lift between strokes.
        paths=[[(1609,409),(1631,442),(1631,477)],[(1654,409),(1631,442)],
               [(1715,410),(1675,410),(1675,476),(1715,476)],[(1675,443),(1708,443)],
               [(1772,416),(1763,410),(1744,410),(1734,418),(1733,430),
                (1741,438),(1764,446),(1773,454),(1773,465),(1764,475),
                (1744,476),(1731,469)]]
        segments=[]
        for path in paths:
            if segments:segments.append((segments[-1][1],path[0],False))
            segments.extend((a,b,True) for a,b in zip(path,path[1:]))
        lengths=[((a-x)**2+(b-y)**2)**.5 for (a,b),(x,y),_ in segments]
        left=u*sum(lengths)
        for ((a,b),(xx,yy),mark),length in zip(segments,lengths):
            q=min(1,left/length)
            x,y=a+(xx-a)*q,b+(yy-b)*q
            if mark:stroke(c,[(a,b),(x,y)],'fff4ce',9)
            left-=length
            if left<=0:break
        y+=6+210*f.u(.52,.74)
        stroke(c,[(x-230,y+310),(x-32,y+47)],'30263a',94)
        stroke(c,[(x-230,y+310),(x-32,y+47)],'2879dc',82)
        stroke(c,[(x-23,y+32),(x,y-6)],'fffce8',11)
        oval(c,x-26,y+35,32,32,'ffdab8',5)
    f.put(2000,draw)
line(G,'c02_n2',S('bg_boiler+0',V(1190,744,1370),enter,pan=(130,0,.96)),
     S('bg_boiler+0',V(824,800,975),rest,pan=(55,-30,.97)),
     S('bg_boiler+0',V(1675,360,1440),lambda f:None,push=1.09,pan=(18,-54,.97)),cues=["it's warm","except"])
line(G,'c02_n3',S('bg_boiler+0',V(1694,472,457),writing),
     S('bg_boiler+1',V(1452,604,1900),rest,push=1.03),cues=['and that'])

def pack(c,r):
    OB.backpack(c,*r['hands']['r'],r['h']/1.88,at='grip',col='316cc0',rot=.09*sin(r['hands']['r'][0]/40))
    T.grasp(c,'GRETA',r,'r')
carry=dict(reach={'r':(.246,-.48),'l':(-.15,-.37)},after=pack,arms_front=True)
def zipway(f):
    f.live(crowd=False)
    # Clear the path to the right before Greta reaches each row.
    for j,y in enumerate((857,988,1156)):
        for d in (-1,1):
            for i in range(4):
                who=A.kid(8*j+4*(d==1)+i)
                start=.055*j+.022*(3-i)
                q=f.u(start,start+(.65 if d>0 else .39))
                dist=(866-68*i if d>0 else 358-47*i)*q
                x=(1320 if d>0 else 841)+d*(261*i+37*(j%2)+dist)
                moving=0<q<1
                t=TFOR(who,d*dist,K.height(who,f.k(y)),d) if moving else 0
                f.on(who,(x,y),'walk' if moving else 'idle',d=d,t=t,
                     face_yaw=-d*.45,look=(-d*.9,0),emo='surprise')
    WALK2(f,x=900,y=1280,speed=.43,R=carry,L=dict(look=(.55,-.65)),end=1530)
line(G,'c02_n4',PAIR(H,WALK2,x=610,speed=.58,end=1790,R=carry,L=dict(look=(.6,-.6)),live=quiet,width=1340),
     S(H,V(1200,720,2320),zipway,pan=(0,35,.92)),cues=['the corridor'])

def book_edge(c,x,y,h):
    T.notebook(c,x-.064*h,y-.009*h,h*.91,rot=-.12)
def friends(f):
    turn=f.id.endswith('n7')
    a=f.u(.13,.79) if turn else 0
    first=f.s.shot.action=='c02_n5_a1'
    book=.36*f.u(.45,.96) if first else .36+.64*f.u(.02,.47) if f.id.endswith('n5') else 1
    f.on('BEN',(790,1160),d=1,face_yaw=.29+.55*a,look=(.61+.32*a,-.16-.19*a),
         emo='surprise' if turn or f.p>.54 else 'neutral',lean=.21*sin(pi*f.u(.08,.61)) if first else 0)
    f.on('ZADIE',(1030,1160),d=-1,motion_yaw=0,mouth=.25*abs(sin(19*f.p)) if f.id.endswith('z2') else 0,face_yaw=-.39+.95*a,look=(-.62+1.45*a,.19-.47*a),
         arms_front=True,emo='surprise' if turn else 'smile',reach={'l':(-.35+.19*book,-.54),'r':(.243,-.42-.155*book)},
         elbows={'r':(.18,-.427),'l':(-.167,-.428)},after=held(book_edge,'r'))
    if f.id.endswith('z2'):
        def whisper(c):
            from filmkit import core
            import ifnlib as I
            n=core._aligned_visible(f.s.shot.line,f.T)[0]
            if not n:return
            x,y,r=f.s.rigs['ZADIE']['head']
            tip=c.user_to_device(x-1.08*r,y+.52*r)
            c.save();c.identity_matrix()
            I.bubble(c,"And number one. Every morning at five,",n,686,203,tip,6,*core._bubble_size())
            c.restore()
        f.put(2900,whisper)
def locker(f):
    f.on('ZADIE',(850,1060),d=-1,motion_yaw=0,face_yaw=-.32,look=(-.55,.1),arms_front=True,
         reach={'l':(-.22,-.42-.24*f.u(.63,.82)),'r':(.24,-.55)},elbows={'r':(.18,-.427),'l':(-.167,-.428)},after=held(book_edge,'r'))
line(G,'c02_n5',hall(V(900,814,1130),friends,pan=(66,-12,1.02)),hall(V(955,798,898),friends),cues=["she's got"])
line(G,'c02_z1',hall(V(725,671,856),locker,pan=(-51,-21,.99)))

# Ink on the ruled page. Slightly uneven double contours stay fixed to the paper.
ink='473449'
def pen(c,pts,w=9,col=ink):
    stroke(c,pts,col,w)
    stroke(c,[(x+5*sin(i*8+x),y+5*cos(y)) for i,(x,y) in enumerate(pts)],col,w*.34,.67)
def ring(c,x,y,r,h,col):
    oval(c,x,y,r,h,col,0)
    pen(c,[(x+(r+2*sin(i*1.7))*cos(i*pi/30),y+(h+2*cos(i*2))*sin(i*pi/30)) for i in range(61)],7)
def page(c,n):
    wood(c)
    box(c,62,-25,1800,1210,'b82841',35,9)
    box(c,97,-8,1720,1160,'fff6db',22,6)
    for i in range(17):rect(c,100,34+69*i,1712,3,'b5ced0',.68)
    rect(c,281,0,5,1120,'df927d')
    for i in range(9):
        y=75+114*i
        ring(c,164,y,13,13,ink);pen(c,[(56,y+9),(87,y-16),(160,y)],17,'80524c')
    label(c,'#'+str(n),432,162,95,'b53546')
def drawing(f,c):
    snow=f.id.endswith('n6') and f.g.size=='wide'
    lake=f.id.endswith('z2')
    page(c,1 if lake else 20 if snow else 12)
    if lake:
        for j in range(54):
            y=267+11*j
            pen(c,[(330+28*sin(j),y),(1690+26*cos(j),y-7*sin(j))],14,'ffbdac' if j<31 else '9edbd9')
        ring(c,1280,476,107,107,'fff2bc')
        for x in range(380,1630,103):
            h=65+47*sin(x)
            pen(c,[(x-37,596),(x,596-h),(x+39,596)],11)
        c.save();c.translate(178+140*f.u(),345);c.scale(.52,.52)
    x=735
    for d in (-1,1):pen(c,[(x+49*d,671),(x+d*(70+35*sin(13*f.p)*lake),843),(x+d*(70+35*sin(13*f.p)*lake)+40,843)],40)
    ring(c,x,465,146,238,ink)
    poly(c,[(x-74,456),(x+72,459),(x+131,725),(x-110,716)],'393143',6)
    ring(c,x+18,367,124,118,'ffdcc2')
    poly(c,[(608,377),(620,258),(699,207),(825,243),(880,335),(734,293),(644,395)],ink,4)
    for xx in (748,833):
        pen(c,[(xx-20,352),(xx+13,358)],10)
        ring(c,xx,381,7,17,ink)
    pen(c,[(774,429),(804,429)],6)
    for y in range(527,692,50):ring(c,764,y,9,10,'d34a41')
    if lake:
        pen(c,[(795,504),(905,622)],37)
        # The final three words ink in the missing tool.
        reveal=f.u(.714,.853)
        if reveal:
            pen(c,[(870,554),(870+137*reveal,554+245*reveal)],23,'854335')
        ring(c,905,622,24,24,'ffe3c5')
        c.save()
        c.rectangle(954,652,216*f.u(.783,.876),172);c.clip()
        poly(c,[(964,743),(1084,681),(1138,796),(997,795)],'99a5aa',11)
        c.restore()
        c.restore()
        return
    if snow:
        a=f.u(.43,.608)
        ring(c,1545,224,68,68,'ffd24d')
        for j in range(10):pen(c,[(1545+r*cos(j*pi/5),224+r*sin(j*pi/5)) for r in (89,118)],8,'e5932c')
        ring(c,1270,837,161+114*a,21+22*a,'a3dedf')
        for y,r in [(725,143),(548,114),(392,90)]:
            ring(c,1270,y+(808-y)*a,r,r*(1-.92*a),'fffffa')
        y=392+410*a
        for xx in (1230,1296):ring(c,xx,y-11,8,10,ink)
        poly(c,[(1241,y),(1250,y+26),(1145,y+31)],'f88133',5)
        pen(c,[(1184,y-73+66*a),(1352,y-73+66*a)],16)
        box(c,1210,y-161+66*a,117,86,ink,6)
        c.save();c.translate(1544,521+760*(1-f.u(.636,.744)));c.rotate(.13)
        box(c,-122,-80,244,199,'fffaf2',12,8);rect(c,-119,-77,238,61,'d3423b')
        label(c,'APRIL',0,-46,45,'ffffff');label(c,'14',0,50,84,ink);c.restore()
    else:
        a=f.u(.45,.61)
        pen(c,[(1210,696),(1176,852),(1130,852)],34)
        pen(c,[(1320,696),(1348,852),(1395,852)],34)
        box(c,1160,494,212,239,'928b98',35,9)
        ring(c,1260,394,147,144,'fac399')
        ring(c,1260,477,129,73,'744334')
        for xx in (1189,1294):
            pen(c,[(xx-21,389),(xx,375),(xx+24,389)],9)
            if a:pen(c,[(xx,397),(xx-12,397+175*a),(xx+12,397+320*a)],23,'61bede')
        ring(c,1253,484,47,10+21*a,'482734')
        for j in range(5):
            x=950+154*j;y=1063-39*sin(j)-85*f.u(.65,.91)
            ring(c,x,y,79,91,('d59772','ffdfbb','c58561')[j%3])
            for dx in (-24,24):ring(c,x+dx,y-27,5,9,ink)
snow_page=ins(drawing)
snow_page.size='wide'
line(G,'c02_n6',ins(drawing),snow_page,cues=['number twenty'])
line(G,'c02_z2',hall(V(883,704,965),friends,dlg=False),ins(drawing,dlg=False,pan=(44,40,1.08)),cues=['every morning'])
def case(f):
    def go(c):
        f.s.rigs['GRETA']=T.hold(c,'GRETA','pencil_case',1200,1190,f.t,-1,f.k(1190),face_yaw=-.19,look=(-.5,.2))
    f.put(1190,go)
    if f.s.shot.action.endswith('a3'):
        def squeak(c):
            p=f.u(.237,.52)
            for j in (-1,0,1):
                stroke(c,[(1176+(15+19*p)*j,846-9*p),(1176+(18+25*p)*j,834-21*p)],'ffde58',3,sin(pi*p))
        f.put(1200,squeak)
line(G,'c02_n7',hall(V(917,795,995),friends),hall(V(1200,760,944),case),
     hall(V(1176,868,312),case,transition='out',shake=.36),cues=["she's","it's the one"])

# The zipper is made from cached transparent cels. QA sees the local sprite
# origin and cache misses, not their three actual floor lines (857/988/1156).
WAIVE={'POP':{'c02_n4_02'},'FEET_OFF_FLOOR':{'c02_n4_02'}}
# Walk to locker bank, then reverse angle on the empty locker.
NEW_TIME={'c02_n5_01','c02_z1_01'}
