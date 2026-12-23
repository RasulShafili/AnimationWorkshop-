"""One good question. The same smile goes from the studio to the stairs."""
import math
import sn_kit as q
import sn_inserts as ins
from sn_kit import Frame, cut, ramp, oval, text, line, _box as box

CUTS, WAIVE, AIR, NEW_TIME = [], {}, set(), set()
S,T,H='studio:day','town:night','kitchen:night'
B,R,C='BEN','ROSIE','CAMERAMAN'
# the policeman of the film; if another chapter has given him to the cast, it is the same man
COP=next((n for n in ('POLICE','COP','OFFICER','POLICEMAN') if n in q.K.CAST),None) or q.K.add('COP','X57:adult:m',dict(costume='shirt'),
    top='3a4152',pants='2c303c',hair='crew',hat='police',hat_col='2c303c',glasses=False)
insert=(1200,675,.86)


def portrait(c,who,x,y,h,t,emo='sad',cover=False):
    p=q.M.pose('idle',t,1,who)
    p.update(emo=emo,face_yaw=0)
    if who==B:
        p.update(lean=.034*math.sin(t*2.8),look=(.19*math.sin(t*2),0))
    if cover:
        p=q.M.pose('sit',t,-1,who)
        p.update(emo=emo,face_yaw=-.21,reach={**p['reach'],'r':(-.087,-.61)},arms_front=True)
        y-=h*.19
    scale=h/q.K.height(who,1)
    rig=q.K.draw(c,who,x,y+.77*h,p,t,scale)
    if cover:
        rig['who']=who
        ins.hush(c,rig)


def screen(c,x,y,w,h,who,t,lit=True):
    box(c,x-w/2-14,y-h/2-14,w+28,h+28,'19192c',12)
    box(c,x-w/2,y-h/2,w,h,'9cbfd1' if lit else '686e80',6)
    c.save()
    c.rectangle(x-w/2,y-h/2,w,h)
    c.clip()
    portrait(c,who,x,y+(.03 if who!=B else -.04)*h,1.93*h,t,'sad' if who!=B else 'neutral',who==R)
    c.restore()
    oval(c,x+w*.41,y+h/2+7,4,4,'f94234' if lit else '858396')


def c06_memory(s):
    with Frame(s,memory=True,set_live=False) as f:
        def monitors(c):
            box(c,-40,-40,2480,1430,'272438')
            for i in range(9):                   # acoustic wall of the control room
                box(c,20+270*i,-20,236,900,'302c46',14,0)
            box(c,-40,1040,2480,360,'3a3049',4,7,'171828')
            line(c,[(-40,1062),(2440,1062)],'5b4b70',10)
            for i in range(46):                  # faders and lamps of the desk
                x=60+51*i
                line(c,[(x,1130),(x,1240)],'1b1b2a',9)
                box(c,x-15,1170+34*math.sin(i*2.1)+5*math.sin(3*s.u+i),30,20,'cfd2de',4,2)
                oval(c,x,1098,7,7,('ff5a4a','58d27a','ffc24a')[(i*7)%3],a=.55+.45*math.sin(4*s.u+i*1.7))
            for i,(who,word) in enumerate(zip(('BAKER',R,'OMAR'),('missus',"rosie's","omar's"))):
                x=495+i*705
                lit=f.said(word)<=s.u and (i==2 or s.u<f.said(("rosie's","omar's")[i]))
                if lit:
                    q.halo(c,x,560,640,'b6faff',.5)
                box(c,x-46,800,92,220,'151626')
                box(c,x-170,1006,340,36,'171828')
                k=1.05 if lit else 1.
                screen(c,x,560,620*k,540*k,who,s.u,lit)
        f.put(1300,monitors)


def c06_lens(s):
    with Frame(s,set_live=False) as f:
        def lens(c):
            box(c,0,0,2400,1350,'30283a')
            box(c,315,58,1770,1240,'45495a',92)
            for r,col in [(590,'171821'),(523,'363946'),(482,'191c2b'),(414,'39516b'),(370,'233450')]:
                oval(c,1160,675,r,r,col,q.PEN,9)
            c.save()
            c.arc(1160,675,367,0,math.tau)
            c.clip()
            c.translate(1160,675)
            c.rotate(math.pi)
            box(c,-250,-190,500,640,'e0a53c',60,9,'7a4a22')
            box(c,-205,-140,410,560,'f2bd55',40,0)
            portrait(c,B,0,-30,1130,s.u,'neutral')
            c.restore()
            oval(c,991,488,78,55,'fffafe',a=.28)
            on=s.u>=f.said('camera')-.25
            oval(c,1890,315,64,64,'ff382e' if on else '741822',q.PEN,9)
            if on:
                q.halo(c,1890,315,159,'ff3934')
                text(c,1885,465,'ON AIR',58,'ffe4d1')
        f.put(1350,lens)


