"""The borrowed sign. Plate coordinates on the hill follow the road grade."""
import math
import lp_kit as q
from lp_kit import Frame, cut, prop, oval, line, poly, rect, INK, WHITE, LP
from lp_places import downhill
from filmkit import film
from functools import lru_cache
import lp_crowd as CR
import lp_sets_track as TRK
EYE=dict(eye=True)          # the pigeon's proper eye
MOTHER='X487:adult:f'

# Dot's bun otherwise wins the automatic overhead placement. Pin only her line.
_left=film.current().cfg['render']['bubble_left']
if 'c04_p1_01' not in _left:
    _left.append('c04_p1_01')

S='square:stop'
H='hill:stop'
D='hill:day'
CUTS=[]
GRADE=math.atan(.21)

def mark4(x,y,m=230):
    return dict(x=x,floor=y,scale=m/q.Cast.PPM)

def move(k,shot,u):
    delta={'p4_scan':(640,0),'p4_gap':(-720,-150),'p4_ride':(471,110),'p4_wheel':(70,16),
           'p4_return':(-495,-104),'p4_alone':(-365,-77)}.get(shot.action)
    if delta:
        v=u/shot.duration
        return dict(k,cx=k['cx']+delta[0]*v,cy=k['cy']+delta[1]*v)
    return k

def p4_scan(s):
    with Frame(s) as f:
        for i,x in enumerate((460,893,1270,1770,2100)):
            f.on(f'X{421+i}:adult:'+('m' if i%2 else 'f'),('wave','walk','idle')[i%3],
                 (x,815+54*(i%2)),1 if i<2 else -1,phase=.31*i)
        # Play a leftward stride in reverse so each planted foot stays put.
        z=204/q.Cast.PPM
        p=q.M.pose('run',-s.u,-1,'BEN',speed=.43)
        x=531+q.Cast.height('BEN',z)*p['travel']
        f.on('BEN','jog',mark4(x,1040,204),-1,p=p,over=dict(emo='worried',look=(math.sin(6*s.u),-.43)))

def p4_seek(s):
    with Frame(s) as f:
        f.on('BEN','jog_look',(1420,1052),over=dict(emo='worried',look=(math.cos(4*s.u),-.3)))

def mime_face(s,name):
    """white face, black lines through the eyes, beret: nobody takes him for a cheering woman"""
    def paint(c):
        x,y,r=s.rigs[name]['head']
        for _,a,b,w in [e for e in q.I.LAST_EYES][-2:]:
            pass
        c.save()
        c.translate(x-.16*r,y-.80*r); c.rotate(-.14)
        poly(c,[(-1.0*r,.10*r),(-.92*r,-.22*r),(-.35*r,-.46*r),(.45*r,-.42*r),(1.0*r,-.12*r),(.98*r,.12*r)],'2b2b38',4)
        line(c,[(.05*r,-.44*r),(.12*r,-.60*r)],'2b2b38',7)
        c.restore()
    return paint

def p4_test(s):
    with Frame(s,extra=EYE) as f:
        f.on('X450:adult:m:police','idle',(1035,952),over=dict(look=(.8,0)))
        f.on('X452:adult:m','shove',(1500,939),-1,phase=.5,wear=dict(outfit='stripe',top='393443'),
             over=dict(emo='shock',mouth=.35,reach={'l':(-.27,-.66),'r':(-.16,-.50)},lean=-.03))
        f.still.append((940,mime_face(s,'X452:adult:m')))
        f.on('BEN','jog_reach',(1255,1043),-1,over=dict(emo='worried',look=(-.92,-.4)))

def p4_bite(s):
    back=s.u>.75
    with Frame(s,extra=EYE) as f:
        f.on('BEN','jog_look',(1408,1052),-1,over=dict(look=(-.85,.75),emo='shock' if back else 'neutral',mouth=.4 if back else .08,face_yaw=-.55))
        f.movers.append((1000,lambda c:prop(c,'sandwich',1232,806,430,'bite')))      # his own lunch keeps its colour
    for i in range(5):
        oval(s.c,1268+10*i,817+(i*7)%5,3.4,2.4,'e7b86a',1)

