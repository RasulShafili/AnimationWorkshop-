"""Lantern Night. The mill is upstream of the camera. Safe ice is always left."""
from bg_kit import *
from random import Random

MILL, SHORE = 'bg_mill:night', 'bg_shore:night'
Y = 1095
k = B.scale(Y)
G, H, TOWN = 'GRETA','BEN',P.TOWN
def cut(lid,*shots,cues=()):
    # Filmkit locks dialogue to the entire VO. Queue kit speech per sentence cut.
    if lid in ('n9','n10','n11','n12','t1','b3','n13','n14','g4'):
        for g in shots:
            if g.stage.startswith(('bg_lake','bg_mill')):
                g.live['clock']=(11,58)
    if lid=='g3':
        for g in shots:g.dlg=False
    line(globals(),'c07_'+lid,*shots,cues=cues)

def shot(x,y,w,fn,stage=MILL,**kw):
    return S(stage,V(x,y,w),fn,**kw)

def actor(f,who,draw,d=1,z=Y):
    def paint(c):
        r=draw(c)
        r['d']=d
        f.s.rigs[who]=r
    f.put(z,paint)

def gait(who,dist,move='run',d=1,scale=k):
    return TFOR(who,dist,K.height(who,scale),d,move)

def axe(f,x=810,t=0,move='idle',emo='scared',look=(.93,0),d=1,**kw):
    actor(f,G,lambda c:T.axe_walk(c,x,Y,t,d,k,move,emo=emo,look=look,
          **f.face(G,G),**kw),d)

def star(f,x=1370,y=Y,d=-1,emo='scared',look=(-.9,.25),t=None,**pose):
    actor(f,'TOBY',lambda c:T.toby_star(c,x,y,f.t if t is None else t,d,k,
          emo=emo,look=look,**f.face('TOBY','TOBY'),**pose),d)

def procession(c,x,y,i,phase=0,d=1):
    # Far shore figures. Swing each leg by the stride the lantern has travelled.
    m=B.ppm(y)
    top=('c55244','e5a64d','743c65','487958','a75663','694b63')[i%6]
    skin=('e7b893','a87453','f4c49d','8f593c')[i%4]
    def xy(a,b):return x+a*m,y-b*m
    for sign in (-1,1):
        foot=.11*sign+.17*sign*sin(phase)
        stroke(c,[xy(sign*.075,.63),xy(foot,.05)],'273451',.121*m)
        stroke(c,[xy(foot-.041,.04),xy(foot+.065,.04)],'403048',.077*m)
    box(c,x-.2*m,y-1.17*m,.4*m,.67*m,top,.069*m,.025*m)
    oval(c,x,y-1.39*m,.207*m,.22*m,skin,.021*m)
    oval(c,x,y-1.55*m,.229*m,.117*m,top,.022*m)
    B.dot(c,x+.12*d*m,y-1.4*m,.028*m,'302335')
    hx,hy=xy(.29*d,.9)
    stroke(c,[xy(.095*d,1.04),(hx,hy)],top,.13*m)
    stroke(c,[xy(.29*d,.78),xy(.32*d,1.53)],'623d30',.03*m)
    B.dot(c,hx,hy,.069*m,skin)
    B.lantern(c,*xy(.32*d,1.61),m)
    halo(c,x,y,.48*m,.092*m,'ffc451',.45)

def trail(f):
    def far(c):
        for i in range(17):
            y=599+i%3*14+9*sin(6*i)
            dist=f.p*83
            procession(c,906+i*73+dist,y,i,dist/B.ppm(y)*5+i)
    f.put(40,far)

def dash(f):
    trail(f)
    dist=750*f.u()
    f.on(H,(345+dist,Y),'run',outside=True,emo='scared',t=gait(H,dist))
def tree(f):
    trail(f)
    axe(f,790,f.t,emo='sad',look=(.91,.34))
    f.put(1120,lambda c:halo(c,931,718,135,173,'ffb23c',.32))
def confession(f):
    trail(f)
    axe(f,790,d=-1,look=(-.74,.52))
    f.on(H,(488,Y),outside=True,lean=.17*(1-f.u()),emo='scared',look=(.76,-.72))
