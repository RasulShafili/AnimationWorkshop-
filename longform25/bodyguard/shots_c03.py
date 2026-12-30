"""Days two to five. The school goes quiet, the ice goes quiet, then Greta does."""
from bg_kit import *


def cut(id,*beats,cues=()):
    line(globals(),'c03_'+id,*beats,cues=cues)

def since(f,word,span=.12,n=0):
    return smooth(f.word(word,n)/(span*f.s.length))

def ball(c,x,y,h):
    r=.078*h
    oval(c,x,y,r,r,'ed5336',3)
    stroke(c,[(x-.85*r,y-.45*r),(x,y-.25*r),(x+.86*r,y+.48*r)],'9b322a',3)
    oval(c,x-.32*r,y-.56*r,.27*r,.12*r,'ffb888',0)

def game(f,give=False):
    a=1 if give else since(f,'nobody',.22)
    b=f.u(.33,.57) if give else 0
    if give or f.word('amazing')<0:
        f.on('GRETA',(875 if give else 695,1090),look=(1,0),face_yaw=.44)
    else:
        f.walk('GRETA',695,875,1090,speed=.64,t0=f.t-f.word('amazing'),look=(1,0),face_yaw=.44)
    f.on('BEN',(1060,1120),emo='smile' if b>.64 else 'surprise',look=(1,.26),face_yaw=.42,
         reach={'r':(.16+.09*b,-.4-.11*b)},after=held(ball) if b>=.98 else None)
    for i,(x,y) in enumerate([(1310,1120),(1515,1090),(1690,1110),(1860,1070)]):
        drop=b if not i else 0
        q=a if i==0 else (1 if give else f.u(.58+i*.06,.77+i*.06))
        f.on(P.KIDS[i+4],(x,y),d=-1,emo='scared' if q>.4 else 'focused',
             face_yaw=-.52,look=(-1,-.3),lean=-.12*drop,
             reach={'l':(-.245-.035*drop+.14*f.u(.58,.87)*(not i and give),-.85+.37*q-.03*drop)},
             after=held(ball,'l') if i or b<.98 else None)
cut('n1',S('bg_gym',V(1240,917,1510),game,push=1.1,transition='in',live=dict(team=True)),
    S('bg_gym',V(1250,851,1040),lambda f:game(f,True),pan=(-60,0,1.02),live=dict(team=True)),cues=['the other'])

def maths(f,blank=False):
    a=1 if blank else since(f,'gives',.21)
    f.on('BEN',(1040,1190),face_yaw=.35,reach={'r':(.16+.115*a,-.38-.235*a)},face_roll=-.14*a,look=(.7,.85),emo='surprise' if a>.5 else 'smile')
    if not blank:
        if a<1:
            f.on('MATHS',(1410,1190),d=-1,look=(-1,.75),emo='scared',
                 reach={'l':(-.273,-.71+.13*a)})
        else:f.walk('MATHS',1410,2030,1190,'run',t0=f.t-max(0,f.word('B')-.06*f.s.length),emo='scared')
    def desk(c):
        box(c,854,966,506,184,'be7440',8,5)
        box(c,831,936,550,45,'ecae62',9,5)
        x,y=1255-35*a,935+66*(a-1)
        box(c,x-65,y-147,130,173,'fffcf0',5,3)
        for j in range(6):stroke(c,[(x-52,y-63+13*j),(x+51,y-63+13*j)],'bfd9dd',1.6)
        label(c,'B',x+26,y-104,53,'d32c38')
        stroke(c,[(x+5,y-73),(x+45,y-80)],'d32c38',3)
        if a>.98:
            import la_hands
            la_hands.grasp(c,'BEN',f.s.rigs['BEN'],'r')
        if not blank and a<1:
            import la_hands
            la_hands.grasp(c,'MATHS',f.s.rigs['MATHS'],'l')
    f.put(1191,desk)
cut('n2',S('bg_class',V(1240,861,1000),maths,pan=(64,20,1)),
    S('bg_class',V(1130,808,623),lambda f:maths(f,True),tilt=17),cues=["you haven't"])

