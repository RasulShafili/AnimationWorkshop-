"""The best secret. All cues are relative to the approved read."""
import math
import lp_kit as q
from lp_kit import Frame, cut, LP, prop, line, oval, rect, poly, label, INK, WHITE
T='track:day'
B='bank:day'
S='square:stop'
H='hall:stop'
CUTS=[]
import cairo
from functools import lru_cache
import lp_crowd as CR
import lp_sets_track as TRK
EYE=dict(eye=True)          # the pigeon's proper eye

def at(x,y,m):
    return dict(x=x,floor=y,scale=m/q.Cast.PPM)

def ease(u):
    u=min(1.,max(0.,u))
    return u*u*(3-2*u)

# Authored camera changes inside a shot: (seconds from, to, start tuple). The view of the cut is the end.
PUSH={'c03_n4_02':(.75,2.3,(1278,225,3.3)),'c03_n10_01':(1.0,1.9,(1005,1000,4.3))}

def move(k,shot,u):
    if shot.id=='c03_n5_01':                       # keep all 41 ribbons in the picture to the end
        return dict(k,cx=min(k['cx'],600),cy=min(k['cy'],325))
    if shot.id=='c03_n7_03':                       # his feet stay in the picture
        return dict(k,cx=min(k['cx'],1610))
    if shot.id in PUSH:
        a,b,(x,y,z)=PUSH[shot.id]
        w=ease((u-a)/(b-a))
        zz=z*(k['z']/z)**w
        # zoom and centre together: the start point stays inside the picture
        v=(1/z-1/zz)/(1/z-1/k['z'])
        k=dict(k,z=zz,cx=x+(k['cx']-x)*v,cy=y+(k['cy']-y)*v)
        if shot.id=='c03_n4_02':                   # slow drift in the hold: a frozen world, not a frozen video
            k['cx']-=34*(1-ease((u-a)/(b-a)))*(1-min(1,u/a))
    return k

@lru_cache(None)
def fans(mood='cheer'):
    return CR.Seated(T,TRK.stand_spots(),mood,1)

@lru_cache(None)
def fence_fans():
    # families behind the track, between the finish board and the balls
    return CR.Crowd(T,[dict(x=x,y=y) for x,y in ((1642,633),(1700,640),(1905,641),(2085,634),(2140,641),(2210,633),(2290,640))],
                    'cheer',seed=9,d=-1,ages=('adult','elder'))

def stands(f,mood='cheer'):
    f.crowd(fans(mood))
    f.crowd(fence_fans())

def sackers(f,t0=0.,only=range(10)):
    """the ten of the sack race; t0 = seconds they have hopped before this shot"""
    for i in only:
        y=681+39*i
        name='BEN' if i==9 else 'LANE'+str(i+1) if i<7 else ('BOY','GIRL')[i-7]
        x=370+(i*263)%750
        if t0:
            H=q.Cast.height(q.wardrobe.IDS.get(name,name),q.mark(T,(x,y))['scale'])
            tr=lambda u:q.M.pose('sack_hop',u,1,q.wardrobe.IDS.get(name,name))['travel']
            x+=H*(tr(t0+i*.137)-tr(i*.137))
        f.on(name,'sack_hop',(x,y),path=True,phase=i*.137+t0,wear={'top':'ba516d'} if i==4 else {})

def flags(c):
    for i in range(20):
        x=i*120
        y=370+85*math.sin(i*.16)
        line(c,[(x,y),(x+120,370+85*math.sin((i+1)*.16))],INK,4)
        poly(c,[(x,y),(x+88,y+6),(x+42,y+75)],('f25752','ffd75a','44b795')[i%3])

def sports(s):
    with Frame(s) as f:
        stands(f)
        sackers(f)
        f.on('OMAR','wave',(2010,1040),-1,hold=('banana','l'))
    flags(s.c)

def fruit(s):
    with Frame(s) as f:
        stands(f)
        sackers(f,4.43,(0,2,3))
        f.on('OMAR','wave',(2010,1040),-1,hold=('banana','l'),over=dict(emo='scared'))

