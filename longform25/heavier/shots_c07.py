"""The catch, the confession and the crossing. All cues use the aligned line."""
from math import sin, pi
import hv_kit as q
from hv_kit import Frame, G, M, A, K, ramp, cut

CUTS, PAN, WAIVE, AIR, NEW_TIME = [], {}, {}, set(), set()


def shot(lid, view, cam, cue=None, pan=None):
    def add(fn):
        name = 'c07_'+fn.__name__
        globals()[name] = fn
        stage = ('hv_kitchen:dusk' if view=='kitchen' else
                 'gorge:'+('dusk' if view=='land' else 'snow')+'+'+view)
        if not cue:
            CUTS.append(('c07_'+lid, [], []))
        else:
            CUTS[-1][2].append(cue)
        CUTS[-1][1].append(cut(stage,name,cam,'full',lid[0]!='n' and lid not in ('b3','b4')))
        if pan:
            PAN[name]=pan
        return fn
    return add


def at(f,word,length=.5,offset=0,n=0):
    start=f.said(word,n)+offset
    return ramp(f.t,start,start+length)


def deck(f, sit=1, grip=1, damage=0, tail=False, emo='focused', look=(1,0),
         flat=(0,0), turn=0, size=1, **face):
    def player(c,u,x,y,k,line,expression):
        k*=size
        h=K.height('BEN',k)
        p=M._floor_sit(1,'BEN')
        p['root_y']*=sit
        p['lean']*=sit
        for lab,d in [('l',-1),('r',1)]:
            dx,dy=p['ankles'][lab]
            p['ankles'][lab]=(.09*d*(1-sit)+(dx+.032*d)*sit,dy)
            p['foot_roll'][lab]*=sit
        p.update(no_shadow=True,**expression)
        Y=y-h*(.61-.267*sit+.006*sin(5*u))
        L,R=(x+.092*h,Y),(x+.241*h,Y)
        end=(R[0]+(1-grip)*300,Y-90*(1-grip))
        G.wire(c,[(-40 if line else L[0]-44+300*(1-grip),end[1]),end,(1374,350)],24)
        p=A.touch(p,'BEN',x,y,k,l=(L[0]-85*(1-grip),Y+93*(1-grip)),r=R)
        r=K.draw(c,'BEN',x,y,p,u,k)
        for lab in 'lr':q.fist(c,'BEN',r,lab)
        for i,lab in enumerate(('l','r')):
            ax,ay=r['ankles'][lab]
            d=2*i-1
            with q.local(c,ax,ay+.04*h,1,d*(.105-.115*(1-flat[i])*sit)):
                q.plank(c,0,0,h/400,d,0)
        return r
    f.options.update(holder_fn=player,damage=damage,doors=0,turn=turn,
                     cable='line' if tail else 'ben',
                     face=dict(emo=emo,look=look,**face))


@shot('n1','station',(930,630,.835),pan=(-178,0,1.01))
def catch(s):
    with Frame(s) as f:
        queue(f)
        deck(f,0,.53*at(f,'think',.8,-.38)+.47*at(f,'grab',.31,-.11),turn=2*s.u,emo='scared')

@shot('n1','station',(900,390,1.49),('and',.64,-.1),pan=(0,110,1.07))
def sit(s):
    with Frame(s) as f:
        queue(f)
        deck(f,at(f,'sit',.48,-.09),turn=2*s.u)
@shot('n2','station',(1210,505,1.14))
def brake(s):
    with Frame(s) as f:
        queue(f)
        deck(f,turn=1.2*at(f,'tight',.65,-.4),emo='angry')
@shot('n2','above',(1150,690,1.04),('the cabin',.31),pan=(140,55,1.07))
def halt(s):
    with Frame(s,fall=1,cable='ben',emo='scared') as f:
        f.options.update(sag=.32*(1-at(f,'stops',.54,-.36)),swing=.07*sin(5*s.u)/(1+s.u))
@shot('n3','face',(770,1060,2.12),pan=(60,12,1.08))
def fist(s):
    with Frame(s,face=dict(emo='focused')): pass
