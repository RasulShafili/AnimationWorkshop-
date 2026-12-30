"""Giants kit: faces, giant hands and feet, props, camera. Base copied from strongmom/sm_kit.py."""
import math
import warnings
import cairo

import sys as _sys
from pathlib import Path as _P
_sys.path[:0] = [q_ for q_ in (str(_P(__file__).resolve().parent), str(_P(__file__).resolve().parents[1] / "pipeline")) if q_ not in _sys.path]
from filmkit.lib import A, FX as _library_fx, K, M, OB, SL, X, XF            # noqa: F401
import cast
import ifnlib as I

TAU = math.tau
line = K._line
PAPER, BLUE_LINE, PEN, WAVY = "fff6df", "a9cbe0", "2b3560", "f4e6c4"


def ramp(t, a, b):
    k = min(1., max(0., (t - a) / max(1e-6, b - a)))
    return k * k * (3 - 2 * k)


def bell(t, a, b):
    return math.sin(math.pi * (t - a) / (b - a)) if a < t < b else 0.


def oval(c, x, y, w, h, col, edge=None, lw=2., a=1.):
    c.save(); c.translate(x, y); c.scale(max(w, 1e-3), max(h, 1e-3)); c.new_path(); c.arc(0, 0, 1, 0, TAU); c.restore()
    K._rgb(c, col, a); c.fill_preserve()
    if edge:
        K._rgb(c, edge); c.set_line_width(lw); c.stroke()
    c.new_path()


def text(c, x, y, s, h, col=PEN, font="Nunito", bold=True, align="c", slant=0., w=None):
    """one line of text; (x, y) = middle of the line (align c), its left (l) or right end (r). w = widest allowed"""
    c.save(); c.select_font_face(font, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL); c.set_font_size(h)
    if w:
        c.set_font_size(h * min(1., w / max(1., c.text_extents(s)[4])))
    e = c.text_extents(s); c.translate(x - dict(c=e[4] / 2, l=0, r=e[4])[align], y + h * .34)
    if slant:
        c.transform(cairo.Matrix(1, 0, -slant, 1, 0, 0))
    c.move_to(0, 0); K._rgb(c, col); c.show_text(s); c.restore(); c.new_path()
    return e[4]
from la_core import box, poly
INK="34303b"
from contextlib import contextmanager

@contextmanager
def local(c,x,y,k=1,rot=0):
    c.save()
    try:
        c.translate(x,y)
        c.rotate(rot)
        c.scale(k,k)
        yield
    finally:
        c.restore()

