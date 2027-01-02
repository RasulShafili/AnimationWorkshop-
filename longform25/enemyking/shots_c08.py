"""Home in both directions."""
from ek_kit import *
from la_hands import grasp

bridge='ek_newbridge'
town='ek_whitetown'
home='ek_home:day'
def row(n,*shots,cues=()):
    line(globals(),'c08_'+n,*shots,cues=cues)

def travel(f,w,x,end,y,move='run',p=None,k=None,**opts):
    """Invert linear gait travel so one phase drives both the feet and the track."""
    d=1 if end>x else -1
    p=f.p if p is None else p
    k=k or f.k(y)
    v=M.pose(move,1,d,w)['travel']-M.pose(move,0,d,w)['travel']
    f.on(w,(x+(end-x)*p,y),move,d,k=k,t=(end-x)*p/(v*K.height(w,k)),helmet=False,**opts)

def kings(f,shrug=False):
    for w,x,d in [('BERTRAM',942,1),('RUFUS',1470,-1)]:
        a=f.u(.07,.41) if d==1 else f.u(.37,.72)
        u=(a-f.u(.77,1)) if shrug else 0
        f.on(w,(x,1070),d=d,crown=False,wet=True,muddy=True,coat=False,
             one_boot=w=='RUFUS',sock_side='r',lace_side='l',lace='clover',string=False,
             look=(d*.75*(1 if shrug else a),-.25*d),emo='smile' if shrug and a>.5 else 'sad',
             face_roll=d*.12*u,la=-.17-1.28*u,ra=.17+1.28*u)

def knock(f):
    u=f.u(.59,.8)
    f.live(door=u)
    if u:
        def inside(c):
            c.save()
            c.rectangle(1165-390*u,123,390*u,768);c.clip()
            P.person(c,'WHITE5',1035,890,f.t,-1,1.03,helmet=False,emo='happy',outfit=dict(hair='knot',hair_col='dad1bf',glasses=True),look=(.72,0))
            c.restore()
        f.put(12,inside)
    tap=sin(pi*f.u(.42,.59)*4)
    f.on('RED3',(1220,964),d=-1,k=1.14,helmet=False,outfit=dict(hair='sidep',hair_col='ddd2c6',glasses=True),emo='smile' if u else 'focused',
         look=(-.7,0),la=-.35-(1.55+.16*tap)*(1-u))

row('n1',S('ek_bank',V(1210,620,970),kings,tilt=-35),
    S('ek_bank',V(1200,760,1460),lambda f:kings(f,True),pan=(0,-26,.97)),
    S('ek_hill:dusk+boats','bridge',lambda f:f.live(boats=f.u()),pan=(100,0,1.02)),
    S(town+':dusk+doors',V(1110,620,1100),knock,push=1.11),
    cues=['so','and that','some'])

def race(f,d):
    for w,x,y in [('BO',-120,1050),('RUBY',145,1125)]:
        travel(f,w,1200-d*(670-d*x),1200+d*(670+d*x),y,emo='happy',props=False)

def crossing(d):
    return S(bridge,V(1200,873,1150),lambda f:race(f,d),
             pan=(0,0,.97),air=True,track=None)

def new(f):
    travel(f,'RED15',330,1120,980,'walk')
    travel(f,'WHITE5',1950,1250,1040,'walk')
    f.on('BAKER',(1590,957),d=-1,emo='smile')
    f.on('WHITE2',(1400,989),d=1,emo='happy',helmet=False)
def follow(g,start,end,y):
    g.follow=lambda u,length:(start+(end-start)*u/length,y)
    return g
row('n2',S(bridge,V(955,785,1700),new,pan=(507,40,.97),parallax='branch'),
    follow(crossing(1),645,1755,873),follow(crossing(-1),1755,645,873),
    cues=['you can walk','and you'])

def sidelines(f):
    for w,x,y,d in [('WHITE4',510,940,1),('WHITE9',1640,942,1),('RED5',1880,957,-1)]:
        f.on(w,(x,y),'clap' if d==1 else 'idle',d,helmet=False,emo='smile',look=(.55*d,.23),t=f.t+x/200)
def game(f):
    sidelines(f)
    travel(f,'RUBY',485,1050,1080,emo='smile')
    f.on('BERTRAM',(1300,1085),d=-1,crown=False,look=(-.7,.55),emo='happy')