def loot(c,x,y,h=120):
    """money bag"""
    poly(c,[(x-.16*h,y-.78*h),(x+.16*h,y-.78*h),(x+.44*h,y-.3*h),(x+.36*h,y),(x-.36*h,y),(x-.44*h,y-.3*h)],'c9a063',4)
    poly(c,[(x-.2*h,y-h),(x+.2*h,y-h),(x+.13*h,y-.78*h),(x-.13*h,y-.78*h)],'c9a063',4)
    line(c,[(x-.17*h,y-.78*h),(x+.17*h,y-.78*h)],'8a5b31',8)
    label(c,'$',x,y-.33*h,.5*h,'5f3d20')

def gang(f,fall=False):
    f.on('MOM','laugh' if fall and f.s.u>.8 else 'cheer',(1790,840),-1,over=dict(emo='happy' if fall and f.s.u>.8 else 'shock'))
    f.still.append((965,lambda c:loot(c,618,968)))
    for i,x in enumerate((415,815,1260)):
        f.on('ROBBER'+str(i+1),'fall_back' if fall else ('point','idle','shout')[i],
             (x,970+25*i),phase=-.17*i if fall else .3)

def robbery(s):
    with Frame(s) as f: gang(f)
CUTS.append(('c03_n1',[cut(T,'sports',(1200,676,1.05),'wide'),cut(T,'fruit',(1985,745,2.38)),
                        cut(B,'robbery',(1100,704,1.04))],[('Omar',.56),('Somebody',.78)]))

def dots(s):
    with Frame(s): pass
    for i in range(5):
        u=min(1,max(0,s.u/s.length*5-i))
        for j in range(int(u*25)):
            v=j/25
            x=435+300*(i+v)
            y=900-82*(i+v)-138*4*v*(1-v)
            oval(s.c,x,y,12,12,'298bff')
            oval(s.c,x,y,5,5,'cbfaff')
    v=min(4.98,s.u/s.length*5)
    j=v%1
    x=435+300*v
    y=900-82*v-138*4*j*(1-j)
    with CR._norec():       # map marker: a big little Ben in his sack at the end of the line
        q.actor(s.c,'BEN','sack_hop',x,y+20,.28,1,.62,'c03_n2',props=True)

def street_hop(s):
    with Frame(s) as f:
        f.on('X410:adult:m','cheer',(1690,843),-1,phase=.6)
        def act(c):
            for i in range(5):
                a=math.pi*(i+.5)/5
                oval(c,1690+128*math.cos(a),408-160*math.sin(a),27,27,('fff3a8','ec4254')[i%2],5)
            for x in (680,706,792,816):
                line(c,[(x,839),(x+10,891)],'935134',17)
            oval(c,748,825,95,51,'c98a48',4)
            oval(c,833,772,54,54,'eda757',4)
            oval(c,865,768,7,8,INK)
            oval(c,796,790,21,44,'87452e',4)
            oval(c,889,791,14,10,INK)
            line(c,[(664,824),(626,778)],'935134',16)
        f.still.append((898,act))
        f.on('BEN','sack_hop',(925,1080),path=True)
CUTS.append(('c03_n2',[cut('aerial:stop','dots',(1190,650,1.0),'wide'),
                       cut('street:stop','street_hop',(1140,685,1.23),'full')],[('in the sack',.49)]))

def bows(s):
    with Frame(s) as f:
        gang(f)
        f.on('BEN','sack_hop',(1525,1100),-1,over=dict(lean=-.21,look=(-.5,.8)))
    for i,x in enumerate((415,815,1260)):
        if s.u>.1+.86*i:
            y=942+25*i
            line(s.c,[(x-72,y),(x,y-28),(x+72,y)],'c32d48',9)
            prop(s.c,'bow',x,y-28,530)
    r=s.rigs['BEN']
    line(s.c,[r['hands']['l'],(1260,964)],'c32d48',6)

def tumble_bags(s):
    with Frame(s) as f: gang(f,True)
    for i in range(3):                      # the laces stay tied after the snap: this is why they fall
        (a,b),(u,v)=s.rigs['ROBBER'+str(i+1)]['ankles'].values()
        line(s.c,[(a,b),((a+u)/2,(b+v)/2+9),(u,v)],'c32d48',8)
        prop(s.c,'bow',(a+u)/2,(b+v)/2+2,560)