def studio(s):
    a,t=s.shot.action,s.u
    fall=a=='c06_fall'
    with Frame(s) as f:
        hit=f.said('foot')
        broadcast(f,ramp(t,hit-.68,hit) if fall else int(f.id=='c06_n5'))
        def card(c,r):
            x,y=r['hands']['r']
            box(c,x-9,y-49,76,44,'ffe5ba',4,2)
            text(c,x+29,y-19,'TV',21,'8b2547')
        if a!='c06_ask':                         # the close-up belongs to Ben alone
         f.on('HOST',at='host',turn=.48,after=card,
             over=dict(lean=.07,reach={'r':(.31,-.5)},emo='smile'))
        f.on(C,at=(2110,1080),d=-1,turn=.12,over=dict(look=(-.4,.6 if f.id=='c06_n5' else 0),lean=(-.13*q.bell(t,hit,hit+.5)+.05*q.bell(t,hit+.35,hit+.8)) if fall else 0))
        if fall and hit<t<hit+.4:                # clang: short lines and dust round the lamp
            def clang(c):
                v=(t-hit)/.4
                for i in range(9):
                    a=math.pi*(1.02+.12*i)
                    r0,r1=70+90*v,105+130*v
                    line(c,[(2150+r0*math.cos(a),1085+r0*math.sin(a)),(2150+r1*math.cos(a),1085+r1*math.sin(a))],'fff3c4',9*(1-v)+1)
                for d in (-1,1):
                    oval(c,2150+d*(60+110*v),1112,36+26*v,17+9*v,'cbb6c8',a=.55*(1-v))
            f.put(1141,clang)
        if a=='c06_air':
            f.walk(B,(1530,1115),(1200,1115),over=dict(emo='sad'))
        elif fall:
            if t<hit:
                f.seat(B,'gold',turn=0,over=dict(emo='neutral',look=(0,0)))
            else:
                s.rise(B,'gold',(1350,1115),t0=hit+.05,over=f.face(B,over=dict(emo='scared')))
        elif f.id=='c06_n5':
            f.on(B,at=(1350,1115),d=-1 if a=='c06_clap' else 1,turn=.75,over=dict(emo='surprise',look=(-.5 if a=='c06_clap' else .5,-.2)))
        else:
            k=ramp(t,f.said('fix'),f.said('question')) if a=='c06_idea' else float(a=='c06_ask')
            f.seat(B,'gold',turn=0,over=dict(emo='smile' if k>.7 else 'sad',
                   look=(0,.68*(1-k)),lean=.08*(1-k)))


c06_air=c06_gold=c06_idea=c06_ask=c06_fall=c06_pain=c06_clap=studio
CUTS.extend([
 ('c06_n1',[cut(S,'c06_air','wide','wide'),cut(S,'c06_gold',(1170,816,1.45),'full'),
            cut(S,'c06_memory',(1200,675,.815),'close')],[('they give',.28),('you think',.52)]),
 ('c06_n2',[cut(S,'c06_idea',(1055,760,1.88)),cut(S,'c06_lens',insert,'close')],[('so you',.72)]),
 ('c06_b1',[cut(S,'c06_ask',(1225,774,4.36),'close',True)])])


def c06_windows(s):
    with Frame(s,people=None) as f:
        def windows(c):
            # One broadcast feed relayed to every window.
            sf=q.cairo.ImageSurface(q.cairo.FORMAT_ARGB32,144,132)
            ctx=q.cairo.Context(sf)
            screen(ctx,72,66,103,89,B,s.u)
            for x in (332,567,804,1720,2032):
                q.PL.stamp(c,sf,x-72,90)
        f.put(890,windows)
        # they look up at the windows; then the toks run through the street
        first=f.said('every')
        for i,(x,y,d,turn) in enumerate(SPOTS):
            at=first+.17*((i*4)%9)
            up=1-ramp(s.u,at-.1,at+.1)
            f.on(FOLK[i],at=(x,y),d=d,turn=turn*(.45+.75*up),t=s.u+.6*i,yes=at,over=dict(look=(.3,-.9*up)))


