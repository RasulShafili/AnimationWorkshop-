"""The question that never reaches Mia. All cues are local to the voice line."""
import math
import sn_kit as q
import sn_inserts as ins
from sn_kit import Frame, cut, ramp, oval, text, line, _box as box

CUTS, WAIVE, AIR, NEW_TIME = [], {}, set(), set()
H, R, F = 'corridor:day', 'rosie_room:night', 'harbour:day+fish'
B, M, O = 'BEN', 'MIA', 'OMAR'
left, right = (1030,1100), (1380,1100)


def poster(c):
    box(c,1580,480,275,310,'ffdf97',6)
    text(c,1718,543,'DANCE',60)
    text(c,1718,605,'SATURDAY',39)
    for j in range(4):
        x=1618+j*62
        c.save()
        c.translate(x,693+12*(j%2))
        c.rotate(.32 if j%2 else -.32)
        oval(c,0,0,22,47,'aa354a' if j<2 else '383253')
        oval(c,0,12,14,25,'ffe6cf')
        c.restore()


def hall(s):
    a=s.shot.action
    t=s.u
    with Frame(s) as f:
        f.put(830,poster)
        def penguin(c):
            x,y=q.PL.kevin(c,700 if a=='c05_joke' else 854,1150,160,t,'waddle' if a=='c05_joke' else 'look')
            box(c,x-75,y-89,43,62,'a04434',11,3)
            box(c,x-76,y-66,38,28,'e38c45',7,2)
            line(c,[(x-54,y-88),(x-25,y-96),(x-21,y-64)],'73372d',6)
        if a!='c05_catch':                       # the close shot would cut his head
            f.put(1150,penguin)
        joke=a in ('c05_joke','c05_laugh','c05_listen')
        catch=a=='c05_catch'
        leave=a=='c05_bow'
        shake=.5+.5*math.sin(t*15)
        giggle=q.bell(t,.45,3.6) if a=='c05_laugh' else 0
        f.on(M,at=right,d=-1,turn=.38,real=f.said('laughs') if joke and a!='c05_listen' else None,
             laugh=joke,over=dict(emo='sad' if leave else 'smile',look=(-.65,0),
             lean=.09*giggle*shake-.05*giggle,**(dict(arms_front=True,reach={'l':(-.02,-.50-.012*shake),'r':(.05,-.47-.012*shake)}) if giggle>.05 else {})))
        if leave:
            go=max(1.15,f.said('because')+.1)
            if t<.62:                                # he still faces her: the question goes back into his mouth
                k=ramp(t,.05,.5)
                f.on(B,'hold_box',left,turn=.4,over=lambda p:dict(emo='shame' if k>.95 else 'surprise',mouth=.85*(1-ramp(t,.44,.56)),look=(.65,.2),
                     reach={h:tuple(m+(n-m)*ramp(t,.46,.62) for m,n in zip((v[0]+((.02 if h=='l' else .15)-v[0])*k,v[1]+(-.60-v[1])*k),q.M.pose('idle',t,1,B)['reach'][h]))
                            for h,v in p['reach'].items() if h in 'lr'}))
                def gulp(c):
                    hx,hy,r=s.rigs[B]['head']
                    hands=s.rigs[B]['hands']
                    x0=(hands['l'][0]+hands['r'][0])/2
                    y0=(hands['l'][1]+hands['r'][1])/2
                    if k<.97:
                        q.ask(c,x0+(hx+.62*r-x0)*k,y0+(hy+.5*r-y0)*k,r=40*(1-.72*k),t=1)
                f.put(1300,gulp)
            elif t<go:                               # a bow for no reason
                f.on(B,at=left,turn=.4,over=dict(emo='shame',lean=.34*q.bell(t,.62,go),look=(.3,.8)))
            else:
                f.walk(B,left,(430,1100),t0=go,over=dict(emo='shame'))
        else:
            mouth=ramp(t,f.said('open'),f.said('mouth')) if a=='c05_dance' else 0
            f.on(B,'hold_box' if catch else ('think' if a=='c05_joke' else 'idle'),left,turn=.4,
                 over=dict(emo=('laugh' if a=='c05_listen' else 'smile') if joke else ('scared' if catch else 'blush'),
                           mouth=.38+.2*math.sin(t*18) if a=='c05_joke' else mouth,look=(.65,.6*ramp(t,.3,.6) if catch else 0)))
            if not joke:
                f.ask(t0=f.said('mouth'),caught=.33 if catch else None)


