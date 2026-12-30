"""Four o'clock. World anchor for iron and paper is (1200,926)."""
from wk_kit import *
G=globals()
HOME='wk_kitchen:day+birthday'
def kitchen(view,paint,**kw):
    def play(f):
        B.kitchen_live(lambda z,draw:f.put(z,draw) if z!=1130 else None,f.t,'day','birthday',on=None,homework=False)
        paint(f)
    return S(HOME,view,play,flat=True,**kw)

def IN(v,paint,k=1.34,**kw):
    """starts wider, drives in to the framing v"""
    return kitchen((v[0],v[1],v[2]/k),paint,push=k,**kw)

def tabletop(c,t,dy=0,paper=True,iron=True):
    c.save()
    c.translate(0,dy)
    B.table(c,False)
    B.cake(c,1510,926,184,t)
    if paper:B.paper(c,1200,920,300)
    if iron:B.anvil(c,1200,926,248)
    c.restore()

def group(mode):
    def scene(f):
        u=f.u(.08,.83)
        lift=mode=='lift'
        dy=-62*u if lift else 0
        for who,x,d in [('GRANDMA',701 if lift else 953,1),('MOM',1700 if lift else 1434,-1),
                        ('DAD',1670,-1),('ROSIE',750,1),('BEN',1190,1)]:
            if lift and who!='GRANDMA' and who!='MOM':continue
            if mode=='flex':x={'GRANDMA':838,'MOM':1546,'DAD':2050,'ROSIE':350}.get(who,x)      # room for his elbows
            p=dict(emo='happy',look=(d*.5,.55),motion_yaw=d*.38,lean=d*.1*u)
            if lift:
                p.update(reach={a:(d*(.15+i*.1), (965+dy-1130)/K.height(who,f.k(1130))) for i,a in enumerate('lr')})
            if mode=='tap' and who=='GRANDMA':p.update(reach={'r':(.39,-.71+.045*sin(f.p*pi*3))})
            if who=='BEN':
                p.update(motion_yaw=0,lean=0,root_y=.05*(1-u))
                if mode=='flex':p.update(reach={'r':(.25,-.68-.14*u),'l':(-.25,-.68-.14*u)},elbows={'l':(-.33,-.54),'r':(.33,-.54)})
            f.on(who,(x,1130 if lift else 1090),d=d,**p)
        f.put(1140,lambda c:tabletop(c,f.t,dy))
    return scene

def ring(f,c):
    wood(c)
    box(c,246,148,1428,804,'e9ab68',80,14)
    B.paper(c,960,580,630)
    B.anvil(c,960,659,550)
    B.cake(c,1490,779,292,f.t)
    for i,who in enumerate(('BEN','MOM','DAD','ROSIE','GRANDMA')):
        c.save()
        c.translate(960,540)
        a=2*pi*i/5
        c.translate(638*sin(a),-(373 if i==0 else 275)*cos(a))
        c.rotate(a+pi)
        P.person(c,who,0,510+21*f.u(),f.t,1,660/K.height(who),emo='happy',look=(0,-.8),motion_yaw=0)
        c.restore()

def siblings(f,c):
    P.person(c,'ROSIE',284,1380,f.t,1,3.13,emo='neutral',motion_yaw=.42,
             look=(.69,.94),lean=.055*f.u(.16,.86))
    P.person(c,'BEN',960,1420,f.t,1,2.94,emo='happy',motion_yaw=0,look=(0,.6))

line(G,'c01_n1',ANVIL(behind=siblings,pan=(-14,-6,1.04)),kitchen(V(1190,780,1180),group('all'),push=.74),
     ins(ring,push=1.06),cues=['and','around'])

def tick(f):
    f.live(h=15,m=58+2*f.u(.13,.55),on=None,homework=False)
line(G,'c01_n2',IN(V(1130,800,1290),group('tap'),1.36),
     IN(V(1195,755,950),group('flex'),1.30),
     S(HOME,V(690,365,492),lambda f:None,tilt=-65,push=1.24,live=dict(h=15,m=58)),
     IN(V(1200,855,1500),group('lift'),1.36),cues=['gets','at exactly','she did'])

def flush(c):
    c.save(); c.scale(.01,.01)
    for j in (-1,1):halo(c,39*j,39,61,43,'ff2612',.76)
    c.restore()