def tag(f):
    sidelines(f)
    a=sin(pi*f.u(.02,.82))
    f.on('RUBY',(1050,1080),z=1090,ra=.38+1.85*a,emo='smile',look=(.6,-.55))
    f.on('BERTRAM',(1300,1085),d=-1,crown=False,look=(-.6,.48),emo='shock' if a>.6 else 'smile',face_roll=.12*a)
def chase_it(f):
    sidelines(f)
    travel(f,'RUBY',1050,351,1095,emo='smile')
    travel(f,'BERTRAM',1300,665,1080,crown=False,look=(-.8,.4),emo='happy',mouth=.68,ra=1.15)
row('n3',S(bridge,V(1170,816,1660),game,air=True,pan=(90,0,1.02)),
    S(bridge,V(1170,691,938),tag,push=1.08),
    follow(S(bridge,V(1200,790,1420),chase_it,air=True,pan=(0,0,.94)),1180,706,790),
    cues=['but','you aren\'t'])

def carry(f):
    def bed(c,r):
        x,y=r['hands']['l'][:2];X,Y=r['hands']['r'][:2]
        with T.at(c,(x+X)/2,(y+Y)/2,1,.027*sin(f.p*6*pi)):
            for side in (-1,1):
                box(c,side*410-24,-261,48,372,'84402a',9,5)
                oval(c,side*410,-261,29,28,'c8864c',5)
            box(c,-388,-168,776,103,'ffdfaf',32,5)
            T.pillow(c,258,-190,350)
            box(c,-425,-78,850,83,'ab6538',8,6)
            T.blanket(c,-96,-125,460)
        for j in 'lr':grasp(c,'BEN',r,j)
    x=520 if f.g.view[2]<2 else 1310
    travel(f,'BEN',x,x+790,1120,'walk',reach={'l':(-.19,-1.025),'r':(.19,-1.025)},
           lace='clover',emo='focused',after=bed)
def toss(f):
    a=f.u(.19,.84)
    f.on('BEN',(636,1080),d=1,emo='happy',look=(.7,-.28),ra=1.7,arms_front=True,lace='clover')
    f.on('RUBY',(1250,845),'sofa',-1,k=1.27,z=800,la=-.72-1.15*a,emo='happy',look=(-.7,0))
    def quilt(c):
        boy=f.s.rigs['BEN']
        x,y=boy['hands']['r'][:2]
        X,Y=f.s.rigs['RUBY']['hands']['l'][:2]
        T.blanket(c,(X-142)*(1-a)+(x+131)*a,Y*(1-a)+(y+40)*a-98*sin(pi*a),326,rot=-.27*sin(2*pi*a))
        if a<.16:grasp(c,'RUBY',f.s.rigs['RUBY'],'l')
        if a>.85:grasp(c,'BEN',boy,'r')
    f.put(1100,quilt)
def keys_home(f):
    f.live(rows=5)
    turn=f.u(.22,.56)
    open_=f.u(.57,.98)
    def porch(c):
        rect(c,0,1045,2400,345,'cd9861')
        for i in range(6):
            stroke(c,[(0,1050+i*60),(2400,1050+i*60)],'ac6942',4)
        rect(c,1475,0,975,1060,'bf5539')
        for i in range(10):
            stroke(c,[(1475,105*i),(2400,105*i)],'933c30',6)
        box(c,1440,-40,91,1115,'613736',6,8)
        box(c,1509,255,592,821,'573235',32,9)
        box(c,1540,286,526,763,'fbc77c',21,6)
        left=1540+246*open_
        box(c,left,286,2066-left,763,'982735',19,7)
        for i in range(1,6):
            x=left+(2066-left)*i/6
            stroke(c,[(x,301),(x,1035)],'6b2431',4)
        box(c,left+18,745,78,136,'683637',16,5)
        oval(c,left+57,780,24,24,'ffcc61',4)
        oval(c,left+57,843,12,16,'351d2a',2)
        oval(c,1360,1092,225,25,'724238',0,.3)
    f.put(805,porch)
    def unlock(c,r):
        x,y=r['hands']['r']
        a=-.98-.59*turn
        T.key(c,x-42*sin(a),y+42*cos(a),820,rot=a)
    f.on('RED8',(1325,1090),k=1.15,helmet=False,emo='happy' if open_ else 'focused',
         look=(.8,.42),reach={'r':(.31-.12*open_,-.49+.09*open_)},after=unlock)
    f.on('RED6',(1010,1075),k=1.12,helmet=False,look=(.83,-.2),emo='happy',ra=.36+1.5*turn)