def lunch(f,inspect=False):
    a=1 if inspect else since(f,'brings',.23)
    b=f.u(.07,.52) if inspect else 0
    f.on('BEN',(860,1140),look=(1,.6),face_yaw=.6,emo='smile')
    f.on('BROCK',(1090,1140),d=1,look=(.9,.8),emo='scared',lean=.19*a,face_roll=.16*a,
         reach={'r':(.22,-.45+.008*a)})
    f.on('GRETA',(1340,1140),d=-1,look=(-1,.85),face_yaw=-.42,
         lean=-.14*sin(pi*f.u(.53,.94)),reach={'l':(-.23,-.45-.155*b)})
    def serve(c):
        box(c,1159,881,120,15,'fff9ea',5,3)
        for j in range(4):stroke(c,[(1165+5*j,883),(1165+5*j,894)],'d7ad80',1)
        T.sandwich(c,1218,859-79*b,430,crusts=False)
    f.put(1141,serve)
cut('n3',S('bg_cafe',V(1110,781,1010),lunch,live=dict(tables=False,mood='look')),
    S('bg_cafe',V(1253,715,633),lambda f:lunch(f,True),live=dict(tables=False,mood='look')),cues=["he's"])

def questions(f,ask=False):
    origin=1260 if ask else 530
    n=sum(f.word(w)>=0 for w in (('how','what','where') if ask else ('one','two','three')))
    def book(c,x,y,h):
        box(c,x-48,y-78,98,106,'90512f',6,3)
        box(c,x-43,y-72,88,92,'fff6d6',4,2)
        for i in range(3 if ask else n):
            stroke(c,[(x-22+i*22,y-54),(x-26+i*22,y-17)],'3e3746',6)
    def symbol(c,r):
        if n==1:label(c,'?',0,0,76,'483041')
        if n==2:
            oval(c,0,-17,43,23,'d44f3a',3)
            oval(c,0,-27,44,13,'ffc551',3)
            for x in (-18,0,18):stroke(c,[(x,-48),(x+5,-60),(x,-72)],'ae7766',4)
        if n==3:
            box(c,-29,-45,58,48,'ffbc67',3,3)
            poly(c,[(-42,-42),(0,-79),(42,-42)],'be4030',3)
            rect(c,-8,-22,16,25,'754446')
    if ask and n:f.put(1500,lambda c:bubble_pic(c,origin+730*f.p,673,58,symbol))
    a=sin(6*pi*f.p)
    stroll(f,origin,1095,730,1,dict(outside=True,motion_yaw=.02,elbows={'l':(-.19,-.48),'r':(.145,-.46)},look=(1,-.5),face_yaw=.57,emo='smile' if ask else 'focused',
           after=held(book),mouth=.3+.24*a if ask else 0,
           reach={'r':(.26,-.49),'l':(-.26,-.56+(.095 if ask else .025)*a)}),dict(face_yaw=-.26,look=(-.65,.42)),342)
def stroll(f,x,y,distance,d,L,R,gap=306):
    for who,dx,pose in [('BEN',-d*gap/2,L),('GRETA',d*gap/2,R)]:
        delta=d*distance*f.p
        f.on(who,(x+dx+delta,y),'walk',d,t=TFOR(who,delta,K.height(who,f.k(y)),d),**pose)
def follow(lid,idx,x,y,dx):
    def track(u,T):
        from filmkit import core
        s=next(s for s in core.registry().shots if s.action=='c03_'+lid+'_a'+str(idx))
        return x+dx*u/s.duration,y
    return track
cut('n4',S('bg_lake:sunrise+low',V(1200,755,836),questions,track=follow('n4',1,530,755,730)),
    S('bg_lake:sunrise+low',V(1200,728,912),lambda f:questions(f,True),track=follow('n4',2,1260,728,730)),cues=['you ask'])

def answer():
    def act(f):
        i=int(f.word('soup')>=0)+int(f.word('there')>=0)
        c=f.s.c
        c.translate(1240,715);c.scale([1,1.14,.94][i],[1,1.14,.94][i]);c.translate(-1240,-715)
        f.on('GRETA',(1330,1095),d=-1,face_yaw=0,look=(-.6,.18),
             reach={'l':(-.18-.15*f.u(0,.45),-.44-.21*f.u(0,.45))} if i==2 else {'l':(-.145,-.39)})
        def say(c):
            r=f.s.rigs.pop('GRETA')
            import ifnlib as I
            from filmkit import core
            x,y,radius=r['head']
            tip=c.user_to_device(x-radius*.9,y+radius*.42)
            c.save();c.identity_matrix()
            I.bubble(c,('Fine.','Soup.','There.')[i],1,660,390,tip,6,*core._bubble_size())
            c.restore()
            f.s.rigs['GRETA_speech']=r
        f.put(3000,say)
    return S('bg_lake:sunrise+low',V(1240,715,596),act)
