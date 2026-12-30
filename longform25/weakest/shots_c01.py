"""Autumn noon. One hand, one truck, one crane, one door that says PULL."""
from we_kit import *
from la_hands import grasp
G=globals()
STREET='we_street:day+truck'
SQUARE='we_square:day'
LEAD=M.lead(1)[0]
def tyre(f):return 712+5*sin(2*f.t),626
def strong(f,z=1040,**pose):
    """He only says hello. The wheel of the hanging truck stands on his round hand."""
    def hello(c):f.s.rigs['BEN']=T.hello(c,618,1040,f.t,tyre=tyre(f),**pose)
    f.put(z,hello)
def mobile(c,x,y,h,back=True,tilt=0):
    """A phone upright in a hand: grip in the middle of its lower half."""
    c.save();c.translate(x,y);c.rotate(tilt)
    box(c,-.27*h,-.78*h,.54*h,h,'2d3048',.09*h,max(2,.03*h))
    if back:oval(c,-.13*h,-.65*h,.06*h,.06*h,'9adcf0',1)
    else:box(c,-.22*h,-.72*h,.44*h,.86*h,'a7e4f5',.04*h,1)
    c.restore()
def filming(c,r):
    x,y=r['hands']['r'];mobile(c,x,y,.17*r['h'],False,.05)
def fans(f,places,seed=3,view='back',**kw):
    """People of the town with a phone in the raised hand."""
    q=dict(reach={'r':(.17,-.93),'l':(-.15,-.36)},emo='happy',view=view);q.update(kw)
    f.town(places,seed=seed,after=lambda i:(lambda c,r:(filming(c,r),grasp(c,r['who'],r,'r')) if 'who' in r else filming(c,r)),**q)

# ---- the truck
def opening(f):
    from we_placesB import house,tree_round,leaves,N
    def skyline(c):
        # Lower the distant roofline and treetops while keeping the curb fixed.
        c.save()
        c.rectangle(0,0,2400,830)
        c.clip()
        grad(c,0,0,2400,830,'478fd8','fff6d8')
        for i in range(4):
            N.cumulus(c,490*i,290+80*sin(i*5),610,118,'day',15+i,.8)
        for i in range(13):
            oval(c,185*i,842,270,145+24*sin(i),'94b5c0',0)
        c.translate(0,830)
        c.scale(.46,.46)
        for i in range(20):
            h=235+70*sin(12*i)
            house(c,267*i-125,-h,255,h,i%10,False)
            tree_round(c,i*267+90,0,.84+.1*sin(i),i,leaves)
        c.restore()
        tree_round(c,70,930,2.76,24,leaves)
    f.put(40,skyline)
    strong(f)

def hero(f):strong(f)
def crowd(f):
    strong(f)
    fans(f,[(40,1290),(255,1215),(850,1300),(1110,1285),(1350,1215)])
def lens(f,c):
    """What everybody sees: the picture in the phone, REC, more and more hearts."""
    blur(c,'f7a44b','ffe0a3')
    c.save();c.translate(960,560);c.rotate(.012*sin(f.t*5))
    box(c,-800,-450,1600,900,'2b2e45',70,9)
    box(c,-735,-388,1470,776,'69c7ef',26,4);c.rectangle(-735,-388,1470,776);c.clip()
    grad(c,-735,-388,1470,776,'3f98e2','c9eefd')
    for x,y,r in [(-640,250,210),(-420,320,170),(520,300,220),(700,210,190)]:oval(c,x,y,r,.8*r,'f08a2a',0)
    rect(c,-735,300,1470,120,'e0a477')
    c.save();c.translate(-330,356);c.scale(.86,.86);c.translate(-618,-1040)
    T.truck(c,712+5*sin(2*f.t)+180,626,.70,1)
    T.hello(c,618,1040,f.t,tyre=tyre(f));c.restore()
    c.restore()
    if int(f.t*2.4)%2==0:oval(c,1470,236,22,22,'ff3148',0)
    label(c,'REC',1560,252,48,'ffffff')
    for i in range(7):
        q=(f.p*1.5+i*.31)%1;x=1500+60*sin(9*q+i);y=880-640*q;s=30*(1-.4*q)
        for j in (-1,1):oval(c,x+j*.48*s,y,.55*s,.55*s,'ff4a67',0,1-q)
        poly(c,[(x-.98*s,y+.18*s),(x+.98*s,y+.18*s),(x,y+1.25*s)],'ff4a67',0,1-q)
    for d in (-1,1):palm(c,960+d*842,690,6.2,skin='c98a5e')