c05_joke=c05_laugh=c05_listen=c05_dance=c05_catch=c05_bow=hall


def c05_dream(s):
    with Frame(s,memory=True) as f:
        f.on(M,at=right,d=-1,turn=.2,yes=f.said('ask'),over=dict(emo='scared'))
        f.put(1345,lambda c:ins.dream(c,(1360,801,3.7)))


CUTS += [
 ('c05_n1',[cut(H,'c05_joke',(1220,822,1.44),'full'),cut(H,'c05_laugh',(1428,846,3.6),'close'),
            cut(H,'c05_listen',(1020,820,4.5),'close')],[('mia',.2),("you didn't",.77)]),
 ('c05_n2',[cut(H,'c05_dance',(1300,802,1.5),'wide'),cut(H,'c05_catch',(1195,825,2.85),'close')],[('and then',.72)]),
 ('c05_n3',[cut('class:day','c05_dream',(1360,801,3.7),'close'),cut(H,'c05_bow',(1155,831,2.1))],[('not ever',.45)])]


def c05_team(s):
    with Frame(s,score=(0,9)) as f:
        ask=q.bell(s.u,f.said('am'),f.said('yes'))
        f.on(B,at=(585,1085),turn=.6,over=dict(emo='sad',mouth=.42*ask,reach={'r':(.25,-.47-.03*ask)}))
        for i,who in enumerate(q.cast.TEAM):         # two loose rows round their captain
            back=i%2
            f.on(who,at=(855+133*i+(0,18,-14)[i%3],940+9*(i%3) if back else 1075+22*(i%4)),d=-1,yes=f.said('yes')+.03*(i%3),turn=.15+.13*(i%4),
                 outfit=dict(costume='jersey',top='3f9a78',pants='f4f2ee',shoes='3a3234',number=i+1),t=s.u+.7*i,
                 over=dict(emo=('sad','shame','neutral')[i%3],**({'reach':{'l':(-.12,-.33),'r':(.12,-.33)}} if i%4==1 else {})))


boy=q.cast.CLASS[1]


def c05_up(s):
    with Frame(s,speed=400) as f:
        s.rise(boy,'front',(1170,1009),t0=f.said('gets')-.58,over=f.face(boy,yes=f.said('yes',1)))
        f.on(B,at=(585,1009),d=1,turn=.5,over=dict(emo='sad'))


def c05_empty(s):
    with Frame(s,speed=400) as f:
        f.seat(B,'front','sit',turn=.3,over=dict(emo='shame',look=(0,.7)))
        f.on(boy,at=(1170,1009),turn=.5,over=dict(emo='sad',lean=.045*math.sin(s.u*4)))


CUTS.append(('c05_n4',[cut('field:day','c05_team','wide','wide'),
                       cut('bus:day','c05_up',(885,760,1.53)),cut('bus:day','c05_empty',(905,735,1.3),'wide')],
             [('is this',.53),('and stands',.86)]))