cut('g1',answer())

def crossing(f,high=False,near=False):
    # Cool lower ice against the salmon band of reflected sunset.
    def sheen(c):
        gradation=cairo.LinearGradient(0,515,0,1200)
        gradation.add_color_stop_rgba(0,1,.78,.42,.04)
        gradation.add_color_stop_rgba(.72,.04,.84,.87,.27)
        gradation.add_color_stop_rgba(1,.02,.65,.81,.41)
        c.set_source(gradation);c.rectangle(0,515,2400,835);c.fill()
        for j in range(34):
            x=(j*631)%2320
            y=765+(j*133)%509
            stroke(c,[(x,y),(x+12+23*(j%4),y-2)],'ddffff',2,.56)
    f.put(40,sheen)
    y=1050 if not high else 943
    origin,dist=(1930,547) if near else ((1320,759) if high else (1383,705))
    x=origin-dist*f.p
    for who,dx in [('GRETA',-137),('BEN',137)]:
        def shadow(c,x=x+dx):
            c.save()
            if not near and not high:
                c.translate(2*x,0);c.scale(-1,1)
            c.set_source_rgba(.13,.19,.42,.28)
            c.move_to(x-41,y-3)
            c.line_to(x+31,y-4)
            c.line_to(x+491,y+138)
            c.curve_to(x+580,y+180,x+470,y+181,x+427,y+159)
            c.close_path();c.fill();c.restore()
        f.put(y-1,shadow)
    stroll(f,origin,y,dist,-1,
           dict(outside=True,emo='smile',look=(-1,-.43),face_yaw=-.61),
           dict(face_yaw=-.68,look=(-.87,0)),274)
    for i in range(19 if high else 8):
        yy=B.row(780+18*(i%4),1.95) if high else 645+17*(i%4)
        dist=265 if high else 233
        f.on(P.TOWN[i],(380+113*i-dist*f.p,yy),'walk',-1,
             t=TFOR(P.TOWN[i],-dist*f.p,K.height(P.TOWN[i],f.k(yy)),-1),face_yaw=-.54)
cut('n5',S('bg_lake:dusk',V(1840,805,1150),lambda f:crossing(f,near=True),
           track=follow('n5',1,1840,805,-457),pan=(0,0,.94)),
    S('bg_lake:dusk',V(1383,675,2010),crossing,track=follow('n5',2,1383,675,-367),
          pan=(0,23,.92)),
    S('bg_lake:dusk+high','high',lambda f:crossing(f,True),pan=(-125,48,.96)),cues=['in kettle','in winter'])

def hole(c):
    oval(c,1250,1095,19,7,'bcf6ed',0)
    oval(c,1250,1095,12,5,'144763',0)
    oval(c,1248,1093,8,2,'0a2f4c',0)
    for i in range(7):
        oval(c,1250+24*cos(i*2.4),1095+10*sin(i*2.4),2+i%3,1+i%2,'edfff9',0)
def pennant(f):
    def paint(c):
        hole(c)
        T.flag(c,1250,1095,250,t=f.t,base=True,d=-1)
    f.put(1095,paint)
    f.live(flags=[(630,850),(1740,755),(950,690)])
def take(f,detail=False):
    a=1 if detail else since(f,'take',.24)
    f.put(1094,hole)
    f.walk('GRETA',814 if not detail else 463,135,918,speed=.68,view='back')
    down=1 if detail else f.u(.2,.64)
    bend=(1-a)*down
    if down<1:f.put(1095,lambda c:T.flag(c,1250,1095,250,t=f.t,base=True,d=-1))
    f.on('BEN',(1338,1095),d=-1,lean=-.37*bend,root_y=.134*bend,outside=True,face_yaw=-.52,look=(-.7,.96-.53*a),emo='smile' if a>.45 else 'focused',
         reach={'l':(-.15-.073*down,-.38+.222*down-.452*a)},after=held('flag','l',d=-1,t=f.t,rot=-.12*a) if down==1 else None)
cut('n6',S('bg_mill:dusk',V(1250,939,1020),pennant,pan=(23,33,1.06)),
    S('bg_mill:dusk',V(1060,750,1640),take,pan=(100,8,1.06)),
    S('bg_mill:dusk',V(1287,905,857),lambda f:take(f,True),tilt=-93,shake=.24),cues=['you find',"it'll"])
cut('n7',S('bg_mill:dusk',V(1250,1095,353),lambda f:f.put(1094,hole),locked=True,flat=True))