def smoky(s):
    with Frame(s) as f:
        stands(f,'laugh')
        f.on('BEN','sack_hop',(1550,1056),path=True,state={'shoes':'smoking'},over=dict(emo='sad'))
        f.on('OMAR','surprised',(2240,1040),-1,hold=('banana','l'))
        for i in range(5):
            f.on('LANE'+str(1+i),'sack_hop',(1700+85*i,695+43*i),phase=.12*i,wear={'top':'ba516d'} if i==4 else {})
    x,y=s.rigs['BEN']['x'],1056
    for i in range(6):                      # the sack smokes
        u=(s.u*.8+i/6)%1
        q.Effects.puffs(s.c,[(x-40-150*u+18*math.sin(i*2),y-30-170*u,(10+30*u)),(x-70-150*u,y-22-170*u,(7+22*u))],'e9e2da',.75*(1-u),2)
def cramp(s):
    with Frame(s) as f:
        stands(f,'laugh')
        for i in range(5):
            f.on('LANE'+str(1+i),'sack_hop',(1700+85*i,695+43*i),phase=.12*i,wear={'top':'ba516d'} if i==4 else {},over=dict(emo='happy'))
        f.on('BEN','sack_hop',(1905,1056),p=q.M.pose('sack_hop',0,1,'BEN'),over=dict(emo='sad',look=(.8,-.4),fx={'sweat'},mouth=.2+.12*math.sin(7*s.u)))
        f.on('OMAR','plead',(2240,1040),-1,hold=('banana','l'),bubble=-1,over=dict(emo='scared',fx={'sweat'}))
CUTS.extend([
('c03_n3',[cut('bank:stop','bows',(920,824,1.32)),cut(B,'tumble_bags',(1100,696,1.01)),
           cut(T,'smoky',(1770,822,1.54))],[('bows',.49),('Then',.65)]),
('c03_o1',[cut(T,'cramp',(2030,800,1.95),dlg=True)])])

# Swimmers behind the pool wall are in water, outside the deck mask.
# Painted lanes extend beyond the walk trapezoid on both sides. The driver sits inside the tram.
WAIVE={'FEET_OFF_FLOOR':{'sports','fruit','cramp','street_hop','smoky','dry'},
       'HEAD_EDGE':{'spares'}}      # the camera tilts up from the melting soles to his face: the head crosses the edge for some frames

P='pool:day'
def diver(c,i,t):
    """one swimmer leaves block i: crouch, push, head first; at .55 s his hands are just over the water"""
    b=LP.high(P,'block'+str(i))
    who='LANE'+str(i)
    u=min(1,max(0,(t+.10-.02*((i*3)%5))/.66))
    x=b['x']-52+118*u
    y=b['floor']-46*u-176*u*(1-u)
    down=ease((u-.22)/.6)
    p=q.M.pose('crouch' if u<.16 else 'dive',.3,1,q.wardrobe.IDS[who])
    p.update(no_shadow=True)
    c.save()
    c.translate(x,y)
    if u>=.16:
        c.rotate(-.95*(1-down)+(.10,-.06,.04,0,-.08,.07,-.03)[i-1])
    q.actor(c,who,'dive',0,0,.3,1,b['scale']*.94,'c03_n4',p=p)
    c.restore()
    for j in range(8):                             # drops shaken off the feet
        a=j*2.4+i
        oval(c,x-46-34*math.sin(a)*u,y-120+30*math.cos(a*1.7),4,5.5,'bdf4fb',1,.0 if u<.4 else 1)

def diving(s):
    with Frame(s,LP.Clock([(.55,None)]),snap_at=(590,900)) as f:
        def seven(c):
            with CR._norec():
                for i in range(1,8): diver(c,i,f.wt)
        f.still.append((LP.high(P,'block1')['floor']+1,seven))
        f.on('BEN','run',(405,1095),path=True)

W9='tower:stop'
@lru_cache(None)
def gapers():
    spots=[]
    for xm,z in ((-9.3,31.5),(-7.6,29.6),(-6.1,31),(-4.6,28.6),(4.9,30.5),(6.3,28.8),(7.9,31.2),(9.6,29.4)):
        x,y=LP.pt(W9,xm,z)
        spots.append(dict(x=x,y=y,m=LP.cam(W9).pz(z),d=1 if xm<0 else -1))
    return CR.Crowd(W9,spots,[('look_up',.4),('point',.3),('surprised',.6),('hands_on_head',.4),('film_phone',.5)],seed=11,ages=('adult','teen','elder'))

