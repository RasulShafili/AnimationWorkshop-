"""Drawn. Coordinates in px, m = pixels per metre, y = base. See CAST.md."""
from math import sin, cos, tau, pi
from filmkit.lib import K, M, X, XF, OB

_Ink, PAPER, INKC = XF._Ink, XF.PAPER, XF.INKC
ink, bell, clamp = XF.ink, XF.bell, XF.clamp
peel, tear, inked = XF.peel, XF.tear, XF.inked


def _palm(k,x,y,a):
    def pt(u,v):
        return (x+u*cos(a)-v*sin(a), y+v*cos(a)+u*sin(a))
    for i,h in enumerate((.046,.059,.064,.052)):
        u=(i-1.5)*.016
        k.tube([pt(u*.77,.008),pt(u*1.22,h)],.009)
    k.tube([pt(-.012,0),pt(-.045,.024)],.011)
    k.dot(x,y,.033,.031,PAPER,.8)
    k.line([pt(-.016,.007),pt(.006,-.008)],.5)


# Film variants of lib_anime/la_fx_extra. Keep its pen and animation clock.
def _cat(p, v, t=0., look=0., target=(.32,.33), turn=0., mic=True, blink=0.):
    """The first drawing that lived: a bored cat, four strokes, tiny HUMAN hands for front paws. Never in a hurry. Views sit, walk (move it .25 m/s), wave, stretch."""
    k = _Ink(p, t, .5)
    s = sin(tau * t * .35)
    walk = v == "walk"
    ph = tau * t * 1.1
    by = .20 if walk else .17
    # tail
    k.line([(-.17, by - .02), (-.27, by + .04), (-.25 + .02 * s, by + .16), (-.33 + .03 * s, by + .22)], 2.6)
    if walk or v == "stretch":
        for i, x in enumerate((-.15, -.09, .10, .15)):
            dx = .045 * sin(ph + i * 2.2) if walk else (.10 if i > 1 else 0)
            up = .015 * max(0, cos(ph + i * 2.2)) if walk else 0
            if i > 1:
                k.line([(x, by), (x + dx, .045 + up)], 1.4); _palm(k,x+dx,.032+up,-1.5)
            else:
                k.shape([(x - .025, by), (x + dx - .03, .012 + up), (x + dx + .035, .010 + up), (x + .03, by)], w=1.)
        if v == "stretch":
            k.shape([(-.20, .23), (-.10, .27), (.05, .17), (.17, .10), (.18, .05), (.05, .08), (-.08, .12), (-.20, .13)])
            hx, hy = .20, .17
        else:
            k.shape([(-.20, .20), (-.14,.31),(-.05,.28),(.02,.30),(.06,.25), (.16, .27), (.18, .19), (.08, .13), (-.10, .13), (-.19, .14)])
            hx, hy = .21, .31
    else:
        k.shape([(-.17,.01),(-.235,.09),(-.20,.19),(-.21,.23),(-.14,.30),(-.04,.29),(.07,.36),(.16,.27),(.15,.19),(.18,.11),(.13,.01),(0,0)])
        k.line([(-.14, .015), (-.05, .02), (-.02, .09)], .9)
        hx, hy = .072, .354
        lift = v in ("wave","door","interview")
        k.line([(.10, .19), (.11, .05)], 1.5); _palm(k,.115,.032,-1.48)
        if lift:
            w = .35 * sin(tau * t * 1.6)
            tx,ty = target if v == "door" else (.29+.025*w,.30)
            k.line([(.12,.20),(.21,.205),(tx,ty)],1.8)
            if v=="interview" and mic:
                p.c.save()
                p.c.scale(1/p.m,1/p.m)
                OB.mic(p.c,tx*p.m,-ty*p.m,p.m,rot=-1.13,cube="TV")
                p.c.restore()
            _palm(k,tx,ty,w if v=="wave" else -.8+turn)
        else:
            k.line([(.05, .18), (.055, .05)], 1.5); _palm(k,.04,.032,1.45)
    p.c.save()
    if walk or v=="stretch": p.c.translate(.035,-.055)
    k.line([(-.18,.12),(-.14,.16),(-.08,.14)],.74)
    k.line([(-.16,.18),(-.11,.10)],1.12)
    k.line([(-.185,.105),(-.095,.18)],.92)
    p.c.restore()
    for sd in (-1, 1):
        k.shape([(hx + sd * .035 - .02, hy + .055), (hx + sd * .091, hy + (.17 if sd<0 else .101)), (hx + sd * .085, hy + .035)], smooth_=False)
    k.shape([(hx + .13 * cos(a), hy + .093 * sin(a)+.014*cos(3*a)) for a in [tau * i / 9 for i in range(9)]])
    for sd in (-1, 1):                                            # half shut eyes: bored
        ex, ey = hx + .012 + sd * .038, hy + .012
        k.dot(ex, ey, .021, .021, PAPER, .8); k.dot(ex + .006 + .008 * look, ey - .004, .009)
        k.p.c.new_path(); k.p.c.arc(ex, -ey, .022, pi, tau); k.p.c.close_path(); ink(k.p.c, p.col(PAPER)); k.p.c.fill()
        k.line([(ex - .024, ey + .001), (ex + .024, ey + .001)], .9)
        if blink > .5:
            k.dot(ex,ey,.023,.023,PAPER)
            k.line([(ex-.024,ey),(ex+.024,ey)],1.)
    k.dot(hx + .014, hy - .022, .008, .006)
    k.line([(hx - .012, hy - .040), (hx + .014, hy - .034), (hx + .040, hy - .041)], .7)
    for sd in (-1, 1):
        for q in (-.004, .010):
            k.line([(hx + sd * .065, hy - .02 + q), (hx + sd * (.158+2*q-.015*sd), hy - .024 + q * 3)], .45)
    if v=="interview":
        k.dot(hx+.014,hy-.041,.018,.005+.012*abs(sin(13*t)))