@shot('n3','face',(1080,656,.837),('seven',.54))
def hungry(s):
    with Frame(s) as f:
        k=at(f,'no',.3,-.14)
        f.options.update(face=dict(emo='sad' if k>.5 else 'focused',look=(.8-k,k)))
def nail(f,d):
    def draw(c):
        if d:
            x,y=835,1019+92*d*d
            for sign in (1,-1):
                pts=[(x+sign*a,y+b) for a,b in [(0,0),(55,17),(39,32),(129,40),(111,56),(240,80),(285,78),(388,94),(443,89),(575,114),(712,113)]]
                pts=[(a,1019+92*d*d+(b-1019-92*d*d)*(1-.5*d)) for a,b in pts]   # stays inside the top boards
                q.line(c,pts[:2+int(10*d)],q.INK,5+10*d)
        with q.local(c,655,1084+92*d*d,1,d*1.65):
            q.line(c,[(0,0),(0,-60*d)],q.INK,8)
            q.oval(c,0,-60*d,12,5,'cddbe4',q.INK,3)
    f.put(1200,draw)


@shot('n5','ben',(910,968,1.85))
def split(s):
    with Frame(s) as f:
        d=.45*at(f,'cracks',.72,-.08)
        deck(f,damage=d,look=(0,1),emo='scared')
        nail(f,d)
def queue(f,omar=True):
    def paint(c):
        for j in range(4): G.board(c,-40,604+j*36,310,37,0,"bd7548")
        for i,who in enumerate(['GRAN1','TEAM3','GRAN0','BROCK','TEAM1']):
            x,y=[(292,635),(405,640),(182,684),(326,700),(55,680)][i]
            p=M.pose('idle',f.t+i,1,who)
            p.update(emo='scared',look=(1,.2))
            K.draw(c,who,x,y,p,f.t+i,.65+i*.048)
    f.put(1,paint)
    if omar:
        omar_at(f,123,715,1.25)


@shot('n5','station',(950,492,.94),('it\'s',.35),pan=(0,30,1.05))
def old(s):
    with Frame(s) as f:
        queue(f)
        deck(f,damage=.45+.12*at(f,'not'),emo='scared',look=(0,1))

def omar_at(f,x,y,k,d=1,move="idle",pose=None,extra=None,**over):
    def paint(c):
        p=pose or M.pose(move,f.t,d,'OMAR')
        p.update(emo='scared',mouth=f.voice('OMAR'))
        p.update(over)
        r=K.draw(c,'OMAR',x,y,p,f.t,k)
        q.plaster(c,r,False)
        if extra: extra(c,r)
        f.s.rigs['OMAR']=r
    f.put(y,paint)
BOTH=(1,1)


@shot('n6','ben',(1020,994,1.49))
def stamp(s):
    with Frame(s) as f:
        deck(f,damage=.57,flat=(at(f,'press',.3),at(f,'flat',.29,-.15)))
        nail(f,.57)
@shot('n6','ben',(704,1008,1.85),('big',.42),pan=(-35,12,1.04))
def pause(s):
    with Frame(s) as f:
        d=.57+.1*at(f,'crack',.37,-.2)
        deck(f,damage=d,flat=BOTH)
        nail(f,d)
@shot('n6','ben',(975,723,.96),('then',.79))
def resume(s):
    with Frame(s) as f:
        d=.67+.18*at(f,'goes')
        deck(f,damage=d,flat=BOTH,look=(.6,1),emo='scared')
        nail(f,d)
@shot('n7','station',(685,487,1.4),pan=(122,10,1.04))
def dash(s):
    with Frame(s) as f:
        queue(f,False)
        path=A.Walk('OMAR',123,550,1.25,f.said('runs')-.17,'run')
        x,p,_=path.at(s.u)
        omar_at(f,x,715,1.25,pose=p,reach={'l':(-.074,-.403),'r':(.115,-.49)})
        deck(f,damage=.85,flat=BOTH,emo='scared',look=(-1,0))
def warning(f,move='idle',d=1,**kw):
    queue(f,False)
    omar_at(f,550,715,1.25,d,move,**kw)