def offices(c):
    """people at work behind the glass of floors 8 and 9"""
    with CR._norec():
        for x0,x1,y0,y1,who,mv,t,col in ((1010,1108,196,300,'X461:adult:f','surprised',.6,'ffe9b8'),(1296,1390,196,300,'X458:adult:m','hands_on_head',.4,'ffe9b8'),
                                 (1296,1390,82,186,'X463:adult:f','phone_call',.5,'ffe9b8'),(1200,1290,306,410,'X470:adult:f','drink',1.3,'ffe9b8')):
            c.save()
            c.rectangle(x0,y0,x1-x0,y1-y0)
            c.clip()
            rect(c,x0,y0,x1-x0,y1-y0,col)
            rect(c,x0+6,y0+12,30,24,'8fb7a4')
            rect(c,x0+46,y0+8,x1-x0-60,8,'fffdf2')
            q.M.draw(c,mv,who,(x0+x1)/2,y1+24,t,1 if x0<1150 else -1,94/q.Cast.PPM*.72,travel=False)
            rect(c,x0,y1-16,x1-x0,16,'9b6a48')
            c.restore()

def workman(c):
    """what he was doing: a soapy arc on the glass, the squeegee falls beside him, the floor number"""
    for i in range(16):
        a=.25+i*.12
        oval(c,1178+78*math.cos(a),262-58*math.sin(a),7+3*(i%3),6+2*(i%2),'ffffff',0,.8)
    line(c,[(1196,262),(1210,288)],INK,8); line(c,[(1196,262),(1210,288)],'ec4644',5)
    line(c,[(1184,268),(1210,256)],INK,9); line(c,[(1184,268),(1210,256)],'f3efe2',5)
    rect(c,1027,163,52,24,'2f8f8a'); label(c,'9',1053,182,21,WHITE)

def mattress(c,x,y,w=150,h=27):
    """x = the grip corner (right, top); soft, striped, dragged"""
    n=6
    top=[(x-w+w*i/n,y+(3*math.sin(math.pi*i))) for i in range(n+1)]
    c.save(); c.set_line_join(cairo.LINE_JOIN_ROUND)
    poly(c,[(x-w-8,y+4),(x-w+16,y-15),(x+14,y-15),(x,y+2)],'fffdf0',3)
    poly(c,[(x-w-8,y+4),(x,y+2),(x+1,y+h-2),(x-w-7,y+h)],'f4e3bd',3)
    for i in range(7):
        u=x-w+6+i*w/7
        poly(c,[(u,y+4),(u+9,y+4),(u+9,y+h-2),(u,y+h-2)],'5fa8a0',0)
        line(c,[(u+1,y+3),(u+23,y-14)],'5fa8a0',3)
    for i in range(5):
        oval(c,x-w+28+i*28,y-6,2.4,1.6,'c9ae89',0)
    c.restore()

def ninth(s):
    far=s.shot.id.endswith('_02')
    with Frame(s) as f:
        f.still.append((3,offices))
        f.still.append((300,workman))
        f.crowd(gapers())
        def tower_sign(c):
            rect(c,1106,1002,188,24,'2f8f8a')
            label(c,'NORTH TOWER',1200,1014,19,WHITE)
        f.still.append((1070,tower_sign))
        x,y=q.Moves.hang_at('X324:adult:m',1278,166,1,42/q.Cast.PPM)
        f.on('CLEANER','hang_rope',at(x,y,42))
        if far: return
        f.on('BEN','run',at(1080,1120,55),path=True,over=dict(lean=.05,elbows={'r':(.055,-.47)},reach={'l':(-.16,-.37),'r':(.22,-.58)}))
    a,b=s.rigs['BEN']['hands']['l']
    mattress(s.c,a+4,b,150,1118-b)

def dry(s):
    with Frame(s) as f:
        for i in range(7):
            x=360+280*i
            f.on('LANE'+str(i+1),'idle',at(x,881,127),phase=.2*i,over=dict(emo='sad',fx={'sweat'}))
        f.still.append((886,lambda c:rect(c,180,791,2030,92,'49d2dd',.91)))
        f.on('BEN','walk',(670,1140),path=True,over=dict(emo='smile'))