def _bike(p, v, t=0., speed=1., brake=0., look=0.):
    """The bike Ben drew too fast: gallops like a horse (speed 0 = stands and pants), a lamp for a face, HANDS for handlebars, exclamation marks on the frame.
    brake 0..1 draws the two small strokes on the front wheel: put speed to 0 then."""
    k = _Ink(p, t, 1.1)
    g = tau * t * 2.2
    a = .16 * sin(g) * speed
    hop = max(r*(1+.09*sin(2*g+2*i)*speed-cos(a))-x*sin(a)
              for i,(x,r) in enumerate(((-.55,.216),(.58,.33))))
    hop += .06*max(0.,sin(g+.8))*speed
    c = p.c
    c.save(); c.translate(0, -hop); c.rotate(-a)
    # Small rear wheel shares the same baseline.
    for i, x in enumerate((-.55, .58)):
        R = .33 if i else .216
        sq = 1 + .09 * sin(g * 2 + i * 2) * speed
        k.shape([(x + R * cos(b) * (2 - sq), R + R * sin(b) * sq) for b in [tau * j / 12 for j in range(12)]], w=1.8)
        for j in range(4):
            b = pi * j / 4 - g * (.43/R) * (speed > .02)
            k.line([(x - R * .88 * cos(b), R - R * .88 * sin(b)), (x + R * .88 * cos(b), R + R * .88 * sin(b))], .55)
        k.dot(x, R, .035)
    k.line([(-.55, .216), (-.28, .78), (.42, .80), (.58, .33)], 2.4); k.line([(-.55, .216), (-.02, .30), (.42, .80)], 2.4); k.line([(-.28, .78), (-.02, .30)], 2.2)
    k.shape([(-.45, .82), (-.40, .90), (-.16, .88), (-.12, .82), (-.28, .79)], INKC)
    k.line([(.42, .80), (.46, 1.00)], 2.4); k.hand(.44, 1.05, .055, .9, .8); k.hand(.50, 1.01, .055, .1, .8)
    k.dot(.60, .83, .115, .115, PAPER, 1.2)                       # the lamp is its face
    for sd in (-1, 1):
        k.dot(.60 + sd * .042, .85, .022, .026, "fffef8", .6); k.dot(.605 + sd * .042 + .01 * look, .845 - .012 * brake, .011)
        k.line([(.60 + sd * .02, .885 + (.02 if not brake else .005)), (.60 + sd * .075, .885 + (0 if not brake else .025))], .9)
    k.line([(.565, .775), (.60, .765 if speed > .1 else .785), (.64, .778)], .8)
    k.line([(-.04, .30), (.05, .22)], 1.6); k.line([(.0, .30), (-.09, .38)], 1.6)
    for x in (.02, .14):
        k.line([(x, .70), (x + .01, .58)], 1.3); k.dot(x + .012, .53, .013)
    if brake > 0:
        b = clamp(brake * 2); b2 = clamp(brake * 2 - 1)
        k.line([(.44, .60), (.44 + .13 * b, .665)], 3.)
        if b2:
            k.line([(.62, .675), (.62 + .13 * b2, .62)], 3.)
    c.restore()
    if speed > .4:
        for i in range(3):
            u = (t * 3 + i * .33) % 1
            k.line([(-1.0 - .25 * u, .30 + .28 * i), (-.80 - .1 * u, .30 + .28 * i)], 1.2 * bell(u) + .05)