def rosie_room(s):
    with Frame(s) as f:
        t=s.u
        hush=f.id=='c05_n6'
        cover=ramp(t,f.said('hand'),f.said('mouth')) if hush else 0
        def pose(p):
            r=dict(p['reach'])
            a,b=r['r']
            r['r']=(a*(1-cover)-.087*cover,b*(1-cover)-.61*cover)
            return dict(reach=r,arms_front=cover>.02,lean=(.022*math.sin(2.3*t) if hush else 0),emo='sad' if hush else 'neutral',look=(-.75,.15*math.sin(t*5)))
        f.seat('ROSIE','bed_edge','sit',d=-1,turn=.38,yes='voice' if f.id=='c05_r1' else None,over=pose,
               after=lambda c,r:ins.hush(c,r,cover))
        f.on(B,at=(350,1093),turn=.48,over=dict(emo='sad' if hush else 'blush',mouth=.38*q.bell(t,f.said('ask'),f.said('you',1))))


def c05_door(s):
    with Frame(s,set_live=False) as f:
        ins.door(s,1.15,f)


c05_proud=c05_yes=c05_hand=rosie_room
CUTS.extend([('c05_n5',[cut(R,'c05_proud',(816,789,1.13))]),
             ('c05_r1',[cut(R,'c05_yes',(1280,794,3.9),'close',True)]),
             ('c05_n6',[cut(R,'c05_hand',(1280,794,4.6),'close'),cut(R,'c05_door',(1200,675,.86),'close')],[("you'll",.73)])])

# Same standing marks on the little rock in both lens directions.
def friends(f,alone=False):
    t=f.t
    a=f.s.shot.action
    arriving=a=='c05_offer'
    away=a in ('c05_away','c05_stay')
    k=ramp(t,f.said('now')-.4,f.said('now')+.35) if a=='c05_away' else float(a=='c05_stay')
    def actor(who,x,d,expr,pose):
        apply=f.face(who,d,**expr)
        def draw(c,v):
            X,Y=v.lens.pt(x,0,12)
            m=v.lens.m(12)
            p=q.M.pose('idle',t,d,who)
            p.update(pose)
            p.update(apply(p))
            p['lean']=p.get('lean',0)+.02*math.sin(1.9*t+x)          # wind and breath: nobody stands frozen
            r=q.K.draw(c,who,X,Y,p,t,m/q.K.PPM,**f._wear(who))
            f._after(who,d=d)(c,r)
            if a=='c05_stay' and who==B:
                ins.palm(c,r,'r')
            if who==O:
                q.rod(c,r,"r",1,Y+(.78 if a=="c05_far" else .4)*m)
                q.crisps(c,r,'l')
            return r
        f.things.append(q.HB.Thing(12,draw,who=who,on_rock=True))
    yes='voice' if a=='c05_tok' else None
    hit=q.bell(t,.12,.75) if a=='c05_hurt' else 0
    sink=max(k,ramp(t,.55,1.7)) if a=='c05_hurt' else max(k,float(a in ('c05_far','c05_away')))
    expr=dict(yes=yes,turn=.46-k*1.22,over=dict(emo='smile' if arriving or alone else ('surprise' if a=='c05_hurt' and .1<t<1.05 else 'sad'),
              look=(-.7+k*1.4,.33*k),lean=.13*hit,**({'blink':q.bell(t,.98,1.16)} if a=='c05_hurt' else {})))
    if a=='c05_hurt' and t>1.05:                    # under the smile: a boy who has been hit
        expr['over']=lambda p:q.own_mouth(dict(emo='sad',look=(-.6,.1),lean=0),k=-.75,t=t)
    actor(O,-1,-1,expr,dict(reach={'l':(-.33+.17*sink,-.52+.19*sink),'r':(.22,-.43)}))
    if not alone:
        pose={}
        if a=='c05_stay':
            pose=dict(arms_front=True,reach={'r':(.235,-.66+.01*math.sin(5*t)),'l':(-.14,-.36)})
        actor(B,1,1,dict(turn=.35,over=dict(emo='shame' if not away else 'sad',look=(.42,.72))),pose)


def c05_cross(s):
    with Frame(s) as f:
        f.fisher(O)
        f.boat('row',lambda t:-5.8+t*.9,depth=13.5,emo='sad')


def harbour(s):
    with Frame(s,sails=s.shot.action=='c05_far') as f:   # close shots would cut a hull at the upper edge
        friends(f)