CUTS.append(('c03_n4',[cut(P,'diving',(1200,720,1.0),'wide'),
    cut('tower:stop','ninth',(1200,600,1.09)),cut('tower:stop','ninth',(1160,1012,3.3),'wide'),
    cut(P,'dry',(1200,849,1.03))],[('a window',.17),('you bring',.51),('and finish',.65)]))

K_WALL=(440,180,230)
def awards(s):
    with Frame(s) as f:
        f.still.append((2,lambda c:prop(c,'ribbons',*K_WALL)))
        st=LP.high('hall:day','step6')
        H=q.Cast.height('BEN',st['scale'])
        # he lifts his hand to ribbon number 41 and presses it on
        up=ease(s.u/.8)
        hand=((K_WALL[0]-st['x']-10)/H,(K_WALL[1]+50*K_WALL[2]/100-st['floor'])/H)
        f.on('BEN','point',st,1,over=dict(emo='sad',look=(.75,-.55) if s.u<2.6 else (.1,.75),root_y=.004*math.sin(2.6*s.u),
             reach={'r':(.17+(hand[0]-.17)*up,-.42+(hand[1]+.42)*up),'l':(-.12,-.40+.006*math.sin(2.6*s.u))}))
def maths(s):
    from filmkit.lib import SL
    x,y,w,h=SL.marks(s.stage)['board_rect']
    rect(s.c,x+8,y+7,w-16,h-14,'306458')
    label(s.c,'IF BEN LOSES',x+w*.5,y+.32*h,w*.077,'fff7dc')
    if s.u>.55:
        label(s.c,'41 RACES...',x+w*.5,y+.68*h,w*.084,'ffdd82')
    s.on('TEACHER','point','board_left')
    s.on('BEN','hide_eyes' if s.u>1.75 else 'shame','aisle_r',-1)
    for i in range(4):
        s.seat('X'+str((351,352,353,355)[i])+':teen:m','sit','r2c'+str(i+1),over=dict(view='back',face_yaw=.7 if s.u>.8+.14*i else 0,**(dict(emo='happy',mouth=.45+.25*math.sin(11*s.u+i),blink=1.) if s.u>1.15+.14*i else {})))
CUTS.append(('c03_n5',[cut('hall:day','awards',(545,322,2.1)),cut('classroom:day+board','maths',(1200,710,1.42))],[('the maths',.6)]))

def player(f):
    f.on('X441:adult:f','offer',(567,884),phase=.65,over=dict(reach={'l':(.19,-.49),'r':(.36,-.63)}))
    def strings(c):
        x,y=f.s.rigs['X441:adult:f']['collar']
        for a in (51,105):
            oval(c,x+a,y+27,40,29,'ac532b',4)
        line(c,[(x+50,y+27),(x+190,y+10)],INK,9)
        line(c,[(x+75,y-55),(x+89,y+102)],'63381f',5)
    f.still.append((885,strings))
def hush(s):
    with Frame(s,extra=EYE) as f:
        player(f)
        f.on('BEN','jog_look',(1060,1008),-1,over=dict(emo='sad'))
def c03_lunch(s):
    with Frame(s,extra=EYE) as f:
        player(f)
        p=q.M.pose('run',s.u,1,'BEN',speed=.43)
        eat=q.M.pose('jog_eat',s.u,1,'BEN')
        p.update({k:eat[k] for k in ('reach','mouth','blink','motion_yaw')})
        x=710+p['travel']*q.Cast.height('BEN',q.mark(S,(0,1052))['scale'])
        f.on('BEN','jog_eat',(x,1052),p=p,hold=('sandwich','r'))
def listener(s):
    with Frame(s,extra=EYE) as f:
        f.on('BEN','jog_talk',(1420,1052),hold=('sandwich','r'),over=dict(look=(.8,.85),emo='sad' if s.u>1.2 else 'smile'))
CUTS.extend([
('c03_n6',[cut(S,'hush',(1200,675,1),'wide'),cut(S,'hush',(875,758,1.78))],[('no music',.57)]),
('c03_n7',[cut(S,'c03_lunch',(1190,807,1.23),'full'),cut(S,'listener',(1520,847,2.1)),cut(S,'listener',(1600,1060,4.0))],[('you talk',.45),("he's",.68)])])