@shot('n7','station',(737,421,1.89),('behind',.42))
def okay(s):
    with Frame(s) as f:
        warning(f,look=(-1 if s.u<1 else 1,.2))
        deck(f,damage=.85,flat=BOTH,emo='happy' if at(f,'okay')>.1 else 'sad',look=(-1,0))
@shot('o1','station',(766,378,2.28))
def shout(s):
    with Frame(s) as f:
        warning(f,emo='angry',reach={'r':(.235,-.52+.18*at(f,'floor',.36,-.35))})
        deck(f,damage=.85,flat=BOTH,emo='scared',look=(-1,0),mouth=0)
@shot('b1','face',(1150,663,.802))
def falls(s):
    with Frame(s) as f:
        f.options.update(face=dict(emo='scared',look=(-1+2*at(f,'she',.24,-.18),0)))
@shot('n8','face',(1060,633,.845),pan=(-50,-20,1.01))
def reflex(s):
    with Frame(s) as f:
        k=at(f,'mouth',.45,-.37)-at(f,'exactly',.36)
        f.options.update(face=dict(emo='happy' if k>.7 else 'sad',
                                   mouth=.48*k,look=(-.7,at(f,'know'))))
@shot('n8','face',(840,1130,2.14),('come',.48),pan=(87,0,1.04))
def white(s):
    with Frame(s) as f:
        def splinter(c):
            y=1135+11*sin(5*s.u)
            G.poly(c,[(720,y-36),(671,y-86+3*sin(31*s.u)),(740,y-42)],'daa058',3)
        f.put(2,splinter)
@shot('b2','face',(981,495,1.04))
def truth(s):
    with Frame(s) as f:
        k=at(f,'not',.36,-.34)
        f.options.update(face=dict(emo='sad',look=(0,1-k),motion_yaw=0,face_yaw=0))
def move(camera,shot,u):
    if shot.action=='c07_help_me' and u<1.32:
        return dict(camera,cx=894,cy=452,z=3.8+.11*u)
    return camera


def cry(f,d):
    pose=dict(emo='scared',look=(d*.6,-.26),face_yaw=d*.22,motion_yaw=0)
    q.own_mouth(pose,0,0,width=.7,tears=.8,t=f.t)
    def shout(c,th,spec):
        q._mouth_space(c,spec['male'],th)
        h=.18+.12*f.voice('BEN')
        q.oval(c,0,.02,.214,h,'722139','2d1829',.032)
        q.oval(c,0,.02+.59*h,.131,.29*h,'ed7987')
        q.oval(c,0,.02-.73*h,.113,.12*h,'fff9eb')
    q._overlay(pose,shout)
    return q.seal('BEN',{},pose)


@shot('b3','station',(928,475,1.04))
def help_me(s):
    import ifnlib
    with Frame(s) as f:
        warning(f)
        deck(f,damage=.85,flat=BOTH,**cry(f,-1))
        if .07<s.u<1.32:
            f.put(1500,lambda c:ifnlib.bubble(c,'Help me!',2,1035,372,(908,441),s.u*30,28,208))


@shot('n9','station',(659,416,1.79),pan=(-140,0))
def calculate(s):
    with Frame(s) as f:
        k=at(f,'people',.29,-.39)
        warning(f,emo='focused',look=(1-2*k,.5-.5*k),face_yaw=.8-1.6*k)
        deck(f,damage=.85,flat=BOTH,emo='sad',look=(-1,0),face_yaw=-.7)
@shot('n9','station',(577,457,1.62),('and',.63,-.3))
def tally(s):
    with Frame(s) as f:
        def pencil(c,r):
            x,y=r['hands']['r']
            a,b=r['hands']['l']
            q.box(c,a-26,b-62,57,62,'fff7db',5,4)
            for j in range(4):
                q.line(c,[(a-18,b-54+11*j),(a+17,b-54+11*j)],'a89789',2)
            q.line(c,[(x+9,y+9),(x-34,y-18+11*sin(15*s.u))],'e1a337',9)
        warning(f,d=-1,emo='focused',extra=pencil,
                reach={'r':(-.19,-.49+.025*sin(12*s.u)),'l':(.05,-.42)})
        deck(f,damage=.85,flat=BOTH,emo='sad',face_yaw=-.7)