def _bridge(p, v, t=0., step=None, proud=0.):
    """The drawn bridge over the bay: an arch with railings that stands on two big feet. step = phase in turns: it walks (the feet lift in turn);
    proud 0..1: pulls itself up straighter for a photo. base = the waterline / ground."""
    k = _Ink(p, t, 22.)
    hi = 8.0 + 1.8 * proud
    f = lambda x: hi - (hi - 4.2) * (x / 27.) ** 2 + 2.8*max(0,1-abs(x-12)/3)
    lift = lambda i: 0. if step is None else 3.2 * max(0., sin(tau * (step + i * .5)))
    xs = [-27 + 54 * i / 18 for i in range(19)]
    for x in xs[1:-1:2]:
        k.line([(x, f(x)), (x, f(x) * .45 + 1.0 + (2.6 - 2.6 * (x / 27) ** 2))], .8)
    k.shape([(x, f(x) - 1.4 - 3.0 * (abs(x) / 27) ** 2) for x in xs[::-1]] + [(x, f(x)) for x in xs], smooth_=False)
    for x in xs:
        k.line([(x, f(x)), (x, f(x) + 1.3)], .55)
    k.line([(x, f(x) + 1.3) for x in xs], .9)
    for i, sd in enumerate((-1, 1)):
        q = lift(i)
        k.shape([(sd * 25.5, 4.6), (sd * 25.0, 1.4 + q), (sd * 28.6, 1.4 + q), (sd * 28.6, 5.0)], smooth_=False)
        k.shape([(sd * 24.6, 1.5 + q), (sd * 24.4, q), (sd * 32. if sd > 0 else sd * 30.5, q), (sd * 31.6 if sd > 0 else sd * 30.2, 1.0 + q), (sd * 28.6, 1.7 + q)])
        k.line([(sd * 25.4, 1.1 + q), (sd * 28.2, 1.1 + q)], .7)
    for sd in (-1, 1):                                            # a small proud face on the arch
        k.dot(sd * 1.5, f(0) - .72, .42, .42, "fffef8", .8); k.dot(sd * 1.5 + .1, f(0) - .70, .18)
        k.line([(sd * .8, f(0) + .05 + .2 * proud), (sd * 2.2, f(0) + .05 + .1 * proud)], 1.3)

def _whale(p, v, t=0., sing=0., dive=0., mood=-.3):
    """The whale: water = the waterline (y 0); the belly below it is not drawn, view deep shows all of it. sing 0..1 opens the mouth (add fx.music_notes at the blow hole),
    mood -1 sad .. 1 happy. It rocks slowly."""
    k = _Ink(p, t, 4.)
    c = p.c
    b = .10 * sin(tau * t * .18)
    c.save()
    if v == "side":
        c.rectangle(-9, -8, 18, 8); c.clip()
    c.translate(0, -b + dive * 3.4); c.rotate(.02 * sin(tau * t * .18 + 1))
    tl = .22 * sin(tau * t * .3)
    k.shape([(-3.6, .75), (-4.2, 1.75 + tl), (-5.0, 2.25 + tl), (-4.55, 1.55 + tl), (-3.9, 2.55 + tl), (-3.45, 1.9 + tl), (-3.3, .75)])
    k.shape([(-3.9, .55), (-2.6, 1.55), (-.8, 2.35), (1.2, 2.55), (2.9, 2.15), (3.75, 1.2), (3.8, .1), (2.8, -.75), (.6, -1.1), (-1.8, -.7), (-3.3, .1)])
    if sing > .05:                                                # a small round singing mouth
        k.dot(3.32, .42, .20 + .10 * sing, (.12 + .30 * sing) * (1 + .15 * sin(tau * t * .7)), "24212c", 1.)
        k.dot(3.32, .42 - .22 * sing, .15, .08, "b9b4c4")
    else:
        k.line([(2.55, .30 + .22 * mood), (3.0, .42), (3.72, .34 + .1 * mood)], 1.3)
    for i in range(6):
        k.line([(.2 + .4 * i, -.92 + .05 * i), (1.5 + .33 * i, -.30 + .02 * i - .1 * sing)], .7)
    ex, ey = 2.35, 1.35
    k.dot(ex, ey, .30, .30, "fffef8", 1.); k.dot(ex + .06, ey - .05, .16); k.dot(ex + .01, ey + .04, .055, fill_="ffffff")
    k.line([(ex - .42, ey + .42 + .16 * mood), (ex, ey + .55), (ex + .42, ey + .42 - .16 * mood)], 2.4)
    k.shape([(.6, -.2), (.2, -1.0), (-.6, -1.35), (-.2, -.5)])
    k.shape([(.76,2.47),(.70,3.69),(1.73,3.69),(1.62,2.45)],smooth_=False)
    k.shape([(.59,3.42),(.56,3.77),(1.88,3.77),(1.86,3.42)],INKC,smooth_=False)
    k.line([(.78,2.92),(1.67,2.92)],2)
    for j in range(3):
        u=(t*.57+j/3)%1
        k.dot(1.22-1.45*u*u,3.91+1.55*u,.015+.40*sin(pi*u),fill_=PAPER,w=.65)
    c.restore()