def tears(c):
    for j in (-1,1):
        stroke(c,[(j*.39,.31),(j*.41,.76)],'93dafa',.078)
        oval(c,j*.41,.79,.063,.082,'e8fbff',0)

def pull(mode):
    def scene(f):
        grip=f.u(.04,.65) if mode=='grab' else 1
        u=0 if mode=='grab' else f.u(.06,.85) if mode=='strain' else 1
        h=K.height('BEN',f.k(1130))
        x=1075-25*u
        def draw(c):
            # Side angle: show knees and soles below the edge of the table.
            B.table(c,False)
            B.paper(c,1200,920,300)          # lies on the table, behind his hoodie
            r=P.person(c,'BEN',x,1130,f.t,1,f.k(1130),motion_yaw=.75,face_yaw=.48,
                emo='angry' if u else 'focused',look=(.8,.62),head_overlay=flush if u else None,
                lean=.20-.12*u+.018*u*sin(f.p*48),root_y=.074-.078*u,
                ankles={'l':(-.12-.14*u,-.0385),'r':(.18,-.0385)},
                knees={'l':(.04-.17*u,-.18),'r':(.24-.13*u,-.2)},
                reach={a:((1200+j*48-x)/h,(851-1130)/h+.16*(1-grip)) for a,j in zip('lr',(-1,1))})
            B.cake(c,1510,926,184,f.t)
            B.anvil(c,1200,926,248)
            for a in 'lr':grasp(c,'BEN',r,a)
        f.put(1140,draw)
        if mode in ('grab','strain','cry'):
            f.on('GRANDMA',(827,1090),emo='cry' if mode=='cry' else 'happy',motion_yaw=0,face_yaw=0,arms_front=True,reach={a:(j*.153,-.735+.028*sin(f.p*14+j)+(.16 if mode!='cry' else 0)) for a,j in zip('lr',(-1,1))},head_overlay=tears if mode=='cry' else None)
    return scene
line(G,'c01_n3',S(HOME,V(690,330,470),tick,push=1.30),
     kitchen(V(1030,776,958),pull('grab'),push='fast'),
     IN(V(1070,876,1110),pull('strain'),1.34,shake=.72),
     kitchen(V(1050,745,805),pull('cry'),whip=V(932,750,692)),cues=['you grab','you pull',"grandma's"])
line(G,'c01_n4',FACE(push=1.24))