def alarm(f):
    trail(f)
    dist=885*f.u()
    axe(f,713+dist,gait(G,dist),'run')

cut('n1',shot(466,864,956,dash,SHORE,pan=(750,0,1),transition='in'),
    shot(782,809,1118,tree,SHORE,pan=(106,-25,.98)),
    shot(964,747,819,tree,SHORE,pan=(-68,-35,1.02),parallax='branch'),cues=['there she','she watches'])
cut('b1',shot(591,755,749,confession,SHORE))
cut('n2',shot(735,850,1020,confession,SHORE,push=1.08,tilt=-99),
    shot(760,702,482,lambda f:axe(f,790,f.t,d=-1,look=(-.74,.52),blink=max(0,1-abs(f.p-.62)/.045)),SHORE,push=1.06),cues=["you've never"])
cut('g1',shot(869,814,930,alarm,SHORE,pan=(885,0,1)))

def parade(f):
    f.live(lanterns=dict(x=220,y=735,count=18,spread=808,progress=.16*f.p))
    q=f.u(.06,.76)
    star(f,1260+110*q,Y-184*q*(1-q),1,'smile',(.84,-.48),_mq_air=True,
         no_shadow=True,lean=.09*sin(pi*q))
    f.put(1080,lambda c:oval(c,1260+110*q,Y,65,9,'173d6b',0,.35,False))
def split(f):
    q=.24*clamp(f.word('whip')/.13)+.76*f.u(.3,.94)      # lead: the first piece bursts exactly on the whip sound
    f.live(crack=(B.PATH,7/9*q) if q>.01 else 0)
    star(f,d=1,look=(0,.99))
def boots(f):
    f.live(crack=(B.PATH,7/9))
    star(f,d=1,look=(.6*(1-f.u()),.96),lean=.13*f.u())

cut('n3',shot(1230,893,897,parade),shot(1195,590,569,split,pan=(175,493,1),shake=.84),
    shot(1384,1060,422,boots,tilt=-208,pan=(29,0,.85)),cues=['it sounds','right between'])

def extras(f,mode='stand',count=14):
    f.live(crack=0 if f.id=='c07_g3' and f.s.shot.action.endswith(('a2','a5','a6')) else 1)
    def watching(c):
        for i in range(count):
            x=120+67*i
            y=659+39*sin(i*5)+27*(i%2)
            # Keep actors and tails readable against clean ice.
            if f.id.startswith('c07_g') and 547<x<1150:continue
            if f.id=='c07_b2' and x<829:continue
            procession(c,x,y,i,d=-1 if f.id not in ('c07_n4','c07_g2') else 1)
    f.put(41,watching)

def band(f):
    extras(f)
    f.put(Y,lambda c:T.hold(c,'TUBA','tuba',931,Y,f.t,-1,k,emo='surprise',
                            look=(-.96,0),props=dict(rot=-.24*f.u())))
def looming(f):
    axe(f,810,f.t,emo='neutral',glare=True)
    f.put(1080,lambda c:halo(c,794,780,366,379,'162144',.57))
    f.live(crack=1)
def panic(f):
    extras(f)
    for i,(x,y) in enumerate([(216,950),(393,998),(567,974),(739,994),(892,949)]):
        q=f.u(.22+i*.053,.91+i*.02)
        dist=(307-i*36)*q
        f.on(P.KIDS[15+i],(x-dist,y),'run' if q else 'idle',-1,
             t=gait(P.KIDS[15+i],dist,'run',-1,f.k(y)),emo='scared',
             face_yaw=.36-.94*f.u(.03*i,.25+.03*i))
cut('n4',shot(905,854,820,band),shot(922,859,1146,looming,push=1.10,tilt=-14),
    shot(701,805,904,panic,whip=V(456,804,870)),cues=['out of','so they'])

