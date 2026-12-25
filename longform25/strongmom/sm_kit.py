"""Strongmom actor, camera and prop helpers. See KIT.md."""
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
import sm_places as P
FACES={
 'sweet_helpless':('smile',0,.04),'bored_carrying':('neutral',0,.64),
 'proud_smug':('confident',.35,.26),'jaw_drop':('shock',1,0),
 'delighted':('laugh',.9,0),'itch':('neutral',0,0),
 'relief':('happy',0,1),'exhausted':('sad',0,.58),
 'tearful_smile':('smile',.25,.18),'ashamed':('shame',0,.32),
 'quiet_anger':('angry',0,.29),'understanding':('neutral',0,.35)}
FACES.update(quiet_cry=('sad',0,0),tired_proud=('smile',0,0),
             effort=('focused',0,0),listening=('smile',0,0))
_FACE_ALIASES={'cry':'quiet_cry','crying':'quiet_cry','proud_tired':'tired_proud','listen':'listening'}
# Keep the stock head, hair and rig. Only tagged Mom poses replace facial ink.
_stock_face = getattr(K._anime_face, 'original', K._anime_face)

def _mom_face(c,p,t):
    mood=p.get('mom_face')
    if not mood or not (p['_who'].startswith('MOM') or (p['_who']=='BEN' and mood=='listening')):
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
        if feeling in ('jaw_drop','proud_smug','bored_carrying'):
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
def check_faces():
    def draw(c,i):
        name=list(FACES)[i//2]
        who={'quiet_anger':'ROSIE','jaw_drop':'BEN','understanding':'BEN','proud_smug':'BEN','ashamed':'BEN'}.get(name,'MOM')
        d=1-2*(i%2)
        p=M.pose('idle',.4,d,who)
        x,y,r=M.probe(who,0,0,p,.4,1)['head']
        c.translate(158,138);c.scale(91/r,91/r)
        M.draw(c,'idle',who,-x,-y,.4,d,p=p,over=acting(who,name,.85))
    sheet('faces',24,4,316,246,draw)
    names=cast.LEADS+('MOM10','LBEN','GRANDMA','MAYOR','PIANO','SOFA','LATE','DRIVER','FISHER')+cast.QUEUE+cast.FIRE+('MOMSEA',)
    sheet('cast',len(names),8,182,340,lambda c,i:M.draw(c,'idle',names[i],91,326,.4,1,scale=.63))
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
    """Palm toward lens. Anchor at index tip, angle in radians."""
    if d is not None:facing=d
    if skin=="MOM":skin,sleeve="eec09a",sleeve or "fff1ce"
    fill,shade,light,edge,cloth=_tones(skin,sleeve)
    with local(c,x,y,k,-.44*facing if angle is None else angle):
        c.scale(facing,1)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        _ink_shape(c,fill,edge,(-5,188),(-4,154,-17,152,-15,116),
                   (-14,14),(-14,-4,13,-5,14,14),(16,94),(93,104),
                   (99,148,70,151,71,188),(-5,188),lw=2.4)
        for y0 in (38,67):
            line(c,[(-8,y0),(0,y0+2),(8,y0)],shade,1.7)
        for i in (2,1,0):
            with local(c,30+26*i,77+8*i,1-.07*i,.08):
                _ink_shape(c,fill,edge,(-15,16),(-16,-7,15,-6,15,15),
                           (15,39),(15,57,-14,58,-15,40),(-15,16),lw=2)
                line(c,[(-9,20),(0,18),(9,20)],shade,1.6)
        _ink_shape(c,shade,shade,(-7,123),(10,100,64,103,63,122),
                   (62,139,28,134,17,153),(-7,123))
        _ink_shape(c,fill,edge,(12,159),(-16,149,-30,111,1,104),
                   (42,96),(68,90,70,119,51,122),(29,128),(24,139),lw=2.3)
        _ink_shape(c,light,shade,(40,103),(59,96,62,113,52,115),(42,117),(40,103),lw=1)
        line(c,[(18,107),(22,113),(22,119)],shade,2)
        if show_sleeve:_cuff(c,31,175,99,cloth)

def point(c,x,y,k=1,skin="BEN",sleeve=None,angle=0,facing=1,show_sleeve=True):
    # Preserve attached wrists and the exact nose contact angle.
    if not show_sleeve and abs(angle)<.43:
        # Attached hands use the drawn wrist instead of a long cuff.
        # The large overlay has a shorter distance from tip to rig hand.
        length=126 if k>.5 else 170
        tilt=math.copysign(.44,angle or -facing)
        side=1 if tilt>0 else -1
        scale=k*length/183
        x+=k*(8 if length==126 else -30 if tilt>0 else 22)
        x-=scale*(31*side*math.cos(tilt)-181*math.sin(tilt))
        y+=k*length-scale*(31*side*math.sin(tilt)+181*math.cos(tilt))
        k,angle,facing=scale,tilt,side
    elif show_sleeve and (angle,k) in ((-.65,1.45),(-.4,1.15)):
        # Legacy 413 inserts pass a point under the words. Swing around
        # the page margin as Ben tracks from the second to the third line.
        if angle==-.65:
            x=1555+.35*(x-1555)
        else:
            x=1450+150*ramp(y,851,886)*(1-ramp(y,1005,1033))
        y+=36
        angle,facing,k=-1.53,-1,.84*k
    elif show_sleeve and abs(angle)<.43:
        angle=math.copysign(.44,angle or -facing)
    one_finger(c,x,y,k,skin,sleeve,angle,facing,show_sleeve)

def palm(c,x,y,k=1,d=1,angle=0):
    """Contact centre. At k=1 fits an actor 418px tall."""
    with local(c,x,y,k,angle):
        c.scale(d,1)
        for i in range(3):
            line(c,[(1,10),(30+i*4,3+i*3)],'884937',7)
            line(c,[(1,10),(30+i*4,3+i*3)],'ffd0a4',5)
        _ink_shape(c,'efbe95','91543e',(-11,26),(-10,19,-23,10,-20,2),
                   (-17,-3,-10,7,-5,5),(8,0,21,0,30,1),(37,1,34,7,29,8),
                   (14,11),(9,15,10,23,10,26),lw=1)
        line(c,[(-6,8),(0,12),(7,12)],'c78362',1)

def groceries(c,x,y,k=1):
    with local(c,x,y,k):
        for a in (-28,14):
            oval(c,a,-32,21,30,'65a439',INK)
        with local(c,26,-63,1,.33):
            box(c,-13,-44,28,103,'eca345',13,2)
            for b in (-28,-8,12):line(c,[(-8,b),(6,b-7)],PAPER,4)
        oval(c,-10,-30,20,19,'e83734',INK)
        poly(c,[(-57,-38),(56,-38),(49,84),(-46,84)],'edb774',2)
        poly(c,[(-57,-38),(-30,-31),(-26,84),(-46,84)],'bb7844')
        line(c,[(-24,-24),(-19,2),(20,2),(24,-24)],'995535',5)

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

LOADS=('car','shed','bus','whale','piano','boat','bridge','move','tower','jolt')
def _flat_hand(c,x,y,k,d,high):
    """Wrist anchor. The two palms fan away from the masonry seam."""
    with local(c,x,y,k):
        c.scale(d,1)
        c.rotate(-.41 if high else -1.43)
        fill,edge='eec09a','89513d'
        # Continuous outer silhouette, short creases between the pressed fingers.
        _ink_shape(c,fill,edge,(-10,6),(-11,-4,-7,-10,0,-11),
                   (9,-13,13,-19,17,-17),(21,-14,15,-11,13,-8),
                   (31,-11),(36,-11,36,-5,32,-5),(36,-5),
                   (41,-5,41,1,36,1),(34,1),(39,2,38,7,33,7),
                   (29,7),(34,8,32,13,28,13),(13,14),
                   (4,15,-7,14,-10,6),lw=1.45)
        for i in range(3):
            line(c,[(16,-3+5*i),(32-i,-5+6*i)],'bb7758',1)
        line(c,[(5,-3),(10,-6),(13,-8)],'ba7356',1.1)

def hold(c,thing,contacts=None,*,x=1200,g=1170,h=510,t=0,d=1,lean=.65,
         lift=1,walk=False,feeling=None,amount=None,back=None,paint=True,over=None):
    """contacts are world palm centres at rest, left to right. Callback draws at centre, angle in radians."""
    k=h/418
    jolt=thing=='jolt'
    release=bell(t,.05,.93) if jolt else 0
    drop=(ramp(t,.34,.52)+.13*bell(t,.49,.65)) if jolt else 0
    shake=(math.sin(t*42)*bell(t,.5,1.35)*.008 if jolt else 0)
    bend=.145*drop+.12*(1-lift)+shake
    angle=.09*lean if thing in ('tower','jolt') else -.31*lift if thing=='bridge' else 0
    if contacts is None:
        sides=[-d] if thing=='car' else [-1,1]
        contacts=[(x+a*h*.224,g-h*(1.07-.224*a*math.tan(angle))) for a in sides]
    pts=[(a,b+h*bend) for a,b in contacts]
    cx,cy=[sum(z)/len(z) for z in zip(*pts)]
    if len(pts)==2:angle=math.atan2(pts[1][1]-pts[0][1],pts[1][0]-pts[0][0])
    if thing=='move':
        cx=x+d*.18*h
        cy=g-h*(.575-bend)
        pts=[]
    if paint:
        with local(c,cx,cy,k,angle):
            if callable(thing):thing(c,0,0)
            elif thing=='car':P.car(c,0,40,250)
            elif thing=='shed':P.shed(c,0,450,450)
            elif thing=='bus':P.bus(c,0,96)
            elif thing=='whale':P.whale(c,-100,-3,1.35,t)
            elif thing=='piano':P.piano(c,0,10,250)
            elif thing=='boat':P.boat(c,0,-86,250)
            elif thing=='bridge':c.translate(-1632,-974);P.bridge(c,0)
            elif thing=='move':
                c.scale(d,1)
                P.masonry(c,-53,-1400,264,1600,32)
                P.rect(c,-53,-1400,53,1600,'774454',.34)
                P.rect(c,0,-1400,3,1600,'fff4d6',.84)
                for b in (146,177):box(c,-61,b,280,25,'c88554',4)
            elif thing in ('tower','jolt'):P.corner(c,0,0,scale=.52)
            else:raise KeyError(thing)
    if jolt and .4<t<1.4:FX.dust(c,x,g,t-.4,size=h*.48)
    p=M.walk(t,d,'MOM') if walk else M.pose('idle',t,d,'MOM')
    overhead=thing not in ('move','car')
    p.update(root_y=bend,arms_front=not overhead,arms_back=overhead,motion_yaw=d*(.94 if thing=='move' else .18),
             reach={},ankles=p.get('ankles') if walk else {'l':(-.13,-.038),'r':(.13,-.038)})
    if thing=='move':
        high,low=('r','l') if d>0 else ('l','r')
        p.update(face_yaw=.54*d,head_x=.053*d,face_roll=.15*d,
                 reach={high:(.251*d,-.638+bend),low:(.112*d,-.465+bend)},
                 elbows={high:(.176*d,-.602+bend),low:(-.041*d,-.439+bend)})
    hand=[]
    for i,(a,b) in enumerate(pts):
        side=-1 if a<x else 1
        if len(pts)==2:side=i*2-1
        off=release if side==d else 0
        a-=off*d*h*.048
        b+=off*h*.19
        rot=angle+off*d*.55
        p['reach']['l' if side<0 else 'r']=((a-x)/h-.045*math.sin(rot),(b-g)/h+.045*math.cos(rot))
        hand.append((a,b,side,rot))
    if thing=='car':p['reach']['r' if d>0 else 'l']=(d*.135,-.45)
    p.update(acting('MOM',feeling or ('exhausted' if thing in ('tower','jolt') else 'bored_carrying'),t if amount is None else amount,over)(p))
    rear=thing in ('bus','whale') if back is None else back
    scratch=None
    if release>.02 and len(hand)==2:                         # the free hand goes to the itching nose, one finger out
        i=1 if d>0 else 0
        hx,hy,hr=M.probe('MOM',x,g,p,t,k)['head']
        nx,ny=_nose_center(p)
        ang=-1.05*d
        far=.08*h
        ball=(hx+hr*(nx+.05*d)-math.sin(ang)*far,hy+hr*(ny+.03)+math.cos(ang)*far)
        a,b,side,_=hand[i]
        w=ramp(release,0,1)
        a+=(ball[0]-a)*w;b+=(ball[1]-b)*w
        p['reach']['l' if side<0 else 'r']=((a-x)/h,(b-g)/h)
        hand[i]=(a,b,side,angle+w*d*.35)
        scratch=(i,w,ang,far)
    rig=K.draw(c,'MOMSEA' if thing=='whale' else 'MOM',x,g,p,t,scale=k,view='back' if rear else 'front')
    if thing=='move':
        for lab in (high,low):
            _flat_hand(c,*rig['hands'][lab],k,d,lab==high)
    for i,(a,b,side,rot) in enumerate(hand):
        if scratch and scratch[0]==i and scratch[1]>.45:
            _,_,ang,far=scratch
            one_finger(c,a+math.sin(ang)*far,b-math.cos(ang)*far,.00048*h,'efc29d',angle=ang,facing=side,show_sleeve=False)
        else:palm(c,a,b,k,side,rot)
    if thing=='car':
        a,b=rig['hands']['r' if d>0 else 'l']
        groceries(c,a+d*28*k,b,k)
        wrap(c,rig,'r' if d>0 else 'l','MOM',d=d)
    return rig

def check_lifts():
    def draw(c,i):
        c.scale(.79,.79)
        hold(c,LOADS[i//2],x=386,g=740,h=416,t=.55,d=1-2*(i%2))
    for j in range(5):
        sheet('lift'+str(j),4,2,610,600,lambda c,i:draw(c,i+j*4))

def _nose_center(p):
    f=K._theta(p)/.93
    twitch=.029*math.sin(34*p['mom_amount']) if p['mom_face']=='itch' else 0
    return .765*math.sin(f*1.11)+twitch,.246

def _button(c,p):
    x,y=_nose_center(p)
    k=1.55 if p.get('nose_big') else 1
    with local(c,x,y,k):
        oval(c,0,0,.062,.048,'f1927b')
        c.move_to(-.054,.011)
        c.curve_to(-.032,.057,.044,.057,.057,.004)
        K._rgb(c,'a05545');c.set_line_width(.012);c.stroke()
        oval(c,-.018,-.018,.02,.009,'ffdebf')

def dry_face(c,x=1140,y=692,k=1,t=0,d=1,*,sleeve='3985e4',skin='BEN',angle=-.72):
    """Cheek contact at x,y. Ben reaches in from screen right for d=1."""
    fill,shade,light,edge,cloth=_tones(skin,sleeve)
    with local(c,x,y,k):
        c.scale(d,1)
        c.rotate(angle+.045*math.sin(t*5))
        oval(c,2,6,51,24,'87472f',a=.16)
        _ink_shape(c,fill,edge,(-35,24),(-41,-17,-46,-43,-31,-48),
                   (-25,-55,-17,-51,-15,-47),(-10,-61,3,-61,7,-51),
                   (16,-61,27,-53,26,-41),(38,-47,46,-36,41,-21),
                   (36,4),(33,22),(-35,24),lw=2.2)
        for a,b in ((-15,-47),(7,-51),(26,-41)):
            line(c,[(a,b),(a-1,-33),(a+1,-24)],edge,1.65)
        _cuff(c,0,9,96,cloth)
        line(c,[(-37,1),(-9,0),(36,3)],'83b9f9',3)
        _ink_shape(c,fill,edge,(-37,12),(-55,6,-51,-21,-37,-25),
                   (-21,-32,-4,-18,-12,-9),(-18,-2,-27,-8,-29,3),
                   (-30,9,-32,12,-37,12),lw=2)
        oval(c,-21,-16,7,5,light,shade,1)

def nose(c,x=1200,y=675,r=355,left=0,approach=1,relief=0,*,nose_big=True,d=1,t=None):
    """c07 insert. One pose drives nose and fingertip. t in seconds, d = ±1."""
    p=M.pose('idle',0,d,'MOM')
    phase=.84 if t is None else .68+.14*math.sin(4*t)
    p.update(expression('relief' if relief else 'itch',phase if not relief else float(relief)))
    p.update(face_yaw=.43*d,motion_yaw=.43*d,face_roll=0,nose_big=nose_big,nose_insert=True)
    def touch(ctx):
        nx,ny=_nose_center(p)
        dx=(.058-.083*left)*(1 if nose_big else .64)
        point(ctx,nx+d*(dx+.62*(1-approach)),ny+.02+.21*(1-approach),
              .0053,angle=-1.22*d,facing=d)
    p['head_overlay']=touch
    a,b,R=M.probe('MOM',0,0,p,0,1)['head']
    with local(c,x,y,r/R):K.draw(c,'MOM',-a,-b,p)

def grip(c,x,y,k=1,skin='MOM',angle=0):
    """Centre of lid or stamp handle."""
    fill,edge=('f2c9a4','995b42') if skin=='BEN' else ('eec09a','965d43')
    with local(c,x,y,k,angle):
        _ink_shape(c,fill,edge,(-34,-9),(-36,-34,6,-33,26,-22),(76,-18),(77,8),
                   (47,5),(22,5,30,-8,12,-10),lw=.8)
        for i in range(4):
            a=-35+i*14
            with local(c,a,-13+i*.55,1,-.12):
                _ink_shape(c,fill,edge,(-7,0),(-9,27,6,29,7,13),(7,0),lw=.8)
                _nail(c,0,15,.49,_tones('BEN',None))
        _ink_shape(c,fill,edge,(44,-11),(28,-16,6,-2,12,6),(17,14,34,2,44,3),lw=.8)
        _cuff_side(c,64,-5,skin)
def _cuff_side(c,x,y,skin):
    with local(c,x,y,.36,-math.pi/2):_cuff(c,0,0,100,'fff1ce' if skin=='MOM' else '3985e4')

def stamp_hand(c,x,y,k=1,press=1):
    with local(c,x,y-73*k*(1-press),k):
        P.stamp(c,0,0)
        grip(c,0,-69,.94,'BEN')
def jar_grip(c,x,y,k=1,lid=0,skin='MOM'):
    P.jar(c,x,y,k,lid)
    u=max(0,(lid-.38)/.62)
    grip(c,x+112*k*u,y-k*(119+62*u),k,skin,.48*u)

def paper_fold(c,number=413,fold=1.,handwriting=None):
    """the slip about its middle fold: 0 = folded in half (blank back), 1 = open"""
    if fold>=.995:return ticket(c,0,0,1,number,handwriting)
    g=-math.cos(math.pi*fold)
    c.save();c.rectangle(-520,0,1040,520);c.clip();ticket(c,0,0,1,number,handwriting);c.restore()
    if g>0:
        c.save();c.scale(1,max(g,.01));c.rectangle(-520,-520,1040,520);c.clip();ticket(c,0,0,1,number,handwriting);c.restore()
    else:
        box(c,-485,0,970,max(6,-470*g),'f4e2b8',10,5)
        line(c,[(-470,8),(470,8)],'c9a877',5)

def held_slip(c,r,lab,who='BEN',size=172,number=413,fold=1.,angle=-.1,d=-1,hand=True,handwriting=None):
    """A real hand round the corner of a paper slip: palm behind it, thumb in front. d=-1: the slip points to screen left."""
    x,y=r['hands'][lab]
    u=.037*r['h']/23
    fill,shade,light,edge,_=_tones(who if who in ('BEN','OMAR') else K.spec(who)['skin'],None)
    with local(c,x,y,u):
        c.scale(-d,1)
        _ink_shape(c,fill,edge,(-20,18),(-33,3,-35,-24,-20,-36),(0,-46,25,-31,25,-6),(25,12,15,23,0,24),(-9,24,-15,23,-20,18),lw=1.7)
    with local(c,x,y,1,angle):
        with local(c,d*(size*.5+31*u),-size*.485+1*u,size/970):paper_fold(c,number,fold,handwriting)
    with local(c,x,y,u):
        c.scale(-d,1)
        _ink_shape(c,fill,edge,(12,-2),(1,-20,-20,-33,-38,-36),(-52,-37,-54,-23,-43,-20),(-29,-15,-19,-5,-11,8),(-4,17,10,9,12,-2),lw=1.7)
        with local(c,-43,-29,.8,-1.35):_nail(c,0,0,1,_tones('BEN',None) if who!='OMAR' else _tones('OMAR',None))
        line(c,[(-20,-19),(-17,-23)],shade,1.4)

def wrap(c,r,lab,who='BEN',d=-1,n=4,k=1.):
    """Fingers of the hand r[lab] round something they hold (jar, glass): they lie over its near edge and point to d."""
    x,y=r['hands'][lab];u=.037*r['h']/23*k
    fill,shade,light,edge,_=_tones(who if who in ('BEN','OMAR') else K.spec(who)['skin'],None)
    with local(c,x,y,u):
        c.scale(-d,1)
        _ink_shape(c,fill,edge,(-14,-22),(2,-28,22,-20,23,2),(23,20,8,26,-12,22),(-20,8,-20,-8,-14,-22),lw=1.6)
        for i in range(n):
            L=(27,33,32,25)[i%4]
            box(c,-L,-22+11.4*i,L+6,10.8,fill,5.3,0)
            _ink_shape(c,fill,edge,(4,-21.6+11.4*i),(-L+5,-21.6+11.4*i),(-L-2,-21.6+11.4*i,-L-2,-11.6+11.4*i,-L+5,-11.6+11.4*i),(4,-11.6+11.4*i),lw=1.4)
        _ink_shape(c,fill,fill,(2,-20),(16,-20),(19,18),(2,20),(2,-20),lw=.5)

def pen_hand(c,x,y,u,who='MOM',wag=0.):
    """Writing hand. x,y: tip of the pen on the paper."""
    fill,shade,light,edge,_=_tones('BEN',None)
    with local(c,x,y,u,.06*wag):
        line(c,[(0,0),(4,-7)],'2a2130',2.4)
        line(c,[(4,-7),(37,-70)],'2a2130',8.5);line(c,[(5,-9),(36,-69)],'d6453f',5.5)
        _ink_shape(c,fill,edge,(22,-34),(40,-44,66,-34,66,-12),(64,6,40,8,28,2),(18,-6,14,-22,22,-34),lw=1.6)
        _ink_shape(c,fill,edge,(40,-40),(26,-42,14,-34,7,-22),(2,-15,8,-9,14,-14),(20,-22,28,-26,38,-26),(40,-40),lw=1.5)
        _ink_shape(c,fill,edge,(34,-8),(26,-6,18,-8,12,-13),(6,-16,10,-24,17,-21),(24,-18,32,-19,38,-20),(34,-8),lw=1.5)

def flat(c,x,y,w,number=413,rot=0.,handwriting=None,stamped=False,squash=.27):
    """A ticket lying on a table top (centre x,y; w px wide), seen from sitting height."""
    c.save();c.translate(x,y);c.scale(1,squash);c.rotate(rot)
    with local(c,9,15,1):box(c,-w*.5,-w*.485,w,w*.97,'7a4a2a',4,0,.28)
    ticket(c,0,0,w/970,number,handwriting,stamped)
    c.restore()

def big_slip(c,x,y,number,who='Q1',size=900,handwriting=None,rot=0.,u=4.4,thumb=True):
    """Close-up: a real hand and sleeve hold the ticket by its lower right corner. x,y: centre of the ticket."""
    with local(c,x,y,1,rot):
        hx,hy=size*.5+4*u,size*.485-46*u
        s=K.spec(who)
        with local(c,hx,hy,u,-.16):
            _ink_shape(c,s['top'],'33222b',(-21,34),(-30,120),(-34,190,44,190,44,120),(30,34),(16,28,-8,28,-21,34),lw=1.7)
            _ink_shape(c,s['top'],'33222b',(-23,18),(-24,38),(-10,43,18,43,33,38),(32,18),(18,13,-8,13,-23,18),lw=1.7)
        held(c,dict(hands=dict(l=(hx,hy)),h=u*23/.037),'l',lambda c:ticket(c,-hx,-hy,size/970,number,handwriting),who,d=-1)

def held(c,r,lab,paint,who='BEN',d=-1):
    """palm, then paint(c) with the origin at the hand, then the thumb over it. For phones and other flat things."""
    x,y=r['hands'][lab]
    u=.037*r['h']/23
    fill,shade,light,edge,_=_tones(who if who in ('BEN','OMAR') else K.spec(who)['skin'],None)
    with local(c,x,y,u):
        c.scale(-d,1)
        _ink_shape(c,fill,edge,(-20,18),(-33,3,-35,-24,-20,-36),(0,-46,25,-31,25,-6),(25,12,15,23,0,24),(-9,24,-15,23,-20,18),lw=1.7)
    with local(c,x,y):paint(c)
    with local(c,x,y,u):
        c.scale(-d,1)
        _ink_shape(c,fill,edge,(12,-2),(1,-20,-20,-33,-38,-36),(-52,-37,-54,-23,-43,-20),(-29,-15,-19,-5,-11,8),(-4,17,10,9,12,-2),lw=1.7)
        with local(c,-43,-29,.8,-1.35):_nail(c,0,0,1,_tones('OMAR' if who=='OMAR' else 'BEN',None))

def real_hand(c,r,lab,who='BEN',angle=0.,k=1.):
    """relaxed hand with fingers over the ball hand, for close-ups. Fingers hang down at angle 0."""
    x,y=r['hands'][lab]
    u=.037*r['h']/23*k
    side=1 if lab=='r' else -1
    fill,shade,light,edge,_=_tones(who if who in ('BEN','OMAR') else K.spec(who)['skin'],None)
    with local(c,x,y,u,angle):
        c.scale(side,1)
        _ink_shape(c,fill,edge,(-14,6),(-26,14,-30,30,-25,40),(-21,46,-14,40,-13,32),(-11,24,-8,20,-4,18),(-14,6),lw=1.5)
        for i in (3,2,1,0):
            with local(c,-9+9.4*i,24,1,-.05*(i-1)):
                h=(24,28,26,19)[i]
                _ink_shape(c,fill,edge,(-5.6,-4),(-5.6,h),(-5,h+7,5,h+7,5.6,h),(5.6,-4),lw=1.5)
                line(c,[(-3,h*.45),(3,h*.45)],shade,1.1)
        _ink_shape(c,fill,fill,(-17,-8),(-17,24),(-10,31,22,30,24,22),(24,-8),(12,-17,-10,-17,-17,-8),lw=.6)
        line(c,[(-17,-6),(-16.5,8)],edge,1.5);line(c,[(24,-6),(24.4,22)],edge,1.5)

def fingers(c,x,y,k=1,d=1,opened=5,ice=False,cuff=True):
    with local(c,x,y,k):
        c.scale(d,1)
        fill,edge='eec09a','9e6147'
        if cuff:_cuff(c,0,80,111,'fff1ce')
        _ink_shape(c,fill,edge,(-43,86),(-50,39,-65,-33,-44,-48),(44,-46),
                   (66,-31,52,36,40,86),lw=1.5)
        for i in range(4):
            u=ramp(opened,3-i,4-i)
            with local(c,-39+26*i,-32,1,(i-1.5)*.13*u):
                h=(66,94,103,85)[i]*u+18
                _ink_shape(c,fill,edge,(-13,0),(-13,-h),(-12,-h-16,13,-h-16,13,-h),(13,1),lw=1.5)
                line(c,[(-8,-h*.48),(0,-h*.48+2),(7,-h*.48)],'cb8966',1.5)
                if u<.88:
                    box(c,-12,-h,24,42*(1-u)+7,'f2c49f',10,1)
                    _nail(c,0,-h+30*(1-u),.88,_tones('BEN',None))
        u=ramp(opened,4,5)
        with local(c,39,32,1,-1.12+u*1.97):
            _ink_shape(c,fill,edge,(-21,-5),(-18,-32,-12,-35,-12,-63),
                       (-12,-81,13,-84,14,-61),(20,-23,21,3,3,25),lw=1.5)
        line(c,[(-35,4),(-2,11),(23,29)],'c78564',2)
        if ice:
            box(c,-55,-46,107,90,'b4e8ef',14,2)
            for a,b in [(-31,-21),(15,-22),(-7,14),(31,18)]:
                box(c,a-15,b-15,30,30,'e3fbfa',7,1)
            line(c,[(-50,-1),(51,-1)],PAPER,11)

def _tip(i,opened):
    """tip of Mom's finger i (3 index .. 0 little, 4 thumb) in fingers() units at this moment"""
    if i==4:
        u=ramp(opened,4,5);q=-1.12+u*1.97
        return 39+70*math.sin(q),32-70*math.cos(q)
    u=ramp(opened,3-i,4-i);q=(i-1.5)*.13*u
    h=(66,94,103,85)[i]*u+18
    return -39+26*i+(h+8)*math.sin(q),-32-(h+8)*math.cos(q)

def ten(c,x=1200,y=675,k=3,progress=0,ice=False,t=0):
    """Her ten stiff fingers. Ben's finger lies under the one that opens and lifts it; his other hand steadies her wrist."""
    with local(c,x,y,k):
        if not ice:
            P.masonry(c,-480,-385,960,320,80)
            box(c,-480,-85,960,45,'ae7751',8,2)
        for j,d in enumerate((1,-1)):
            n=min(5,max(0,progress*10-j*5))
            a=-d*113+(3*math.sin(39*t+j) if ice else 0)
            b=(4*math.sin(47*t+j) if ice else 44*ramp(n,0,5))
            fingers(c,a,b,1,d,5 if ice else n,ice)
            if ice:continue
            if progress<=0:continue                           # at first nobody touches them: they just will not open
            live=(0<=progress*10-j*5<=5.2) if j else progress*10<5.2
            if live:
                step=min(4,int(n));part=n-step
                nxt=min(4,step+1)
                order=(3,2,1,0,4)
                ax,ay=_tip(order[step],n)
                if part>.74 and step<4:                      # slide to the next finger
                    v=ramp(part,.74,1);qx,qy=_tip(order[nxt],n)
                    ax+=(qx-ax)*v;ay+=(qy-ay)*v+10*math.sin(math.pi*v)
                one_finger(c,a+d*ax-d*2,b+ay+7,.80,'BEN','3985e4',angle=.98*d,facing=-d)
            else:
                X,Y=a-d*30,b+72                              # a whole hand round her wrist, and its sleeve
                line(c,[(X-d*26,Y+17),(X-d*230,Y+205)],'2a4f8f',57)
                line(c,[(X-d*26,Y+17),(X-d*230,Y+205)],'3985e4',52)
                line(c,[(X-d*41,Y+1),(X-d*10,Y+35)],'2f6fc6',15)
                wrap(c,dict(hands=dict(r=(X,Y)),h=590),'r','BEN',d=d)
def ice_hands(c,x,y,k=1,t=0):ten(c,x,y,k,ice=True,t=t)

machine,stamp,pot,jar=P.machine,P.stamp,P.pot,P.jar
cafe_window,bus_inside,beach_blur,shoes_flat=P.cafe_window,P.bus_inside,P.beach_blur,P.shoes_flat
blurred_beach=beach_close=beach_blur
TICKETS=P.TICKETS
def ticket(c,x,y,k=1,number=413,handwriting=None,stamped=False):
    if not 1<=number<=413 or number==413 and stamped:raise ValueError(number)
    P.ticket(c,x,y,k,number,handwriting,stamped)
def sign(c,x,y,k=1,number=1):
    if number is not None and not 1<=number<=412:raise ValueError(number)
    with local(c,x,y,k):
        box(c,-170,-100,340,200,P.red,15,4)
        text(c,0,-61,'NOW SERVING',36,P.cream)
        box(c,-141,-25,282,109,P.ink)
        if number:text(c,0,27,str(number),98,'ff8059')
def phones(c,share=1,close=False):
    c.save()
    c.set_source_surface(P.onlookers(close,round(1-share,3)),0,620 if close else 895)
    c.paint()
    c.restore()
def note(c,x,y,k=1):
    with local(c,x,y,k,-.04):
        box(c,-465,-210,930,420,'fff1bc',6,3)
        for i,s in enumerate(('Gone to say sorry','to the tower.')):
            text(c,0,-78+146*i,s,107,'304879','Z003',False,w=834)
def spoons(c,x,y,k=1):
    with local(c,x,y,k):
        for i in range(3):
            with local(c,(i-1)*98,0,1,(i-1)*.22):
                for col,w in ((INK,20),('acbeca',16)):
                    line(c,[(0,0),(0,172)],col,w)
                oval(c,0,0,29,46,'c7d5db',INK,3)
                oval(c,-4,1,20,35,'829bab')
                oval(c,-10,-10,6,18,'effbff')
def jar_shot(line,lid=0):
    def action(s):
        with Frame(s) as f:
            def paint(c):
                box(c,-80,1000,2560,370,"d49c64",10,3)
                box(c,-80,1000,2560,173,"f0bc7c",10,3)
                if line.startswith('c04'):
                    for j in range(4):flat(c,1185+j*22,1092-j*7,600,9+j,(.05,-.11,.16,-.03)[j],squash=.27)
                dy=-98*(1-ramp(s.u,0,.42))
                if line.startswith('c08'):dy=0
                jar(c,1200,1066+dy,4.2,lid)
                with local(c,1365+180*ramp(s.u,.68,1.55)*(line.startswith('c08')),906+dy,4):
                    _ink_shape(c,'eec09a','92543e',(0,-19),(12,-24,33,-14,58,-15),
                               (58,13),(31,12,16,24,0,18),lw=.75)
                    for i in range(4):
                        a=-17+(i-1)**2*2
                        b=-16+9*i
                        linepts=[(a,b),(7,b+2),(17-i,b+1)]
                        K._line(c,linepts,'92543e',10)
                        K._line(c,linepts,'eec09a',9)
                        with local(c,a+3,b,.38,-1.45):_nail(c,0,0,1,_tones('BEN',None))
                    _cuff_side(c,51,0,'MOM')
            f.put(2100,paint)
    return action

def check_hands():
    def draw(c,i):
        c.scale(.49,.49)
        if i<2:nose(c,384,337,220+i*157,i)
        elif i<4:ten(c,490,334,1.93,i-2)
        elif i==4:ice_hands(c,490,346,2,.4)
        elif i==5:jar_grip(c,358,602,3.4,.15)
        elif i==6:stamp_hand(c,489,545,4)
        elif i==7:ticket(c,490,327,.68)
        elif i==8:note(c,490,345)
        elif i==9:sign(c,490,330,2.4,412)
        elif i==10:machine(c,305,555,2);spoons(c,745,249)
        else:pot(c,455,487,1.7,.7)
    sheet('hands',12,3,480,320,draw)

def ice_wrap(c,r):
    """A bag of ice lying over both of Mom's hands. Her fingers show under it."""
    (a,b),(x,y)=r['hands']['l'],r['hands']['r']
    cx,cy,u=(a+x)/2,(b+y)/2,r['h']/418
    fill,shade,light,edge,_=_tones('BEN',None)
    for hx,d in ((a,1),(x,-1)):
        for i in range(4):
            with local(c,hx+d*(-9+7*i)*u,cy+5*u,u,.10*d*(1.5-i)):
                box(c,-4,0,8,17+(3 if i in (1,2) else 0),fill,4,1.4)
    with local(c,cx,cy-9*u,u):
        _ink_shape(c,'cfeef4','7fb4c4',(-46,12),(-52,-4,-44,-22,-28,-23),(-10,-30,14,-29,30,-22),(47,-20,52,-2,45,12),(30,20,-30,20,-46,12),lw=1.8)
        for i in range(8):
            with local(c,-35+i*10,-5+7*math.sin(i*2.7),1,.5*math.sin(i*3)):
                box(c,-7,-7,14,14,'f1fcff',3,1);line(c,[(-4,-3),(1,-4)],'ffffff',2)

import sets
import json
TEARS=set()
JAR_CAM=(1200,675,.8)
class StateWarning(UserWarning):pass
def sm_state(shot,**actual):
    lid=shot if isinstance(shot,str) else shot.line['id']
    row=cast.state(lid)
    if not isinstance(shot,str):
        actual={**getattr(shot,'continuity',{}),**actual}
    actual.update(actual.pop('clothes',{}))
    for key,value in actual.items():
        field={'number':'sign','state':'tower','colour':'car'}.get(key,key)
        if field not in row or field=='sign' and value is None:continue
        allowed=row[field]
        if value not in (allowed if isinstance(allowed,tuple) else (allowed,)):
            warnings.warn(f'{lid} {field}={value!r}, expected {allowed}',StateWarning,stacklevel=2)
    return row

TABLE={('sm_kitchen',n):(948,1220) for n in ('left','middle','right')}
TABLE.update({('sm_street',n):(934,1160) for n in ('boss','lunch')})
def q0(p,H,place,y):
    '''reach y that puts a hand at screen height y for this sitter'''
    return p.get('_table_y') or (y-(place['seat'][1]+SIT_DROP*H))/H
SIT_DROP=.172
class Frame:
    def __init__(self,s,*,set_live=True,**options):
        self.s,self.t,self.id=s,s.u,s.shot.line['id']
        self.data=sm_state(s.shot,**options)
        self.options={k:v for k,v in options.items() if k not in self.data and k!='clothes'}
        self.set_live=set_live
        if s.stage.startswith('sm_square'):
            state=self.data['tower']
            self.options.setdefault('state',state[0] if isinstance(state,tuple) else state)
            if self.id.startswith('c07') or self.id=='c01_n5':
                self.options.setdefault('time',(9,45 if self.id in ('c07_n15','c07_n16') else 5))
    def __enter__(self):return self
    def __exit__(self,exc,*args):
        if not exc and self.set_live:P.live(self.s,**self.options)
    def _args(self,who,kw):
        feeling=kw.pop('feeling',None)
        amount=kw.pop('amount',self.t-kw.pop('feeling_start',0))
        if 'emo' in kw:
            emo=kw.pop('emo')
            if emo in FACES:feeling=emo
            else:kw.setdefault('over',{})['emo']=emo
        if who in cast.LEADS and ('outfit' in kw or 'wear' in kw):
            spec=K.spec(who,kw.get('outfit'),**kw.get('wear',{}))
            if any(spec.get(f)!=K.spec(who).get(f) for f in ('top','costume','pants')):
                warnings.warn(f'{self.id} {who} wardrobe override',StateWarning)
        if who=='MOMICE':
            kw.setdefault('after',ice_wrap)
            kw.setdefault('over',dict(reach={a:(d*.055,-.42+.006*math.sin(self.t*42+d)) for a,d in zip('lr',(-1,1))},arms_front=True))
        build=acting(who,feeling,amount,kw.pop('over',None))
        def pose(p):
            q=build(p)
            if self.s.shot.dialogue and self.s.shot.line['who']==who:
                q['mouth']=self.voice(who)
            return q
        return dict(kw,over=pose)
    def lift(self,thing,**options):
        options.setdefault('t',self.t)
        def paint(c):self.s.rigs['MOM']=hold(c,thing,**options)
        self.put(options.get('g',1170),paint)
    def on(self,who,move="idle",at="center",d=1,**kw):
        self.s.on(who,move,at,d,**self._args(who,kw))
    def seat(self,who,seat,move="sofa",d=None,**kw):
        probe=kw.get('over') or {}
        args=self._args(who,kw)
        top=TABLE.get((self.s.stage.split(':')[0].split('+')[0],seat)) if move=='table' else None
        if top is None:return self.s.seat(who,move,seat,d=d,**args)
        s,edge,layer=self.s,*top
        place=A.on_seat(SL,s.stage,seat,who,d)
        base,after=args.get('over'),args.pop('after',None)
        if who=='LBEN':                                      # a small child sits on a cushion, so that his arms reach the table
            place=dict(place,seat=(place['seat'][0],place['seat'][1]-58,*place['seat'][2:]))
        H=K.height(who,place['scale'])
        def pose(p):
            """a hand nobody placed lies on the table, never behind the hip"""
            q=base(p) if base else p
            sx=place['seat'][0]
            reach=dict(q.get('reach') or {})
            asked=kw_reach
            for lab,k in (('l',-1),('r',1)):
                if lab not in asked:reach[lab]=(k*.155,q0(q,H,place,edge-15))
            return dict(q,reach=reach,arms_front=True)
        try:kw_reach=set((probe(dict()) if callable(probe) else probe).get('reach') or {})
        except Exception:kw_reach={'l','r'}
        over=dict(args,over=pose)
        rig={}
        def mark(c,r):
            rig.update(r)
            if after:after(c,r)
        if who=='LBEN':
            y0=A.seat_y(who,A.on_seat(SL,s.stage,seat,who,d))
            def cushion(c):
                x,y=place['seat'][:2]
                box(c,x-62,y-6,124,34,'e07a4f',14,3);box(c,x-58,y+26,116,32,'5a8fc0',14,3)
            self.put(y0-.5,cushion)
            s.q.at(y0,s._keep(who,lambda:M.draw(s.c,move,who,t=s.u,over=s._face(who,pose),**place),None,mark,place['scale']*K.PPM))
        else:s.seat(who,move,seat,d=d,after=mark,**over)
        def arms(c):
            """forearms again, in front of the table top"""
            if not rig:return
            u=.075*H
            c.save();c.new_path()
            any_=False
            for sh,el,ha,_f in rig['arms']:
                if ha[1]<edge+14 and max(el[1],ha[1])>edge-44:
                    any_=True
                    c.save();a=math.atan2(ha[1]-el[1],ha[0]-el[0]);L=math.dist(el,ha)
                    c.translate(*el);c.rotate(a);c.rectangle(0,-u,L+1.5*u,2*u);c.new_sub_path();c.arc(0,0,u,0,TAU);c.restore()
                    c.save();a=math.atan2(sh[1]-el[1],sh[0]-el[0]);c.translate(*el);c.rotate(a);c.rectangle(0,-.86*u,.75*math.dist(el,sh),1.72*u);c.restore()
            if any_:
                c.set_fill_rule(cairo.FILL_RULE_WINDING);c.clip()
                mq=K._mq();rec=getattr(mq,'_rec',None) if mq else None
                if mq:mq._rec=None
                garment=K._garment
                def bare(c,*a,**kw):                         # only the arms: wipe the legs, skip the body
                    c.save();c.set_operator(cairo.OPERATOR_CLEAR);c.paint();c.restore()
                K._garment=bare
                c.push_group()
                try:M.draw(c,move,who,t=s.u,over=s._face(who,pose),**place)
                finally:
                    K._garment=garment
                    if mq:mq._rec=rec
                    c.pop_group_to_source();c.paint()
            c.restore()
        self.put(layer+.5,arms)
    def walk(self,who,start,end,t0=.2,**kw):
        return self.s.walk(who,start,end,t0,**self._args(who,kw))
    def put(self,y,fn,layer=0):self.s.put(y,fn,layer)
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


def cut(key,action,view='medium',size='medium',dlg=False,*,tear=False):
    from filmkit.chapters import beat
    if tear:TEARS.add(action)
    return beat(sets.stage(key),view,action,size,dlg)
ROOT=_P(__file__).resolve().parent
@lru_cache(1)
def timeline():
    return {r["id"]:r for r in json.loads((ROOT/"out/global.json").read_text())["lines"]}

def dialogue(s,left,right,**options):
    with Frame(s,**options) as f:f.dialogue(left,right)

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



def TEAR(c,u,previous=None):
    if not 0<=u<.35:return
    v=u/.35
    if v<.26 and previous is not None:
        c.set_source_surface(previous,0,0);c.paint()
    with local(c,960,540,.18+2.6*ramp(v,0,.26),-.14):
        c.translate(0,150)
        for side in (-1,1):
            c.save()
            c.move_to(-485,-170)
            for i in range(51):
                x=-485+i*19.4
                a=ramp(v,.23+.27*i/50,.66+.34*i/50)
                c.line_to(x,-170+side*a*980+(i%2)*5)
            c.line_to(485,side*1800);c.line_to(-485,side*1800)
            c.close_path();c.clip()
            c.translate(0,side*900*ramp(v,.48,1))
            ticket(c,0,0,1,1)
            if side>0:grip(c,300,68,2.3,'BEN')
            c.restore()

def thumbnail(s):
    """Live window shot. Foreground Ben, car, Mom, shopping and falling jar."""
    with Frame(s,neighbor=False) as f:
        f.lift('car',x=1335+170*min(s.u,1.12),g=1210,h=570,t=min(s.u,1.12)*.387,walk=True)
        def ben(c):
            p=M.pose('idle',s.u,1,'BEN')
            p.update(reach={'r':(.29,-.72)},arms_front=True,face_yaw=.68)
            p.update(acting('BEN','jaw_drop')(p))
            r=K.draw(c,'BEN',391,2260,p,s.u,scale=4.45)
            s.rigs['BEN']=r
            a,b=r['hands']['r']
            with local(c,a,b,1.13,.63):
                fingers(c,0,-65,1,1,5,cuff=False)
            with local(c,a+130,b+240+700*ramp(s.u,.48,1.26),1,.09):
                jar(c,0,0,1.38)
        f.put(2260,ben)
def check_examples(qa=False):
    from filmkit import film,core
    from types import SimpleNamespace
    film.load(ROOT)
    from filmkit import chapters
    ns={}
    exec((ROOT/"KIT.md").read_text().split("```python\n")[1].split("```")[0],ns)
    module=SimpleNamespace(**ns)
    chapters.CH.insert(0,module)
    if qa:
        import motionqa as mq, motionqa_cfg as cfg
        mq.install(cfg)
        problems=0
    im=Image.new("RGB",(1472,414*5))
    try:
        assert len(module.CUTS)==10
        for i,(lid,[beat]) in enumerate(module.CUTS):
            key,cam,size,name,dlg=beat
            row=timeline()[lid]
            start=round(row["t0"]*30)
            shot=core.Shot(lid+"_01",row,start,start+90,key,cam,size,name,1,dlg)
            if qa:
                records=[]
                for n in range(shot.start,shot.stop):
                    mq.begin(n,shot)
                    core.render_frame(n,shot,qa_preview=True)
                    records.append(mq.end())
                hits=mq.analyse(records,[shot],cfg,stride=1)
                problems+=len(hits)
                print(name,len(hits),[(h["check"],h["who"],h["detail"]) for h in hits[:4]],flush=True)
                core.background.cache_clear()
                continue
            frame=core.render_frame(start+module.SAMPLES[i],shot)
            im.paste(frame.resize((736,414)),(i%2*736,i//2*414))
            core.background.cache_clear()
    finally:chapters.CH.remove(module)
    if qa:assert problems==0,problems
    if not qa:im.save(ROOT/"assets/kit_examples.jpg",quality=93)

def check_motion():check_examples(True)

def check_places():
    from filmkit import film
    film.load(ROOT)
    from filmkit.lib import Scene,_surface
    from types import SimpleNamespace
    tests=[('sm_beach:day',dict(mode='gone')),('sm_beach:day+behind',dict(progress=.7)),
           ('sm_square:day+under',dict(lean=.65)),('sm_square:day+face',dict(lean=.6)),
           ('sm_street:day',dict(number=31,length=2)),('sm_kitchen:dusk',{}),
           ('sm_street:day',dict(length=1,soup=True)),('sm_square:day+back',{})]
    def paint(c,i):
        key,opts=tests[i]
        c.scale(.3,.3)
        img=sets.bake(key)
        c.set_source_surface(_surface(img.convert('RGBA'))[0]);c.paint()
        s=Scene(c,SimpleNamespace(stage=key,duration=3),.6,.6,{})
        P.live(s,**opts)
        s.flush()
    sheet('live',len(tests),2,720,405,paint)

def check_details():
    def tear(c,i):
        c.scale(.25,.25)
        TEAR(c,i*.067)
    sheet('tear',6,3,480,270,tear)
    def draw(c,i):
        c.scale(.2,.2)
        if i<6:ten(c,progress=(i*2)/10)
        elif i<9:phones(c,(i-6)*.5,True)
        elif i==9:
            p=M.pose('idle',0,1,'MOMICE')
            p.update(reach={'l':(-.12,-.4),'r':(.12,-.4)},arms_front=True)
            r=K.draw(c,'MOMICE',1200,1320,p,scale=3)
            ice_wrap(c,r)
        elif i==10:jar_grip(c,940,1280,6,1,'BEN')
        else:stamp_hand(c,1200,1100,9,0.8)
    sheet('details',12,3,480,270,draw)

if __name__=='__main__':
    import sys
    for task in sys.argv[1:]:
        {'sets':sets.check,'examples':check_examples,'qa':check_motion,'faces':check_faces,
         'details':check_details,'hands':check_hands,'lifts':check_lifts,'live':check_places}[task]()