def rescue(phase):
    def scene(f):
        up=[0,f.u(.08,.95),1,1,1-f.u(.12,.78),0][phase]
        slide=[0,0,f.u(.1,.93),1,1,1][phase]
        straight=f.u(.12,.88) if phase==4 else float(phase==5)
        h=K.height('ROSIE',f.k(1100))
        x=1370
        ax=1200+9*up
        ay=926-281*up
        px=1343+105*slide
        py=916-113*slide-12*sin(pi*f.p)*(phase==0)
        if phase==5:
            # Reach below the far edge, lift onto the table, shove and release.
            fetch=f.u(0,.12)
            setdown=f.u(.12,.31)
            shove=f.u(.32,.59)
            catch=f.u(.48,.66)
            raise_box=f.u(.67,.94)
            bx=1342-111*shove-217*f.u(.51,.66)
            by=1010-80*setdown-73*sin(pi*setdown)
            rx=1266+76*fetch-111*shove-29*f.u(.51,.55)+98*f.u(.55,.9)
            ry=854+72*fetch-80*setdown-73*sin(pi*setdown)-27*f.u(.59,.9)
            bh=K.height('BEN',f.k(1100))
            straight=1-.57*f.u(0,.39)+.57*raise_box
            hand=((1014-945)/bh,(851+18*sin(pi*catch)-5*catch-67*raise_box-1100)/bh)
        f.on('BEN',(945,1100),emo='sad' if phase==0 else 'sad' if phase==5 and catch>.8 else 'shock',look=(.9,.48-.89*up),
             lean=.08*(1-straight),root_y=.11*(1-straight),motion_yaw=.45,
             **(dict(arms_front=True,elbows={'r':(.12,-.48)}) if phase==5 else {}),
             reach={'r':hand if phase==5 else (.24,-.42),'l':(-.12,-.4-.12*straight)})
        f.on('ROSIE',(x,1100),d=-1,look=(-.6 if slide<1 else .68,.55),motion_yaw=-.18,
             elbows={"r":((1421-x-10*slide)/h,(854-5*slide-1100)/h)} if phase<=2 else {"l":(-.14,-.63+.09*shove)} if phase==5 else {},
             root_y=.07*(1-up)*(1-straight),reach={'l':((rx-x)/h,(ry-1100)/h) if phase==5 else ((ax+66*(1-up)-x)/h,(ay+6-78*(1-up)-1100)/h),   # on the table: on the side of the anvil, never a ball under it
             'r':((px-x)/h,(py-1100)/h)},arms_front=True)
        def front(c):
            tabletop(c,f.t,paper=False,iron=False)
            rb,rr=(f.s.rigs[n] for n in ('BEN','ROSIE'))
            c.save()
            c.translate(px,py)
            c.rotate(-.33*slide)
            # Pivot the page about the grasp, keeping a hairline when edge-on.
            width=1-1.64*slide if phase==2 else 1-.36*slide
            c.scale(width if abs(width)>.012 else .012,1+3*slide)
            B.paper(c,-143+(16 if phase==2 else 270)*slide,4,300)
            c.restore()

            B.anvil(c,ax,ay,248)
            if phase<=2:
                _,el,wr,_=rr["arms"][1]
                stroke(c,[el,wr],"773f59",.071*h)
                stroke(c,[el,wr],"ee7fb0",.061*h)
            if phase==5:
                hx,hy=rb['hands']['r']
                c.save()
                if setdown<.5:
                    c.rectangle(0,0,2400,878)
                    c.clip()
                if catch==1:
                    bx_now,by_now=hx,hy+84
                else:
                    bx_now,by_now=bx,by
                T.lunchbox(c,bx_now,by_now,122)
                _,el,wr,_=rr['arms'][0]
                stroke(c,[el,wr],'773f59',.071*h)
                stroke(c,[el,wr],'ee7fb0',.061*h)
                grasp(c,'ROSIE',rr,'l')
                c.restore()
                grasp(c,'BEN',rb,'r')
                grasp(c,'ROSIE',rr,'r')
            else:
                for a in 'lr':grasp(c,'ROSIE',rr,a)
        f.put(1140,front)
    return scene
line(G,'c01_r1',IN(V(1220,807,983),rescue(0),1.36))
line(G,'c01_n5',IN(V(1230,791,942),rescue(1),1.32,tilt=-98),
     IN(V(1260,741,936),rescue(2),1.36),IN(V(1260,724,969),rescue(3),1.32),cues=['with','and takes'])

def audience(c):
    p=0
    index=0
    for row in range(2):
        for i in range(12):
            x=i*166+22+row*73
            if 649<x<1300:continue
            who=P.TOWN[index]
            index+=1
            P.person(c,who,x,1010+row*120+24*sin(i),p,1,.94+.09*row,view='back',no_shadow=True)
    c.save();c.translate(0,99);foreground(c,'seats');c.restore()

def roof(f):
    k=f.k(1100)
    f.live(state=1,contact=T.beam_contact(1100,k,1),crack=1)
    def draw(c):
        T.support(c,1200,1100,f.t,1,k,1,draw=False)
        r=T.beside(c,982,1100,f.t,1,k,outside=True,lean=.22+.025*sin(f.p*14),reach={'l':(-.11,-.35),'r':(.15,-.35)})
        T.lunchbox(c,992,970+2*sin(f.p*37),138,'open')
        for a in 'lr':grasp(c,'BEN',r,a)
    f.put(1101,draw)
RINK='wk_rink:night+held'
line(G,'c01_n6',IN(V(1230,764,1150),rescue(4),1.34),
     kitchen(V(1190,783,1040),rescue(5),pan=(-92,-15,1.16)),
     S(RINK,V(1200,541,2200),roof,'wide',tilt=189,parallax=audience),
     S(RINK,V(1090,811,943),roof),S(RINK,V(1087,790,807),roof,transition='out'),
     cues=['you got','and in',"and you'll",'with'])

# Aerial insert uses five rotated local coordinate systems, unrelated to plate floor or depth.
WAIVE={'FEET_OFF_FLOOR':{'c01_n1_03'},'DEPTH_SCALE':{'c01_n1_03'}}
# n2_02 looked at in large pictures: a close picture of Ben with Grandma and Mom beside him; Dad and Rosie stand outside of it.
WAIVE['CUT_JUMP']=set(WAIVE.get('CUT_JUMP',()))|{'c01_n2_02'}