line(G,'c01_n1',S(STREET,V(1010,560,1560),opening,push=1.16,tilt=17,live=dict(reveal=0),transition=False),
     S(STREET,V(790,715,760),hero,push='fast',live=dict(reveal=0)),
     S(STREET,V(900,760,1130),crowd,pan=(-60,0,.72),live=dict(reveal=0)),
     ins(lens),cues=['with','and everybody','filming'])

# ---- the crane
def found(f):
    strong(f)
    fans(f,[(130,1240),(400,1310)])
def cable(f):strong(f)
def driver(f):strong(f)
def wilt(f):
    u=f.u(.30,.62)
    x,y=618,1040;H=K.height('BEN',1)
    a=((712-x)/H,(626-y)/H+.034)
    f.on('BEN',(x,y),k=1,root_y=.042*(1-u),look=(.8-.5*u,-.88+.9*u),face_yaw=.36,emo='smile' if u<.5 else 'sad',shrug=-.039*(1-u),motion_yaw=.2,
         mouth=0,reach=T.arms(1,(a[0]+.02*sin(pi*u),a[1]*(1-u)-.36*u),(-.14,-.36)),elbows={LEAD:(.179+.02*u,-.79*(1-u)-.50*u)})
line(G,'c01_n2',REVEAL(paint=lambda f:None),
     S(STREET,V(985,300,950),cable,tilt=165,pan=(140,0,.80),live=dict(reveal=1)),
     S(STREET,V(1790,640,760),driver,whip=V(820,760,900),live=dict(reveal=1)),
     S(STREET,V(740,775,820),wilt,pan=(0,14,1.02),live=dict(reveal=1)),
     cues=["it's right",'you only','to say'])

# ---- the door
def struggle(f,**pose):
    def draw(c):
        slip=26*((f.t*1.35)%1)**2
        f.s.rigs['BEN']=T.push(c,1478-slip*.35,950,f.t,1,.93,draw=False,**{**f.face('BEN','BEN'),**pose})
        x,y,r=f.s.rigs['BEN']['head'][:3]
        for i in range(3):
            q=(f.t*1.1+i*.33)%1
            oval(c,x-(.9+.5*q)*r,y-(.55-.5*i*.4)*r+.8*r*q*q,.07*r,.10*r,'a5e6fb',2,1-q)
    f.put(974,draw)
def shoes(f):
    H=K.height('BEN',.93)
    def draw(c):
        u=(f.t*1.15)%1
        s=70*smooth(u)*(1-ramp(u,.86,1))
        for j in range(3):stroke(c,[(1090+30*j,972+13*j),(1270-20*j,972+13*j)],'8c5a57',4,.35)
        f.s.rigs['BEN']=T.push(c,1478,950,f.t,1,.93,draw=False,
            ankles=T.arms(1,(.096-s/H,-.0385),(-.108-(70-s)*.6/H,-.0385-.03*sin(pi*ramp(u,.86,1)))))
        for i in range(5):
            q=(u+i*.2)%1
            oval(c,1090-120*q+20*i,962-34*q,17*(1+q),12*(1+q),'e9c6b5',0,.45*(1-q))
    f.put(974,draw)
def cheek(f):
    struggle(f,face_yaw=.95,lean=.27+.02*sin(24*f.t),emo='focused',mouth=0,head_overlay=red)
def red(c):
    c.save();c.scale(.01,.01)
    for j in (-1,1):halo(c,44*j,30,66,50,'ff3a1c',.62)
    c.restore()
line(G,'c01_n3',DOOR(push=1.12),
     S(SQUARE,V(1250,930,560),shoes,pan=(-46,0,1.02)),
     S(SQUARE,V(1478,400,470),lambda f:None,tilt=60,live=dict(minute=lambda f:8+5*(int(f.p*5.6)/5+.2*ramp(f.p*5.6%1,.55,.95)))),
     S(SQUARE,V(1330,655,640),cheek,push='fast',shake=.55),
     cues=["you're the","you've been",'for five'])