def mass(f):
    # Far ranks and a full front row converge on the same patch.
    q=f.u(.04,.96)
    def lights(c):
        rng=Random(71)
        for j in range(17):
            for i in range(22):
                x=95+43*i+rng.uniform(-25,25)+42*sin(j*.5)
                y=565+j*9+rng.uniform(-12,12)+14*sin(i*.69)
                x+=(877-x)*.51*q
                y+=q*(52+16*sin(i))
                r=(y-470)*.039
                oval(c,x,y-r*1.6,r,r*1.97,'283554',0)
                oval(c,x,y-4*r,r,r,'694454',0)
                B.lantern(c,x+r*1.5,y-4*r,r*4)
    f.put(36,lights)
    f.live(crack=1)
    def runners(c):
        for i in range(16):
            dist=(321-19*i)*q
            y=715+29*sin(i*7)+21*q
            procession(c,211+i*51+dist,y,i,dist/B.ppm(y)*5+i)
        for i in (2,5,1,9,7,3,6,0,8,4):
            y=789+36*sin(i*4)+15*q
            scale=B.scale(y)
            dist=(440-41*i)*q
            x=147+i*91+dist
            who=P.TOWN[(20,21,22,23,24,36,27,28,29,30)[i]]
            t=gait(who,dist,'run',1,scale)
            rig=P.person(c,who,x,y,t,1,scale,'run',emo='scared',
                         reach={'r':(.31,-.65)},elbows={'r':(.255,-.5)})
            B.carried_light(c,rig,B.ppm(y))
    f.put(40,runners)
    star(f,1590,d=-1,lean=.04*f.u())
def sink(f):
    b=f.u(.06,.94)
    f.live(crack=1,bend=b,lanterns=dict(x=590,y=750,spread=527,count=10,mode='stand'))
    def rim(c):
        pts=[(x,B.bend_y(x,851,b)) for x in range(562,1230,9)]
        stroke(c,pts,'193f6a',1+13*b,b)
        stroke(c,pts,'65ceda',1+5*b,b)
    f.put(48,rim)
cut('n5',shot(998,691,1900,mass,tilt=67),shot(922,791,834,sink,tilt=65),cues=['and slowly'])

def plea(f):
    extras(f)
    axe(f,705,f.t)
def drop(f):
    extras(f)
    q=ramp(f.word('drops')/f.s.length,0,.23)
    if f.word('drops')<0:axe(f,705,f.t)
    else:
        f.on(G,(705,Y),emo='scared',look=(.96,0),reach=T.arms(1,(.23,-.49+.11*q),(.25-.38*q,-.39)))
        f.put(Y+1,lambda c:T.axe_fall(c,705,Y,f.t,1,k,q))

def tremble(a,t):
    return {'l':(-.174+.016*a*sin(41*t),-.428+.015*a*cos(39*t)),
            'r':(.206+.016*a*sin(40*t),-.48+.016*a*sin(37*t))}
def girl(f,a=1,emo='scared',**opts):
    f.on(G,(705,Y),emo=emo,reach=tremble(a,f.T),**opts)
    f.put(Y-1,lambda c:T.axe_fall(c,705,Y,f.t,1,k,1))
def fear(f):
    extras(f,count=23)
    girl(f,look=(.97,.22*sin(6*f.p)))
def watch(f):
    extras(f)
    girl(f)
    q=f.u(.24,.68)
    f.on(H,(417,Y),outside=True,emo='sad',look=(.84,.52-.73*q),face_yaw=.52)
def join(f):
    extras(f)
    girl(f,look=(.9-1.8*f.u(.68,1),.31))
    dist=216*f.u(.04,.47)
    f.on(H,(280+dist,Y),'walk' if dist<216 else 'idle',t=gait(H,dist,'walk'),
         outside=True,emo='focused',look=(.87,-.72+.69*f.u(.62,.88)))