c05_offer=c05_friends=c05_tok=c05_hurt=c05_far=c05_away=c05_stay=harbour


def c05_part(s):
    with Frame(s,set_live=False) as f:
        q.insert_shake(s,'part',let_go=f.said('break')-.12,sky=('6fc0ea','d5f0fb','2b8fbb','6fc3dc'))


def c05_ring(s):
    ins.phone(s,'tv')


def c05_car(s):
    with Frame(s) as f:
        f.things.append(q.HB.Thing(None,lambda c,v:ins.limousine(c,1085,868,79),wall=True))
        f.wall('HOST',3.06,d=-1,turn=.4,over=dict(reach={'l':(-.2,-.69),'r':(.14,-.36)}),after=lambda c,r:q.OB.hold('umbrella',c,r,90,'l',col='44384c'))


def c05_leave(s):
    with Frame(s,water=.05,sails=False) as f:        # the tide is still at the edge, the next shot brings it up
        th=f.omar('stand',yes=f.said('small'),plain=True,emo='sad',face=-1)
        paint=th.fn
        def with_rod(c,v):
            r=paint(c,v)
            q.rod(c,r,'r',1)
            return r
        th.fn=with_rod
        f.boat('row',lambda t:-3.4-.34*t,depth=14.3,dir=1,emo='focused')


def c05_shoes(s):
    with Frame(s,water=lambda t:.105+.095*min(1,t/2.6),wave=.25) as f:
        f.omar('pole',emo='sad')


whole=(1200,675,.86)
two=(1200,838,2.24)
face=(1448,766,4.5)
CUTS += [
 ('c05_n7',[cut('harbour:day+wide','c05_cross',(1040,821,1.94),'wide'),cut(F,'c05_offer',two,'full'),cut(F,'c05_part',whole,'close')],[('person',.31),('and you break',.7)]),
 ('c05_b1',[cut(F,'c05_friends',(1190,798,2.56),'medium',True)]),
 ('c05_o1',[cut(F,'c05_tok',face,'close',True)]),
 ('c05_n8',[cut(F,'c05_hurt',face,'close'),cut(F,'c05_far',(1200,788,1.22),'wide')],[('he looks',.54)]),
 ('c05_o2',[cut(F,'c05_away',(1440,811,3.27),'medium',True)]),
 ('c05_n9',[cut(F,'c05_ring',whole,'close'),cut('harbour:day+wall','c05_car',(1160,797,2.64),'full')],[('the car',.7)]),
 ('c05_b2',[cut(F,'c05_stay',two,'medium',True)]),
 ('c05_n10',[cut('harbour:day+boat','c05_leave',(1570,871,1.19),'wide'),cut('harbour:day+rock','c05_shoes',(1240,981,4.1),'close')],[("you don't",.55)])]

# The fitted seat interpolates from its own floor to the aisle during the rise.
# Its first few standing samples are still in the seat footprint.
WAIVE['FEET_OFF_FLOOR']={'c05_up'}
# The hall outside her room is an own picture with an own scale.
WAIVE['CUT_SIZE']={'c05_door'}


def move(camera,shot,u):
    if shot.action=='c05_team':
        return dict(camera,cx=1400,cy=600,z=.97+.015*u)
    if shot.action=='c05_ring':                   # the whole phone stays in the picture
        return dict(camera,cx=1200,cy=665,z=.86+.02*u)
    if shot.action=='c05_dance':                  # Kevin and the poster stay whole to the end
        return dict(camera,cx=1262,cy=802,z=1.46+.03*u)
    if shot.action=='c05_hurt':
        return dict(camera,z=camera['z']*(1+.10*ramp(u,.2,1.)))
    return camera
# The bed of the room behind that door is not in the picture.
WAIVE['ON_PROP']={'c05_door'}
# "He gets up and stands": between the two bus shots Ben has sat down.
WAIVE['CUT_JUMP']={'c05_empty'}