@shot('o2','station',(713,410,1.48),pan=(-149,0))
def hundred(s):
    with Frame(s) as f:
        k=at(f,'so',.43,-.29)
        warning(f,d=-1 if k>.5 else 1,emo='focused',motion_yaw=.15,face_yaw=.85-1.7*k,look=(1-2*k,0),
                reach={'r':(.21-.40*k,-.55-.05*k*sin(9*s.u)),'l':(-.07,-.5)})
        deck(f,damage=.85,flat=BOTH,emo='sad',face_yaw=-.7,mouth=0)
def join(f):
    def arrival(i):
        if not i: return f.said('takes')+.34
        if i<12: return f.said('then')+.11*i
        if i<15: return f.said('three')+.31*(i-12)+.17
        if i==99: return f.said('omar')-.13
        if i==98: return f.said('-nine')+.26
        if i==97: return f.said('-eight')+.32
        return f.said('grandmothers')+.4+.013*(i-15)
    # Isolate the two spoken counts from the vanishing point of the long line.
    slots=None
    if f.s.shot.action=='c07_grans':
        slots=[(i,1800-(i-12)*573,757-(i-12)*39,798,1) for i in (12,13,14)]
    elif f.s.shot.action=='c07_town':
        slots=[(i,1890-(i-96)*575,784-(i-96)*42,740,1) for i in (96,97,98)]
    f.options.update(chest=True,slots=slots,count=sum(arrival(i)<=f.t for i in range(100)),arrival=arrival)


@shot('n10','line',(1690,765,1.32))
def brock(s):
    with Frame(s) as f: join(f)
@shot('n10','line',(1200,675,.81),('then',.2,-.24))
def players(s):
    with Frame(s) as f: join(f)
@shot('n10','line',(1200,675,.85),('three',.36,-.2),pan=(-64,0))
def grans(s):
    with Frame(s) as f: join(f)
@shot('n10','line',(1200,675,.855),('ninety',.5,.1),pan=(-60,0,1.05))
def town(s):
    with Frame(s) as f: join(f)
@shot('n10','line',(1700,634,1.56),('and omar',.75),pan=(-83,0))
def last(s):
    with Frame(s) as f: join(f)
@shot('n11','ben',(912,699,.869),pan=(0,19,1.01))
def breakaway(s):
    with Frame(s) as f:
        d=.85+.15*at(f,'breaking',.72,-.34)
        deck(f,damage=d,tail=True,flat=BOTH,emo='scared',look=(0,1))
        nail(f,d)
@shot('n11','face',(1064,675,.813),('you have',.52))
def burden(s):
    with Frame(s) as f:
        k=at(f,'down',.7)
        f.options.update(face=dict(emo='sad',look=(k,1-k),face_roll=.06*(1-k)))
# Filmkit locks an automatic bubble to the whole line. Split this speech
# on "I lied" and keep the speaker's tail only on his side of the cut.
@shot('b4','face',(1090,570,.94),pan=(-173,-44))
def confess(s):
    from filmkit import core
    import ifnlib
    with Frame(s) as f:
        f.options.update(face=cry(f,1))
        def breath(c):
            for j in range(6):
                t=(s.u*1.14+j/6)%1
                G.oval(c,942+365*t,662-105*t+19*sin(4*j),31+67*t,16+52*t,
                       'ffffff',a=.26*sin(pi*t),out=False)
        f.put(1400,breath)
        def speech(c):
            words,_=core._aligned_visible(s.shot.line,s.t)
            if words:
                ifnlib.bubble(c,"Rosie! Dad isn't coming! He's not coming home!",min(words,8),
                              1580,306,(1160,602),s.u*30,50,570)
        f.put(1500,speech)
@shot('b4','cabin',(992,875,2.5),('i lied',.72))
def heard(s):
    with Frame(s,fall=1,emo='sad',listen=True,swing=.018*sin(s.u*3)) as f:
        import ifnlib
        n=sum(f.t>=f.said(w) for w in ('i','lied','to','you'))
        if n: f.put(1500,lambda c:ifnlib.bubble(c,'I lied to you!',n,773,985,(540,987),f.t*30,24,178))