def lamplight(c):
    # lamp by the door and the landing light upstairs: a soft pool on the wall, the same before and after the snap
    for x,y,r,col,a in ((1452,470,820,'ffdf9c',.60),(420,120,900,'ffd9a0',.50),(980,560,620,'ffe6b8',.34)):
        g=cairo.RadialGradient(x,y,10,x,y,r)
        for k in range(7):
            v=k/6
            g.add_color_stop_rgba(v,*q.I.C(col),a*(1-v)**2)
        c.set_source(g)
        c.paint()

def lamp_still(c):
    # the stop grade eats most of the lamp light: give the wall back a pale, still glow
    for x,y,r,a in ((1452,470,900,.42),(560,190,980,.34)):
        g=cairo.RadialGradient(x,y,10,x,y,r)
        for k in range(7):
            v=k/6
            g.add_color_stop_rgba(v,*q.I.C('d8c9f2'),a*(1-v)**2)
        c.set_source(g)
        c.paint()

# Hold the same yawn pose until the ring passes. Only the catchlight stays warm.
def stair(s):
    cue=s.shot.action
    free=cue=='wake'
    eyes=[]
    with Frame(s,LP.Clock([(0,.14)]) if free else None,snap_at=(985,684)) as f:
        step=LP.high(H,'step3')
        f.still.append((1,lamplight))
        if f.stop: f.movers.append((2,lamp_still))
        t=min(3.19,1.52+.84*f.wt)
        f.on('ROSIE','yawn',step,phase=t-f.wt,wear=dict(outfit='pyjama'),
             over=dict(blink=.31 if t<2.21 else 0,look=(.84,.21),emo='sad' if free else 'neutral'))
        f.still.append((step['floor']+.1,lambda c:eyes.extend(q.I.LAST_EYES)))
        f.on('BEN','idle' if free and not f.stop else 'jog_look' if cue=='landing' else 'jog_talk',
             (1030,996),-1,bubble=-1,over=dict(emo='sad',look=(.65,.5) if cue=='clue' else (-.75,-.28)))
    if cue=='clue':
        for _,a,b,w in eyes:
            x,y=s.c.device_to_user(a,b)
            r=abs(s.c.device_to_user_distance(w,0)[0])
            oval(s.c,x+r*.3,y+r*.31,r*.36,r*.16,'96ebfc')
            oval(s.c,x+r*.35,y+r*.28,r*.14,r*.11,'ffffff')

landing=confide=whisper_ben=clue=wake=stair
CUTS.extend([
('c03_n8',[cut(H,'landing',(929,655,1.32),'wide'),cut(H,'confide',(852,644,2.0))],[('you jog',.62)]),
('c03_b1',[cut(H,'whisper_ben',(990,624,3.6),dlg=True)]),
('c03_n9',[cut(H,'clue',(636,499,4.33)),cut('hall:night','wake',(854,630,1.87))],[('she finishes',.34)])])

def goo(c,x,y,k=1.,cool=False):
    """rubber of the melted soles on the stones"""
    for dx,w in ((-22,27),(20,24),(2,34)):
        oval(c,x+dx*k,y+4,w*k,7*k,'54403a',2)
    oval(c,x-8*k,y+1,13*k,2.5*k,'8d6c5e' if cool else 'ff9a4a',0,.9)

def old_pair(c):
    goo(c,985,1083,1.1,True)
    prop(c,'shoes',985,1080,250)
    for a in (-35,35):                             # burnt soles, toes run into the puddle
        oval(c,985+a,1078,34,7,'54403a',2)
        oval(c,985+a+17,1070,12,7,'7a5a4c',0,.85)

def spares(s):
    with Frame(s,extra=EYE) as f:
        f.on('BEN','jog_tired',(999,1084),over=dict(look=(-.1,.9) if s.u<1.7 else (.8,.75),emo='shock' if s.u<1.7 else 'smile',mouth=.3 if s.u<1.7 else .12))
        f.movers.insert(0,(1083,lambda c:goo(c,999,1088)))
        f.movers.append((992,lambda c:prop(c,'shoes',1290,993,252)))
    r=s.rigs['BEN']
    for u,v in r['ankles'].values():               # rubber strings from the soles to the ground
        if v<1066:
            for d in (-13,0,12):
                y0=v+17
                c=s.c
                c.new_path(); c.move_to(u+d-3.5,y0); c.curve_to(u+d-.6,y0+12,u+d-.6,1078,999+(u+d-999)*.7-4,1088)
                c.line_to(999+(u+d-999)*.7+4,1088); c.curve_to(u+d+.6,1078,u+d+.6,y0+12,u+d+3.5,y0); c.close_path()
                c.set_source_rgb(*q.I.C('54403a')); c.fill()