FOLK=[w for w in q.PL.residents() if w!=q.PL.residents()[-1]][:8]+['OWNER']
SPOTS=[(235,1062,1,.8),(505,1130,-1,.9),(742,1008,1,.3),(985,1085,1,.9),(1150,1012,-1,.5),
       (1430,1128,-1,.85),(1625,1016,1,.6),(1900,1098,-1,.9),(2125,1030,-1,.4)]


def c06_family(s):
    with Frame(s) as f:
        for who,x in [('MOM',370),(R,675)]:
            f.on(who,at=(x,1130),yes=f.said('yes'),turn=.34,over=dict(look=(.7,-.3)))
        def tv(c):
            box(c,878,880,270,316,'734a3b')
            screen(c,1008,778,263,189,B,s.u)
            q.halo(c,913,762,225,'d2f5ff',.18)
        f.put(1210,tv)


def c06_joy(s):
    t=s.u
    with Frame(s,people=None) as f:
        wet=.75*ramp(t,f.said('minute')-.1,f.said('minute')+.7)     # beautiful first, the tears come with "a minute"
        glad=dict(eyes='smile' if wet<.3 else None,tears=wet)
        moves=[(0,'dance',280,1075,1),(1,'fist_pump',545,1010,1),(2,'dance',770,1120,-1),(5,'dance',1480,1125,1),(6,'clap',1650,1010,-1),(7,'dance',2130,1040,-1)]
        for i,mv,x,y,d in moves:
            f.on(FOLK[i],mv,at=(x,y),d=d,turn=.25,t=t+.37*i,**glad)
        f.pair('hug',(FOLK[3],'OWNER'),at=(1080,1050),start=-.6,faces={w:dict(glad) for w in (FOLK[3],'OWNER')})
        # the policeman throws his cap and catches it
        u=(t+.35)%1.25/1.25
        up=.08<u<.86
        def cap(c,r):
            if not up:
                return
            hx,hy,R=r['head']
            v=(u-.08)/.78
            c.save()
            c.translate(hx+.35*R,hy-1.0*R-4*v*(1-v)*2.7*R)
            c.rotate(math.tau*v)
            box(c,-.75*R,-.30*R,1.5*R,.42*R,'343b4c',.18*R,.05*R,'1d202a')
            box(c,-.55*R,-.02*R,1.1*R,.22*R,'20242f',.06*R,.05*R,'1d202a')
            line(c,q._curve((-.6*R,.22*R),(-.2*R,.36*R),(.2*R,.36*R),(.6*R,.22*R)),'14161d',.12*R)
            oval(c,0,.08*R,.12*R,.12*R,'f2c14e')
            c.restore()
        f.on(COP,at=(1850,1120),d=-1,turn=.2,after=cap,outfit=dict(hat=None) if up else {},
             over=dict(arms_front=True,reach={'r':(.24,-1.0-.05*q.bell(u,0,.2)),'l':(-.2,-.82)}),**glad)


CUTS.extend([
 ('c06_n3',[cut(T,'c06_windows',(1200,618,.93),'wide'),cut(H,'c06_family',(720,798,1.42))],[('the whole',.57)]),
 ('c06_n4',[cut(T,'c06_joy',(1200,770,.96),'wide')]),
 ('c06_n5',[cut(S,'c06_fall',(1620,763,1.16),'full'),cut(S,'c06_pain',(2110,650,3.05),'close'),
            cut(S,'c06_clap',(815,672,1.45),'wide')],[("he's smiling",.39),("and he's",.8)])])


STREET=[(0,225,1062,1,'wave'),(1,372,1090,1,'idle'),(2,752,996,1,'clap'),(3,1010,1040,-1,'wave'),(4,1215,992,-1,'idle'),
        (5,1445,1045,-1,'wave'),(6,1632,1000,1,'idle'),(7,2165,1082,-1,'film_phone')]