def p4_alibi(s):
    """he bends down to the witness and shows the evidence"""
    with Frame(s,extra=EYE) as f:
        f.on('BEN','jog_low',(1500,1072),over=dict(look=(.8,.65),emo='focused',lean=.44,face_roll=-.05,mouth=.25+.2*abs(math.sin(9*s.u)),
             reach={'r':(.40,-.42),'l':(.02,-.36)}))
    x,y=s.rigs['BEN']['hands']['r']
    prop(s.c,'sandwich',x+14,y-10,330,'bite')

CUTS.extend([
('c04_n1',[cut(S,'p4_seek',(1420,726,3.29)),cut('street:stop','p4_scan',(731,698,1.37),'wide'),
           cut(S,'p4_test',(1335,770,1.93))],[('you search',.38),('nobody',.7)]),
('c04_n2',[cut(S,'p4_bite',(1300,795,3.9)),cut(S,'p4_alibi',(1610,915,3.0))],[('the pigeon',.61)])])

def board4(c,x,y,angle=0,turn=0):
    # View the blank back until the narrator reads the warning.
    c.save()
    c.translate(x,y)
    c.rotate(angle)
    c.scale(max(.02,abs(math.cos(math.pi*turn))),1)
    if turn>.5:
        prop(c,'sign',0,0,220,'loose')
    else:
        poly(c,[(-86,-64),(86,-64),(86,64),(-86,64)],'ffca32',4)
        for v in (-44,44):
            line(c,[(-66,v),(66,v)],'dc9225',7)
            for u in (-67,67):
                oval(c,u,v,5,5,'efead2',2)
    c.restore()

def road(s,**extra):
    """Frame of the hill with the mailbox flags behind the people"""
    f=Frame(s,extra=dict(flags_behind=True,**extra))
    def flags(c):
        for x in (195,840,1190,1620):
            y=downhill(x,-263)
            line(c,[(x+28,y),(x+28,y+21)],WHITE,5)
    f.still.append((1,flags))
    return f

def family4(f,parked=False):
    f.on(MOTHER,'clap' if parked else 'plead',mark4(830 if parked else 793,downhill(830 if parked else 793,36)),over=dict(look=(.8,.48),
         emo='happy' if parked else 'shock'),wear=dict(top='b95763'))
    def buggy(c):
        x=1130 if parked else 1081
        y=downhill(x,52)
        prop(c,'pram',x,y,235,'laugh',f.wt,angle=GRADE if parked else .34)
        if parked:
            # The board leans into the downhill wheel.
            turn=min(1,f.t/.68) if f.s.shot.action=='p4_warning' else 0
            board4(c,1299,871,-.16,turn)
    # The loose leaves on the road pass behind the wheel and sign.
    f.still.append((1241,buggy))

def p4_risk(s):
    with road(s) as f:
        family4(f)
        f.still.append((741,lambda c:prop(c,'sign',490,735,220,'stand')))
        f.still.append((742,lambda c:board4(c,563,538)))
        f.on('BEN','jog_look',mark4(403,799),-1,over=dict(look=(-.93,-.1),emo='worried'))

def p4_take(s):
    v=min(1,max(0,(s.u-.35)*1.6))
    with road(s) as f:
        family4(f)
        f.still.append((741,lambda c:prop(c,'sign',490,735,220,'stand')))
        f.on('BEN','jog',mark4(403,799),over=dict(emo='focused',look=(-.8,-.2),face_yaw=-.56,
             reach={'r':(.32,-.60-.075*v)}))
    x,y=s.rigs['BEN']['hands']['r']
    board4(s.c,563+(x+70-563)*v,538+(y-45-538)*v,.17*v)

def p4_safe(s):
    with road(s) as f:
        family4(f,True)
        f.still.append((741,lambda c:prop(c,'sign',490,735,220,'stand')))

@lru_cache(None)
def fans(mood):
    return CR.Seated('track:day',TRK.stand_spots(),mood,1)

@lru_cache(None)
def fence_fans():
    return CR.Crowd('track:day',[dict(x=x,y=y) for x,y in ((1642,633),(1700,640),(1905,641),(2085,634),(2140,641),(2210,633))],'cheer',seed=9,d=-1,ages=('adult','elder'))