@shot('n12','wide',(988,654,1.17),pan=(213,0,1.02,'ease'))
def echo(s):
    with Frame(s,t=.5,fall=1,cable='line',emo='sad',listen=True): pass
@shot('n12','cabin',(1120,842,1.52),('and then',.51))
def quiet(s):
    with Frame(s,fall=1,listen=True,emo='sad'): pass
@shot('n13','ben',(949,685,.875))
def exhale(s):
    with Frame(s) as f:
        deck(f,damage=1,tail=True,flat=BOTH,emo='sad',look=(0,1),lean=-.12+.15*at(f,'go',.88))
        nail(f,1)
@shot('n13','face',(628,1120,3.38),('times fifty',.24,-.47))
def fifty(s):
    with Frame(s): pass
@shot('n13','shoes',(1174,707,.886),('a hundred',.44))
def skid(s):
    with Frame(s) as f:
        f.options.update(slide=at(f,'slide',1.65,-.13))
@shot('n13','face',(705,1110,2.82),('times twenty',.72,-.34))
def empty(s):
    with Frame(s): pass
@shot('n14','wide',(1280,825,1.77))
def metre(s):
    with Frame(s,cable='line',emo='scared',listen=True) as f:
        k=at(f,'drops',.53)
        f.options.update(fall=1+.15*k,swing=.093*sin(pi*k))
@shot('n14','hands',(1160,665,.85),('and it',.39,-.46))
def lock(s):
    with Frame(s) as f:
        f.options.update(slide=at(f,'stops',.5,-.5))
@shot('n14','cabin',(1125,890,2.07),("they've",.69))
def safe(s):
    with Frame(s,fall=1.04,listen=True,swing=.048*sin(7*s.u)/(1+6*s.u),
               emo='scared' if s.u<.52 else 'smile'): pass
def rise(f,k):
    deck(f,1-k,damage=1,tail=True,flat=BOTH,size=.89,emo='smile',look=(-.8,.04),face_yaw=-.46+.21*k)
    def team(c):
        for j in range(4): G.board(c,-40,604+j*36,310,37,0,'bd7548')
        y=710+.78*58-K.height('BEN',1.48*.89)*(.343+.267*k+.006*sin(5*f.t))
        for who,x,scale in [('TEAM1',142,1.13),('OMAR',358,1.21),('BROCK',596,1.34)]:
            p=M.pose('pull',f.t,1,who)
            p.update(emo='focused',root_y=.151*(1-k))
            hands=dict(r=(x+127,y))
            if who!='OMAR': hands['l']=(x+53,y)
            else: hands['l']=(x-25,528)
            p=A.touch(p,who,x,732,scale,**hands)
            r=K.draw(c,who,x,732,p,f.t,scale)
            for lab in ('r' if who=='OMAR' else 'lr'):q.fist(c,who,r,lab)
            if who=='OMAR': q.plaster(c,r,False)
    f.put(10,team)


@shot('n15','station',(788,458,2.4))
def boy(s):
    with Frame(s) as f:
        rise(f,0)
@shot('n15','station',(743,433,1.34),('holding',.49,-.19))
def stand(s):
    with Frame(s) as f:
        rise(f,at(f,'holding',.95,-.11))
@shot('n16','line',(1200,675,.806))
def haul(s):
    with Frame(s,state='hold',chest=True,arrival=lambda i:0) as f:
        f.options.update(step=2*at(f,'walk',3.47,-.09))
@shot('n16','wide',(1127,705,.93),('step',.48,-.2),pan=(-175,-21,1.05))
def return_trip(s):
    with Frame(s,cable='line',listen=True,emo='smile') as f:
        k=at(f,'step',1.96,-.25)
        f.options.update(t=.5-.411*k,fall=1.15*(1-k),swing=-.05*sin(pi*k))
BEN=(463,1092)
ROSIE=(686,1092)


@shot('n16','land',(1200,675,.8),('and the cabin',.76))
def dock(s):
    with Frame(s,t=.17*(1-ramp(s.u,0,.73)),bridge=ramp(s.u,.73,1.46),
               door=0,listen=True,emo='smile') as f:
        f.on('BEN','idle',BEN,emo='sad')