def blaze(c,t):
    """the corner cafe burns: behind the glass and up through the awning"""
    FX=q.FX
    c.save()
    c.rectangle(1716,500,560,430)
    c.clip()
    q.halo(c,2010,800,420,'ff8a2a',.75)
    for x,w,h in ((1800,150,150),(1960,210,235),(2130,190,190)):
        FX.fire_ground(c,x,884+14*math.sin(x*.7),t+x*.01,size=h,width=w,night=1,scorch=False)
    c.restore()
    FX.smoke_column(c,2060,470,t+2,size=430,dark=.45,drift=.15)
    for x,w,h in ((1935,150,105),(2075,190,165),(2195,120,95)):
        FX.fire_ground(c,x,535+8*math.sin(x),t+x*.013,size=h,width=w,night=1,scorch=False)


def street(s):
    a,t=s.shot.action,s.u
    with Frame(s,people=None) as f:
        shop=a!='c06_lost'                       # the fire is told one line later
        if a=='c06_shop':                        # out of the picture in the close shot
            f.put(886,lambda c:blaze(c,t))
        for i,x,y,d,mv in STREET:
            f.on(FOLK[i],mv,at=(x,y),d=d,turn=(.55,.3,.75)[i%3],t=t+.6*i,over=dict(look=(.3,0)))
        w=math.sin(9*t)                          # the owner waves at the fire like at a train
        if shop:
            f.on('OWNER',at=(1870,1062),d=1,turn=1.02,over=dict(look=(.7,-.5),arms_front=True,reach={'r':(.27+.055*w,-.93),'l':(-.16,-.40)}))
        def glove(c,r):
            x,y=r['hands']['r'][:2]
            box(c,x-17,y-64,37,66,'bb313a',16,3)
            oval(c,x-18,y-29,10,16,'bb313a',q.PEN)
            box(c,x-19,y-12,40,14,'fff0bd',3,2)
        f.on('LOSTBOY',at='boy',turn=.31,after=glove,
             over=dict(reach={'r':(.36,-.68)},look=(.67,-.6)))
        if a=='c06_lost':
            f.walk(B,(2040,1195),(1310,1195),gait='run',t0=-.23,over=dict(emo='scared'))
        else:
            f.on(B,at=(1310,1195),turn=.75*math.sin(4*t) if a=='c06_spin' else .6,
                 over=dict(emo='surprise',mouth=.35,look=(.8*math.sin(4*t),0)))
c06_lost=c06_shop=c06_spin=street


def c06_engine(s):
    with Frame(s,flash=False) as f:
        def mug(c,r):
            x,y=r['hands']['r'][:2]
            oval(c,x+11,y-3,18,14,'ffebbd',q.PEN)
            box(c,x-29,y-28,42,49,'fff3db',6,3)
            oval(c,x-8,y-25,19,5,'582d27',q.PEN)
        f.put(886,lambda c:blaze(c,s.u))
        def cab(c):                              # two of them behind the windscreen
            c.save()
            for x in (805,1216):
                c.rectangle(x,345,379 if x>1000 else 379,313)
            c.clip()
            for i in (0,1):
                who=q.cast.FIREMEN[i]
                kw=q.A.on_seat(q.SL,s.stage,('passenger','driver')[i],who)
                rig=q.M.draw(c,'sofa',who,t=s.u+i,over=s._face(who,f.face(who,1,turn=.1,over=dict(arms_front=True,reach={'l':(-.13,-.42),'r':(.16,-.56-.05*max(0,math.sin(1.5*s.u+i)))}))),**kw)
                mug(c,rig)
            line(c,[(840,640),(1010,360)],'dff2fb',26,.10)
            line(c,[(1290,640),(1460,360)],'dff2fb',26,.10)
            c.restore()
        f.put(1160,cab)
        for i,at in ((2,(270,1100)),(3,(525,1150)),(4,(1800,1168))):
            who=q.cast.FIREMEN[i]
            f.on(who,at=at,d=(1,-1,1)[i-2],turn=(.5,.4,.3)[i-2],t=s.u+i,after=mug,over=dict(reach={'r':(.24,-.48-.05*max(0,math.sin(1.3*s.u+i)))}))


def c06_call(s):
    ins.phone(s,'help','OWNER',wave=True)


def c06_belt(s):
    with Frame(s,crowd='none',wave=.55) as f:
        f.omar(emo='scared',plain=True)