def _pony(p,v,t):
    k=_Ink(p,t,1.)
    b=.5+.5*sin(tau*t*.28)
    for i in range(5):
        x=-.56+.184*i
        u=x+.075+.025*sin(t*3+i)
        k.tube([(x,.27),(x,.14),(u,.045)],.046)
        k.shape([(u-.045,0),(u+.068,0),(u+.058,.076),(u-.05,.08)],INKC,.5,False)
    k.line([(-.62, .30), (-.82, .22), (-.90, .06), (-.98, .10)], 3.); k.line([(-.62, .27), (-.80, .13), (-.86, .03)], 2.)
    k.shape([(-.66, .20), (-.58, .42), (-.30, .52 + .035 * b), (.05, .53 + .045 * b), (.34, .47), (.44, .30), (.38, .12), (.05, .164), (-.40, .164), (-.62, .18)])
    k.shape([(.28, .46), (.52, .50), (.66, .42), (.70, .28), (.48, .16), (.34, .18)])
    k.shape([(.58, .42), (.62, .54), (.70, .42)], smooth_=False)
    k.shape([(.56, .40), (.72, .44), (.92, .28), (1.00, .14), (.92, .05), (.76, .08), (.60, .18)])
    k.line([(.72, .29), (.78, .265), (.84, .29)], 1.2)
    k.dot(.945, .155, .014, .010); k.line([(.86, .075), (.91, .085 + .01 * b), (.95, .10)], .8)
    for i in range(6):
        x, y = .30 + .055 * i, .50 - .004 * i * i
        k.line([(x, y), (x - .05, y + .07), (x + .02, y + .10 + .02 * (i % 2))], 1.6)


    u=(t*.42)%1
    k.dot(1.01,.19,.008+.08*sin(pi*u),fill_=PAPER,w=.55)


def _statue(p,v,t):
    k=_Ink(p,t,1.7)
    k.shape([(-.52,0),(.52,0),(.46,.25),(-.46,.25)],smooth_=False)
    for d in (-1,1):
        k.tube([(.1*d,.80),(.135*d,.34),(.21*d,.34)],.075)
        k.tube([(.18*d,1.12),((.33+.02*sin(t*4))*d,.85),(.12*d,.79)],.068)
    k.shape([(-.24,.72),(-.22,1.18),(0,1.31),(.21,1.16),(.24,.72)])
    k.line([(-.15,1.19),(0,1.02),(.15,1.19)])
    k.dot(0,1.46,.31,.29,PAPER,1)
    k.shape([(-.29,1.43),(-.38,1.74),(-.22,1.70),(-.16,1.91),(.02,1.78),(.27,1.86),(.24,1.73),(.37,1.60),(.12,1.65),(.04,1.55),(-.06,1.64)],smooth_=False)
    for d in (-1,1):
        k.dot(d*.106+.025*sin(3*t),1.46,.027)
    k.line([(-.065,1.32),(0,1.34),(.07,1.32)])