def p4_last(s):
    """over the line at last: flat on his back under the finish, thumb up"""
    with Frame(s) as f:
        f.crowd(fans('laugh'))
        f.crowd(fence_fans())
        for i,mv in enumerate(('pant','fist_pump','laugh','clap')):
            f.on('LANE'+str(i+1),mv,(1735+125*i,700+42*i),(-1,1,-1,-1)[i],phase=.4*i)
        f.on('OMAR','idle',(1560,1000),1,over=dict(look=(.7,.88),emo='worried'))
        f.on('BEN','lie_back',(1800,1062),-1,over=dict(emo='tired' if s.u<.5 else 'smile'))
    x,y=s.rigs['BEN']['hands']['l'] if s.rigs['BEN']['hands']['l'][1]<s.rigs['BEN']['hands']['r'][1] else s.rigs['BEN']['hands']['r']
    k=min(1,max(0,(s.u-.35)/.2))
    c=s.c                                          # a real thumb on the raised fist
    line(c,[(x+1,y-6),(x-1,y-8-21*k)],INK,15); line(c,[(x+1,y-6),(x-1,y-8-21*k)],'f2c9a4',10.5)
    oval(c,x,y,13,12,'f2c9a4',3)
    for i in (-4,1,6):
        line(c,[(x-7,y+i),(x+3,y+i)],'b9835f',2)

p4_gap=p4_warning=p4_baby=p4_safe
CUTS.extend([
('c04_n3',[cut(H,'p4_risk',(775,644,1.37),'full'),cut(H,'p4_take',(484,568,3.93)),
           cut(D,'p4_safe',(1080,735,2.0),'full')],[('you stop',.48),('a road sign',.78)]),
('c04_n4',[cut(D,'p4_baby',(1150,735,4.4)),cut('track:day','p4_last',(1630,815,1.8)),
           cut(D,'p4_gap',(1150,707,1.81),'wide')],[('you run',.31),('and forget',.68)]),
('c04_n5',[cut(D,'p4_warning',(1261,855,4.97))])])

def brace_arm4(p,who,hand,d):
    # Shallow bend for a load-bearing arm, in the flexion direction.
    r=q.M.probe(who,0,0,p,0,1)
    sh=next(a[0] for a in r['arms'] if a[2]==r['hands'][hand])
    a,b=(v/r['h'] for v in sh)
    x,y=p['reach'][hand]
    p['elbows']={hand:((a+x)/2-d*.073*(y-b),(b+y)/2+d*.073*(x-a))}

def stand4(f):
    # the same empty stand in every shot of the hill
    f.still.append((741,lambda c:prop(c,'sign',490,735,220,'stand')))

def flat4(c):
    c.save(); c.translate(1398,827); c.transform(q.cairo.Matrix(1,.21,-.55,.36,0,0))
    poly(c,[(-88,-58),(92,-58),(92,74),(-88,74)],'8a5a1c',4)
    board4(c,0,0)
    c.restore()
    for i in range(9):                             # grass blades over its lower edge
        x=1300+i*20
        y=846+.21*(x-1392)
        line(c,[(x,y+6),(x+5,y-10-(i*5)%7)],'5f9f4c',4)

def dropped4(f):
    # the forgotten sign: face down on the grass below the hole until Ben picks it up
    f.still.append((742,flat4))