def sister(f):
    u=f.u(.05,.5)
    f.on('ROSIE',(1055,1040),k=.98,emo='smile' if f.word('it')>0 else 'neutral',lean=.17*u,look=(.8,-.25),face_yaw=.5,motion_yaw=.5,
         reach={'r':(.2+.05*u,-.40-.24*u),'l':(-.13,-.36)})
    struggle(f)
def easy(f):
    u=f.u(.16,.62)
    f.on('BEN',(1105,975),k=.93,lean=.12*(1-u),emo='surprise' if u>.25 else 'focused',look=(.8,-.1),face_yaw=.6,
         reach=T.arms(1,(.24-.09*u,-.52+.14*u),(-.12,-.36)))
    f.on('ROSIE',(1305,1015),k=.96,d=1,emo='smile',look=(-.8,-.1) if u>.6 else (.7,-.2),face_yaw=.4-.8*f.u(.55,.8),motion_yaw=.6,
         reach={'r':(.25-.02*u,-.56),'l':(-.13,-.36)})
line(G,'c01_r1',S(SQUARE,V(1012,735,1250),sister,pan=(0,0,1.04)),
     S(SQUARE,V(1478,560,420),lambda f:None,push=1.22,dlg=False),
     S(SQUARE,V(1330,740,1010),easy,dlg=False,live=dict(door=lambda f:f.u(.16,.62))),cues=["it says",'pull'])

# ---- famous
def views(f,c):
    wood(c)
    n=int(2000000*f.u(.05,.72)**2)
    box(c,560,96,1160,900,'e8515a',40,5,0) if False else None
    # a plate with a sandwich, one bite gone
    oval(c,392,600,300,262,'fff7ea',7);oval(c,392,596,214,184,'f1e2cd',3)
    for y,h,col in [(660,58,'e8a758'),(632,30,'7cc154'),(612,28,'e4543f'),(590,24,'ffd45c'),(524,72,'edb163')]:box(c,235,y,316,h,col,24,5)
    # the phone, lying flat
    c.save();c.translate(1190,540);c.rotate(.035)
    box(c,-640,-372,1280,744,'2b2e45',66,9);box(c,-586,-322,1172,644,'3f98e2',22,3)
    c.rectangle(-586,-322,1172,644);c.clip()
    grad(c,-586,-322,1172,644,'3f98e2','c9eefd')
    for x,y,r in [(-520,210,190),(520,190,220),(330,260,150)]:oval(c,x,y,r,.8*r,'f08a2a',0)
    rect(c,-586,230,1172,120,'e0a477')
    c.save();c.translate(-330,292);c.scale(.72,.72);c.translate(-618,-1040)
    T.truck(c,712+5*sin(2*f.t)+180,626,.70,1);T.hello(c,618,1040,f.t,tyre=tyre(f));c.restore()
    box(c,-20,150,590,150,'20243a',30,0,.9)
    label(c,f'{n:,}',275,236,88,'ffffff');label(c,'views',275,284,36,'ffdf9a')
    c.restore()
def famous(f):
    """The whole square holds the same picture. He walks through and nobody sees him."""
    f.town([(560,1010),(820,1035),(1430,1015),(1690,1045)],seed=5,d=lambda i:1 if i%2 else -1,emo='happy',look=(.3,.55),
           reach={'r':(.17,-.50),'l':(-.06,-.45)},arms_front=True,after=lambda i:(lambda c,r:(mobile(c,r['hands']['r'][0],r['hands']['r'][1],.15*r['h'],True))))
    f.walk('BEN',860,1500,1120,emo='surprise',look=(.5,-.2))
def hoist(f):
    u=f.u(.05,.86)
    for i,(x,d) in enumerate([(430,1),(1970,-1)]):
        w=P.TOWN[(4,9)[i]]
        pull=.05*sin(6*pi*u)
        def rope_(c,r,x=x,d=d):
            a,b=r['hands']['l'],r['hands']['r'];X=x+d*150
            stroke(c,[(X,300),(min(a,b,key=lambda q:q[1])),(max(a,b,key=lambda q:q[1])),(x-d*30,1090)],'8d5a36',9)
            for h in 'lr':grasp(c,w,r,h)
        f.on(w,(x,1095),d=d,emo='focused',look=(.5*d,-.9),name=f'W{i}',lean=-d*.06,arms_front=True,after=rope_,
             reach=T.arms(d,(.2,-.80+pull),(.2,-.60-pull)))