def _fish(p,v,t):
    k=_Ink(p,t,.32)
    swing=.065*sin(tau*2*t)
    k.shape([(-.085,.095),(-.20,.18+swing),(-.19,.04+swing)],smooth_=False)
    k.shape([(-.08,.13),(-.05,.22),(.065,.13)])
    k.dot(0,.092,.138,.083,PAPER,1.35)
    k.dot(.071,.116,.015)
    k.line([(.08,.071),(.103,.065),(.136,.084)])
    k.line([(-.021,.12),(-.064,.09+swing*.36),(-.028,.068)])


def _study(p,v,t):
    k=_Ink(p,t,.44)
    for x,a in [(-.23,1.9),(0,1.4),(.22,1.08)]:
        k.line([(x-.02,0),(x,.115)],2)
        k.hand(x,.116,.061,a,.4)


_LOCAL=dict(fish=_fish,study=_study,cat=_cat,bike=_bike,bridge=_bridge,whale=_whale,pony=_pony,statue=_statue)
WIDTH=dict(fish=.42,study=.82,cat=.79,bike=2.6,bridge=66,whale=10.5,pony=2.3,statue=1.2,
           sandwich=.29,knight=1.65,moon=9,dragon=25,head=4.5,small=10,hands=5.5)


def draw(c,name,x,y,m,t=0.,view=None,d=1,**kw):
    """Anchor bottom centre. Returns world grips for shared objects and cat door."""
    c.save()
    try:
        if name in _LOCAL:
            c.translate(x,y)
            c.scale(m*d,m)
            c.set_line_cap(1)
            c.set_line_join(1)
            _LOCAL[name](OB.Pen(c,m,d,0),view or 'side',t,**kw)
            if name=='cat' and view=='door':
                u,v=kw.get('target',(.32,.33))
                return dict(hand=(x+d*m*u,y-m*v))
            return {}
        if name=='head' and kw.get('brow',-1)>0:
            kw.setdefault('wet',1)
            kw.setdefault('open_',0)
        if name=='sandwich':
            kw.setdefault('open_',min(1.,2*(1+cos(6*t))))
        if name=='dragon':
            m*=2
            kw.setdefault('h',20.)
            kw.setdefault('turns',2)
            # Keep thin facial marks separate in a harbour wide.
            c.translate(x,y)
            c.scale(m*d,m)
            c.set_line_cap(1)
            c.set_line_join(1)
            return _coil(OB.Pen(c,max(34,m),d,0),t,**kw)
        if name=='moon':
            c.translate(x,y)
            c.scale(.91,1)
            g=OB.ink_moon(c,0,0,m,at='base',t=t,**kw)
            return {key:(x+.91*u,y+v) for key,(u,v) in g.items()}
        key=dict(head='dragon_head',hands='dragon_hands',small='dragon_small').get(name,'ink_'+name)
        return getattr(OB,key)(c,x,y,m,at='base',t=t,d=d,view=view,**kw)
    finally:
        c.restore()


def omar_two(c,x,y,m,t=0.,move='idle',d=1,bow=0.,tape=0.,vector=False,**kw):
    over=dict(kw.pop('over',{}))
    groom=move=='idle' and not tape and 'reach' not in over
    if groom:
        side='r' if d>0 else 'l'
        over.setdefault('lean',0.)
        over.setdefault('emo','smile')
        u=clamp(bow*2)
        over['elbows']={side:(d*(.196-.046*u),-.814+.304*u)}
        over['reach']={side:(d*(.14+.015*sin(4*t)+.22*sin(pi*u)),(-.979+.009*cos(4*t))*(1-u)-.35*u),
                       ('l' if d>0 else 'r'):(-d*.16,-.37)}
    if bow:
        over.update(lean=.49*d*bow,look=(0,.8),emo='smile')
    if vector and not tape:
        # Use the existing paper costume directly on tight lenses. XF.inked
        # otherwise allocates several full-height float images per rig.
        over["blink"]=0.
        c.save()
        c.rectangle(x-m*1.3,y-2.5*m,2.6*m,3.45*m)
        c.clip()
        c.push_group()
        rig=M.draw(c,move,"OMAR2",x,y,t,d,m*1.93/K.height("OMAR2"),over=over,**kw)
        body=c.pop_group()
        c.set_source_rgb(.085,.073,.112)
        for a in range(4):
            c.save()
            c.translate(.012*m*cos(a*pi/2+int(t*8)),.012*m*sin(a*pi/2+int(t*8)))
            c.mask(body)
            c.restore()
        c.set_source(body)
        c.paint()
        c.restore()
        X.banana_hands(c,"OMAR2",rig,1.15,t=t)
    else:
        rig=X.omar_two(c,move,x,y,t,d,m*1.93/K.height("OMAR2"),tape=tape,over=over,**kw)
    if groom:
        hx,hy,R=rig['head']
        c.save()
        c.translate(hx,hy)
        c.rotate(.49*d*bow)
        c.scale(d*R,R)
        k=_Ink(OB.Pen(c,R,d,0),t,2)
        k.shape([(.03,-.34),(.37,-.38),(.68,-.32),(.55,-.54),(.26,-.55)],'ffffff',1.7)
        k.line([(.13,-.43),(.38,-.46),(.61,-.41)],.54)
        c.restore()
    return rig