from functools import lru_cache
from PIL import Image
def sheet(name,n,cols,w,h,draw):
    im=Image.new("RGB",(cols*w,((n+cols-1)//cols)*h))
    for i in range(n):
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h)
        c=cairo.Context(sf)
        K._rgb(c,"efc58d");c.paint()
        draw(c,i)
        im.paste(Image.frombytes("RGB",(w,h),bytes(sf.get_data()),"raw","BGRX"),(i%cols*w,i//cols*h))
    im.save(_P(__file__).parent/"assets"/("kit_"+name+".jpg"),quality=92)
import gi_places as P
FACES={
 'sweet_helpless':('smile',0,.04),'bored_carrying':('neutral',0,.64),
 'proud_smug':('confident',.35,.26),'jaw_drop':('shock',1,0),
 'delighted':('laugh',.9,0),'itch':('neutral',0,0),
 'relief':('happy',0,1),'exhausted':('sad',0,.58),
 'tearful_smile':('smile',.25,.18),'ashamed':('shame',0,.32),
 'quiet_anger':('angry',0,.29),'wail':('sad',0,0),'sob':('sad',0,0),'understanding':('neutral',0,.35)}
FACES.update(quiet_cry=('sad',0,0),tired_proud=('smile',0,0),
             effort=('focused',0,0),listening=('smile',0,0))
_FACE_ALIASES={'cry':'quiet_cry','crying':'quiet_cry','proud_tired':'tired_proud','listen':'listening'}
# Keep the stock head, hair and rig. Only tagged Mom poses replace facial ink.
_stock_face = getattr(K._anime_face, 'original', K._anime_face)

def _mom_face(c,p,t):
    mood=p.get('mom_face')
    if p['_who']=='DAD':
        _stock_face(c,p,t)
        f=K._theta(p)/.93
        with local(c,.85*math.sin(1.11*f),.375,1,-.12*f):
            c.scale(1-.30*abs(f),1);w=.03*p.get('mouth',0)
            _ink_shape(c,'5b3a26','3a2418',(0,-.075),(.10,-.13,.24,-.07,.33,.05+w),(.22,.03,.12,.085,0,.02),(-.12,.085,-.22,.03,-.33,.05+w),(-.24,-.07,-.10,-.13,0,-.075),lw=.016)
        return
    if not mood or not p['_who'].startswith('MOM'):
        return _stock_face(c,p,t)
    u=p['mom_amount']
    f=K._theta(p)/.93
    mx=.85*math.sin(1.11*f)
    vis,eyes=I.eye_geom(p)
    if vis<=.01:return
    I.LAST_EYES[:]=[(s,*c.user_to_device(x,y),abs(c.user_to_device_distance(w,0)[0])+1e-6)
                    for s,x,y,w,h,_ in eyes]
    def curve(col,width,x,y,*pts):
        c.new_path();c.move_to(x,y)
        for j in range(0,len(pts),6):c.curve_to(*pts[j:j+6])
        K._rgb(c,col);c.set_line_width(width);c.set_line_cap(cairo.LINE_CAP_ROUND);c.stroke()
    ink='472635'
    squeeze=ramp(u,.89,.966)
    c.save()
    c.new_path();c.arc(0,0,.982,0,TAU);c.clip()
    for s,x,y,w,h,tilt in eyes:
        with local(c,x,y,1,tilt):
            c.scale(s*w/.226,1)
            if mood in ('quiet_cry','tired_proud','effort','listening'):
                crying=mood=='quiet_cry'
                effort=mood=='effort'
                warm=mood=='listening'
                oval(c,.028,.291,.178,.083,'ee7368',a=.32)
                if effort:
                    curve('5b302d',.046,-.19,-.156,-.074,-.17,.066,-.31,.185,-.293)
                else:
                    rise=.10 if crying else .045
                    curve('603330',.037,-.175,-.263-rise,-.09,-.28-rise,.052,-.33,.172,-.23)
                if mood=='tired_proud':
                    curve('b66956',.012,-.122,.182,-.034,.217,.08,.208,.132,.166)
                shut=min(1,max(0,p.get('blink',0)))
                height=(.197 if warm or crying else .149)*(1-shut)
                if shut>.52:
                    curve(ink,.032,-.18,.016,-.1,.097,.107,.103,.19,.008)
                else:
                    with local(c,0,.02):
                        c.scale(1,height/.2)
                        c.save()
                        oval(c,0,0,.209,.2,'fffaf3',ink,.014)
                        c.scale(.209,.2);c.arc(0,0,1,0,TAU);c.clip();c.scale(1/.209,5)
                        ix=(.054 if f>0 else -.054)*s-.021
                        iy=.036 if effort else -.012
                        oval(c,ix,iy,.123,.186,'478465' if not warm else '4384cf',ink,.016)
                        oval(c,ix,iy-.024,.092,.14,'352637')
                        oval(c,ix-.045,iy-.098,.042,.046,'ffffff')
                        oval(c,ix+.052,iy+.08,.019,.024,'fffce1')
                        c.restore()
                        curve(ink,.032,-.208,-.002,-.18,-.27,.152,-.276,.21,-.024)
                        if not warm:line(c,[(.18,-.08),(.237,-.109)],ink,.024)
                        if crying:
                            curve('96d7e3',.04,-.155,.122,-.074,.21,.114,.202,.178,.094)
                            curve('ffffff',.013,-.097,.164,-.024,.191,.05,.176,.118,.141)
                if crying and shut<=.52 and s==(-1 if f>=0 else 1):
                    length=.067+.25*ramp(u,.08,.86)
                    curve('9ad9ed',.037,.148,.145,.167,.19,.127,.18+length,.138,.17+length)
                    oval(c,.138,.17+length,.045,.063,'aceafa','539db4',.008)
                    oval(c,.121,.15+length,.014,.022,'ffffff')
            elif mood=='relief':
                oval(c,.04,.295,.175,.072,'f38777',a=.29)
                curve('663531',.035,-.16,-.28,-.085,-.367,.078,-.36,.17,-.275)
                curve(ink,.041,-.188,.067,-.112,-.092,.106,-.12,.198,.04)
                line(c,[(.147,-.014),(.216,-.039)],ink,.022)
            elif mood=='exhausted':
                oval(c,0,.147,.203,.078,'844655',a=.19+.08*u)
                curve('bc785c',.012,-.091,.19,-.023,.211,.074,.209,.127,.165)
                curve('603330',.04,-.186,-.269,-.116,-.254,.025,-.134,.181,-.166)
                c.save()
                c.move_to(-.2,.016);c.curve_to(-.13,.18,.138,.181,.2,.016)
                c.curve_to(.107,-.023,-.105,-.039,-.2,.016)
                c.clip();K._rgb(c,'fff7ee');c.paint()
                oval(c,-.023,.004,.114,.148,'4a806c',ink,.016)
                oval(c,-.023,-.01,.078,.106,'312535')
                oval(c,.021,.049,.023,.019,'fff8e3')
                c.restore()
                curve(ink,.037,-.203,.016,-.105,-.039,.107,-.023,.213,.016)
                curve('8c5744',.011,-.15,-.044,-.071,-.083,.06,-.072,.151,-.048)
            else:
                oval(c,.045,.36,.192,.108,'ff887c',a=.42)
                curve('bd6659',.013,.185,.31,.23,.345,.23,.41,.176,.44)
                by=-.307+.032*math.sin(26*u+s)
                curve('603330',.041,-.17,by,-.12,by-.084,.064,by-.078,.16,by+.006)
                if squeeze>.93:
                    line(c,[(.179,-.056),(-.142,.054),(.155,.132)],ink,.039)
                else:
                    c.scale(1,1-squeeze)
                    oval(c,0,.016,.226,.246,'fffdf6',ink,.018)
                    curve(ink,.031,-.219,-.045,-.172,-.288,.148,-.31,.222,-.04)
                    line(c,[(.19,-.117),(.25,-.156)],ink,.024)
                    ix=-.11-.017*u
                    oval(c,ix,.084,.087,.118,'42816d',ink,.017)
                    oval(c,ix,.064,.065,.087,'351f30')
                    oval(c,ix-.024,.025,.03,.037,'ffffff')
                    oval(c,ix+.032,.137,.017,.019,'9dd5b7')
                    curve('93d9e2',.025,-.127,.204,-.039,.27,.113,.253,.17,.156)
                    oval(c,.118,.213,.036,.014,'ffffff')
        mq=K._mq()
        if mq and hasattr(mq,'lid'):mq.lid(c,p['_who'],s,(x,y),I.LAST_EYES)
    if mood!='itch':
        if p.get('nose_big') or p.get('nose_insert'):_button(c,p)
        else:curve('ab664c',.018,mx*.9,.21,mx*.9,.233,mx*.9-.03,.266,mx*.9,.269)
        with local(c,mx,.477,1,-.12*f):
            c.scale(1-.32*abs(f),1)
            talk=p.get('mouth',0)
            if mood=='effort' and talk<.07:
                _ink_shape(c,'fffbea',ink,(-.19,.048),(-.17,-.11,.143,-.118,.19,.038),
                           (.11,.084,-.075,.02,-.19,.048),lw=.024)
                curve('986751',.012,-.17,.012,-.061,-.016,.085,-.017,.177,.006)
            elif mood=='quiet_cry' and talk<.07:
                a=.012*math.sin(43*p['emotion_time'])
                curve(ink,.024,-.122,.022,-.065,-.044,.04,a-.038,.123,.018)
                curve('b9735a',.014,-.049,.075+a,-.01,.091+a,.04,.088+a,.063,.075+a)
            elif mood in ('tired_proud','listening') and talk<.07:
                curve(ink,.023,-.14,-.016,-.065,.066,.063,.055,.146,-.032)
            elif mood=='relief':
                breath=bell(u,-.05,1.02)
                if breath>.2 or talk>.06:
                    oval(c,0,.014,.102,.024+.064*max(breath,talk),'843448',ink,.018)
                    curve('ef8988',.014,-.044,.046,-.02,.037,.02,.037,.044,.046)
                else:curve(ink,.023,-.121,-.02,-.064,.07,.066,.07,.121,-.02)
            elif talk>.06:
                oval(c,0,0,.091,.015+.087*talk,'813343',ink,.016)
            else:curve(ink,.023,-.084,.015,-.047,-.017,.016,-.016,.084,.004)
        c.restore()
        return
    _button(c,p)
    with local(c,mx,.487,1,-.12*f):
        c.scale(1-.32*abs(f),1)
        if squeeze>.25 or p.get('mouth',0)>.06:
            op=max(squeeze,p.get('mouth',0))
            oval(c,0,.026,.132,.145*op,'76283d',ink,.023)
            oval(c,0,.102*op,.083,.044*op,'f58287')
        else:
            curve(ink,.029,-.175,.01,-.102,-.096,-.08,.076,0,0,.083,-.078,.101,.088,.175,-.012)
    c.restore()
    with local(c,-.575 if f>=0 else .575,.022+.16*u):
        _ink_shape(c,'97d9ef','528596',(0,-.138),(-.188,.15,.182,.15,0,-.138),lw=.013)
        oval(c,-.031,.013,.015,.035,'ffffff')

_mom_face.original=_stock_face
K._anime_face=_mom_face

def expression(name,t=0):
    name=_FACE_ALIASES.get(name,name)
    emo,mouth,blink=FACES[name]
    u=min(1,max(0,t))
    q={}
    if name in ('itch','relief','exhausted'):
        q.update(mom_face=name,mom_amount=u)
    if name in ('quiet_cry','tired_proud','effort','listening'):
        q.update(mom_face=name,mom_amount=u,emotion_time=t)
    if name=='listening':
        nod=bell(t,.12,.48)+.76*bell(t,.61,.95)
        q.update(head_nod=nod)
    if name=='understanding':
        emo='neutral' if u<.45 else 'sad'
        blink=.35*(1-u)+.54*bell(u,.27,.56)
        mouth=.28*u
        q['look']=(0,.85-u)
    if name=='ashamed':q['look']=(0,1)
    return dict(q,emo=emo,mouth=mouth,blink=blink)
def acting(who,feeling=None,t=0,over=None):
    def apply(p):
        q=expression(feeling,t) if feeling else {}
        if feeling=='relief' and who.startswith('MOM') and not p.get('sit'):
            q['root_y']=p.get('root_y',0)+.028*ramp(t,0,.92)
        q.update((over(p) if callable(over) else over) or {})
        if 'head_nod' in q:
            nod=q.pop('head_nod')
            q['face_roll']=q.get('face_roll',0)+math.copysign(.083*nod,K._theta({**p,**q}))
            q['root_y']=q.get('root_y',p.get('root_y',0))+.008*nod
        if feeling in ('jaw_drop','proud_smug','bored_carrying','wail','sob'):
            f=K._theta({**p,**q})/.93
            previous=q.get('head_overlay')
            def mouth(c):
                if previous:previous(c)
                # Use the same mouth pivot and foreshortening as la_cast.
                with local(c,.85*math.sin(1.11*f),.47,1,-.12*f):
                    c.scale(1-.32*abs(f),1)
                    if feeling=='jaw_drop':
                        _ink_shape(c,'682431','431e25',(-.19,.105),(-.20,-.22,.18,-.25,.185,.06),
                                   (.18,.30,-.20,.28,-.19,.105),lw=.027)
                        _ink_shape(c,'fff8e8','682431',(-.145,-.047),(-.094,-.203,.11,-.18,.14,-.055),
                                   (.025,-.079,-.035,-.078,-.145,-.047),lw=.008)
                        oval(c,0,.15,.115,.051,'f16c75')
                    elif feeling=='sob':                                   # speaks with the corners of the mouth down
                        o=p.get('_talk',0)
                        if o>.06:_ink_shape(c,'682431','431e25',(-.15,.09),(-.16,-.08-.16*o,.16,-.08-.16*o,.15,.09),(.07,.04+.05*o,-.07,.04+.05*o,-.15,.09),lw=.025)
                    elif feeling=='wail':                                  # corners down, open: a child that cries
                        b=.03*math.sin(9*t)
                        _ink_shape(c,'682431','431e25',(-.22,.16),(-.25,-.20-b,.25,-.20-b,.22,.16),(.10,.05,-.10,.05,-.22,.16),lw=.027)
                        oval(c,0,.045,.09,.035,'f16c75')
                    elif feeling=='proud_smug':
                        _ink_shape(c,'fff6dc','60352b',(-.18,-.04),(-.10,.11,.10,.12,.19,-.09),
                                   (.085,-.019,-.12,.015,-.18,-.04),lw=.024)
                    else:
                        oval(c,0,.015,.145,.067,'eec09a')
                        line(c,[(-.12,.022),(.033,.005),(.12,.026)],'66372b',.026)
            q['head_overlay']=mouth
        if feeling=='tearful_smile':
            eyes=I.eye_geom({**p,**q})[1]
            def tear(c):
                if eyes:
                    side,x,y,w,h,_=eyes[-1]
                    oval(c,x+side*w*.72,y+h,.055,.10,'abe3ef','598aa2',.008)
                    oval(c,x+side*w*.72,y+h-.04,.023,.032,'ffffff')
            q['head_overlay']=tear
        return q
    return apply
def _ink_shape(c,fill,edge,*nodes,lw=1.6):
    c.new_path()
    c.move_to(*nodes[0])
    for node in nodes[1:]:
        (c.line_to if len(node)==2 else c.curve_to)(*node)
    K._rgb(c,fill);c.fill_preserve()
    K._rgb(c,edge);c.set_line_width(lw);c.stroke()


def _tones(skin,sleeve):
    if skin.upper()=="OMAR":
        return "b87850","85472f","d69a75","61372c",sleeve or "31854e"
    return ("ffdbb7" if skin.upper()=="BEN" else skin),"db9975","ffebd6","854e3d",sleeve or "2e65b6"


def _cuff(c,x,y,w,col):
    with local(c,x,y,w/100):
        box(c,-50,4,100,2400,col,17,2)
        box(c,-48,-9,96,30,col,9,2)
        for a in range(-38,42,9):
            line(c,[(a,-4),(a,15)],INK,1.35,.35)


def _nail(c,x,y,k,p):
    with local(c,x,y,k):
        _ink_shape(c,p[2],p[1],(-8,0),(-9,-10,8,-11,8,0),(7,9),(5,13,-6,13,-7,9),(-8,0),lw=.85)


def one_finger(c,x,y,k=1,skin="BEN",sleeve=None,angle=None,facing=1,show_sleeve=True,*,d=None):
    """A round hand that touches: its top is at x,y (owner 2026-12-28: no fingers)."""
    from la_hands import ball
    if d is not None:facing=d
    if skin in ("MOM","DAD","ROSIE"):sleeve=sleeve or SLEEVE[skin]
    fill,shade,light,edge,cloth=_tones(SKIN[skin][0] if skin in SKIN and skin!='BEN' else skin,sleeve)
    with local(c,x,y,k,-.44*facing if angle is None else angle):
        c.scale(facing,1)
        line(c,[(10,70),(31,178)],edge,63);line(c,[(10,70),(31,178)],fill,59)
        ball(c,2,48,47,fill)
        if show_sleeve:_cuff(c,31,172,99,cloth)

class _Effects:
    """Retain the library FX API for chapter calls, with local landing dust."""
    def __getattr__(self,name):
        return getattr(_library_fx,name)

    @staticmethod
    def dust(c,x,y,t,size=150,d=0,col='d9c7a8',night=0,seed=0):
        if not 0<t<.9:return
        u=t/.9
        sweep=1-(1-u)**3
        alpha=ramp(u,0,.09)*(1-ramp(u,.14,1))
        tone=_library_fx.nt(col,night)
        light=_library_fx.nt('fff2cf',night)
        for side in ((-1,1) if not d else (d,)):
            with local(c,x,y,size):
                c.scale(side,1)
                for j,(speed,rise,w,h) in enumerate(((.46,.04,.67,.093),(.78,.11,.54,.129),
                                                      (.31,.19,.43,.113),(.98,.07,.32,.078))):
                    xx=.12+speed*sweep
                    yy=-.026-rise*u*(1.5+.25*math.sin(seed+j+side))
                    with local(c,xx,yy,1,-.045):
                        c.scale(w*(.38+sweep),h*(.54+sweep))
                        g=cairo.RadialGradient(0,0,0,0,0,1)
                        for r,a in ((0,.63),(.56,.44),(1,0)):
                            g.add_color_stop_rgba(r,*(tone if j==0 else light),a*alpha)
                        c.set_source(g);c.arc(0,0,1,0,TAU);c.fill()

FX=_Effects()


import sets,json
SKIN=dict(MOM=('eec09a','965d43','f8d8b8'),DAD=('efc49e','965d43','fadcbd'),ROSIE=('f1c7a3','9b6048','fbdfc4'),BEN=('f2c9a4','995b42','ffe1c4'))
SLEEVE=dict(MOM='4f9f5d',DAD='d2553f',ROSIE='f7c63d',BEN='3985e4',PJ='f3a6c8')
PJ=dict(outfit='pyjama',top='f3a6c8',pants='f3a6c8',shoes='f1c7a3')
def pyj(c,x0,y0,x1,y1,seed=0,n=9,k=1):
    """ducks on pyjama cloth inside a clip"""
    import random
    q=random.Random(seed)
    for i in range(n):
        x,y=x0+(x1-x0)*q.random(),y0+(y1-y0)*(i+.5)/n
        with local(c,x,y,k,q.uniform(-.3,.3)):
            oval(c,0,0,30,20,'ffd23f','c98a1e',3);oval(c,24,-20,15,15,'ffd23f','c98a1e',3);_ink_shape(c,'f07f2e','a9521c',(37,-22),(54,-16),(38,-12),(37,-22));oval(c,28,-23,3,3,INK)

def face(f,who,cx,cy,r,d=1,y=1900,feeling=None,move='idle',amount=None,outfit=None,after=None,t0=.4,**over):
    """A giant head: centre and radius on the plate. The body hangs below it."""
    t=f.t
    def paint(c):
        p=M.pose(move,t0+t*.6,d,who)
        a=acting(who,feeling,t if amount is None else amount,over)
        p.update(a(p))
        if who==f.s.shot.line['who'] and f.s.shot.dialogue:p['mouth']=max(p.get('mouth',0)*.2,f.voice(who))
        if feeling=='sob':p['_talk']=p.get('mouth',0);p['mouth']=0
        kw=dict(PJ) if outfit=='pyjama' else dict(outfit=outfit) if outfit else {}
        hx,hy,hr=M.probe(who,0,0,dict(M.pose('idle',.4,d,who)),.4,1)['head']
        k=r/hr
        rig=K.draw(c,who,cx-hx*k,cy-hy*k,p,t,scale=k,**kw)
        f.s.rigs[who]=rig
        if who=='DAD':pencil_ear(c,rig,k,d)
        if after:after(c,rig)
    f.put(y,paint)
def pencil_ear(c,rig,k,d):
    x,y,r=rig['head'][:3]
    with local(c,x-d*.62*r,y-.12*r,r/100,-d*.5):
        box(c,-46,-6,92,13,'d63b36',4,2);poly(c,[(46*d,-6),(64*d,0),(46*d,7)],'f3d2a4',2)

def town_lights(c):
    """the little town far away at night"""
    import random;r=random.Random(5)
    for i in range(40):
        a,b=1180+r.uniform(-320,320),795+r.uniform(-34,30);P.halo(c,a,b,30,30,'ffd06a',.45);oval(c,a,b,5,5,'ffe08a')

def flat_palm(c,x,y,k=1,who='MOM',d=1,sleeve=None,curl=0,arm=True):
    """Round open hand, palm up, seen from the side. (x,y) = middle of the palm surface. The arm goes out to side -d. k=1: palm 420 px wide."""
    fill,edge,light=SKIN[who];cloth=sleeve or SLEEVE[who]
    with local(c,x,y,k):
        c.scale(d,1)
        if arm:_ink_shape(c,cloth,INK,(-1700,-20),(-330,-6),(-318,150),(-1700,190),(-1700,-20),lw=5)
        box(c,-352,-14,58,176,cloth,18,5)
        _ink_shape(c,fill,edge,(-310,8),(-200,-6,-70,4,40,4),(130,4,230,-14,300,-34),(352,-46,372,-6,348,40),(300,130,190,178,40,176),(-90,176,-200,158,-310,146),(-310,8),lw=5)
        line(c,[(-250,24),(-120,18),(40,22),(200,8)],light,9)

def hand_down(c,x,y,k=1,who='MOM',spread=.35,sleeve=None,ang=0):
    """Round hand from above. (x,y) = its lowest point."""
    from la_hands import ball
    fill,edge,light=SKIN[who];cloth=sleeve or SLEEVE[who]
    with local(c,x,y,k,ang):
        box(c,-120,-1900,240,1600,cloth,20,5)
        ball(c,0,-150,150,fill,5)
        box(c,-132,-352,264,64,cloth,16,5)

def fist(c,x,y,k=1,who='ROSIE',opened=0,sleeve='f3a6c8',up=False):
    """Hand on the ground, fingers toward us, little finger on the left. opened 0..1. (x,y) = bottom middle."""
    fill,edge,light=SKIN[who]
    with local(c,x,y,k):
        c.scale(-1,1)
        c.save();box(c,-150,-1300,300,1010,sleeve,40,6);c.rectangle(-146,-1300,292,1000);c.clip()
        if sleeve=='f3a6c8':pyj(c,-120,-1280,120,-330,3,9)
        c.restore();box(c,-164,-330,328,70,'fff1c9',24,5)
        from la_hands import ball
        ball(c,0,-150,156+14*opened,fill,6)
        box(c,-164,-330,328,70,'fff1c9',24,5)

def leg(c,x,y,k=1,kind='pj',d=1,toe=0,h=1500):
    """Giant foot and lower leg, side view, toes to side d. (x,y) = sole middle. kind pj (bare foot, ducks) | dad (boots or socks) | mom (stocking feet)."""
    fill,edge,light=SKIN['ROSIE' if kind=='pj' else 'DAD' if kind[:3]=='dad' else 'MOM']
    with local(c,x,y,k,-toe*.35*d):
        c.scale(d,1)
        cloth={'pj':'f3a6c8','dad':'46557a','dadsock':'46557a','mom':fill}[kind]
        w=118 if kind!='mom' else 84
        c.save();_ink_shape(c,cloth,INK if kind!='mom' else edge,(-96-w*.35,-190),(-110-w*.5,-h),(60+w*.6,-h),(30+w*.3,-190),(-96-w*.35,-190),lw=6)
        if kind=='pj':
            c.move_to(-130,-190);c.line_to(-160,-h);c.line_to(130,-h);c.line_to(66,-190);c.close_path();c.clip();pyj(c,-120,-h,90,-240,5,int(h/150))
        c.restore()
        if kind=='pj':box(c,-152,-226,236,54,'fff1c9',20,5)
        sole={'dad':'5a3a26','dadsock':'9aa4b8','mom':fill,'pj':fill}[kind];e2=edge if kind in('pj','mom') else INK
        _ink_shape(c,sole,e2,(-116,-186),(-150,-90,-168,-20,-128,-2),(230,-2),(300,-6,308,-60,262,-86),(170,-104,92,-128,52,-190),(-116,-186),lw=6)
        if kind in('pj','mom'):
            for i in range(4):
                a=262-i*31;oval(c,a,-32-i*3,30-i*3,29-i*3,fill,edge,5)
            _nail(c,276,-40,1.6,(fill,edge,light))
        elif kind=='dad':
            box(c,-140,-22,440,30,'3a251a',10,4)
            for i in range(4):line(c,[(20+i*30,-150+i*14),(62+i*30,-170+i*18)],'e8d3a8',9)
        else:
            oval(c,250,-44,44,40,'c0c8d8');line(c,[(-100,-70),(-60,-6)],'c0c8d8',22)

def sole(c,x,y,k=1,arrow=1,wiggle=0):
    """Rosie's bare sole toward us. (x,y) = middle; the arrow sticks out near the heel."""
    fill,edge,light=SKIN['ROSIE']
    with local(c,x,y,k,.05*wiggle):
        _ink_shape(c,fill,edge,(-150,420),(-216,300,-120,120,-176,-60),(-250,-250,-120,-380,30,-372),(190,-360,236,-220,186,-70),(136,80,214,270,160,400),(110,506,-90,512,-150,420),lw=8)
        oval(c,20,-190,150,110,light,a=.7);oval(c,8,330,110,100,light,a=.7)
        for i,(a,b,r) in enumerate(((-150,-396,74),(-34,-446,52),(56,-440,46),(134,-406,42),(198,-352,36))):oval(c,a,b,r,r*1.12,fill,edge,7)
        for a in (60,110):line(c,[(-60,a),(60,a+14)],edge,4,.5)
        oval(c,20,236,60,46,'e2604f',a=.55)
        if arrow>0:P.gold_arrow(c,20,236,1.7,.3)

def splinter(c,x,y,k=1,ang=0):
    with local(c,x,y,k,ang):
        _ink_shape(c,'c98a4e','7a4a26',(0,0),(150,-20),(420,-14),(440,2),(420,16),(120,16),(0,0),lw=4)
        line(c,[(60,-2),(400,-2)],'8f5a30',3)
def stepladder(f,x,g,top,w=78):
    """A wooden stepladder on the table: feet on g (front) and g-46 (back), platform at top. The person on it needs y > g+38."""
    def back(c):
        P.shade(c,x+10,g-4,w+120,24)
        for d in (-1,1):line(c,[(x+d*(w+54),g-46),(x+d*(w-20),top+14)],INK,20);line(c,[(x+d*(w+54),g-46),(x+d*(w-20),top+14)],'8d5a30',13)
        a=.45;line(c,[(x-w-22,g-46-(g-46-top)*a),(x+w+22,g-46-(g-46-top)*a)],'8d5a30',12)
    def front(c):
        n=max(3,round((g-top)/92))
        for i in range(1,n):
            k=i/n;hw=w+22-22*k;y=g-(g-top)*k;box(c,x-hw,y-9,2*hw,19,'d79a5e',4,3)
        for d in (-1,1):line(c,[(x+d*(w+24),g),(x+d*(w-4),top+8)],INK,26);line(c,[(x+d*(w+24),g),(x+d*(w-4),top+8)],'b98f52',19)
        box(c,x-w-16,top-3,2*w+32,24,'e3ad72',6,4)
    f.put(g-46,back);f.put(g+38,front)
def grasp(c,who,r,lab,d=None,n=4,k=1.):
    """The round hand r[lab] again, in front of the thing it holds."""
    from la_hands import grasp as g
    g(c,who,r,lab,k)

def streams(c,r):
    """two tear lines under the eyes; the mouth stays sad (emo cry has a smiling mouth)"""
    x,y,h=r['head'][:3];d=1
    for s in (.10,.74):
        a=x+d*s*h
        line(c,[(a,y+.24*h),(a+.012*h*d,y+.40*h),(a-.01*h*d,y+.58*h)],'5fb2de',.062*h);line(c,[(a,y+.24*h),(a+.012*h*d,y+.40*h),(a-.01*h*d,y+.58*h)],'aee6f8',.038*h)
def lunchbox(c,x,g,k=1,lid=0):
    """red with a white dot; bottom middle. k=1: 1000 px wide"""
    with local(c,x,g,k):
        oval(c,0,0,560,34,INK,a=.28)
        if lid>0:
            with local(c,-470,-460,1,-1.9*lid):box(c,0,-110,960,116,'d9443a',40,8)
        box(c,-500,-470,1000,470,'d9443a',46,8);box(c,-500,-130,1000,130,'b8332d',40,6)
        oval(c,0,-250,120,120,'fff8ec',INK,7)
        if lid<=0:
            box(c,-514,-580,1028,136,'e25247',46,8);c.save();c.set_line_width(34);K._rgb(c,INK);c.arc(0,-580,150,math.pi,TAU);c.stroke();c.set_line_width(20);K._rgb(c,'f1b542');c.arc(0,-580,150,math.pi,TAU);c.stroke();c.restore();box(c,-60,-490,120,90,'f1b542',14,6)
def cannon(c,x,g,k=1,ang=.2,d=1):
    """old cannon, barrel end toward d. bottom middle of the wheels"""
    with local(c,x,g,k):
        c.scale(d,1);oval(c,30,0,260,22,INK,a=.3)
        with local(c,0,-160,1,-ang):
            _ink_shape(c,'596079',INK,(-190,-62),(300,-44),(330,-56),(330,56),(300,44),(-190,62),(-232,30,-232,-30,-190,-62),lw=6);oval(c,-236,0,24,24,'596079',INK,5)
            for a in (-120,60,220):box(c,a,-60,20,120,'747c98',4,3)
            line(c,[(-150,-34),(280,-24)],'8d96b4',9)
            oval(c,330,0,18,50,INK)
        _ink_shape(c,'a9683d',INK,(-280,-20),(-60,-150),(70,-120),(60,-70),(-220,8),(-280,-20),lw=5)
        oval(c,0,-92,92,92,'8f5a34',INK,7);oval(c,0,-92,66,66,'c9824e',INK,4)
        for i in range(4):line(c,[(66*math.cos(a),-92+66*math.sin(a)) for a in (i*math.pi/4,i*math.pi/4+math.pi)],'8f5a34',11)
        oval(c,0,-92,16,16,'f1b542',INK,4)
def cannon_end(ang=.2):
    """end of the barrel at k=1, relative to the ground middle"""
    return 300*math.cos(ang),-160-300*math.sin(ang)-46
def mug(c,x,y,k=1,words='BIG MAN'):
    with local(c,x,y,k):
        c.save();c.set_line_width(14);K._rgb(c,INK);c.arc(58,-46,28,-1.4,1.4);c.stroke();c.set_line_width(8);K._rgb(c,'ffd24a');c.arc(58,-46,28,-1.4,1.4);c.stroke();c.restore()
        box(c,-56,-96,114,96,'ffd24a',12,4);a,b=words.split();text(c,0,-66,a,34,INK,w=94);text(c,0,-32,b,34,INK,w=94)
def lantern(c,x,y,k=1):
    with local(c,x,y,k):
        P.halo(c,0,40,260,240,'ffcf6a',.55);line(c,[(-24,8),(0,-16),(24,8)],INK,6);box(c,-28,8,56,12,INK,4,2);box(c,-24,20,48,60,'ffe9a0',8,4);oval(c,0,54,11,18,'ff9a3c');box(c,-30,80,60,12,INK,4,2)
def splash(c,x,y,t,k=1,n=16):
    if not 0<t<1.1:return
    for i in range(n):
        a=math.pi*(i+.5)/n;v=(620+(i*173)%380)*k;px=x+math.cos(a)*v*t;py=y-math.sin(a)*v*t*1.25+900*k*t*t
        oval(c,px,py,(13+i%4*5)*k,(18+i%3*6)*k,'c9effc','4fa0c8',3*k,1-ramp(t,.75,1.1))
def boss(c,name,hp,x=1200,y=130,w=900):
    """our own game bar"""
    box(c,x-w/2-14,y-58,w+28,120,'241f38',18,5);text(c,x,y-24,name,46,'fff6dc')
    box(c,x-w/2+10,y+8,w-20,36,'4a2030',10,3)
    if hp>0:box(c,x-w/2+12,y+10,(w-24)*hp,32,'ef4a3e',9,2)

class Frame:
    def __init__(self,s,*,set_live=True,**options):
        self.s,self.t,self.id,self.options,self.set_live=s,s.u,s.shot.line['id'],options,set_live
    def __enter__(self):return self
    def __exit__(self,exc,*args):
        if not exc and self.set_live:P.live(self.s,**self.options)
    def _args(self,who,kw):
        feeling=kw.pop('feeling',None);amount=kw.pop('amount',self.t-kw.pop('feeling_start',0))
        if 'emo' in kw:
            emo=kw.pop('emo')
            if emo in FACES:feeling=emo
            else:kw['over']=(lambda o,e:(lambda p:dict((o(p) if callable(o) else o or {}),emo=e)))(kw.get('over'),emo)
        build=acting(who,feeling,amount,kw.pop('over',None))
        def pose(p):
            q=build(p)
            if self.s.shot.dialogue and self.s.shot.line['who']==who:q['mouth']=self.voice(who)
            return q
        return dict(kw,over=pose)
    def on(self,who,move="idle",at="center",d=1,**kw):
        self.s.on(who,move,at,d,**self._args(who,kw))
    def seat(self,who,seat,move="sofa",d=None,**kw):
        self.s.seat(who,move,seat,d=d,**self._args(who,kw))
    def walk(self,who,start,end,t0=.2,**kw):
        return self.s.walk(who,start,end,t0,**self._args(who,kw))
    def put(self,y,fn,layer=0):self.s.put(y,fn,layer)
    def fig(self,who,move,x,floor,h,d=1,y=None,feeling=None,t0=.3,outfit=None,after=None,speed=1,**over):
        """a person of a free height h in px (memory pictures, giants in full, falls)"""
        def paint(c):
            tt=t0+self.t*speed;p=M.pose(move,tt,d,who);o={k:(v(p) if callable(v) else v) for k,v in over.items()}
            p.update(acting(who,feeling,self.t,o)(p))
            if self.s.shot.dialogue and self.s.shot.line['who']==who:p['mouth']=self.voice(who)
            kw=dict(PJ) if outfit=='pyjama' else dict(outfit=outfit) if outfit else {}
            rig=K.draw(c,who,x,floor,p,tt,scale=h/K.height(who),**kw);self.s.rigs[who]=rig
            if who=='DAD':pencil_ear(c,rig,1,d)
            if after:after(c,rig)
        self.put(floor if y is None else y,paint)
    def voice(self, who):
        from filmkit import core
        return core.speaking(self.s.shot, self.s.t) if self.s.shot.line["who"] == who else 0.

    def said(self, word=None, n=0):
        """second in this shot at which the word (default: the first) of the line begins: yes=f.said("yes")"""
        ws = [w for w in self.s.shot.line["words"] if word is None or w[2].lower().strip(".,!?…") == word.lower()]
        start = self.s.t - self.s.u
        return ws[min(n, len(ws) - 1)][0] - start if ws else 0.

    def dialogue(self,left,right,listen="idle"):
        for (w,p),d in zip((left,right),(1,-1)):
            self.on(w,"talk" if self.s.shot.line["who"]==w else listen,p,d)


def cut(key,action,view='medium',size='medium',dlg=False):
    from filmkit.chapters import beat
    return beat(sets.stage(key),view,action,size,dlg)
ROOT=_P(__file__).resolve().parent
def chapter(ns,ch,first,draw):
    """seq('n1',[(key,cam,dlg)...],words...) builds actions named <ch>_<number> and CUTS."""
    ns.setdefault('CUTS',[]);ns.setdefault('AIR',set());ns.setdefault('WAIVE',{});ns.setdefault('NEW_TIME',set())
    state=dict(j=first)
    def seq(lid,views,*words):
        beats=[]
        for key,cam,*dlg in views:
            j=state['j'];state['j']+=1;name=f'{ch}_{j}'
            ns[name]=lambda s,j=j:draw(s,j,s.u,s.u/s.length)
            beats.append(cut(key,name,cam,'close' if len(cam)==3 and cam[2]>1.6 else 'wide',bool(dlg)))
        assert len(words)==len(views)-1,(lid,len(words),len(views))
        ns['CUTS'].append((ch+'_'+lid,beats,[(w,i/len(views)) if isinstance(w,str) else (*w,i/len(views)) if len(w)==1 else w for i,w in enumerate(words,1)]))
    return seq
def frame(key, *people, size="medium"):
    """camera round people: (name, mark or (x, y)) ...; size full | medium | close"""
    key = sets.stage(key); b = []
    for name, p in people:
        x, y = SL.marks(key)["stand"][p] if isinstance(p, str) else p; h = K.height(name, SL.ppm(key, y) / K.PPM)
        b.append((x - .36 * h, x + .36 * h, y - 1.18 * h, y + dict(full=.13, medium=-.36, close=-.62)[size] * h))
    a, z, u, v = [fn(col) for fn, col in zip((min, max, min, max), zip(*b))]
    return (a + z) / 2, (u + v) / 2, min(1680 / (z - a), 938 / (v - u))



def seat_frame(key, *people, size="medium"):
    """the same for sitters: (name, seat) ..."""
    key = sets.stage(key); b = []
    for name, seat in people:
        q_ = A.on_seat(SL, key, seat, name); h = K.height(name, q_["scale"]); x, y = SL.seat(key, seat)["x"], SL.seat(key, seat)["y"]
        b.append((x - .40 * h, x + .40 * h, y - .80 * h, y + dict(full=.36, medium=.05, close=-.20)[size] * h))
    a, z, u, v = [fn(col) for fn, col in zip((min, max, min, max), zip(*b))]
    return (a + z) / 2, (u + v) / 2, min(1680 / (z - a), 938 / (v - u))

def camera_keys(table):
    """move() of a chapter file: {action: [(second, cx, cy, zoom), ...]} replaces the standard push and drift of these shots (eased between the keys)."""
    def move(camera,shot,u):
        keys=table.get(shot.action)
        if not keys:return camera
        a=b=keys[0]
        for a,b in zip(keys,keys[1:]):
            if u<=b[0]:break
        k=ramp(u,a[0],b[0]) if b[0]>a[0] else 1.
        return dict(camera,**{n:p+(q-p)*k for n,p,q in zip(('cx','cy','z'),a[1:],b[1:])})
    return move