row('n4',S('ek_redtown',V(1130,683,1710),keys_home,pan=(330,27,1.02)),
    follow(S(town+'+street',V(900,730,1780),carry),790,1310,730),
    follow(S(town+'+street',V(900,784,939),carry,shake=.25),1310,1990,784),
    S('ek_bedroom:day',V(1050,756,1410),toss,live=dict(blanket=False),pan=(-90,0,.98)),
    cues=['you carried','and it squeaked','ruby'])

def bends(f):
    f.on('BERTRAM',(1630,1030),'creak',-1,crown=False,down=1 if f.g.view=='biscuit' else f.u(.08,.8),look=(-.6,.83),emo='focused')
def note(f):
    def paper(c,r):
        x,y=r['hands']['r'][:2]
        with T.at(c,x,y,1,-.16):
            box(c,-13,-100,97,136,'fff0b3',7,4)
            for i in range(4):stroke(c,[(5,-73+15*i),(63,-73+15*i)],'936241',4)
        grasp(c,'WHITE7',r,'r')
    f.on('WHITE7',(1110,1040),k=.86,helmet=False,ra=.46+1.12*f.u(.04,.56),after=paper,emo='happy',mouth=.6,look=(.8,0))
    f.on('BERTRAM',(1580,1040),'creak',-1,crown=False,down=1,lean=-.21-.068*f.u(.22,.72),face_roll=-.13+.15*sin(pi*f.u(.45,.94)),look=(-.8,-.1),emo='smile')
row('n5',S(town,V(1550,712,1280),bends,tilt=94),
    S(town,'biscuit',bends,push=1.1),
    ins(lambda f,c:T.ins_finds(c,f.u(),f.t)),
    S(town,V(1330,756,1210),note,push=1.07),
    cues=['he found','he also','and a man'])

def supper(f):
    for w,d in [('BEN',1),('MUM',-1),('RUFUS',-1)]:
        count=f.g.view[0]==1160
        a=sum(f.u(t,t+.135) for t in (.28,.47,.66))/3 if count else 1
        gaze=((2*a-1,.83) if count else (-.85,.32)) if w=='MUM' else (.72*d,-.27 if w=='BEN' else .17)
        f.sit(w,w.lower(),over=dict(emo='smile',crown=False,look=gaze,lace='clover',mouth=.24*abs(sin(3*pi*a)) if w=='MUM' else .05,
                                   lean=(.049*d*sin(pi*f.u(.1,.95)) if w!='MUM' else .058*sin(3*pi*a)),face_roll=.12*sin(3*pi*a) if w=='MUM' else 0))
    f.live(flat=True)
row('n6',ins(lambda f,c:T.ins_mill(c,f.u(.02,.96),f.t,item='crown'),pan=(88,0,.9)),
    S(home,V(1420,790,376),supper,tilt=8),
    S(home,V(1160,656,1090),supper,pan=(0,-22,.97)),
    S(home,V(1008,626,631),supper,push=1.08),
    cues=['so now','and at','she could'])

def walkers(f,start,end,red,white):
    p=start+(end-start)*f.p
    travel(f,red,335,2065,959,'walk',p=p,emo='smile')
    travel(f,white,2160,400,913,'walk',p=p,emo='focused')

def small(f):
    widths={862:(0,.51),737:(.51,.82),465:(.82,1)}
    width=round(1920/f.g.view[2])
    if width in widths:walkers(f,*widths[width],'RED8','WHITE4')
    f.on('BEN',(993,1100),look=(.63,.63),emo='smile',lace='clover')
    f.on('GIRL',(1269,1100),d=-1,slip=1,lace='open',other_lace='open',emo='sad')
def past(f):
    small(f)
    travel(f,'WHITE5',550,1920,1220,'walk',la=-.12,ra=.12)
    travel(f,'RED6',2080,790,1185,'walk',la=-.12,ra=.12)