HOME='bg_home:dusk+open'
def home(view,paint,**kw):
    return S(HOME,view,paint,live=dict(door=1),**kw)
def door(f):
    a=since(f,'opens',.34)
    f.live(door=a)
    # The visitor stays behind the opening leaf until the reverse angle.
    f.on('GRETA',(1870,970),z=80,d=-1,look=(-.7,.8),face_yaw=-.32,no_shadow=True)
    x=1851-210*(1-cos(a*pi*.48))
    t=TFOR('TOBY',x-1851,K.height('TOBY',f.k(1050)),-1)
    f.on('TOBY',(x,1050),'walk' if 0<a<1 else 'idle',d=-1,t=t,
         look=(1,-.43),face_yaw=.46,emo='smile',motion_yaw=0,elbows={'r':(.26,-.81)},
         reach={'r':(.345,-1.09-.028*sin(a*pi*.48))})
def grin(f):
    stiff(f)
    f.on('TOBY',(1645,1050),look=(1,-.32-.55*f.u(.42,.84)),face_yaw=.33,emo='smile',
         mouth=.12+.67*sin(pi*f.p),face_roll=-.15*f.u(.55,.95))
def climb(u,T):
    from filmkit import core
    s=next(s for s in core.registry().shots if s.action=='c03_n8_a3')
    ups=[t for t,_,w in s.line['words'] if w.lower().startswith('up')]
    return 1870,981-sum(107*smooth((T-t)/(.15*s.duration)) for t in ups)
def stiff(f):
    outside=f.s.shot.action in ('c03_n8_a3','c03_n9_a1')
    f.on('GRETA',(1870,970 if outside else 1050),no_shadow=outside,d=-1,face_yaw=-.32,look=(-.74,.84),emo='sad' if f.id=='c03_g2' else 'neutral')
cut('n8',S(HOME,V(1750,818,925),door,pan=(-40,0,1)),
    home(V(1614,823,342),grin,push=1.07),
    home(V(1870,981,552),stiff,track=climb),cues=["toby's",'he looks'])
def hello(f):
    toby_words(f,2)
    a=f.u(.09,.28)-f.u(.63,.91)
    f.on('TOBY',(1645,1050),look=(1,-.78),face_yaw=.3,emo='smile',motion_yaw=0,face_roll=-.11*a,elbows={'l':(-.19,-.55)},
         reach={'l':(-.24-.08*a,-.43-.31*a)})
cut('t1',home(V(1700,819,411),hello))
cut('g2',home(V(1770,687,553),stiff))
def hop(f):
    toby_words(f,2)
    a=sin(pi*f.u(.16,.71))
    f.on('TOBY',(1645,1050-43*a),look=(1,-.75),face_yaw=.44,emo='smile',
         motion_yaw=0,elbows={'l':(-.19,-.52),'r':(.19,-.52)},reach={'r':(.22,-.53-.17*a),'l':(-.23,-.5-.22*a)})
cut('t2',home(V(1715,805,477),hop,air=True))
def wink(f):
    a=f.u(.04,.1)-f.u(.16,.24)+f.u(.31,.39)-f.u(.55,.63)
    f.on('TOBY',(1645,1050),look=(1,-.8),face_yaw=.25,emo='smile',blink=a,lean=-.14*a)
    stiff(f)
    f.on('BEN',(2095,1050),d=1,outside=True,emo='smile',look=(1,.64),after=held('flag'),
         reach={'r':(.21,-.48)})
def pull(f):
    # One shared contact point, with each stride solved for the distance travelled.
    grab=since(f,'takes',.15)
    delta=-482*f.u(.37,1)
    for who,start,hand,rest,goal,look in (
        ('TOBY',1645,'r',(.16,-.37),(114,-201),(1,-.76)),
        ('GRETA',1870,'l',(-.145,-.39),(-111,-201),(-.8,.91))):
        h=K.height(who,f.k(1050))
        target=tuple(r+(g/h-r)*grab for r,g in zip(rest,goal))
        f.on(who,(start+delta,1050),'walk' if delta else 'idle',-1,
             t=TFOR(who,delta,h,-1) if delta else f.t,
             motion_yaw=-.12,arms_front=True,reach={hand:target},
             face_yaw=(.33-.86*f.u(.28,.47)) if who=='TOBY' else -.41,
             look=look if who=='GRETA' else (1-1.9*f.u(.28,.47),-.76+.67*f.u(.28,.47)),
             emo='smile' if who=='TOBY' else 'neutral')