def shout(f):
    # Place the line to the left of the boy. The normal right-hand tail
    # would cut across the taller face behind his shoulder.
    def call(c):
        from filmkit import core
        import ifnlib as I
        r=f.s.rigs.pop(H)
        ln=f.s.shot.line
        n=core._aligned_visible(ln,f.T)[0]
        if not n:return
        x,y,radius=r['head']
        x,y=c.user_to_device(x,y)
        radius=abs(c.user_to_device_distance(radius,0)[0])
        c.save()
        c.identity_matrix()
        w,h=core._bubble_box(c,ln['text'])
        TOP.append(lambda c:I.bubble(c,ln['text'],n,36+w/2,y-1.44*radius-h/2,(x-.88*radius,y+.42*radius),6,*core._bubble_size()))
        c.restore()
    f.put(2260,call)
    extras(f)
    girl(f,look=(-.79,.51))
    f.on(H,(496,Y),d=-1,face_yaw=-.12,motion_yaw=-.13,emo='focused',outside=True,look=(.97,0),lean=.09,
         reach={'l':(-.24,-.55),'r':(.19,-.59)})
    for i,x in enumerate((872,1037)):
        f.on(P.KIDS[26+i],(x,930),d=-1,face_yaw=.46-.98*f.u(.05+i*.27,.53+i*.27),emo='surprise')

cut('g2',shot(827,734,623,plea))
cut('n6',shot(804,861,1163,drop,tilt=5,pan=(0,0,.91)),shot(857,728,709,fear,pan=(-87,0,.99),parallax='shoulder'),
    shot(717,887,348,fear),cues=['she needs more','and her hands'])
cut('n7',shot(537,778,785,watch,pan=(72,0,1)),shot(516,859,1026,join,pan=(81,0,.99)),cues=['you go'])
cut('b2',shot(733,692,1054,shout,shake=.58))

def breath(f):
    extras(f)
    girl(f,.66,look=(.83,-.1),lean=.045-.062*f.u(),blink=sin(pi*f.p)**8)
def count(f):
    breath(f)
    def light(c):
        for i,w in enumerate(('one','two','three','and','she')):
            a=ramp(f.word(w,int(w=='and'))/f.s.length,0,.065)
            q=ramp(f.word("stop")/f.s.length,-.18+i*.016,.04+i*.014)
            x=847+i*38+122*q
            y=797-235*q+8*sin(5*q+i)
            alpha=a*(1-q)
            halo(c,x,y,36,57,'ffc542',.58*alpha)
            for d in [-1,1]:
                stroke(c,[(x,y+15*(1-q)),(x+d*17*q,y-16+10*q*sin(q*16))],'fff4a3',7,alpha)
    f.put(1170,light)
cut('n8',shot(810,730,689,count,push=1.09),shot(880,712,764,count,tilt=-43),cues=['one'])

def listeners(f):
    for n,x,y in [('BROCK',1234,1055),('ZADIE',1412,1087),('OTIS',1322,1223),('HEAD',1565,986)]:
        if n=='HEAD' and not f.s.shot.action.endswith('a6'):continue
        f.on(n,(x,y),d=-1,look=(-.96,-.19+.48*f.u()*(n=='OTIS')),emo='sad' if n!='HEAD' else 'surprise')

def speaking(listener=None):
    def play(f):
        ln=f.s.shot.line
        from filmkit import core
        def words(c):
            import ifnlib as I
            n=core._aligned_visible(ln,f.T)[0]
            if not n:return
            for part in phrases(f.id,ln['text']):
                if n<=len(part):break
                n-=len(part)
            text=' '.join(part)
            x,y,r=f.s.rigs[G]['head']
            x,y=c.user_to_device(x,y)
            r=abs(c.user_to_device_distance(r,0)[0])
            c.save()
            c.identity_matrix()
            w,h=core._bubble_box(c,text)
            bx=min(1892-w/2,x+1.14*r+24+w/2)
            by=max(h/2+28,y-.34*r)
            TOP.append(lambda c:I.bubble(c,text,n,bx,by,(x+.92*r,y+.59*r),6,*core._bubble_size()))
            c.restore()
        f.put(2200,words)
        p=(f.T-ln['t0'])/(ln['t1']-ln['t0'])
        extras(f)
        girl(f,1-ramp(p,.11,.52),'scared' if p<.29 else 'sad' if p<.51 else 'focused' if p<.86 else 'neutral',
             look=(.94,.28*sin(13*p)),face_yaw=.38,mouth=core.speaking(f.s.shot,f.T))
        if listener=='TOBY':
            star(f,1590,emo='sad')
        elif listener in ('ZADIE','OTIS'):
            listeners(f)
        elif listener=='HEAD':
            listeners(f)
    return play