row('n7',S(bridge,V(1170,815,862),small,pan=(-85,30,1.02)),
    S(bridge,V(1130,798,737),small,push=1.08),
    S(bridge,V(1318,806,465),small,tilt=24),
    S(bridge,V(1269,1066,312),small),
    S(bridge,V(1160,1080,660),past,pan=(40,0,.99)),cues=["she's","her hat's",'and both','and everybody'])
def lower(f):
    a=f.u(.05,.98)
    f.on('GIRL',(1269,1100),d=-1,slip=1,lace='open',other_lace='open',emo='sad')
    f.on('BEN',(993,1100),root_y=(K.CAST['BEN']['body']['leg_len_ratio']-.158)*a,
         lean=.62*a,look=(.53,.89),face_roll=-.26*a,emo='focused',lace='clover',
         motion_yaw=.88,face_yaw=.54,la=.14+.57*a,ra=.23+.42*a,
         ankles={'l':(-.22,-.039-.009*a),'r':(.14,-.0385)},
         knees={'l':(-.13+.105*a,-.2+.157*a),'r':(.19,-.205)})
row('n8',S(bridge,V(1140,873,1020),lower,tilt=58),SHOE('BEN','GIRL',bridge,big_d=1,tie=lambda f:.07*f.u(),
              BIG=dict(lace='clover',head_x=-.088),SMALL=dict(slip=1,lace_side='l',lace=False,other_lace='open')),cues=['knee'])
def boards(c):
    grad(c,-600,-600,3300,2400,'ffe0a5','d88d4c')
    for j in range(-3,5):
        x=820+j*480
        stroke(c,[(x,-600),(x+j*134,1700)],'a7663e',11)
        stroke(c,[(x+14,-600),(x+14+j*134,1700)],'fff2c6',8)
        for i in range(7):
            a=x+45+i*59
            stroke(c,[(a+j*33,40),(a+14+j*51,293),(a+j*91,929)],'b9703f',5,.31)
        oval(c,x+72+j*42,128,17,13,'875134',0)

def loops(lo,hi,scale):
    def detail(f,c):
        with T.at(c,960,610,scale):
            c.translate(-960,-610)
            T.ins_knot_steps(c,lo+(hi-lo)*f.u(0,.88),f.t,hands='kid',deck=boards)
    return ins(detail,dlg=False,pan=(0,0,.98))
row('b1',loops(.03,.6,1),loops(.6,1,1.24),cues=['and once'])

def lift(f):
    walkers(f,.18,.78,'RED1','WHITE6')
    a=f.u(.13,.69)
    f.on('GIRL',(1269,1100),d=-1,slip=1-a,lace_side='l',lace='clover',other_lace='open',
         look=(-.77,.3),emo='smile' if a>.55 else 'sad',arms_front=True,motion_yaw=0,face_yaw=-.18,ra=.23+2.58*sin(pi*f.u(0,.99)))
def homeward(f):
    f.on('MUM',(760,1050),ra=1.98+.22*sin(f.p*4*pi),look=(.7,.38),emo='happy')
    f.on('RUFUS',(482,1060),crown=False,look=(.7,.52),emo='happy')
    travel(f,'BEN',1740,970,1070,emo='happy',lace='clover')
    f.on('GIRL',(1960,1090),d=-1,slip=0,lace_side='l',lace='clover',other_lace='clover',emo='smile')
row('n9',S(bridge,V(1290,775,496),lift,tilt=-12),
    S(bridge,V(1240,782,1920),homeward,air=True,pan=(-40,-99,.79)),
    cues=['and tied'])

# The chapter lace wipe advances from the family reunion to the kings alone.
# Both kings deliberately spread BOTH arms sideways in a matching shrug.
# The river passengers ride inside moving boats, outside the hill walk zone.
# She stands inside the house beyond the street walk zone and is revealed by the sliding clip of the opening door.
WAIVE = {
    'CUT_GONE': {'c08_n1_01'},
    'ARM_DIR': {'c08_n1_02'},
    'FEET_OFF_FLOOR': {'c08_n1_03','c08_n1_04'},
    'SLIDE_NO_STEPS': {'c08_n1_03'},
    'POP': {'c08_n1_04'},
}