def small(f):
    f.on('BEN',(1200,1105),emo='surprise',look=(.0,-1),mouth=0,reach={'l':(-.14,-.36),'r':(.14,-.36)})
    f.on('ROSIE',(1395,1120),d=-1,emo='sad',look=(-.7,-.35),reach={'l':(-.14,-.40),'r':(.12,-.42)},arms_front=True)
line(G,'c01_n4',ins(views,push=1.06),
     S(SQUARE,V(1180,800,1240),famous,pan=(110,0,1.03)),
     S('we_street:dusk+sign',V(1200,680,2060),hoist,tilt=-60,live=dict(hoist=lambda f:f.u(.05,.86))),
     S('we_street:dusk+sign',V(1200,265,1330),small,tilt=338,pan=(0,0,.64),live=dict(hoist=1)),
     cues=['have seen','by dinner','home'])

# ---- the promise
def follow_drop(u,t):
    from we_placesA import drop
    p=u/(82/30)
    x,y,angle=drop(.42*ramp(p,.08,.95))
    lead=1-ramp(p,0,.58)
    return x-140*lead-30*sin(angle),y-24+96*lead

def snap(f):
    def bits(c):
        u=f.u(.42,.95)
        if u<=0:return
        for i in range(9):
            a=-2.5+i*.62
            q=.18+u;oval(c,552+330*q*cos(a)*(1+.2*(i%3)),258+260*q*sin(a)+200*u*u,8,8,'ffd166',2,1-u)
    f.put(3000,bits)
def later(f):
    f.town([(560,1180),(820,1240),(1580,1240),(1850,1180)],seed=9,emo='scared',d=lambda i:1 if i<2 else -1,look=lambda i:(.7 if i<2 else -.7,0))
    u=f.u(.12,.5)
    f.on('BEN',(1200,1140),k=1.06,scarf=True,face_yaw=-.5+.5*u,look=(-.7+.7*u,-.1),emo='scared' if u>.5 else 'smile',mouth=0,
         reach={'l':(-.14,-.36),'r':(.14,-.36)})
line(G,'c01_n5',S('we_valley:day+break','wheel',snap,push=1.18,live=dict(split=lambda f:f.u(.40,.62),drop=0)),
     S('we_valley:day+break',V(1060,418,700),lambda f:None,track=follow_drop,pan=(0,0,3.46),shake=.65,live=dict(close_cable=True,riders=dict(alarm=True,rosie=dict(emo="scared",mouth=.84),pip=dict(emo="surprise",mouth=.9)),drop=lambda f:.42*f.u(.08,.95))),
     S('we_valley:day','cabin',lambda f:None,push=1.14,live=dict(swing=lambda f:.05*sin(f.t*3),riders=lambda f:dict(rosie=dict(emo='scared',mouth=.5+.4*sin(f.t*17)),pip=dict(emo='surprise',mouth=.5+.4*sin(f.t*13)),t=f.t))),
     S('we_square:day+rescue',V(1200,850,1500),later,push='fast',transition='out',live=dict(balloon=True)),
     cues=['with thirty',"and they're",'for you'])
# Looked at every one: the camera tilts from the cable, the driver or the sign down to him, so heads come in from the edge;
# n1_04 is an insert (the phone), its 'sofa' belongs to the empty sheet behind it.
WAIVE={'HEAD_EDGE':{'c01_n2_02','c01_n2_03','c01_n4_04'},'ON_PROP':{'c01_n1_04','c01_n4_01'}}
# After the full check, looked at in large pictures: heads touch the edge for 1-3 frames of a whip, a run or a shake; short bubble tails;
# everybody pulls or falls together, so arms and places change at the cut; 14 frames of one far helper twice in a moving crowd.
for _r,_s in {'TAIL_BEHIND': ['c01_r1_01'], 'EYELINE': ['c01_r1_03']}.items():WAIVE[_r]=set(WAIVE.get(_r,()))|set(_s)