def descend(c,x,chin,m,t,lower,**kw):
    """Neck exits top right. lower 0..1 brings chin down six metres."""
    y=chin-6*m*(1-lower)
    c.save()
    c.translate(x,y)
    c.scale(m,m)
    k=_Ink(OB.Pen(c,m,1,0),t,4)
    _pitch(k,[(5,14),(3.7+.3*sin(t),6),(1.6,3.5),(0,2.1)],1.05)
    c.restore()
    return OB.dragon_head(c,x,y,m,t=t,**kw)


def cradle(c,x,y,m,t,actor,lift=0.):
    """actor(c,x,hip_y,m,t) between the two layers."""
    y-=m*(lift+.045*sin(2*t))
    palm=draw(c,'hands',x,y,m,t,layer='back')['palm']
    actor(c,*palm,m,t)
    draw(c,'hands',x,y,m,t,layer='front')


def door_cat(c,t,opening):
    """Call over dr_art with the same opening 0..1 as art_live. Feet on stool."""
    # The door pivots on x=1930. After release the leaf swings freely.
    m=300
    x,y=2114,809
    c.save()
    c.translate(x,y)
    c.scale(m,m)
    p=OB.Pen(c,m,1,0)
    for d in (-1,1):
        p.line([(.13*d,-.04),(.185*d,-.37)],'7e482d',.042,edge=True)
    p.box(-.24,-.063,.24,0,'d89c54',.02)
    c.restore()
    u=clamp((opening-.065)/.13)
    rx=1930+280*(1-.92*min(.065,opening))
    target=((rx-x)/m+.042*u,(y-710)/m+.058*u)
    return draw(c,'cat',x,y,m,t,'door',target=target,turn=min(.65,opening*10)+.2*u*sin(9*t))


def hide(c,x,y,m,t,u,d=1):
    """Draw before Ben at x,y. One ducking dash into his silhouette."""
    u=clamp(u)
    dx=.85-.78*u*u*(3-2*u)
    return draw(c,'knight',x+d*m*dx,y-.095*m*sin(pi*u),m*.74,t,d=-d)


def _pitch(k,pts,r):
    """Broken nib strokes and wet highlights along a spine, in local metres."""
    c=k.p.c
    for j in range(1,len(pts)-1,3):
        x,y=pts[j]
        a,b=pts[j-1]
        u,v=pts[j+1]
        length=max(.001,((u-a)**2+(v-b)**2)**.5)
        nx,ny=(b-v)/length,(u-a)/length
        side=1 if ny>=0 else -1
        k.shape([(a,b),(x+r*(1.55*side*nx-.36),y+r*1.55*side*ny),(u,v)],INKC,smooth_=False)
    k.tube(pts,r,'101019')
    for i in range(13):
        q=[]
        for j,(x,y) in enumerate(pts):
            a,b=pts[max(0,j-1)]
            u,v=pts[min(len(pts)-1,j+1)]
            f=r*((i-6)*.164+.13*sin(j*4+i*8+k.k))/max(.001,((u-a)**2+(v-b)**2)**.5)
            q.append((x+f*(b-v),-y-f*(u-a)))
        XF.smooth(c,q,False)
        ink(c,('030309','313043','05050c')[i%3],.84)
        c.set_line_width(r*(.055 if i%3==1 else .17))
        c.stroke()
    for j,(x,y) in enumerate(pts[1:-1:4]):
        k.dot(x,y+r*.54,r*.22,r*.055,'8989a3')
        k.dot(x+r*.32,y+r*.58,r*.05,fill_='dadff3')
        f=(k.t*.81+j*.37+x*.02)%1
        k.line([(x,y),(x+.02,y-r*1.22)],1.6)
        k.dot(x,y-r*(1.2+1.4*f**4),r*.07,r*.12)