def p4_ride(s):
    close=s.shot.action=='p4_wheel'
    t=s.u
    x=(935+214*t/s.shot.duration) if close else 420+515*t/s.shot.duration
    y=downhill(x)
    def rider(c):
        c.save()
        c.translate(x,y)
        c.rotate(GRADE)
        who=q.wardrobe.IDS['DOT']
        scale=242/q.Cast.PPM
        h=q.Cast.height(who,scale)
        g=q.M.bike_geom(who)
        # Tie spoke rotation to arc length along the street.
        phase=(x-390)/math.cos(GRADE)/(.13*h)*2/(math.tau*55/60)
        pose=q.M.pose('bike',phase,1,who)
        if not close:
            wave=max(0,min(1,(x-500)/90,(912-x)/90))
            a,b=pose['reach']['l']
            pose['reach']['l']=(a+(-.21-a)*wave,b+(-.78+.05*math.sin(9*t)-b)*wave)
            brace_arm4(pose,who,'l',1)
        rig=q.actor(c,'DOT','bike',0,0,phase,1,scale,f.lid,props=True,p=pose,
                    over=dict(emo='smile',look=(.79,.16),fx=set(),mouth=.32))
        s.rigs['DOT']=rig
        for a,b in (('front','bar'),('rear','saddle')):
            line(c,[(h*u,h*v) for u,v in (g[a],g[b])],'ffbd2f',5)
        # Mounted post basket behind the saddle.
        for i in range(4):
            prop(c,'letter',-74+i*14,-158+i*3,239,angle=-.27+i*.18)
        poly(c,[(-141,-163),(-35,-163),(-44,-102),(-133,-102)],'ffbc32',5)
        q.label(c,'POST',-87,-133,23,INK)
        a,b=g['bar']
        oval(c,h*a+13,h*b-7,10,10,'ffbd32',3)
        c.restore()
    with road(s) as f:
        stand4(f)
        dropped4(f)
        f.still.append((943,lambda c:q.Objects.cat(c,925,downhill(925,-68),245,look=-.8)))
        f.still.append((995,rider))
p4_wheel=p4_ride

def p4_spill(s):
    t=s.u+.10                                      # the crash is already under way at the cut
    with road(s,fence=True) as f:
        dropped4(f)
        def burst(c):
            for i in range(16):
                u=max(0,t-.022*i)
                if u<=0: continue
                x=1440+u*(i-7.5)*88
                y=943-u*(1000+190*math.sin(i*3.7))+470*u*u
                y=min(y,905+.21*(x-1440)-40*((i*5)%3))
                if i==3:                           # the bell: dome, rim, lever
                    c.save(); c.translate(x,y); c.rotate(u*7)
                    c.new_path(); c.arc(0,0,24,math.pi,math.tau); c.close_path()
                    c.set_source_rgb(*q.I.C('fcb733')); c.fill_preserve(); c.set_source_rgb(*q.I.C(INK)); c.set_line_width(4); c.stroke()
                    rect(c,-28,-2,56,8,'d8912a'); line(c,[(0,-24),(0,-31)],INK,7); line(c,[(-13,-9),(-7,-17)],'fff3c4',4)
                    c.restore()
                elif i==8:                         # her cap
                    c.save(); c.translate(x,y); c.rotate(-u*5)
                    c.new_path(); c.arc(0,0,40,math.pi,math.tau); c.close_path()
                    c.set_source_rgb(*q.I.C('285c50')); c.fill_preserve(); c.set_source_rgb(*q.I.C(INK)); c.set_line_width(4); c.stroke()
                    poly(c,[(6,-5),(66,2),(64,10),(4,6)],'1f4a40',4)
                    c.restore()
                else:
                    q.Objects.letter(c,x,y,332,view='back' if i%3 else 'front',rot=i+u*(4+i%4))
        f.still.append((1100,burst))
        def dusty(c):
            u=min(1,t/.45)
            q.Effects.puffs(c,[(1440+(i-5)*42*u,900+.21*(i-5)*42*u-(24+30*(i%2)+12*(i%3))*u-26*t,(22+11*(i%3))*u) for i in range(11)],'e9d9bd',max(0,min(1,1.7-t)),3)
        f.still.append((1099,dusty))

CUTS.append(('c04_n6',[cut(D,'p4_ride',(586,564,1.78),'full'),cut(D,'p4_wheel',(1190,775,2.0))],[('like every',.7)]))

