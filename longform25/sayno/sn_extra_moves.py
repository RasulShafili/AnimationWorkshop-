"""Film-local moves registered on import, in fractions of actor height."""
from math import sin,cos,tau,pi
from filmkit.lib import M,K,A
from la_core import box,rect,oval


def move(tags,hands,**opts):
    def add(fn):
        if fn.__name__ in M.MOVES:
            raise NameError(fn.__name__)
        M.MOVES[fn.__name__]=M.Move(fn,tags,hands,**opts)
        return fn
    return add


@move('water tread swim afloat scared','scull at surface',dur=1.4,air=True)
def sn_tread(t=0,d=-1,who='OMAR'):
    u=t*tau/1.4
    y=M.legs(who)['sh_y']
    elbows={}
    hands={}
    for k,a in [('l',-1),('r',1)]:
        angle=.22*sin(u)+.1*a
        ex=a*(.238+.012*cos(u))
        ey=y-.028+.018*sin(u)
        elbows[k]=(ex,ey)
        hands[k]=(ex+a*.113*cos(angle*2.8),ey+a*.113*sin(angle*2.8))
    return dict(emo='scared',mouth=.32,face_yaw=.34*d,motion_yaw=.12*d,
                look=(.65*d,-.32),_mq_air=True,no_shadow=True,root_y=.012*sin(2*u),
                elbows=elbows,reach=hands,
                ankles={'l':(-.09,-.12+.06*sin(u)),'r':(.09,-.12-.06*sin(u))})


def loose(c,q):
    a,b=q['r']['hands'].values()
    x,y=(a[0]+b[0])/2,(a[1]+b[1])/2
    w=abs(a[0]-b[0])
    box(c,x-.54*w,y-.34*w,w*1.08,.68*w,'ff882a',w*.2,w*.04)
    rect(c,x-.07*w,y-.32*w,.14*w,.64*w,'fff2d9')
    oval(c,x+.28*w,y-.17*w,w*.06,w*.06,'fff2d9',0,1,False)
    M._hands(c,q)


@move('hold armband inflate puff','both edges',prop='orange armband',post=loose,dur=1.6)
def sn_band(t=0,d=1,who='OMAR'):
    p=M.idle(t,d,who)
    y=M.legs(who)['sh_y']+.034+.009*sin(t*tau/1.6)
    p.update(emo='focused',mouth=.16,look=(0,.84),motion_yaw=.09*d,arms_front=True,
             reach={'l':(-.106,y),'r':(.106,y)})
    return p


def palms(c,q):
    r=q["r"]
    h=r["h"]
    d=q["d"]
    for x,y in r["hands"].values():
        oval(c,x+.023*d*h,y+.024*h,.058*h,.015*h,K.CAST[q["who"]]["skin"],.003*h)


@move('pushup push-up exercise mat coach','fixed palms',dur=1.2,post=palms)
def sn_pushup(t=0,d=1,who='PIKE'):
    """Rotate about planted toes. Invert the rig rotation for world-fixed palm targets."""
    g=M.legs(who)
    angle=d*(1.315-.117*cos(t*tau/1.2))
    a,b=sin(angle),cos(angle)
    leg=g['hip']-g['ankle']
    x=leg*a-.314*d
    y=-.09-leg*b
    def local(u,v):
        return (x+(u-x)*b+(v-y)*a,y-(u-x)*a+(v-y)*b)
    near,far=M.lead(d)
    return dict(_rot=angle,root_x=x,root_y=y+g['hip'],upright=True,no_shadow=True,
                motion_yaw=d*1.49,face_roll=-.32*d,emo='focused',mouth=.3,look=(.6*d,.4),
                ankles={k:(x,y+leg) for k in 'lr'},
                reach={near:local(.264*d,-.039),far:local(.336*d,-.057)},
                elbows={k:local(.14*d,-.16) for k in 'lr'})


POLE=.218


def lock(c,r,bands=2):
    """After drawing a pole over the rig, restore only the near arm, hands and bands."""
    from sn_harbour import armbands
    M.redraw_arm(c,r['who'],r,M.lead(r['d'])[0])
    M._hands(c,dict(who=r['who'],r=r))
    armbands(c,r,r['h']*K.PPM/K.height(r['who']),bands)


def iron(c,q):
    r=q['r']
    h,d=r['h'],q['d']
    x=r['x']+POLE*d*h
    y=r['floor']
    box(c,x-.034*h,y-1.4*h,.068*h,1.4*h,'be3739',.01*h,.007*h)
    rect(c,x-.022*h,y-1.39*h,.011*h,1.38*h,'ff8466')
    lock(c,r,q['p']['_bands'])


@move('grip hug pole lock storm','both hands at red pole',dur=1,post=iron,prop='pole and bands')
def sn_pole(t=0,d=1,who='OMAR',bands=2):
    a,b=M.lead(d)
    p=M.idle(t,d,who)
    p.update(emo='scared',mouth=.19,look=(-.6*d,-.15),face_yaw=-.25*d,
             motion_yaw=1.24*d,no_shadow=True,lean=d*.034,_bands=bands,
             elbows={a:(.11*d,-.77),b:(.13*d,-.56)},
             reach={a:(d*(POLE+.03),-.73),b:(d*(POLE+.019),-.632)})
    return p