cut('g3',shot(847,785,737,speaking(),pan=(-20,3,1)),
    shot(1054,757,1036,speaking('ZADIE')),shot(842,717,574,speaking()),
    shot(856,746,690,speaking(),push=1.06),
    shot(1064,794,1044,speaking('OTIS')),shot(1115,774,1220,speaking('HEAD')),
    shot(1142,837,1360,speaking('TOBY')),shot(854,721,617,speaking()),
    cues=["i'm scared too","i'm scared all","but i've","and i know","on your","and slide","i'll stay"])

def listen(f):
    extras(f)
    for i,n in enumerate(('BROCK','OTIS','ZADIE')):
        f.on(n,(802+i*205,Y),d=-1,look=(-.91,-.28),emo='sad')
def rest(c,x,y):
    B.lantern(c,x,y-.15*B.ppm(y),B.ppm(y))
def lower(f,n,x,y,q):
    scale=f.k(y)
    def paint(c):
        if q>=1:
            T.seal(c,n,x,y,f.t,-1,scale,slide=False)
            return
        h=K.height(n,scale)
        # Shift the hips towards the heels while putting the weight on the wrists.
        a=K.CAST[n]['body']['leg_len_ratio']
        p=dict(emo='focused',lean=-q*1.355,root_y=(a-.118)*q,
               ankles=T.arms(-1,(-.075-(a-.125)*q,-.071),(.068-(a-.174)*q,-.086)),
               knees=T.arms(-1,(-.034-.15*q,-.233+.19*q),(.045-.2*q,-.25+.19*q)),
               reach=T.arms(-1,(.146+.34*q,-.41+.37*q),(-.12+.53*q,-.39+.35*q)),
               upright=True,face_roll=1.05*q,face_yaw=-.42)
        P.person(c,n,x,y,f.t,-1,scale,**p)
    f.put(y,paint)