def p4_mail(s):
    cue=s.shot.action
    t=s.u
    pick=cue=='p4_mail'
    pat=cue=='p4_kind'
    dip=math.sin(math.pi*min(1,t/1.48))**2 if pick else 0
    tap=.078*math.sin(math.pi*min(1,t/1.78))**2 if pat else 0
    turn=dict(face_yaw=-.25) if s.shot.id.startswith('c04_n7b') else {}
    with road(s) as f:
        stand4(f)
        dropped4(f)
        f.on('DOT','sit_floor',mark4(1154,830,245),-1,bubble=-1,over=dict(emo='worried' if pick else 'smile',
             look=(-.82,.12),reach={'l':(-.316,-.096+tap),'r':(.135,-.065)}))
        def brace(c):
            r=s.rigs['DOT']
            x,y=r['ankles']['l']
            for col,w in [(INK,38),('fff9e9',32)]:
                line(c,[(x+9,y-1),(x+64,y-16)],col,w)
            for dx in (17,46):
                line(c,[(x+dx-4,y-dx*.26-14),(x+dx+4,y-dx*.26+14)],'bc9563',9)
        f.still.append((831,brace))
        # n7b: he looks away from her; n8: past her, at the sign she cannot see
        gaze=(-.55,.95) if s.shot.id.startswith('c04_n7b') else (.98,-.12) if s.shot.id=='c04_n8_02' else (.52,.91)
        f.on('BEN','kneel',mark4(931,911,233),over=dict(look=gaze,**turn,emo='shock' if s.shot.id=='c04_n8_02' and s.u<.8 else 'sad',
             knees={'l':(-.035,-.026),'r':(.075,-.028)},lean=.12+.32*dip,
             reach={'r':(.301,-.253+.217*dip),'l':(-.104,-.216)}))
    c=s.c
    for i,(x,y) in enumerate(((707,871),(751,916),(1210,922),(1152,961),(1038,940))):
        q.Objects.letter(c,x,y,261,view='back' if i%2 else 'front',rot=.78*i)
    x,y=s.rigs['BEN']['hands']['r']
    # Pinch the envelope at its top corner so Dot can touch his knuckles.
    x+=6
    y+=25*(1-dip)
    if pick and t<.74:
        x,y=1041,899
    q.Objects.letter(c,x,y,302,d=-1,rot=-.24)
    for dx,dy,r in ((44,-19,11),(29,-24,6),(45,-4,4),(18,-8,3)):
        oval(c,x+dx,y+dy,r,r*.7,'875731',0)
p4_kind=p4_shame=p4_mud=p4_mail

def p4_return(s):
    t=s.t-s.shot.line['t0']
    scale=240/q.Cast.PPM
    p=q.M.pose('walk',t,-1,'BEN',speed=.57)
    p['reach']={'r':(.248,-.523+p['root_y'])}
    brace_arm4(p,'BEN','r',-1)
    x=1515+p['travel']*q.Cast.height('BEN',scale)
    y=downhill(x,160)
    with road(s) as f:
        stand4(f)
        f.on('BEN','walk',mark4(x,y,240),-1,p=p,over=dict(emo='sad',look=(-.58,.68)))
    a,b=s.rigs['BEN']['hands']['r']
    prop(s.c,'sign',a+68,b-51,222,'loose',angle=.18+.025*math.sin(5*t))

p4_alone=p4_return
CUTS.extend([
('c04_n7',[cut(D,'p4_spill',(1414,685,1.64),'wide'),cut(D,'p4_mail',(1009,770,2.39),'full')],[('you pick',.45)]),
('c04_p1',[cut(D,'p4_kind',(1061,643,2.29),dlg=True)]),
('c04_n7b',[cut(D,'p4_shame',(890,700,5.2))]),
('c04_n8',[cut(D,'p4_mud',(985,748,3.7)),cut(D,'p4_shame',(1205,760,2.35))],[('and you',.51)]),
('c04_n9',[cut('hill:dusk','p4_return',(1478,922,1.61),'wide'),
           cut('hill:dusk','p4_alone',(1030,753,2.18))],[("that's how",.57)])])
AIR={'p4_ride','p4_wheel','p4_last'} # tyres support Dot and Ben is supine
WAIVE={'FEET_OFF_FLOOR':{'p4_scan'}} # lp_places.tram clips the driver at (922,627) inside the cab.
NEW_TIME={'c04_n6_01','c04_n7_02','c04_n9_01'} # hour later, splint fitted, dusk