def fine(s):
    """one lap ago: he runs past the pair, the laces lie loose"""
    with Frame(s,extra=EYE) as f:
        f.movers.append((992,lambda c:prop(c,'shoes',1290,993,330)))
        f.on('BEN','run',(935,934),path=True,trail=True,state=dict(shoes='melted'))

def socks(c,r):
    for u,v in r['ankles'].values():
        h=r['h']
        poly(c,[(u-.03*h,v-.05*h),(u+.028*h,v-.05*h),(u+.034*h,v+.004*h),(u+.095*h,v+.012*h),(u+.108*h,v+.032*h),(u+.09*h,v+.05*h),(u-.034*h,v+.05*h)],'fff3dc',2.4)
        line(c,[(u-.028*h,v-.032*h),(u+.027*h,v-.032*h)],'d4483f',.016*h)

def tied(c,r,m):
    """the red lace from shoe to shoe with one neat bow"""
    (x,y),(a,b)=r['ankles'].values()
    mx,my=(x+a)/2,(y+b)/2+6
    c.new_path(); c.move_to(x,y); c.curve_to(x,y+14,mx-8,my+10,mx,my); c.curve_to(mx+8,my+10,a,b+14,a,b)
    for w,col in ((9,INK),(6,'e23842')):
        c.set_source_rgb(*q.I.C(col)); c.set_line_width(w); c.stroke_preserve()
    c.new_path()
    prop(c,'bow',mx,my,m)

def leap(s):
    t=s.u
    u=max(0,min(1,(t-.78)/.62))
    # Cover the approach with a real stride, then keep kicking in the air.
    m=q.Cast.height("BEN",265/q.Cast.PPM)
    speed=245/(m*q.M.pose("run",.78,1,"BEN")["travel"])
    p=q.M.pose("run",min(.78,t),1,"BEN",speed=speed)
    x=740+p["travel"]*m+285*u
    if u>0: p=q.M.pose("jog",t,1,"BEN")
    fl=1084-91*u-88*4*u*(1-u)
    with Frame(s,extra=EYE) as f:
        if u<1: f.movers.append((992,lambda c:prop(c,'shoes',1270,993,252,'bow')))
        if u>0:
            f.movers.append((1080,old_pair))
        f.on("BEN","jog",at(x,fl,265-(265-252)*u),p=p,over=dict(emo="focused",look=(.7,.67)),
             state=dict(shoes="melted" if u==0 else "spare" if u==1 else "normal"))
        # Depth follows the landing surface throughout the arc, even above the waterline.
        f.movers[-1]=(1084,f.movers[-1][1])
    if 0<u<1: socks(s.c,s.rigs['BEN'])
    if u==1: tied(s.c,s.rigs['BEN'],230)
def down(s):
    t=s.u if s.shot.action=='down' else s.u+1.8
    p=q.M.pose('trip',min(.62,t),1,'BEN')
    x=1270+q.Cast.height('BEN',q.mark(S,(1270,993))['scale'])*p['travel']
    if t>=.62: p=q.M.pose('floor_run',t,1,'BEN')
    with Frame(s,extra=EYE) as f:
        f.movers.append((1080,old_pair))
        f.on('BEN','jog',(x,993),p=p,state=dict(shoes='spare'))
    tied(s.c,s.rigs['BEN'],265 if s.shot.action=='down' else 215)
knot=down
CUTS.extend([
('c03_n10',[cut(S,'spares',(1150,915,2.35)),cut(S,'leap',(1090,771,1.54),'full'),cut(S,'down',(1490,867,1.84))],[('on thursday',.5),('and fall',.78)]),
('c03_n11',[cut(S,'knot',(1490,911,5.03)),cut(S,'fine',(1255,915,3.6))],[('one lap',.64)])])

# Thursday cuts forward from the first pair. The loose laces are a one-lap flashback.
NEW_TIME={'c03_n10_02','c03_n11_02'}
AIR={'leap','diving'}  # both feet clear the pavement between pairs
# Trip and floor_run rotate a prone body 90 degrees. His elbows brace against the pavement.
WAIVE['ELBOW']={'down'}