def scared(f):
    f.on('GRETA',(1388,1050),d=-1,emo='scared' if f.word('looks')>=0 else 'sad',face_yaw=-.22,look=(-.65,.64),mouth=.15)
def tug(u,T):
    from filmkit import core
    s=next(s for s in core.registry().shots if s.action=='c03_n9_a2')
    return 1748-482*ramp(u/s.duration,.37,1),745
cut('n9',home(V(1842,746,968),wink,pan=(-54,12,1.01)),
    home(V(1748,745,580),pull,track=tug,pan=(0,7,.9)),home(V(1388,703,391),scared,locked=True),
    cues=['then','and for'])

def flat_flag(c):
    box(c,1427,956,150,6,'b87744',3,2)
    poly(c,[(1429,962),(1480,962),(1402,983)],'ee3637',2)
    stroke(c,[(1430,965),(1460,965)],'ff8880',2)

def light(f,close=False):
    a=1 if close else since(f,'lantern',.33)
    if not close:f.on('GRETA',(940,1060),look=(1,.88),face_yaw=.45,emo='sad')
    f.on('TOBY',(1160,1095),look=(1,-.66 if close else .28),face_yaw=.43,emo='smile')
    f.on('BEN',(1470,1095),d=-1,look=(-1,.65),face_yaw=-.44,emo='smile',outside=True)
    def table(c):
        box(c,988,975,610,145,'99502c',6,4)
        box(c,955,951,678,38,'e09958',8,4)
        flat_flag(c)
        halo(c,1290,883,480,401,'ffb039',.38*a)
        box(c,1255,940,76,15,'b27132',4,3)
        T.lantern(c,1290,897,283,star=True,stick=False,t=f.t)
    f.put(1195,table)
def parade(f):
    f.live(crowd=dict(count=30,x=-220,spread=2390,progress=f.p,y=744,lights=True))
    def lights(c):
        for j in range(3):
            for i in range(57):
                x=i*46-216+202*f.p+j*9
                y=550+44*j+14*sin(.28*i+j)
                halo(c,x,y,29,29,'ffb435',.6)
                oval(c,x,y,4,6,'ffed96',0)
    f.put(100,lights)
cut('n10',S('bg_home:dusk',V(1200,822,1140),light),
    S('bg_lake:night',V(1160,650,2110),parade,pan=(120,0,.95),parallax='lamp'),
    S('bg_home:dusk',V(1320,798,692),lambda f:light(f,True)),cues=["that's",'toby'])
def promise(f):
    a=since(f,"can't",.2)
    f.on('TOBY',(1160,1095),look=(1,-.81),face_yaw=.44,emo='sad')
    f.on('BEN',(1470,1095),d=-1,look=(-1+1.9*a,.67),face_yaw=-.46+.84*a,emo='shame',outside=True)
    def foreground(c):
        box(c,955,951,678,38,'e09958',8,4)
        flat_flag(c)
        box(c,1255,940,76,15,'b27132',4,3)
        halo(c,1290,883,480,401,'ffb039',.38)
        T.lantern(c,1290,897,283,star=True,stick=False,t=f.t)
    f.put(1195,foreground)
    toby_words(f,1)

def toby_words(f,side):
    """Keep the tail below the yellow hat, even at the top of the hop."""
    def words(c):
        import ifnlib as I
        from filmkit import core
        n=core._aligned_visible(f.s.shot.line,f.T)[0]
        r=f.s.rigs.pop('TOBY')
        f.s.rigs['TOBY_speech']=r
        x,y,radius=r['head']
        tip=c.user_to_device(x+(.97 if side==2 else .86)*radius,y+(.52 if side==2 else .32)*radius)
        c.save();c.identity_matrix()
        if n:I.bubble(c,f.s.shot.line['text'],n,1510 if side==2 else 940,372 if side==2 else 395,tip,6,*core._bubble_size())
        c.restore()
    f.put(3000,words)

# The three upward tilts deliberately travel from boots across the chin to the eyes.
# Greta stands OUTSIDE, on the snow at the bottom of hall_door (490 + 480).
# Interior walk polygon starts at 985. Moving her indoors would expose her boots
# below the closed door. Checked the opening leaf frame by frame.
WAIVE={'HEAD_EDGE':{'c03_n8_03'},'FEET_OFF_FLOOR':{'c03_n8_01','c03_n8_03','c03_n9_01'}}
cut('t3',S('bg_home:dusk',V(1306,798,662),promise,transition='out'))