@shot('n17','land',(1128,780,1.13),pan=(-260,0,1.05))
def approach(s):
    with Frame(s,bridge=1,listen=True,emo='smile') as f:
        k=at(f,'opens',.92,-.15)
        f.options.update(door=k,rosie=None)
        f.on('BEN','idle',BEN,emo='sad')
        # The same walker passes the window mullion and steps down to the bridge.
        def reveal(c):
            c.save()
            edge=1181+370*k
            c.rectangle(0,0,edge-11,1350)
            c.rectangle(edge+11,416,2330-edge,408)
            c.clip()

        f.put(1091,reveal)
        f.put(1093,lambda c:c.restore())
        if s.u<1.49:
            f.walk('ROSIE',(1652,1092),'exit',.07,emo='sad')
        else:
            f.walk('ROSIE','exit',ROSIE,f.said('rosie')-.28,emo='sad')


def haze(f):
    def air(c):
        fog=G.cairo.LinearGradient(0,820,0,970)
        # Resolve to the frame already used by the c08 sweep.
        density=.58
        if f.s.shot.action=='c07_balance':
            density*=1-ramp(f.t,0,3.7)
        fog.add_color_stop_rgba(0,.90,.94,.97,density)
        fog.add_color_stop_rgba(1,.90,.94,.97,0)
        c.save()
        c.set_source(fog)
        c.paint()
        c.restore()
    f.put(-40,air)


def reunion(s,b=None,r=None):
    with Frame(s,bridge=1,door=1,rosie=None,emo='smile') as f:
        haze(f)
        f.on('BEN','idle',BEN,1,over={'emo':'sad','look':(1,.25),**(b or {})})
        f.on('ROSIE','idle',ROSIE,-1,over={'emo':'sad','look':(-1,-.3),'motion_yaw':-.15,'face_yaw':-.19,**(r or {})})


@shot('r1','land',(647,691,2.54),pan=(-99,0))
def tuesday(s):
    f=Frame(s)
    k=at(f,'tuesday',.53,-.37)-at(f,'washing',.62)
    reunion(s,dict(look=(.8,k)),dict(reach={'l':(-.094-.332*k,-.29-.218*k)},
                                    look=(-1,k-.3)))
@shot('n18','kitchen',(1750,877,2.24))
def fourth(s):
    with Frame(s,plates=3,memory=True) as f:
        k=at(f,'put',.62,-.13)
        x,y=1879+47*k,873+92*k
        def reach(p):
            a=A.touch(p,'ROSIE',1762,1077,s.scale(1077),r=(x-43,y))
            return dict(reach=a['reach'],elbows={})
        f.seat('BEN','table_l',emo='sad',over=dict(look=(1,.7)))
        f.seat('ROSIE','table_r',emo='sad',over=reach)
        def plate(c):
            rig=s.rigs['ROSIE']
            a,b=rig['hands']['r']
            for col,width in [(q.INK,29),('d66a95',23)]:
                q.line(c,[(1811,895),(a,b)],col,width)
            for w,h,col in [(48,16,'ffffff'),(35,11,'ebf6fa')]:
                q.P.oval(c,x,y,w,h,col,2)
            q.oval(c,a,b,12,12,'ffcfac',q.INK,3)
        f.put(1220,plate)
@shot('r2','land',(663,708,2.54),pan=(-73,0))
def palm(s):
    f=Frame(s)
    k=at(f,'you',.59,-.56)
    x,y=567,942-97*k
    def touch(who,pos,dy):
        def apply(p):
            side='r' if who=='BEN' else 'l'
            aim={side:(x+(6 if dy else -6),y+dy)}
            a=A.touch(p,who,*pos,s.scale(pos[1]),**aim)
            return dict(emo='sad',motion_yaw=-.15 if dy else .45,face_yaw=-.17 if dy else .45,reach=a['reach'],elbows={},
                        look=(1 if who=='BEN' else -1,.9-k))
        return apply
    with Frame(s,bridge=1,door=1,rosie=None,emo='smile') as f:
        haze(f)
        f.on('BEN','idle',BEN,1,over=touch('BEN',BEN,0))
        f.on('ROSIE','idle',ROSIE,-1,over=touch('ROSIE',ROSIE,12))