CUTS.extend([
 ('c06_n6',[cut(T,'c06_lost',(1180,928,1.32)),cut(T,'c06_shop','shop','wide'),
            cut(T,'c06_spin',(1318,838,3.0),'close')],[('a shop',.56),('at it',.9)]),
 ('c06_n7',[cut('fire_engine:night','c06_engine','wide','wide'),cut(T,'c06_call',insert,'close')],[('why would',.59)]),
 ('c06_n8',[cut('harbour:storm+rock','c06_belt',(1210,820,3.14),'close')])])


def boxes_to_ceiling(f,skip=()):
    """the same towers in every kitchen picture after the big yes. All of them touch the ceiling, the lane to the stairs is free"""
    PL=q.PL
    for x,y,p,z in [(1732,950,14.4,1218),(1565,955,15,1219),(1896,963,15,1220),(1345,1010,15.5,1015),(1130,1030,16,1035),(905,1060,16,1065),
                    (2130,1230,17,1230),(1240,1250,18,1250),(2315,1290,19,1290),(985,1300,20,1300),(1620,1338,21,1338)]:
        if x in skip:
            continue
        xm,zm=PL.kc.world(x,y)
        top=PL.kc.pt(xm,2.78,zm)[1]
        n=min(90,int((y-top)/p))
        sf=PL.tower(x,n,p,True)
        f.put(z,lambda c,x=x,y=y,sf=sf:PL.stamp(c,sf,x-112,y-sf.get_height()+4))


def stairs(s):
    a=s.shot.action
    with Frame(s,boxes=0) as f:
        boxes_to_ceiling(f)
        t=s.u
        def hold(c,r):
            x=(r['hands']['r'][0]+r['hands']['l'][0])/2
            y=r['hands']['r'][1]
            q.book(c,x,y+4,214,'wavy',-.05)
            q.M._hands(c,dict(who=R,r=r))
        f.seat(R,'stairs',turn=.32,after=hold,
               over=dict(lean=.018*math.sin(29*t),look=(.72,-.38),
                         reach={'r':(.115,-.33),'l':(-.115,-.33)}))
        f.on(B,at='path',d=-1,turn=.53,over=dict(emo='scared',look=(-.7,.46)))
        if a=='c06_boxes':
            f.kevin((720,1262),'look',d=-1)
c06_boxes=c06_stairs=c06_book=c06_words=c06_where=stairs


def c06_dry(s):
    with Frame(s,memory=True) as f:
        def washing(c):
            q.page_line(c,888,1585,689,358,t=s.u,blow=989)
            for x in (888,1585):
                oval(c,x,689,8,8,'b3835b',q.PEN)
        f.put(900,washing)
        f.put(1010,lambda c:ins.coat_stand(c,430,1010,245,s.u))
        f.on(R,at=(772,1100),turn=.65,over=dict(emo='sad',reach={'r':(.36,-.55)}),
             after=lambda c,r:q.hairdryer(c,r,t=s.u))


def c06_tide(s):
    f=Frame(s)
    k=0 if s.u<f.said('four') else 1 if s.u<f.said("it's") else 2
    s.stage="sn_harbour_rock:"+("day","dusk","storm")[k]
    with Frame(s,water=('shoes','knees','belt')[k],wave=(.12,.23,.52)[k],crowd='none') as scene:
        scene.omar(emo='scared',plain=True)


def c06_clock(s):
    with Frame(s,boxes=0) as f:
        boxes_to_ceiling(f,(1896,1620,2130))
        cx,cy=q.PL.kc.pt(3.35,2.2,5.48)
        def clock(c):                            # the kitchen's own wall clock, now at nine
            r=58
            oval(c,cx,cy,r,r,'fff0d4','77392d',9)
            for i in range(12):
                a=i*math.pi/6
                text(c,cx+.77*r*math.sin(a),cy-.77*r*math.cos(a),str(i or 12),13.5)
            line(c,[(cx-.45*r,cy),(cx,cy),(cx,cy-.62*r)],q.PEN,6)
            a=math.tau*(int(s.u*2)/60)
            line(c,[(cx,cy),(cx+.68*r*math.sin(a),cy-.68*r*math.cos(a))],'c0393e',2.5)
            oval(c,cx,cy,4,4,'c0393e')
        f.put(899,clock)
        f.on(B,at=(2135,1235),d=-1,turn=.15+.75*ramp(s.u,0,.4),over=dict(emo='surprise',mouth=.2+.4*ramp(s.u,.6,1.),look=(.55,-.95)))