def wave(f):
    for i in range(10):
        x,y=171+i%5*246+95*(i//5),716+125*(i//5)+13*sin(i)
        lower(f,P.KIDS[i],x,y,f.u(.24+.05*i,.52+.05*i))
        f.put(y+1,lambda c,x=x,y=y:rest(c,x+106,y))
    lower(f,'OTIS',907,Y,f.u(.03,.42))
    f.put(1100,lambda c:rest(c,1067,Y))
def prone(n):
    def paint(f):
        f.live(crowd=dict(mode='lie',positions=[(410+i*259,761+31*sin(i)) for i in range(6)]))
        f.put(Y,lambda c:T.seal(c,n,1000,Y,f.t,-1,k,slide=False))
        f.put(1100,lambda c:rest(c,1220,Y))
    return shot(962,999,740,paint)
def retreat(f):
    f.live(crack=1)
    for i in range(17):
        y=641+i//6*94+16*sin(i)
        x=170+(i%6)*(208+i//6*54)
        if x>1125:continue
        def glide(c,i=i,x=x,y=y):
            m=B.ppm(y)
            dist=1.6*m*f.u()
            stroke(c,[(x-dist,y),(x+m*.81,y)],'d6ffff',m*.054,.72)
            rest(c,x+.89*m,y+8)
            T.seal(c,P.KIDS[i+15 if i!=1 else 14],x-dist,y,f.t,-1,f.k(y),slide=False)
        f.put(y,glide)
    star(f,1590)
cut('n9',shot(1001,782,862,listen),shot(969,886,1313,wave,tilt=80),
    prone('HEAD'),prone('TUBA'),prone('BROCK'),shot(1170,801,1810,retreat,pan=(-196,0,1)),
    cues=['and then','bellies','the man','brock','and they start'])

def island(f,dx=85):
    f.live(crack=1,plate=(dx,.00067*dx))
    star(f,1590+dx,emo='sad',lean=.00067*dx+.036*sin(pi*f.p))
def point(f):
    island(f,0)
    f.on('ZADIE',(957,Y),emo='scared',reach={'r':(.17+.234*f.u(.04,.49),-.46-.18*f.u(.04,.49))},
         look=(.96,.12))
def drift(f):
    island(f,85*f.u())
cut('n10',shot(1060,816,806,point),shot(1538,992,1118,lambda f:island(f,0),push=1.1),
    shot(1527,990,1002,drift,pan=(61,9,.98)),cues=['one little','on a piece'])

def test(f):
    island(f)
    f.on(H,(945,Y),outside=True,look=(.95,.53),emo='sad')
    for who,x,a in [(G,1148,0),('BROCK',739,.49)]:
        q=f.u(a,a+.19)-f.u(a+.25,a+.45)
        f.on(who,(x,Y),emo='scared',lean=.109*q,look=(.88,.73),
             ankles={'l':(-.088,-.049),'r':(.089+.104*q,-.049)})
        f.put(46,lambda c,x=x,q=f.u(a,a+.19):B.crack(c,[(x+75,Y),(x+128,Y-32),(x+144,Y+8)],q))
def me(f):
    island(f)
    a=f.u(.19,.44)-f.u(.66,.86)
    f.on('BROCK',(739,Y),emo='sad',look=(.95,.38))
    f.on(G,(1148,Y),d=-1,emo='sad',look=(-.94,.4))
    f.on(H,(945,Y),outside=True,face_yaw=.49-.99*a,look=(.82-1.75*a,-.4+.97*f.u(.76,1)),
         emo='surprise' if f.p<.78 else 'smile',reach={'r':(.13,-.39-.246*f.u(.72,.98))})
cut('n11',shot(1203,864,1366,test,shake=.23),shot(940,754,965,me),shot(947,782,444,lambda f:f.on(H,(945,Y),outside=True,emo='smile',look=(.92,-.45),reach={'r':(.13,-.636)}),push=1.07),cues=['but you','and for'])

# His palms finish at the near edge. Toby sets off from the left half of his floe.
HIP=1110
def rescue(f):
    f.live(crack=1,plate=(85,.057))
def gait_crawl(f):
    return f.u()*189/(.112*K.height(H,k))*2*pi/5

def crawl(f):
    rescue(f)
    star(f,1511,emo='smile')
    f.put(Y,lambda c:T.seal(c,H,HIP-189,Y,gait_crawl(f),1,k))
def chain(f):
    # Recenter the set to leave room for the full leftward track. The chain stays fixed.
    f.put(Y,lambda c:T.chain(c,HIP+276,Y,f.t,1,k,n=8))
def school(f):
    # A wider field along the unbroken stretch towards town.
    def row(c):
        for i in range(9):
            rest(c,320+i*213,800+38*sin(i*3))
        T.chain(c,2240,Y,f.t,1,k,n=9)
    f.put(Y,row)
cut('n12',shot(1177,956,1028,crawl,pan=(189,0,.98)),shot(1248,984,740,chain,'bg_lake:night',pan=(-891,0,.94)),
    shot(1277,936,2190,school,'bg_lake:night',pan=(-86,0,.94)),cues=['greta holds','and behind'])

def answer(f):
    rescue(f)
    star(f,1511,emo='smile',look=(-.86,.53))
    def draw(c):
        ben=dict(emo='focused',look=(.94,-.67),face_roll=-1.4,**f.face(H,H))
        r=T.chain(c,HIP,Y,f.t,1,k,n=4,stretch=.63+.37*f.u(),ben=ben)[0]
        r['d']=1
        return r
    actor(f,H,draw)
cut('t1',shot(1437,881,879,answer))
cut('b3',shot(1402,935,812,answer))

def catch(c,f,x,q,pull=0):
    # Meet Toby's wrists low in front of the coat. Both sets of hands use
    # the same world-space contacts throughout the tow.
    a=ramp(q,.35,1)
    tx=x+250*(1.60-.485*q-pull)
    ty=Y-250*(1.47*q*(1-q)-.059*a)
    h=K.height(H,k)
    child=K.height('TOBY',k)
    bx=x-250*pull
    grips=T.arms(1,(.669+.032*a,-.04-.321*a),(.59+.048*a,-.04-.275*a))
    def wrist(label,rx,ry):
        u,v=grips[label]
        b=ramp(q,.69,1)
        return (rx*(1-b)+(tx-bx-h*u-8)/child*b,ry*(1-b)+(Y-ty+h*v-7)/child*b-.106*sin(pi*b))
    P.person(c,'TOBY',tx,ty,f.t,-1,k,emo='smile',look=(-.78,.55),no_shadow=True,
        lean=-.12+.23*a,reach=T.arms(-1,wrist('l',.293,-.64),wrist('r',.22,-.55)),
        ankles=T.arms(-1,(.06-.209*a,-.039-.059*a),(-.09-.143*a,-.039-.104*a)),
        knees=T.arms(-1,(.06-.036*a,-.2+.016*a),(-.09+.04*a,-.2+.032*a)),
        foot_roll=dict.fromkeys('lr',-.42*a),_mq_air=True)
    T.chain(c,x,Y,f.t,1,k,1,pull,6,ben=dict(emo='focused' if q<.8 else 'smile',
        look=(.79,-.78),face_roll=-1.40,head_x=-.099*a,
        reach=grips,elbows=T.arms(1,(.479,-.045),(.453,-.044))))

def jump(f):
    rescue(f)
    q=f.u(.03,1)
    f.put(Y,lambda c:catch(c,f,HIP,q))
    f.put(1094,lambda c:T.lantern(c,1422+122*q,924+165*q*q,250,True,f.t,-1,-q*1.48))
def pull(f):
    rescue(f)
    f.put(Y,lambda c:catch(c,f,HIP,1,2.28*f.u()))
    f.put(1098,lambda c:T.lantern(c,1544,1089,250,True,f.t,-1,-1.48))
def turnover(f):
    q=f.u(.12,.86)
    f.live(crack=1,plate=(85,.057,q))
    def floating(c):
        x,y=1422+66*q,1078+80*q
        # The rolling edge covers the shaft from the grip towards the star.
        length=166*(1-ramp(q,.22,.56))
        if length:
            stroke(c,[(x,y),(x+length,y+.091*length)],'975a33',5)
        T.lantern(c,x,y,250,True,f.t,1,-1.48+1.88*q,False)
    f.put(Y,floating)

def deep(f):
    ln=f.s.shot.line
    start=next(a for a,b,w in ln['words'] if w.lower()=='lantern')
    p=clamp((f.T-start)/(ln['t1']-start))
    def water(c):
        grad(c,0,0,2400,1350,'1d849d','060e2b')
        halo(c,1100,126,1071,1090,'52cee8',.42)
        rng=Random(707)
        for i in range(16):
            x=rng.randrange(114,2070)
            w=rng.randrange(30,165)
            poly(c,[(x,0),(x+w,0),(x+w-470,1350),(x-691,1350)],'93eff9',0,.033)
        for j in range(120):
            x=rng.randrange(230,2050)
            y=(rng.randrange(1280)-p*rng.randrange(46,220))%1280
            r=rng.uniform(.9,3.6)
            oval(c,x,y,r,r,'abedf3',0,.33,False)
        for i in range(10):
            x=i*240
            y=219+41*sin(i*5)
            poly(c,[(x-20,0),(x+240,0),(x+240,y-9),(x+41,y+42),(x-20,y)],'75c7d4',0)
            stroke(c,[(x,y),(x+44,y+41),(x+201,y)],'c6f5f4',8,.74)
        x=1210+68*sin(5*p)
        y=383+649*p
        for j in range(9):
            q=(p*2.6+j/9)%1
            xx=x+31*sin(j*5+p*8)+63*q
            yy=y-q*319
            if yy>270:oval(c,xx,yy,4+j%4,5+j%4,'a6f3f9',0,.45*(1-q),False)
        c.save()
        c.push_group()
        size=630*(1-.85*p)
        halo(c,x,y,size*.99,size*.78,'f49c33',.49)
        T.lantern(c,x,y,size,True,p,-1,.53*sin(p*8),False)
        c.pop_group_to_source()
        c.paint_with_alpha(1-ramp(p,.87,1))
        c.restore()
    f.put(2000,water)
cut('n13',shot(1432,911,868,jump,tilt=-22),shot(1121,941,1195,pull,pan=(-570,0,1),shake=.12),
    shot(1618,1104,768,turnover,shake=.57),shot(1200,675,1900,deep,locked=True),
    shot(1200,675,1900,deep,locked=True),cues=['and four','behind you','lantern','a little gold'])

def ashore(f):
    f.put(Y,lambda c:catch(c,f,1536,1,2*f.u()))
def hug(f):
    for i in range(11):
        x=747+139*i
        y=618+28*sin(i*37)
        f.put(y,lambda c,x=x,y=y:rest(c,x,y))
    lift=f.u(.03,.46) if f.s.shot.action.endswith('n14_a2') else 1
    t=.19*lift
    def hold(c):
        g,b,toby=T.carry(c,1030,Y,t,1,k,ankles=T.arms(1,(.112,-.051),(-.112,-.051)),
                         knees=T.arms(1,(.118,-.232),(-.116,-.232)),
                         root_y=.109*(1-lift),
                         reach=T.arms(1,(.294,-.496+.176*(1-lift)),(-.294,-.496+.122*(1-lift))),
                         blink=lift if f.id=='c07_n14' else 1-f.u(.06,.36),
                         **f.face(G,G))
        g['d']=1
        f.s.rigs.update(BEN=b,TOBY=toby)
        if f.id!='c07_g4' or f.T<f.s.shot.line['t1']:
            f.s.rigs[G]=g
    f.put(Y,hold)
def clock(f):
    def tower(c):
        x,y=1170,657
        box(c,837,234,666,1140,'9e5043',6,8)
        for i in range(14):
            stroke(c,[(846,278+72*i),(1494,278+72*i)],'733c42',6)
        poly(c,[(713,300),(1170,29),(1627,300)],'2f3f60',9)
        stroke(c,[(713,300),(1170,29),(1627,300)],'defaff',33)
        for r,col in [(301,'35253d'),(278,'d39145'),(256,'fff1ac')]:
            oval(c,x,y,r,r,col,5)
        for i in range(60):
            a=i*pi/30
            def pt(r):return (x+r*sin(a),y-r*cos(a))
            stroke(c,[pt(232),pt(192 if i%5==0 else 218)],'462b39',11 if i%5==0 else 4)
        stroke(c,[(x,y),(x-23,y-208)],'593947',11)
        stroke(c,[(x,y),(x-1,y-135)],'2b2435',21)
        oval(c,x,y,17,17,'b47437',4)
        halo(c,x,y,479,468,'ffbb43',.21)
    f.put(1510,tower)
cut('n14',shot(1589,954,1192,ashore,SHORE,pan=(-500,0,1)),
    shot(1030,873,1124,hug,SHORE,tilt=-34),shot(1027,756,721,hug,SHORE),
    shot(1170,657,1372,clock,'bg_lake:night',push=1.08),
    cues=['and there','she doesn\'t','it\'s one minute'])
cut('g4',shot(1164,753,1008,hug,SHORE,transition='out'))

# This is a pan down a standing child, then up from his boots. The chain
# track deliberately crosses faces to show the next hand-to-boot grip.
WAIVE={
    # Start on the wheel and split in the ice, then reveal Toby.
    'EMPTY_EDGE':{'c07_n3_a2'},
    # Ellipsis from the prone tow to standing up to lift both boys.
    'CUT_JUMP':{'c07_n14_a2'},
    'HEAD_EDGE':{'c07_n3_a2','c07_n3_a3','c07_n12_a2'},
    # Four glides on bellies, including the two successive pulls. No walking.
    'SLIDE_NO_STEPS':{'c07_n9_a6','c07_n12_a1','c07_n13_a2','c07_n14_a1'},
}
# Changes of viewpoint: crowd ranks and the wider chain use local origins.
# The shore pickup follows the tow after Greta has stood up.
NEW_TIME={'c07_n12_03','c07_g2_01','c07_n9_01','c07_n9_02','c07_n14_02','c07_b2_01','c07_n8_01'}