@shot('b5','land',(512,681,2.76),pan=(-41,0))
def why(s):
    k=at(Frame(s),'up',.47,-.25)
    reunion(s,dict(emo='smile' if k>.68 else 'sad',look=(1,.32-.73*sin(pi*k))))
@shot('r3','land',(647,701,2.88))
def cars(s):
    reunion(s,dict(emo='smile'),dict(emo='neutral',look=(-.75,-.24)))


def embrace(s):
    with Frame(s,bridge=1,door=1,rosie=None,emo='smile') as f:
        haze(f)
        t=f.t-f.said('hugs')
        a=f.t-f.said('lose')
        lean=.125*sin(6*a)*ramp(a,-.3,.2)*(1-ramp(a,.44,2.22))
        def rock(c):
            c.save()
            c.translate(577,1092); c.rotate(lean); c.translate(-577,-1092)
        f.put(1091,rock)
        f.put(1093,lambda c:c.restore())
        f.pair('hug',('BEN','ROSIE'),(577,1092),start=f.said('hugs')-.4,
               over={'BEN':lambda p:dict(emo='surprise' if t<.92 else 'happy',
                                          lean=p.get('lean',0)+lean),
                     'ROSIE':lambda p:dict(lean=p.get('lean',0)+lean)})


@shot('n19','land',(601,675,2.48))
def squeeze(s): embrace(s)
@shot('n19','land',(767,812,1.43),('that you',.32),pan=(203,0,.87,'ease'))
def balance(s): embrace(s)

# Passenger heads on a 412px sprite and cached runners are registered by
# motionqa only when Cairo builds each sprite, not when it paints it.
# On n17 the window passengers use cached sprites behind a live walker.
WAIVE['POP']={
    'c07_'+i for i in (
        'b1_01 b2_01 b4_01 b5_01 n10_01 n10_02 n10_03 n10_04 n10_05 '
        'n11_02 n12_01 n12_02 n13_04 n14_03 n16_01 n17_01 n19_02 '
        'n2_02 n3_01 n3_02 n8_01 n8_02 r1_01 r2_01 r3_01').split()
}
# Matching red varsity uniforms by design. The elderly umbrella carrier
# and Omar in glasses and plaster have similar greens but distinct faces.
WAIVE['LOOKALIKE']={'c07_'+i for i in (
    'b3_01 n10_01 n10_04 n10_05 n15_01 n15_02 n16_01 n1_01 n1_02 n2_01 '
    'n5_02 n7_01 n7_02 n9_01 n9_02 o1_01 o2_01').split()}
# Ben turns away from the car and calls back to the queue across a
# close-to-wide cut. The bubble changes sides with this deliberate turn.
WAIVE['BUBBLE_FLIP']={'c07_b3_01'}
# The runner passes in front of the stationary team. On the flagged
# frame Brock is entirely behind Omar's torso (checked adjacent frames).
WAIVE['FACE_COVER']={'c07_n7_01'}
# Both face shots show the same distant cabin. The passenger sprite is
# cached on reuse, so its local rig is absent from the next QA record.
# n17_01: Rosie is the passenger sprite in the window before and after the cut (looked at, 2026-12-24).
WAIVE['CUT_GONE']={'c07_b4_01','c07_n17_01'}
# At the wide cut the QA hook compares local coordinates from two
# runner sprite surfaces. The visible feet use the same arrival clock.
WAIVE['CUT_LEVEL']={'c07_n10_02'}

# 13906 compares local sprite origins of TOWN1 and TOWN6, both outside
# the close crop on Omar, Brock and the team. Checked at native size.
WAIVE['DEPTH_SCALE']={'c07_n10_05'}
# 15126–15195 compares the same two sprite-local floors during the haul.
# Final painted heights decrease with distance along G.ranks (verified 15126).
WAIVE['DEPTH_SCALE'].add('c07_n16_01')