def c06_chart(s):
    with Frame(s,set_live=False) as f:
        ins.tide_chart(s)


CUTS.extend([
 ('c06_n9',[cut(H,'c06_boxes',(1200,675,.805),'wide'),cut(H,'c06_stairs','stairs','full'),
            cut(H,'c06_book',(265,940,5.6),'close')],[('rosie',.4),('she has',.78)]),
 ('c06_n10',[cut('rosie_room:night','c06_dry',(927,803,1.34),'full'),
             cut(H,'c06_words',(345,842,2.7))],[('she asks',.53)]),
 ('c06_r1',[cut(H,'c06_where',(244,782,4.75),'close',True)]),
 ('c06_n11',[cut('harbour:day+rock','c06_tide',(1200,799,1.91),'full'),
             cut(H,'c06_clock',(1912,640,2.0),'close'),cut(H,'c06_chart',insert,'close')],
             [('nine',.31),('and tonight',.56)])])


def move(camera,shot,u):
    # Keep the marks steady under the push, particularly the book and pole.
    if shot.action.startswith('c06_'):
        return dict(camera,cx=shot.camera[0],z=shot.camera[2]*(1+.021*u))
    return camera


@q.lru_cache(None)
def banks():
    """the two banks without the woman whose hair buns stood on the cameraman's cap"""
    import copy
    a,b=q.PL.audience()
    b=copy.copy(b)
    b.people=[p for p in b.people if not (1990<p['x']<2190)]
    return a,b


@q.lru_cache(12)
def applause(side,phase):
    """One bank of the studio, including the seated poses and their benches."""
    bank=banks()[side]
    sf=q.cairo.ImageSurface(q.cairo.FORMAT_ARGB32,900,915)
    c=q.cairo.Context(sf)
    c.translate(-1500*side,0)
    for row in sorted({a['row'] for a in bank.all}):
        seats=[p for p in bank.all if p['row']==row]
        bank._row(c,0,'watch',seats,[],1)
        for p in bank.people:
            if p['row']!=row:
                continue
            t=(phase/6+p['off'])%1
            who=p['who']
            pose=q.A._member_pose(who,'clap',t,True)
            g=.02+.075*abs(math.sin(math.tau*t))
            pose['reach']={'l':(-g,pose['reach']['l'][1]+.075),'r':(g,pose['reach']['r'][1]+.075)}
            pose.update(q.seal(who,pose,q.feel(who,t,smile=True)(pose)))     # seal = the smile is really painted
            q.K.draw(c,who,p['x'],p['y'],pose,t,p['h']*p['k']/q.K.height(who))
    return sf


def broadcast(f,fall):
    a=f.s.shot.action
    forced=f.id=='c06_n5'
    f.set_live=False
    f.options['smiling']=forced
    def bank_or_lamp(y,fn):
        if y!=875:
            f.put(1175,fn)
    q.PL.broadcast(bank_or_lamp,f.t,'day',lamp_fall=fall)
    for i,bank in enumerate(banks()):
        if a=='c06_ask' or (i==0 and a=='c06_pain'):
            continue
        def draw(c,i=i,bank=bank):
            if forced:
                q.PL.stamp(c,applause(i,int(9*f.t)%6),1500*i,0)
            else:
                bank.draw(c,f.t,'clap' if a=='c06_air' else 'watch')
        f.put(875,draw)

# The upside-down Ben is a reflection in the lens. The host is outside that insert.
WAIVE['FEET_OFF_FLOOR']={'c06_lens'}
WAIVE['CUT_GONE']={'c06_lens'}
# Rise starts on the gold cushion and crosses its front edge on the way down.
WAIVE['ON_PROP']={'c06_fall'}
# The recorder sees the 40 off-screen sprite draws only on cache misses.
# Each stamp already contains the bank's benches, drawn in local bank coordinates.
WAIVE['POP']={'c06_fall','c06_pain','c06_clap'}
WAIVE['SEAT_MISSING']={'c06_fall','c06_pain','c06_clap'}
# The feed in the upper windows has no feet on the pavement.
WAIVE['FEET_OFF_FLOOR'].add('c06_windows')
# The book is 40 px high in this wide shot: font hinting makes its title 3 px wider than the label.
WAIVE['TEXT_OUT']={'c06_boxes'}