def _coil(p,t,h,r,turns,brow=-1,tight=0,layer='both',open_=.3,hold_lamp=0,wet=0,rise=1,down=0):
    rise=clamp(rise)
    if not rise:return
    c=p.c
    c.rectangle(-50,-80,100,80)
    c.clip()
    k=_Ink(p,t,5)
    def at(u):
        return (-(r+4.25-.8*tight-.7*u)*cos(pi*u*2*turns),
                -15*(1-rise)**5+(h-2)*u+.26*sin(4*u+t))
    for i in range(2*turns):
        if layer!=('front' if i%2==0 else 'back') and layer!='both':continue
        a=i/(2*turns)
        b=min(rise,(i+1)/(2*turns))
        if b>a:
            _pitch(k,[at(a+(b-a)*j/16) for j in range(17)],3.05+.38*a)
    if layer=='back':return
    x,y=at(rise)
    hx=x-3.15-3*down-9*(1-clamp((rise-.18)/.18))
    hy=y-3.5-20*down
    _pitch(k,[(x,y),(x-1,y+1),(hx,y+1.4-5*down),(hx,hy+3)],2.4)
    for sd in (-1,1):
        gx=hx+sd*5.2
        gy=hy-.25+.5*sd*sin(t)+hold_lamp
        k.tube([(hx,hy+2),(gx,gy+1.6),(gx,gy)],.58,INKC)
        k.hand(gx,gy,.84,pi/2-.42*sd,.65,sd)
    c.translate(hx,-hy)
    XF.dragon_head.__wrapped__(p,'front',t=t,brow=brow,open_=open_,wet=wet,s=4.1)


def _hatch(p, v, t=0., brow=-1., open_=.5, rear=1.):
    """The dragon just born from the page: rears up on its tail, wings half open, much too angry for its size. Scale it with m."""
    k = _Ink(p, t, 1.6)
    s = .06 * sin(tau * t * .9)
    k.line([(-.35, .25), (-.95, .10), (-1.25, .35), (-1.05, .62), (-1.35, .82)], 4.)
    k.shape([(-1.28, .78), (-1.62, 1.02), (-1.22, 1.02)], INKC, smooth_=False)
    k.shape([(-.35, 1.05), (-1.00, 1.95 + s), (-1.35, 1.72 + s), (-1.10, 1.45), (-1.30, 1.25), (-.80, 1.12), (-.70, .92)], "232333")
    for x, y, a in ((-.58, .42, 3.05), (-.55, .75, 2.80), (-.38, 1.05, 2.50), (-.12, 1.30, 2.30), (.16, 1.50, 2.20)):   # back spikes: base inside the body, tip out
        ux, uy = cos(a), sin(a)
        k.shape([(x - .06 * ux - .12 * uy, y - .06 * uy + .12 * ux), (x + .24 * ux, y + .24 * uy), (x - .06 * ux + .12 * uy, y - .06 * uy - .12 * ux)], INKC, smooth_=False, w=.8)
    k.shape([(-.55, .10), (-.62, .55), (-.40, 1.05), (.05, 1.45), (.45, 1.70), (.70, 1.42), (.42, 1.05), (.38, .60), (.30, .10), (-.1, 0)],"11111b")
    for i in range(5):
        k.dot(-.42+.13*i,.32+.22*i,.09,.022,"676781"); k.line([(.36 + .05 * (i > 2) * i, .22 + .22 * i), (.12 + .05 * i, .26 + .22 * i)], .7)
    k.shape([(-.5, .02), (-.35, .22), (.05, .18), (.15, .0)]); k.shape([(.1, .02), (.25, .22), (.60, .14), (.62, .0)])
    k.line([(.30, 1.05), (.62, .95), (.78, 1.12)], 2.2); k.hand(.80, 1.15, .13, .9, .9)
    k.line([(.10, 1.02), (.36, .78), (.55, .84)], 2.2); k.hand(.57, .85, .13, .5, .9)
    c = p.c
    c.save(); c.translate(.72, -1.38)
    q = type(p)(c, p.m, p.d, p.night)
    XF.dragon_head.__wrapped__(q, "front", t=t, brow=brow, open_=open_, s=.36, drip=0)
    c.restore()
_LOCAL['small']=_hatch
