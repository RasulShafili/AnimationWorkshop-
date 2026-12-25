"""Midnight actor, camera and prop helpers. See KIT.md."""
import math
import warnings
import cairo

import sys as _sys
from pathlib import Path as _P
_sys.path[:0] = [q_ for q_ in (str(_P(__file__).resolve().parent), str(_P(__file__).resolve().parents[1] / "pipeline")) if q_ not in _sys.path]
from filmkit.lib import A, FX, K, M, OB, SL, X, XF            # noqa: F401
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
import mn_places as P

FACES={
 "laughing":dict(emo="laughcry",mouth=.94),
 "stranger":dict(emo="neutral",blink=.39,mouth=0),
 "heartbroken":dict(emo="cry",mouth=.68),
 "waiting":dict(emo="smile",look=(0,-.52),mouth=.15),
 "ashamed":dict(emo="shame",look=(0,.85),blink=.29),
 "forced":dict(emo="smile",blink=.24,mouth=.49),
 "relief":dict(emo="happy",mouth=.83),
 "milk":dict(emo="shock",mouth=.24)}
def expression(name,t=0):
    q=FACES[name].copy()
    if name=="forced":
        k=ramp(t,.35,.94)
        q.update(emo="sad" if k>.54 else "smile",mouth=.49*(1-k),look=(0,k),blink=.15+.85*bell(t,.44,.83))
    return q

def acting(who,data,t,over=None,feeling=None,eyes=None):
    def apply(p):
        q=expression(feeling,t) if feeling else {}
        q.update((over(p) if callable(over) else over) or {})
        pose={**p,**q}
        if feeling in ("laughing","relief"):
            direction=math.copysign(1,K._theta(pose))
            q["face_roll"]=pose.get("face_roll",0)-direction*(.118+.022*math.sin(15*t))
        previous=pose.get("head_overlay")
        def paint(c):
            if previous:previous(c)
            if who=="BEN" and "hair" in data:hair_day(c,data["hair"])
            if who=="OMAR" and data["coin"] and K._theta(pose)<.12:
                ex=.97*math.cos(K._theta(pose))
                oval(c,ex+.05,-.087,.126,.127,"e59927","623324",.026)
                oval(c,ex+.05,-.09,.089,.092,"ffda68")
                line(c,[(ex+.03,-.052),(ex+.078,-.13)],"fff8cc",.029)
            if feeling in ("relief","waiting","laughing"):
                for side,x,y,rx,ry,_ in I.eye_geom(pose)[1]:
                    x+=side*rx*.72
                    length=.09
                    line(c,[(x,y+.135),(x+.015*side,y+.135+length)],"bdecff",.063,.85)
                    oval(c,x,y+.148,.046,.027,"ffffff")
            if feeling=="milk":
                _milk_face(c,pose,who)
                x=.85*math.sin(K._theta(pose)*1.11/.93)
                for d in (-1,1):
                    pts=[(x+d*(.04+i*.071),.47-.056*i+.011*i*i) for i in range(10)]
                    line(c,pts,"a8c6cf",.081)
                    line(c,pts,"fffffa",.059)
                    for j in range(4):
                        u=(t*2+j*.26)%1
                        oval(c,x+d*(.72+.46*u),.79+u*u,.036,.056,"fffffa")
            if feeling in ("laughing","relief","heartbroken","forced","stranger"):
                _expression_mouth(c,pose,who,feeling,t)
            if data.get("whisper") and feeling!="laughing":
                _expression_mouth(c,pose,who,"whisper",t)
            if eyes:eyes(c,pose)
        q["head_overlay"]=paint
        return q
    return apply

def watch(c,x,y,k,time,rot=0):
    with local(c,x,y,k,rot):
        box(c,-18,-9,36,18,"cd233b",4,1.6)
        box(c,-14,-10,28,20,"fa3946",4,1.5)
        box(c,-12,-7,24,14,"341a31",3,0)
        if time and all(ch in "0123456789:" for ch in time):
            width=sum(.27 if ch==":" else .74 for ch in time)
            with local(c,0,0,min(7,22/width)/100):
                c.rectangle(-width*50,-60,width*100,120);c.clip()
                c.push_group()
                P.digits(c,0,0,100,time)
                mask=c.pop_group()
                K._rgb(c,"fff5d3");c.mask(mask)
        else:
            text(c,0,0,time,7,"fff5d3",w=22)

def detail(c,r,who,data):
    h=r["h"]
    if who not in ("OMAR","BEN"):return
    ben=who=="BEN"
    if who=="OMAR" and "hair" in data:
        day_trim(c,r,data[who])
        if data.get("day")==20:
            for px,py in r["hands"].values():oval(c,px,py,h*.053,h*.064,"983647",INK,2)
    sh,el,wr,_=r["arms"][1]  # rig r is anatomical left, including through yaw
    x,y=(a*.29+b*.71 for a,b in zip(el,wr))
    angle=math.atan2(el[0]-wr[0],wr[1]-el[1])
    cx,cy=r["collar"][:2]
    if data[who]=="towel":
        with local(c,cx,cy,h/400):
            box(c,-43,51,86,101,"fff8e6",14,2)
            line(c,[(-41,72),(41,72)],"418ac9",5)
            oval(c,25,61,14,11,"fffcf1","bba790",2)
            poly(c,[(22,67),(39,111),(14,116)],"fff4d9",2)
    if data[who] in ("pine","suit"):
        with local(c,cx,cy,h/400):
            if data[who]=="suit":
                for a in r["arms"]:
                    sx,sy=a[0]
                    oval(c,(sx-cx)*400/h,(sy-cy)*400/h,24,17,"393743","292431",2)
            poly(c,[(-23,5),(23,5),(1,64)],"409951",2)
            line(c,[(-6,13),(-7,34)],"fff3d4",2)
            line(c,[(6,13),(8,29)],"fff3d4",2)
    if ben and not data.get("_clasp_watch"):watch(c,x,y,h/470,data["time"],angle)
    elif not ben and data["jam"]:
        with local(c,x,y,h/400,angle):
            box(c,-17,-8,34,16,"419b58",4,1.4)
            for a,b,radius in ((6,-3,5),(2,1,4),(-6,-4,2)):
                oval(c,a,b,radius,radius,"ae163f")
            oval(c,6,-5,2,1,"ff92a1")

def dog(c,x,y,k=1,d=1):
    with local(c,x,y,k):
        c.scale(d,1)
        line(c,[(-32,-30),(-50,-38),(-53,-54),(-44,-59)],INK,14)
        line(c,[(-32,-30),(-50,-38),(-53,-54),(-44,-59)],"df873f",10)
        for a in (-26,-13,12,25):box(c,a-6,-26,13,26,"fff3d6",5,2)
        oval(c,-4,-31,37,21,"e19548",INK,3)
        box(c,1,-53,36,13,"bc2940",6,2)
        oval(c,44,-70,13,25,"603738",INK,3)
        oval(c,17,-67,33,26,"f0a44e",INK,3)
        with local(c,-10,-68,1,.34):
            oval(c,0,0,14,26,"633739",INK,3)
            line(c,[(-6,-9),(-7,7)],"97533b",4)
        oval(c,28,-57,21,13,"fff6db")
        for a in (-1,1):
            oval(c,22+a*13,-68,4,5,INK)
            line(c,[(22+a*6,-73),(22+a*21,-79)],INK,4)
        oval(c,31,-61,8,5,INK)
        line(c,[(19,-51),(25,-54),(33,-51)],INK,2)

def sheet(name,n,cols,w,h,draw):
    im=Image.new("RGB",(cols*w,((n+cols-1)//cols)*h))
    for i in range(n):
        sf=cairo.ImageSurface(cairo.FORMAT_RGB24,w,h)
        c=cairo.Context(sf)
        K._rgb(c,"efc58d");c.paint()
        draw(c,i)
        im.paste(Image.frombytes("RGB",(w,h),bytes(sf.get_data()),"raw","BGRX"),(i%cols*w,i//cols*h))
    im.save(_P(__file__).parent/"assets"/("kit_"+name+".jpg"),quality=92)

def check_faces():
    def draw(c,i):
        who=("BEN","OMAR")[i%2]
        d=1 if i%4<2 else -1
        t=.31
        data=cast.state("c07_n1")
        p=M.pose("idle",t,d,who)
        x,y,r=M.probe(who,0,0,p,t,1)["head"]
        c.translate(163,160);c.scale(93/r,93/r)
        M.draw(c,"idle",who,-x,-y,t,d,p=p,over=acting(who,data,t,feeling=list(FACES)[i//4]))
    sheet("faces",32,4,326,277,draw)
    looks=[("BEN","towel"),("BEN","blue"),("BEN","sleep"),("OMAR","green"),("OMAR","suit"),("OMAR","pine"),("OMAR","sleep"),("MOM","cream"),("ROSIE","pink")]+[(w,None) for w in cast.ELDERS+cast.BOYS+("CASHIER",)]
    def lineup(c,i):
        if i==len(looks):return dog(c,113,337,1.7)
        who,look=looks[i]
        data=cast.state("c08_n9" if look=="sleep" else "c01_n1")
        data[who]=look
        r=M.draw(c,"idle",who,111,395,.5,1,.87,over=acting(who,data,.5),**cast.clothes(who,"c01_n1",look=look))
        detail(c,r,who,data)
    sheet("cast",18,6,224,410,lineup)
def _mouth_space(c, male, th):
    f = th / .93
    c.translate(math.sin(f * 1.11) * .85, .47); c.rotate(-.12 * f); c.scale((1 - .32 * abs(f)) * (.88 if male else 1.), .90 if male else 1.)

def _curve(a, b, c_, d, n=14):
    return [K._bez(a, b, c_, d, i / n) for i in range(n + 1)]


def _expression_mouth(c,p,who,name,t):
    th=K._theta(p)
    if abs(th)>1.05:return
    sp=K.spec(who)
    c.save();_mouth_space(c,sp["male"],th)
    c.rectangle(-.305,-.138,.61,.39);c.restore();c.save();c.clip()
    K._skin_ball(c,K.C(sp["skin"]),sp["male"]);c.restore()
    c.save();_mouth_space(c,sp["male"],th)
    if name=="whisper":
        opening=.048+.078*min(1,p.get("mouth",0))
        oval(c,-.049,.005,.093,opening,"582037",INK,.026)
        oval(c,-.045,.005+.47*opening,.051,.27*opening,"e78687")
        line(c,[(-.108,opening+.056),(-.054,opening+.067),(-.016,opening+.055)],"894932",.017)
    elif name=="stranger":
        opening=max(0,min(1,p.get("mouth",0)))
        c.move_to(-.151,-.032);c.curve_to(-.076,.043,.085,.043,.151,-.032)
        if opening>.05:
            c.curve_to(.08,.044+.18*opening,-.08,.044+.18*opening,-.151,-.032)
            K._rgb(c,"793346");c.fill_preserve()
        K._rgb(c,INK);c.set_line_width(.029);c.set_line_cap(cairo.LINE_CAP_ROUND);c.stroke()
    elif name=="heartbroken":
        tremor=.024*math.sin(44*t)
        c.move_to(-.226,.10)
        c.curve_to(-.224,-.216,.19,-.222,.228,.081)
        c.curve_to(.257,.253,.105,.084+tremor,0,.105+tremor)
        c.curve_to(-.109,.094+tremor,-.235,.244,-.226,.10)
        c.close_path()
        K._rgb(c,"521a2d");c.fill_preserve();K._rgb(c,INK);c.set_line_width(.027);c.stroke_preserve()
        c.save();c.clip();oval(c,0,.127+tremor,.19,.095,"ef788a");c.restore()
        line(c,_curve((-.09,.19+tremor),(-.05,.164+tremor),(.04,.163+tremor),(.09,.195+tremor)),"a04f4b",.021)
    elif name=="forced" and "lie_time" in p:
        beat=p["lie_time"]
        twitch=.023*math.sin(32*beat)*(.35+.65*math.sin(6*beat)**2)
        line(c,_curve((-.15,-.022),(-.085,.048),(.085,.045),(.15,-.016+twitch)),INK,.034)
    elif name=="forced":
        k=ramp(t,.35,.94)
        line(c,_curve((-.2,-.07+.18*k),(-.09,.118-.15*k),(.09,.118-.15*k),(.2,-.035+.15*k)),INK,.036)
    else:
        # Pull towards the cheek on turns to leave room for the far corner.
        c.translate(-.21*th-.32*math.copysign(max(0,abs(th)-.5),th),0)
        w=(.461 if name=="laughing" else .44)+.009*math.sin(15*t)
        h=.39+.023*math.sin(15*t)
        c.move_to(-w,-.109)
        c.curve_to(-.21,-.152,.21,-.152,w,-.109)
        c.curve_to(w*.96,.21,w*.52,h,0,h)
        c.curve_to(-w*.52,h,-w*.96,.21,-w,-.109)
        c.close_path()
        K._rgb(c,"531528");c.fill_preserve();K._rgb(c,INK);c.set_line_width(.032);c.stroke_preserve();c.clip()
        line(c,_curve((-w,-.039),(-.21,-.082),(.21,-.082),(w,-.039)),"fffcf3",.113)
        oval(c,0,h-.008,.34,.21,"c93f60")
        oval(c,0,h+.038,.314,.18,"ff8691")
        c.restore()
        for side,x,y,rx,ry,_ in I.eye_geom(p)[1]:
            oval(c,x,y+.34,rx*.81,.062,"ff795e",a=.31)
        return
    c.restore()


def _milk_face(c,p,who):
    # Keep pupils inside the lenses. Round cheek arcs squeeze the lips together.
    skin=K.spec(who)["skin"]
    for side,x,y,rx,ry,_ in I.eye_geom(p)[1]:
        oval(c,x,y+.018,rx*.84,ry*.695,"fffef6")
        oval(c,x,y+.01,rx*.25,.073,"372432")
        oval(c,x+.013,y-.023,.018,.021,"ffffff")
    c.save();_mouth_space(c,K.spec(who)["male"],K._theta(p))
    for d in (-1,1):
        c.save();c.scale(d,1)
        c.move_to(.084,-.086)
        c.curve_to(.455,-.245,.50,.292,.102,.236)
        K._rgb(c,skin);c.fill_preserve();K._rgb(c,"803c36");c.set_line_width(.026);c.stroke()
        oval(c,.243,.019,.096,.058,"ff9070",a=.55)
        c.restore()
    c.restore()

import sets
import re
import json
ROOT=_P(__file__).resolve().parent
@lru_cache(1)
def timeline():
    return {r["id"]:r for r in json.loads((ROOT/"out/global.json").read_text())["lines"]}

def count_cues(real=False):
    """Seconds on the master. The last three beats follow the recorded Three."""
    zero=round((timeline()["c07_n7"]["words"][0][0]+3)*30)/30
    if real:return {n:zero-n for n in range(10,-1,-1)}
    ten,nine=(w[0] for w in timeline()["c07_n6"]["words"][:2])
    three,two,one=timeline()["c07_n7"]["words"]
    times={10:ten,3:three[0],2:two[0],1:one[0],0:round((one[1]+.6)*30)/30}
    times.update({n:nine+(9-n)*(three[0]-nine)/6 for n in range(9,3,-1)})
    return dict(sorted(times.items(),reverse=True))

def countdown(t,real=False):
    """Number remaining at absolute film second t. Shared by clock, crowd and sound."""
    return min((n for n,cue in count_cues(real).items() if t+1e-7>=cue),default=10)

def clock(lid,stage="",t=None,real=False,phase=None):
    """t is absolute film time. Return wrist, hall panel and remaining count."""
    raw=cast.state(lid,stage)["time"]
    count=None
    if "watch" in stage and phase is not None:
        if lid=="c01_n3" and phase>=.5:raw="23:59:59"
        if lid=="c08_n2" and phase<.5:raw="00:01"
    if t is not None and cast.ORDER["c07_n1"]<=cast.ORDER[lid]<cast.ORDER["c07_n5"]:
        # The hall clock shows seconds, so they must run.
        base="c07_n4" if cast.ORDER[lid]>=cast.ORDER["c07_n4"] else "c07_n1"
        raw=f"{raw[:5]}:{min(59,max(0,int(t-timeline()[base]['t0']+1e-6))):02}"
    if t is not None and lid=="c07_n5":
        raw=f"23:59:{50-max(0,min(9,math.ceil(count_cues(real)[10]-t-1e-6))):02}"
    if t is not None and cast.ORDER["c07_n6"]<=cast.ORDER[lid]<cast.ORDER["c07_o3"]:
        elapsed=math.floor(t-count_cues(real)[0]+1e-6)
        count=countdown(t,real)
        raw=f"23:59:{60-count:02}" if count else f"00:00:{max(0,elapsed):02}"
    if t is not None and cast.ORDER["c07_o3"]<=cast.ORDER[lid]<cast.ORDER["c08_n1"]:
        raw=f"00:01:{max(0,int(t-timeline()['c07_o3']['t0'])):02}"
    if lid=="c08_n7" and t is not None:
        raw+=f":{max(0,int(t-timeline()[lid]['t0'])):02}"
    return raw,f"{int(raw[:2])%12 or 12:02}"+raw[2:],count

class StateWarning(UserWarning):pass
def mn_state(shot,**actual):
    lid=shot.line["id"]
    stage=shot.stage
    day=actual.pop("day",None)
    if day is None and lid.startswith("c06"):
        m=re.search(r"\+(?:in|out)(\d+)",stage)
        if m:day=int(m[1])
    expected=cast.state(lid,stage,day)
    expected["time"],expected["panel"],_=clock(lid,stage,actual.pop("t",None),actual.pop("real",False),actual.pop("phase",None))
    data={k:getattr(shot,k) for k in ("time","watch","panel","clothes","poster","ben_crossed","jam","coin","weather") if hasattr(shot,k)}
    data.update(getattr(shot,"continuity",{}))
    data.update(actual)
    data.update(data.pop("clothes",{}))
    errors=[]
    for key,val in data.items():
        k={"watch":"time","poster":"ben_crossed","strike":"ben_crossed"}.get(key,key)
        if k in expected and val!=expected[k]:
            errors.append(f"{lid} {key}={val!r}, expected {expected[k]!r}")
    for msg in errors:warnings.warn(msg,StateWarning,stacklevel=2)
    return errors

class Frame:
    def __init__(self,s,*,set_live=True,memory=False,day=None,real=False,**options):
        self.s,self.t,self.id=s,s.u,s.shot.line["id"]
        m=re.search(r"\+(?:in|out)(\d+)",s.stage)
        self.day=day or (int(m[1]) if m and self.id.startswith("c06") else None)
        self.data=cast.state(self.id,s.stage,self.day)
        self.memory,self.set_live,self.options=memory,set_live,options
        self.real=real
        raw,panel,self.count=clock(self.id,s.stage,s.t,real,s.u/s.length)
        if not memory:mn_state(s.shot,t=s.t,day=self.day,real=real,phase=s.u/s.length,**options)
        self.data["time"]=options.pop("time",raw)
        if self.data["time"]!=raw:
            h=self.data["time"]
            panel=f"{int(h[:2])%12 or 12:02}"+h[2:]
        self.panel=options.pop("panel",panel)
        for k in ("coin","jam","weather","mic_on","ben_crossed"):
            if k in options:self.data[k]=options.pop(k)
        self.eyes=None
        self.eye_cut=False

    def __enter__(self):return self
    def __exit__(self,exc,*args):
        if exc or not self.set_live:return
        s,opt=self.s,self.options
        key,tod,v=SL.parse(s.stage)[:3]
        if self.day and key=="mn_porch":
            bounds=(890,336,620,754) if v.startswith("in") else (0,0,2400,930)
            self.put(350,lambda c:weather(c,*bounds,self.data["weather"],self.t))
        if key=="mn_hall":
            flags=SL.parse(s.stage)[3]
            if v!="audience" and flags.get("box",True):
                self.put(799,lambda c:magic_box(c,1970,759))
            if flags.get("pull"):
                amount=opt.pop("pull",ramp(self.t,.25,1.2))
                self.put(950,lambda c:pull_chair(c,amount))
            if v=="audience" and self.count is not None:
                opt.setdefault("reaction","gasp" if not self.count else ("clap" if self.count%2 else "watch"))
            opt.update(time=self.panel,ben_crossed=self.data["ben_crossed"],mic_on=self.data["mic_on"])
            if tod=="night" and self.panel.startswith("12:"):opt.setdefault("rain",True)
        if key=="mn_watch":
            opt.update(time=self.data["time"])
            date={"c08_n2":"JAN 1","c08_n4":"JAN 2","c08_n7":"JAN"}.get(self.id,"DEC 31")
            self.put(1201,lambda c:text(c,1200,931,date,52,"ffbc89"))
        if key=="mn_phone" and v in ("whisper","towel"):
            opt["over"]=acting("BEN",self.data,self.t,opt.get("over"))(dict(motion_yaw=0))
            self.put(2100,lambda c:detail(c,s.rigs["BEN"],"BEN",self.data))
        sets.live(s,**opt)
        if self.eye_cut:self.put(2500,lambda c:_eye_insert(c,s.rigs["BEN"]))

    def _args(self,who,kw):
        # The ear rises on the setup and falls away as the boys laugh.
        look=kw.pop("look_name",self.data.get(who))
        data=dict(self.data);data[who]=look
        if who=="OMAR" and self.s.shot.id in ("c07_n13_02","c07_o4_01"):
            data["whisper"]=self.id=="c07_o4" or self.t>=self.said("mouth")-.12
        dress=cast.clothes(who,self.id,self.s.stage,self.day,look)
        if self.eyes and who=="BEN":kw.setdefault("over",dict(face_yaw=0,blink=0,look=(0,0)))
        if not self.memory:
            mn_state(self.s.shot,day=self.day,clothes={who:look})
            if any(k in kw and kw[k]!=dress.get(k) for k in ("outfit","wear")):
                warnings.warn(f"{self.id} {who} overrides {look}",StateWarning)
        face_time=self.t-kw.pop("feeling_start",0.)
        feeling=kw.pop("feeling",None)
        over,after=kw.pop("over",None),kw.pop("after",None)
        if who=="BEN" and (after is _offer or self.id=="c07_b3" or
                           (self.id=="c06_n4" and self.day==2)):
            over=_right_reach(over)
            if self.day==2:after=_offer
        if "emo" in kw:
            emo=kw.pop("emo")
            if emo in FACES:feeling=emo
            else:
                base=over
                over=lambda p:dict((base(p) if callable(base) else base) or {},emo=emo)
        def paint(c,r):
            detail(c,r,who,data)
            if after:after(c,r)
        return {**dress,**kw,"over":acting(who,data,face_time,over,feeling,self.eyes if who=="BEN" else None),"after":paint}

    def on(self,who,move="idle",at="center",d=1,**kw):
        self.s.on(who,move,at,d,**self._args(who,kw))
    def seat(self,who,seat,move="sofa",d=None,**kw):
        self.s.seat(who,move,seat,d=d,**self._args(who,kw))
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

    def row(self,people,marks,move="idle",d=1,delay=.12,**kw):
        for j,(w,p) in enumerate(zip(people,marks)):
            self.on(w,move,p,d,t=max(0,self.t-delay*j),**kw)


    def pair(self,name,who,at="center",start=0.,d=1,over=None,after=None,**kw):
        wear,faces={},{}
        for w in who:
            q=self._args(w,dict(over=(over or {}).get(w)))
            wear[w]=dict(q.get("wear",{}),outfit=q.get("outfit"))
            faces[w]=q["over"]
        def done(c,r):
            for w in who:detail(c,r[w],w,self.data)
            if after:after(c,r)
        self.s.pair(name,who,at,start,d,over=faces,after=done,wear=wear,**kw)
    def handshake(self,at="center",d=1,**kw):
        # Mirror the leading target onto anatomical right for either facing.
        who="BEN" if d>0 else "OMAR"
        over=dict(kw.pop("over",None) or {})
        over[who]=_right_reach(over.get(who),(.205,-.345) if self.data["BEN"]=="towel" else (.137,-.292),lift=self.data["BEN"]!="towel")
        if d<0 and self.data["BEN"]=="towel":
            base=over.get("BEN")
            def rest(p):
                changed=dict((base(p) if callable(base) else base) or {})
                changed.update(reach={**changed.get("reach",p["reach"]),"r":(.13,-.455)})
                return changed
            over["BEN"]=rest
        kw["over"]=over
        previous=kw.pop("after",None)
        if self.data["BEN"]=="towel" and getattr(previous,"__name__","")=="clasp":
            self.data["_clasp_watch"]=True
        def clasp(c,rigs):
            if previous:previous(c,rigs)
            b=rigs["BEN"]
            if self.data["BEN"]=="towel":
                # Restore forearm in front of the towel wrap.
                _,el,wr,_=b["arms"][0]
                for width,col in ((.074,INK),(.067,"f4d6b6")):
                    line(c,[el,wr],col,width*b["h"])
            for w,col in (("OMAR","a46a49"),("BEN","ffdbb7")):
                r=rigs[w]
                with local(c,*r["hands"]["l"],r["h"]/400):
                    oval(c,0,0,14,13,col,"694636",1.5)
                    if w=="BEN":
                        oval(c,6*d,-8,9,5,col,"875343",1.2)
                        for y in (0,5):line(c,[(5*d,y),(12*d,y)],"ce926e",1)
            rigs["touch"]=[(name,rigs[w]["hands"]["l"],goal)
                           for w,(name,_,goal) in zip(("BEN","OMAR"),rigs["touch"])]
        kw["after"]=clasp
        self.pair("handshake",("BEN","OMAR"),at,d=d,**kw)
    def arm_around(self,a,b,at="center",d=1,*,amount=1,over=None):
        """Queue a then b at a shared midpoint. d=1 puts a on the left.
        The inner sleeve stays behind b. Only the fingers wrap onto the far shoulder.
        """
        s=self.s
        x,y=s.xy(at)
        k=s.scale(y)
        h=K.height(a,k)
        u=max(0,min(1,amount))
        side="r" if d>0 else "l"
        gap=.174*max(h,K.height(b,k))
        ax,bx=x-d*gap,x+d*gap
        def pose(w,facing):
            p=M.pose("idle",self.t,facing,w)
            p.update(face_roll=.055*facing*u,face_yaw=.28*facing)
            extra=(over or {}).get(w,{})
            p.update(extra(p) if callable(extra) else extra)
            return p
        pa,pb=pose(a,d),pose(b,-d)
        target=M.probe(b,bx,y,pb,self.t,k)
        sx,sy=max((arm[0] for arm in target["arms"]),key=lambda pt:d*pt[0])
        start=M.probe(a,ax,y,pa,self.t,k)["hands"][side]
        wrist=(start[0]*(1-u)+(sx-d*.012*h)*u,
               start[1]*(1-u)+(sy-.012*h)*u-.095*h*math.sin(math.pi*u))
        pa["reach"]={**pa.get("reach",{}),side:K.local(wrist,a,ax,y,h,pa)}
        def wrap(c,r):
            if u<.82: return
            source=s.rigs[a]
            c.push_group()
            wx,wy=source["hands"][side]
            with local(c,wx,wy,h/400):
                cuff=K.ch_for(a).top
                c.set_source_rgb(*cuff)
                c.arc(-d*3,-10,13,0,TAU)
                c.fill()
            M._hand(c,a,source,side)
            # Ben’s watch stays on the sleeve behind the shoulder. Only the hand wraps.
            c.pop_group_to_source()
            c.paint_with_alpha(ramp(u,.82,1))
        self.on(a,at=(ax,y),d=d,p=pa)
        self.on(b,at=(bx,y),d=-d,p=pb,after=wrap)


ROLLS={}
def cut(key,action,view="medium",size="medium",dlg=False,*,roll=False):
    from filmkit.chapters import beat
    if roll:ROLLS[action]=True
    return beat(sets.stage(key),view,action,size,dlg)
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



def check_frames():
    from filmkit import film
    from filmkit.lib import Scene,_surface
    from types import SimpleNamespace
    film.load(ROOT)
    cases=[("mn_kitchen:day","c01_n1"),("mn_hall:dusk+stage","c07_n4"),
           ("mn_phone:day+towel","c02_b1"),("mn_watch","c08_n7")]
    def paint(c,i):
        stage,lid=cases[i]
        shot=SimpleNamespace(stage=stage,line=timeline()[lid],duration=3,dialogue=False)
        c.scale(.3,.3)
        c.set_source_surface(*_surface(sets.bake(stage).convert("RGBA")));c.paint()
        s=Scene(c,shot,.6,shot.line["t0"]+.6,{})
        with Frame(s) as f:
            if i==0:f.dialogue(("BEN","ben"),("OMAR","omar"))
            if i==1:
                f.seat("BEN","left")
                f.on("OMAR",at="omar",d=-1)
        s.flush()
    sheet("frames",4,2,720,405,paint)

def _irises(c,p):
    for side,x,y,rx,ry,_ in I.eye_geom(p)[1]:
        kx,ky=K.eye_k(True)
        lx,ly=p.get("look",(0,0))
        with local(c,x+lx*rx*kx*.33,y+ry*ky*(.12+.25*ly),rx*kx*.60):
            yield side

def LOCK(f,start=0.):
    """Register before Ben. Return click in shot seconds."""
    u=f.t-start
    def paint(c,p):
        for side in _irises(c,p):
            dist=.86*(1-ramp(u,.02,.79))
            for d in (-1,1):
                box(c,d*dist-.149,-.15,.30,.30,"fff9cb",0,0,1-ramp(u,.9,1))
    if 0<=u<1:
        f.eyes=paint
        f.eye_cut=.16<=u<.97
    return start+.79

def _reflection(c,omar):
    ink,rim="191423","ffe7a3"
    c.save()
    c.set_line_join(cairo.LINE_JOIN_ROUND)
    c.move_to(-.505,1.12)
    c.line_to(-.488,.579)
    c.curve_to(-.46,.356,-.215,.377,-.124,.295)
    c.line_to(-.124,.152)
    c.curve_to(-.31,.088,-.334,-.049,-.328,-.212)
    if omar:
        c.curve_to(-.342,-.696,.342,-.696,.328,-.212)
    else:
        for xy in [(-.37,-.431),(-.22,-.369),(-.253,-.58),(-.071,-.488),
                   (.037,-.707),(.143,-.504),(.286,-.565),(.25,-.385),(.362,-.43),(.328,-.212)]:
            c.line_to(*xy)
    c.curve_to(.334,-.049,.31,.088,.124,.152)
    c.line_to(.124,.295)
    c.curve_to(.215,.377,.46,.356,.488,.579)
    c.line_to(.505,1.12)
    c.close_path()
    K._rgb(c,ink);c.fill_preserve();K._rgb(c,rim);c.set_line_width(.047);c.stroke()
    if omar:
        line(c,[(-.074,-.177),(.074,-.177)],rim,.051)
        for x in (-.163,.163):
            c.new_sub_path()
            for dx,dy,j in ((.071,-.049,-1),(.071,.049,0),(-.071,.049,1),(-.071,-.049,2)):
                c.arc(x+dx,dy-.158,.051,j*TAU/4,(j+1)*TAU/4)
            c.close_path();c.set_line_width(.053);K._rgb(c,rim);c.stroke()
    else:
        line(c,[(-.268,.372),(0,.589),(.268,.372)],"77bfff",.062)
    c.restore()


def UNPAIR(f,preview=False):
    if not preview and f.id!="c07_n8":raise ValueError("Only at midnight in c07_n8")
    u=0 if preview else ramp(f.s.t,count_cues(f.real)[0],count_cues(f.real)[0]+1.1)
    def paint(c,p):
        for side in _irises(c,p):
            c.arc(0,0,.99,0,TAU);c.clip()
            # Hold Ben still. Omar travels beyond the iris, including his shoulder.
            for omar,x in ((False,-.381),(True,.381+1.31*u)):
                with local(c,x,.165 if preview else .035,.91 if preview else 1):
                    _reflection(c,omar)
            if preview:
                box(c,-.554,-.83,1.108,.354,"281526",.075,0)
                with local(c,0,-.648,.00286):P.digits(c,0,0,100,"11:59")
    f.eyes=paint
    f.eye_cut=True

def _eye_insert(c,r):
    # Crop the already-painted pixels so no duplicate actor enters motion QA.
    target=c.get_target()
    x,y,rad=r["head"]
    cx,cy=c.user_to_device(x,y)
    radius=math.hypot(*c.user_to_device_distance(rad,0))
    scale=1920/(radius*1.92)
    c.save();c.identity_matrix()
    c.push_group()
    c.translate(960,540);c.scale(scale,scale)
    c.set_source_surface(target,-cx,-cy);c.paint()
    c.pop_group_to_source();c.paint();c.restore()

def ROLL(c,u,previous):
    if not 0<=u<.35:return
    v=u/.35
    if v<.5:
        c.set_source_surface(previous,0,0);c.paint()
    k=math.sin(math.pi*v)**2
    with local(c,-180+2280*v,540,165+1340*k,TAU*v):
        c.scale(.08+.92*k,1)
        oval(c,0,0,1,1,"efa22c","98501f",.04)
        oval(c,0,0,.92,.92,"ffdc65","fff0b0",.045)
        oval(c,0,0,.8,.8,"ffca49","e69120",.034)
        for j in range(20):
            c.rotate(TAU/20)
            line(c,[(0,.826),(0,.893)],"c77e21",.023)

def ear(c,x,y,k=1,rot=0):
    with local(c,x,y,k,rot):
        c.move_to(-3,-22);c.line_to(1,-15);c.line_to(5,-22)
        c.curve_to(26,-20,20,1,10,9)
        c.curve_to(3,15,9,26,-4,25)
        c.curve_to(-17,24,-10,15,-16,4)
        c.curve_to(-22,-11,-15,-22,-3,-22)
        K._rgb(c,"ffa480");c.fill_preserve();K._rgb(c,"713849");c.set_line_width(2);c.stroke()
        c.move_to(-10,0);c.curve_to(-12,-18,16,-14,9,-2);c.curve_to(6,5,-2,1,0,13)
        K._rgb(c,"be5259");c.set_line_width(4);c.stroke()
        oval(c,-7,4,3,6,"ffd6a5")

def whisper(f,at="center",d=1):
    x,y=f.s.xy(at)
    k=f.s.scale(y)
    h=K.height("BEN",k)
    pt=(x-d*.002*h,y-.666*h)
    for who,side in (("BEN",d),("OMAR",-d)):
        xx=x-side*.199*h
        pose=M.pose("idle",f.t,side,who)
        pose.update(face_yaw=side*.66,lean=side*.022)
        if who=="BEN":
            hand=M.lead(d)[0]
            pose["reach"]={hand:K.local(pt,who,xx,y,h,pose)}
        else:pose.update(mouth=.32+.23*math.sin(f.t*21))
        f.on(who,at=(xx,y),d=side,p=pose)
    def held(c):
        r=f.s.rigs["BEN"]
        hand=M.lead(d)[0]
        x1,y1=r["hands"][hand]
        ear(c,x1,y1-h*.05,h/400,-d*.18)
        grasp(c,"BEN",r,hand)
    f.put(y+.1,held)

PROMISE_CAM=(1200,677,3.54)
def _close_clock(c,panel):
    with local(c,1200,571,.174):
        c.translate(-1200,-210)
        P.panel(c,panel)

def _right_reach(over, rest=(.125,-.285),lift=False):
    # Legacy shots target the leading wrist. Rig l is anatomical right.
    def apply(p):
        q=dict((over(p) if callable(over) else over) or {})
        reach=dict(q.get("reach",p.get("reach",{})))
        if "r" in reach:
            reach["l"]=reach["r"]
            if lift:
                px,py=reach["l"]
                reach["l"]=(px,min(py,-.492+.08*ramp(px,.145,.215)))
            reach["r"]=rest
            q.update(reach=reach,arms_front=True)
        return q
    return apply

def _offer(c,r,d=None):
    if d is None:d=1 if r["hands"]["l"][0]>=r["collar"][0] else -1
    with local(c,*r["hands"]["l"],r["h"]/400,.14*d):
        c.scale(d,1)
        c.move_to(-8,-10)
        c.curve_to(3,-13,6,-13,11,-24)
        c.curve_to(16,-29,21,-23,15,-12)
        for i,end in enumerate((35,39,36,30)):
            y=-12+i*6.5
            c.line_to(end,y)
            c.curve_to(end+5,y,end+5,y+6.5,end,y+6.5)
            if i<3:
                c.line_to(15+i,y+6.5)
                c.line_to(end-4,y+6.5)
        c.curve_to(14,15,2,16,-9,10)
        K._rgb(c,"ffdbb7");c.fill_preserve()
        K._rgb(c,"905745");c.set_line_width(1.35);c.stroke()
        line(c,[(7,-10),(11,-6),(12,-3)],"d79977",1)

def promise_left(s):
    with Frame(s,memory=True,time="23:59",panel="11:59",ben_crossed=False) as f:
        f.put(810,lambda c:_close_clock(c,f.panel))
        f.arm_around("BEN","OMAR",(1200,980),over={w:acting(w,dict(f.data,coin=False),s.u,feeling="laughing") for w in ("BEN","OMAR")})
def promise_right(s):
    with Frame(s,memory=True,time="00:00",panel="12:00",ben_crossed=True,mic_on=False) as f:
        f.put(810,lambda c:_close_clock(c,f.panel))
        f.seat("BEN","left",emo="stranger",over=lambda p:dict(reach={**p["reach"],"r":(.36,-.42)},arms_front=True),after=_offer)
        f.seat("OMAR","right",emo="heartbroken")

def check_pairs():
    from filmkit import film
    from filmkit.lib import Scene
    from types import SimpleNamespace
    film.load(ROOT)
    def draw(c,i):
        d=1 if i%2==0 else -1
        lid="c07_n8" if i>=8 else "c02_n6"
        shot=SimpleNamespace(stage="mn_hall:night+stage",line=timeline()[lid],duration=3,dialogue=False)
        t=(.29 if i==6 else .79) if i<8 else .02 if i==8 else 1.3
        s=Scene(c,shot,t,count_cues()[0]+t,{})
        with Frame(s,set_live=False) as f:
            if i<6:
                c.translate(330,204);c.scale(1.56,1.56);c.translate(-1200,-709)
                if i<2:f.handshake((1200,980),d)
                elif i<4:f.arm_around("BEN","OMAR",(1200,980),d)
                else:whisper(f,(1200,980),d)
            else:
                if i<8:assert LOCK(f)==.79
                else:UNPAIR(f)
                f.eye_cut=False
                k=s.scale(980)
                p=M.pose("idle",t,d,"BEN");p.update(face_yaw=0,motion_yaw=0)
                x,y,r=M.probe("BEN",1200,980,p,t,k)["head"]
                c.translate(330,202);c.scale(288/r,288/r);c.translate(-x,-y)
                f.on("BEN",at=(1200,980),p=p)
        s.flush()
        if i<2:
            a,b=(s.rigs[w]["hands"][M.lead(v)[0]] for w,v in (("BEN",d),("OMAR",-d)))
            assert math.dist(a,b)<.03*s.rigs["BEN"]["h"],(a,b)
    sheet("pairs",10,2,660,392,draw)

def countdown_audio(rate=44100):
    """Return (master start, mono float32), replacing n6 through n7 in the voice bus."""
    from scipy.io import wavfile
    from scipy.signal import resample_poly
    import numpy as np
    import subprocess
    cues=count_cues(True)
    zero=cues[0]
    out=np.zeros(10*rate,dtype=np.float32)
    def source(lid):
        hz,x=wavfile.read(ROOT/"vo16"/(lid+".wav"))
        return resample_poly(x.astype(np.float32)/32768,rate,hz)
    def put(x,a,b,at,gain=1.,speed=1.):
        clip=x[round(a*rate):round(b*rate)].copy()
        if speed!=1:
            fmt=["-f","f32le","-ar",str(rate),"-ac","1"]
            bts=subprocess.check_output(["ffmpeg","-v","error",*fmt,"-i","-","-af",f"atempo={speed}",*fmt,"-"],input=clip.tobytes())
            clip=np.frombuffer(bts,np.float32).copy()
        n=rate//160
        clip[:n]*=np.linspace(0,1,n)
        clip[-n:]*=np.linspace(1,0,n)
        i=round(at*rate)
        out[i:i+len(clip)]+=clip*gain
    a,b,o=map(source,("c07_n6","c07_n7","c07_o2"))
    for x,start,end,num in [(a,0,.74,10),(a,1.02,1.91,9),(b,0,.84,3),(b,1.01,1.68,2),(b,1.94,2.72,1)]:
        when=10-num
        put(x,start,end,when)
        for delay,speed in ((.031,.95),(.066,1.07),(.089,1.12)):
            put(x,start,end,when+delay,.14,speed)
    put(a,2.30,4.93,1.79,1,1.17)
    put(a,5.17,7.95,4.0,.55,1.08)
    put(o,0,2.72,timeline()["c07_o2"]["t0"]-zero+10)
    return zero-10,out/max(1.,float(abs(out).max())/.96)

def card(c,x,y,k=1,rank=7,rot=0,back=False):
    with local(c,x,y,k,rot):
        box(c,-30,-43,60,86,"fff9e9",5,2)
        if back:
            box(c,-25,-38,50,76,"862846",4,1)
            for j in range(-2,3):poly(c,[(0,j*14-7),(15,j*14),(0,j*14+7),(-15,j*14)],"ffc354",0)
            return
        for _ in range(2):
            text(c,-21,-33,str(rank),13,INK,w=14)
            c.rotate(math.pi)
        def club(a,b):
            for dx,dy in ((-3,0),(3,0),(0,-4)):oval(c,a+dx,b+dy,3.5,3.5,INK)
            poly(c,[(a,b-2),(a-3,b+6),(a+3,b+6)],INK,0)
        for a in (-11,11):
            for b in (-22,0,22):club(a,b)
        if rank>=7:club(0,-11)
        if rank>=8:club(0,11)

def cards(c,x,y,k=1,state="fan",u=0,drop=172):
    """x,y fan grip or origin of fall. floor is drop local units below origin."""
    with local(c,x,y,k):
        if state in ("fan","missing"):
            for i in range(-5,6):
                if state=="missing" and not i:continue
                with local(c,0,0,1,i*.185+(.14*math.copysign(1,i) if state=="missing" else 0)):
                    card(c,0,-35,rank=7+i,back=abs(i)>1)
        elif state in ("falling","floor"):
            for i in range(52):
                t=1 if state=="floor" else min(1,max(0,(u-.005*i)*1.36))
                if t<.05:continue
                a=math.sin(i*11.4)*t*(22+i%8*11)
                b=drop*t*t-7*(i%5)*t
                with local(c,a,b,.46):
                    c.scale(1,1-.68*t**3)
                    card(c,0,0,rank=6+i%3,rot=i*.8+t*4,back=i%3==0)
        else:raise ValueError(state)

def sock(c,x,y,k=1,reveal=1):
    with local(c,x,y,k):
        box(c,-26,-124,52,126,"a8714c",18,2)
        card(c,0,-43-reveal*43,.9)
        poly(c,[(-31,-79),(-33,-34),(-24,-17),(-24,-1),(-61,6),(-58,24),(30,24),(30,-76)],"fff6da",2)
        for j in (-72,-62):line(c,[(-30,j),(29,j+1)],"479468",5)
        line(c,[(-31,-37),(-28,-32),(-20,-30)],"cbad9b",2)
        box(c,-68,3,101,32,"54424a",12,2)
        box(c,-70,24,106,9,"fff8f0",4,2)

def star(c,x,y,r):
    poly(c,[(x+math.sin(j*math.pi/5)*r*(.45 if j%2 else 1),
             y-math.cos(j*math.pi/5)*r*(.45 if j%2 else 1)) for j in range(10)],"ffcb59",1)
def magic_box(c,x,y,k=1,opened=0,dots=31):
    with local(c,x,y,k):
        box(c,-75,-99,150,99,"482a51",10)
        box(c,-75,-41,150,22,P.red,3,0)
        # Hinge away into depth. The raised lid stays inside the box footprint.
        lift=max(0,min(1,opened))
        if lift:box(c,-71,-103-11*lift,142,15+11*lift,"251832",6,1)
        box(c,-78,-104-17*lift,156,19-9*lift,"723456",4)
        if lift:line(c,[(-72,-93-18*lift),(72,-93-18*lift)],"b36c81",2)
        star(c,0,-57,30)
        for i in range(min(dots,31)):
            oval(c,-60+i%16*8,-19+i//16*9,2.6,2.6,"ffdc78")

def _photo_art(c,x,y,k=1,family=False):
    with local(c,x,y,k,-.083):
        box(c,-87,-65,174,133,"fff7df",3,1)
        c.rectangle(-81,-59,162,108);c.clip()
        K._rgb(c,"e6ad72");c.paint()
        for who,a,d in ([("MOM",-53,1),("BEN",0,1),("ROSIE",52,-1)] if family else [("BEN",-34,1),("OMAR",34,-1)]):
            scale=.45 if family else .52
            p=M.pose("idle",.3,d,who)
            xx,yy,_=M.probe(who,0,0,p,.3,scale)["head"]
            if who=="OMAR" and not family:
                p["reach"]={"l":K.local((1,33),who,a-xx,-13-yy,K.height(who,scale),p)}
                p["arms_front"]=True
            rig=M.draw(c,"idle",who,a-xx,-13-yy,.3,d,scale,p=p,over=acting(who,cast.state("c03_n1"),.3,feeling="laughing"),**cast.clothes(who,"c04_n1"))
        if not family:
            hx,hy=rig["hands"]["l"]
            ear(c,hx,hy-13,.67)
            M._hand(c,"OMAR",rig,"l")
@lru_cache(2)
def _photo_tile(family):
    from filmkit.lib import _surface
    with Image.open(ROOT/"assets/kit_photos.jpg") as im:
        x=720 if family else 0
        return _surface(im.crop((x,0,x+720,576)).convert("RGBA"))[0]
def photo(c,x,y,k=1,family=False):
    with local(c,x,y,k,-.083):
        box(c,-87,-65,174,133,"fff7df",3,1)
        c.rectangle(-81,-59,162,108);c.clip()
        c.scale(.25,.25)
        c.set_source_surface(_photo_tile(family),-360,-288);c.paint()

def check_photos():
    def paint(c,i):
        with local(c,360,288,4,.083):_photo_art(c,0,0,family=bool(i))
    sheet("photos",2,2,720,576,paint)
    _photo_tile.cache_clear()
def fridge(c,x,y,k=1):
    with local(c,x,y,k):
        for j in range(2):
            photo(c,0,j*140,1,j==0)
            oval(c,0,j*140-59,11,11,("ca3044","f7c543")[j],INK)
def phone(c,x,y,k=1,owner="BEN",back=True,screen=None,rot=0):
    with local(c,x,y,k,rot):
        box(c,-44,-87,88,174,"e86598" if owner=="ROSIE" else "24426b",13,3)
        if back:
            for j in range(2):oval(c,-29+19*j,-69,7,7,"394269",INK,2)
            if owner=="BEN":photo(c,0,0,.46,True)
            else:star(c,0,0,26)
        else:
            box(c,-38,-80,76,160,"24223b",9,1)
            c.rectangle(-37,-77,74,154);c.clip()
            if screen:screen(c)
            else:text(c,0,0,"Omar",18,"fff5de")
def lists(c,x=1200,y=675,k=1,deleted=0,selected=False):
    with local(c,x,y,k):
        box(c,-1020,-595,2040,1190,"202138",0,0)
        text(c,0,-491,"How to remember Omar",77,P.cream)
        for i in range(21):
            z=1-ramp(deleted,i*.032,i*.032+.36)
            if z<=0:continue
            with local(c,-625+i//7*625,-361+i%7*131,z):
                box(c,-282,-53,564,106,"745176" if selected else "3b3956",19)
                oval(c,-218,0,32,32,"fc695b")
                poly(c,[(-227,-17),(-227,17),(-202,0)],P.cream,0)
                text(c,-53,0,f"LIST  {i+1:02}",47,P.cream)
                text(c,171,0,f"DEC {10+i}",40,"ffc885")
        if deleted>=1:text(c,0,10,"No videos",63,P.cream)
def entry(c,x,y,k=1,day=30):
    with local(c,x,y,k):
        box(c,-218,-143,436,286,"fff3d8",6,2)
        text(c,0,-104,f"DEC {day}   /   How to remember Omar",22,INK,w=405)
        for j,txt in enumerate(("Bites his lip? Laugh.","Drops a card? Like on the roof.","Don't ask about the roof.")):
            b=-45+j*63
            line(c,[(-203,b+19),(203,b+19)],"a0bbc3",1)
            box(c,-191,b-10,19,19,"fff9eb",1,1)
            if j<2:line(c,[(-190,b),(-182,b+7),(-166,b-12)],P.red,3)
            text(c,-153,b,txt,21,PEN,align="l",slant=.12,w=348)

def palm(c,x,y,k=1,call=False,progress=1,time=None,rot=0):
    """Left palm facing viewer. Centre the palm at x,y. Watch below wrist."""
    with local(c,x,y,k,rot):
        c.save();c.scale(-1,1)  # Reflect anatomy only. Keep light in scene space.
        c.move_to(-59,242);c.line_to(-56,108)
        c.curve_to(-58,74,-95,57,-95,-22)
        c.line_to(-106,-124)
        c.curve_to(-108,-151,-81,-153,-76,-130)
        c.line_to(-60,-58);c.line_to(-69,-185)
        c.curve_to(-71,-214,-36,-216,-34,-188)
        c.line_to(-20,-72);c.line_to(-19,-215)
        c.curve_to(-17,-246,20,-244,20,-215)
        c.line_to(22,-74);c.line_to(36,-187)
        c.curve_to(40,-216,76,-211,73,-180)
        c.line_to(64,-47);c.curve_to(58,-4,72,2,92,-29)
        c.curve_to(128,-84,166,-64,146,-37)
        c.curve_to(118,-1,129,9,95,56)
        c.curve_to(83,74,59,79,58,108)
        c.line_to(64,242)
        grad=cairo.LinearGradient(90,0,-108,40)
        for a,col in ((0,"e7a17f"),(.38,"ffdbb4"),(.77,"ffd0a8"),(1,"efac88")):grad.add_color_stop_rgb(a,*K.C(col))
        c.set_source(grad);c.fill_preserve();K._rgb(c,"884c44");c.set_line_width(2.2);c.stroke()
        for a,b in [(-86,-102),(-48,-145),(1,-169),(54,-145),(111,-19)]:
            line(c,[(a-9,b),(a,b+2),(a+8,b)],"c68166",1.5)
        for pts in [((-81,-50),(-62,-40),(12,-36),(42,-54)),((76,4),(51,9),(42,63),(13,76)),
                    ((-65,44),(-38,64),(-12,58),(9,56))]:
            line(c,_curve(*pts),"cb8068",1.6)
        c.restore()
        with local(c,8,6,1,-.085):
            for j,txt in enumerate(("Call Omar","555-0142") if call else ("Let him","tell you")):
                c.save();c.rectangle(-67,-37+j*36,135*min(1,max(0,progress*2-j)),38);c.clip()
                text(c,0,-18+36*j,txt,28,"28385b",font="Comic Sans MS",bold=False,slant=.14,w=125)
                c.restore()
        watch(c,0,142,3.78,time or ("00:01" if call else "00:00"))
        box(c,-84,187,172,110,"2674ce",18,2)
def pen(c,x,y,k=1,rot=.4):
    with local(c,x,y,k,rot):
        poly(c,[(0,0),(-5,-17),(5,-17)],INK,1)
        box(c,-6,-132,12,117,"942a43",3,1)
        line(c,[(-3,-122),(-3,-36)],"fd986a",2)
        line(c,[(8,-125),(8,-90)],"c4b6b0",3)

def strike(c,u):
    for j in range(2):
        p=ramp(u,j*.5,j*.5+.45)
        if p:line(c,[(363,748+13*j),(363+200*p,748+13*j-68*p)],"ff5340",12)
def mic_switch(c,x=1678,y=630,k=1,on=False):
    with local(c,x,y,k):
        box(c,-9,-15,18,30,"3b3543",6,1)
        oval(c,0,-6 if on else 6,6,6,"72ffae" if on else "ff4344",INK,1)

def cube(c,x,y,k=1):
    with local(c,x,y,k):
        for i in range(3):
            for j in range(3):
                a=i*13-39;b=j*13-39
                box(c,a,b,13,13,"ef5552",1,1.8)
                poly(c,[(i*9,b-i*5),(i*9+9,b-i*5-5),(i*9+9,b-i*5+8),(i*9,b-i*5+13)],"479e65",1.6)
                poly(c,[(a+9*j,-39-5*j),(a+13+9*j,-39-5*j),(a+22+9*j,-44-5*j),(a+9+9*j,-44-5*j)],"ffd363",1.6)
def milk(c,x,y,k=1,level=.8,rot=0):
    with local(c,x,y,k,rot):
        poly(c,[(-23,-65),(23,-65),(18,0),(-18,0)],"b4e6ec",2,.7)
        top=-59*level
        poly(c,[(-17+top*.067,top),(17-top*.067,top),(16,-3),(-16,-3)],"fffced",0)
        oval(c,0,-64,23,5,"c3edee",INK,1,.4)
def snacks(c,x,y,k=1):
    with local(c,x,y,k):
        for a in (-24,24):
            box(c,a-21,-82,42,82,"be4442" if a<0 else "eba334",4,2)
            star(c,a,-43,18)
            for b in (-75,-6):line(c,[(a-17,b),(a+17,b)],"ffdab5",3)
def chess(c,x,y,k=1,u=0):
    with local(c,x,y,k):
        for i in range(8):
            for j in range(8):
                box(c,-156+i*39,j*11-44,39,11,P.cream if (i+j)%2 else P.wood,0,0)
                if j in (1,6) and i not in (3,5):
                    col=INK if j==1 else P.cream
                    box(c,-144+i*39,j*11-58,15,23,col,4,1)
                    oval(c,-137+i*39,j*11-60,10,10,col,INK,1)
        with local(c,-20+39*u,32-11*u-26*math.sin(u*math.pi)):
            box(c,-13,-29,26,29,P.cream,4,2)
            line(c,[(0,-23),(0,-49)],INK,6)
            line(c,[(-8,-42),(8,-42)],INK,6)
chair=P.chair
def pull_chair(c,amount):
    x=1150-120*min(1,max(0,amount))
    chair(c,x,970)
    return x,970-260*P.cam.ppm(970)/250

def cake(c,x,y,k=1):
    with local(c,x,y,k):P.doorstep(c,0,0,"cake")
def umbrella(c,x,y,k=1,opened=False):
    if opened:return OB.umbrella(c,x,y,k*240)
    with local(c,x,y,k):P.doorstep(c,0,0,"umbrella")

def bank_path():
    key="mn_street"
    marks=SL.marks(key)["stand"]
    pts=[(332,836),(652,495),(1090,735),(1566,342)]
    for w,mark in zip(cast.BOYS,("one","two","three","four")):
        x,y=marks[mark]
        pts.append(M.probe(w,x,y,M.pose("idle",0,-1,w),0,SL.ppm(key,y)/K.PPM)["head"][:2])
    return pts
def snowball(c,u,path=None,k=1):
    pts=path or bank_path()
    step=min(1,max(0,u))*(len(pts)-1)
    j=min(len(pts)-2,int(step))
    v=step-j
    (a,b),(x,y)=pts[j:j+2]
    x,y=a+(x-a)*v,b+(y-b)*v-abs(x-a)*.45*v*(1-v)
    oval(c,x,y,19*k,18*k,"fffef8","92b2c9",2)
    oval(c,x+5*k,y+7*k,9*k,4*k,"d0e5ec")
    return x,y

def check_props():
    props=[(cards,1.58,{}),(cards,1.58,dict(state="missing")),(cards,1.15,dict(state="falling",u=.72)),(cards,1.15,dict(state="floor")),
           (sock,1.42,{}),(ear,4,{}),(magic_box,1.7,{}),(phone,1.28,{}),(phone,1.28,dict(owner="ROSIE")),
           (entry,.73,{}),(milk,2.65,{}),(snacks,2,{}),(chess,.94,dict(u=.5)),(cube,3,{}),(photo,1.69,{}),
           (cake,1.65,{}),(umbrella,.91,{}),(pen,1.5,{}),(mic_switch,6,{}),(lists,.15,dict(selected=True))]
    def paint(c,i):
        fn,k,kw=props[i]
        y=[213,213,12,12,183,127,222,128,128,128,213,213,142,205,128,201,229,227,127,127][i]
        fn(c,165,y,k,**kw)
    sheet("props",len(props),4,330,258,paint)
    sheet("palms",2,2,580,760,lambda c,i:palm(c,324,379,1.5,bool(i)))

def weather(c,x,y,w,h,kind,t=0):
    c.save();c.rectangle(x,y,w,h);c.clip()
    if kind in ("glare","sun"):
        poly(c,[(x,y),(x+.6*w,y),(x+w,y+h),(x+.9*w,y+h)],"fff7b5",0,.58)
    elif kind=="fog":box(c,x,y,w,h,"f2edf1",0,0,.69)
    elif kind=="frost":
        for i in range(35):
            with local(c,x+(i*317%100)/100*w,y+(i*523%100)/100*h,w/300):
                for j in range(6):
                    c.rotate(TAU/6)
                    line(c,[(0,0),(12,0)],"ffffff",1.8)
                    line(c,[(9,-3),(6,0),(9,3)],"ffffff",1.5)
    else:
        dx,dy={"sleet":(21,14),"gale":(32,3),"snow":(1,5)}[kind]
        density=min(1,740/w)
        for j in range(90):
            a=x+((j*317/101+t*dx*.04)%1)*w
            b=y+((j*443/103+t*dy*.07)%1)*h
            line(c,[(a,b),(a+dx*density*w/350,b+dy*density*h/260)],"ffffff",w*density*(.013 if kind=="snow" else .006))
    c.restore()

def hair_day(c,style):
    col="5b3524"
    if style=="sprout":
        for d in (-1,1):line(c,_curve((0,-.94),(0,-1.38),(.33*d,-1.55),(.4*d,-1.37)),col,.11)
    elif style=="flat":oval(c,0,-.91,.68,.206,col)
    elif style=="curl":
        c.arc(.08,-1.23,.225,0,5.7);K._rgb(c,col);c.set_line_width(.11);c.stroke()
    elif style=="split":
        for d in (-1,1):
            poly(c,[(0,-1.02),(.53*d,-1.32),(.85*d,-.54)],col,.025)
    else:
        for j in range(-2,3):
            x=j*.28
            poly(c,[(x-.19,-.86),(x+.12,-.44 if style=="wet" else -1.42+abs(x)*.43),(x+.19,-.88)],col,.021)
def day_trim(c,r,style):
    with local(c,*r["collar"][:2],r["h"]/400):
        if style in ("red","rust"):
            poly(c,[(-44,1),(-83,129),(80,130),(40,2)],"bd3a48" if style=="red" else "b95b36",2)
            for y in range(28,124,23):
                line(c,[(-42-.24*y,y),(42+.24*y,y+3)],"e8895a",6)
        elif style=="checks":
            for j in range(-2,3):
                line(c,[(j*17,10),(j*17,116)],"ac9691",4)
                line(c,[(-45,66+j*21),(45,66+j*21)],"ac9691",4)
        elif style=="mustard":
            for y in (31,60,89):line(c,[(-16,y),(16,y)],"6e4034",6)

@lru_cache(62)
def _draw_day(day,closed=False):
    """Cached 16:9 phone cell. Same doorbell and locked camera each morning."""
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,480,270)
    c=cairo.Context(sf)
    data=cast.state("c06_n4",day=day)
    P.grad(c,0,0,480,270,"92b3ce","fff7cc")
    for x in range(6,480,79):
        line(c,[(x,46),(x,213)],"705252",8)
        for j in range(3):
            poly(c,[(x,20+j*39),(x-46,86+j*39),(x+46,86+j*39)],"488978",2)
            poly(c,[(x,20+j*39),(x-33,63+j*39),(x+33,63+j*39)],"f3f6ff",0)
    weather(c,0,0,480,270,data["weather"])
    box(c,-5,-9,193,299,"ad5241",0)
    box(c,411,-9,78,296,"337263",0)
    box(c,424,75,41,77,"ffe7bf",11)
    oval(c,444,115,14,14,"c36046",INK)
    box(c,9,0,164,280,"ffe4a7",6)
    box(c,17,7,148,269,"7b5260",4)
    if closed:
        box(c,185,-10,231,295,"2f7867",0)
        for y in (16,151):box(c,191,y,220,122,"277064",6)
        oval(c,386,195,15,15,"ffc658",INK)
    for who,x,d in (("BEN",91,1),("OMAR",302,-1)):
        if closed and who=="OMAR":continue
        c.save()
        if who=="BEN":c.rectangle(17,7,148,263);c.clip()
        p=M.pose("idle",.2,d,who)
        p.update(face_yaw=.34*d)
        sc=1.07
        hx,hy,_=M.probe(who,x,0,p,.2,sc)["head"]
        r=M.draw(c,"idle",who,x,112-hy,.2,d,sc,p=p,over=acting(who,data,.2),**cast.clothes(who,"c06_n4",day=day))
        detail(c,r,who,data)
        c.restore()
    if not closed and day==1:cake(c,297,274,.82)
    if not closed and day==31:cards(c,286,278,1.1)
    return sf
@lru_cache(32)
def day_cell(day,closed=False):
    from filmkit.lib import _surface
    if day not in cast.DAYS:raise ValueError(day)
    if closed and day!=20:return _draw_day(day,True)
    i=31 if closed else day-1
    x,y=i%4*384,i//4*216
    with Image.open(ROOT/"assets/kit_days.jpg") as im:
        tile=im.crop((x,y,x+384,y+216)).resize((480,270))
    return _surface(tile.convert("RGBA"))[0]
def day_card(c,day,x=0,y=0,k=1,closed=False):
    with local(c,x,y,k):
        c.set_source_surface(day_cell(day,closed),0,0)
        c.paint()
def gallery(c,closed=True):
    box(c,180,80,2040,1190,"27213c",0,0)
    for j in range(31):
        x,y=219+j%6*328,97+j//6*193
        day_card(c,j+1,x,y,.665,closed and j==19)
        text(c,x+24,y+150,str(j+1),26,P.cream)
def check_gallery():
    assert len(set(cast.DAYS.values()))==31
    def draw(c,i):
        c.scale(.8,.8)
        c.set_source_surface(_draw_day(i+1 if i<31 else 20,i==31),0,0)
        c.paint()
    sheet("days",32,4,384,216,draw)
    day_cell.cache_clear()

@lru_cache(1)
def _thumbnail():
    return cairo.ImageSurface.create_from_png(str(ROOT.parents[1]/"research/thumbs_v4/midnight_a.png"))
def _half(c,right,x,y,h):
    sf=_thumbnail()
    with local(c,x,y,h/sf.get_height()):
        w=sf.get_width()/2
        c.rectangle(0,0,w,sf.get_height());c.clip()
        c.set_source_surface(sf,-w if right else 0,0);c.paint()
def thumbnail_left(c,x=600,y=0,h=1350):_half(c,False,x,y,h)
def thumbnail_right(c,x=600,y=0,h=1350):_half(c,True,x,y,h)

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

def check_extras():
    from filmkit import film
    from filmkit.lib import Scene,_surface
    from types import SimpleNamespace
    film.load(ROOT)
    def draw(c,i):
        stage,lid=[("mn_hall:dusk+stage+withpull","c07_n3"),("mn_hall:dusk+stage+nobox","c05_n7"),
                   ("mn_stairs:night","c06_n3"),("mn_porch:day+out20","c06_n6"),
                   ("mn_park","c03_n4"),("mn_checkout","c03_n3")][i]
        row=timeline()[lid]
        c.scale(.3,.3)
        c.set_source_surface(*_surface(sets.bake(stage).convert("RGBA")));c.paint()
        s=Scene(c,SimpleNamespace(stage=stage,duration=4.,line=row,dialogue=False),.64,row["t0"]+.64,{})
        with Frame(s) as f:
            if i==0:f.on("OMAR",at="omar",d=-1)
            if i==1:f.put(1001,lambda c:magic_box(c,830,970))
            if i==2:
                f.seat("BEN","step",emo="ashamed")
                f.seat("ROSIE","next")
            if i==3:f.on("OMAR",at="visitor")
            if i==4:
                for w in cast.ELDERS:f.seat(w,w.lower(),emo="angry")
                f.put(1102,lambda c:dog(c,2100,1102,1.4,-1))
            if i==5:
                f.on("CASHIER",at="cashier",d=-1)
                f.on("MOM",at="customer")
        s.flush()
    sheet("extras",6,2,720,405,draw)
def check_signatures():
    from types import SimpleNamespace
    from filmkit.lib import _surface
    cue=count_cues()
    for num,t in cue.items():
        assert countdown(t)==num
        assert clock("c07_n6",t=t)[2]==num
    start,pcm=countdown_audio()
    assert len(pcm)==441000 and abs(pcm).max()<=1
    for j in range(301):
        assert clock("c07_n6",t=start+j/30,real=True)[2]==10-j//30
    shot=SimpleNamespace(stage="mn_hall:night+stage",line=timeline()["c07_n9"])
    with warnings.catch_warnings(record=True) as log:
        warnings.simplefilter("always")
        assert len(mn_state(shot,watch="12:00",poster=False,clothes={"BEN":"towel"},coin=False,jam=False,weather="summer"))==6
        assert len(log)==6
    sf=cairo.ImageSurface(cairo.FORMAT_RGB24,1920,1080)
    tx=cairo.Context(sf)
    thumbnail_left(tx,0,0,1080);thumbnail_right(tx,960,0,1080)
    def draw(c,i):
        c.scale(.375,.375)
        if i==0:
            c.set_source_surface(sf,0,0);c.paint()
        elif i<=3:ROLL(c,(.088,.175,.26)[i-1],sf)
        elif i==4:
            c.scale(.8,.8)
            c.set_source_surface(*_surface(sets.bake("mn_hall:dusk+audience").convert("RGBA")));c.paint()
            c.set_source_surface(P.guests("watch"),0,0);c.paint()
        else:
            c.scale(.8,.8)
            c.set_source_surface(*_surface(sets.bake("mn_street").convert("RGBA")));c.paint()
            for w,mark in zip(cast.BOYS,("one","two","three","four")):
                x,y=SL.marks("mn_street")["stand"][mark]
                M.draw(c,"idle",w,x,y,0,-1,SL.ppm("mn_street",y)/K.PPM)
            points=bank_path()
            for j,pt in enumerate(points):
                assert math.dist(pt,snowball(c,j/7,points))<1e-5
    sheet("signatures",6,2,720,405,draw)
    print("Count cues",cue)


if __name__=="__main__":
    for name in _sys.argv[1:]:
        globals()["check_"+name]()

# Insert art. Coordinates are in prop space, with contact at the origin.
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
        box(c,-50,4,100,620,col,17,2)
        box(c,-48,-9,96,30,col,9,2)
        for a in range(-38,42,9):
            line(c,[(a,-4),(a,15)],INK,1.35,.35)

def _nail(c,x,y,k,p):
    with local(c,x,y,k):
        _ink_shape(c,p[2],p[1],(-8,0),(-9,-10,8,-11,8,0),(7,9),(5,13,-6,13,-7,9),(-8,0),lw=.85)

def point(c,x,y,k=1,skin="BEN",sleeve=None,angle=0,facing=1,show_sleeve=True):
    p=_tones(skin,sleeve)
    with local(c,x,y,k,angle):
        c.scale(facing,1)
        _ink_shape(c,p[0],p[3],(-24,188),(-22,164),(-23,148,-39,130,-40,117),
                   (-41,81,-33,76,-19,80),(-12,84),(-12,19),(-12,-5,10,-7,12,15),
                   (16,81),(20,69,36,70,40,82),(50,76,62,84,63,94),
                   (74,90,85,99,83,117),(80,143,58,151,57,170),(58,188))
        _nail(c,0,16,1,p)
        for a,b in ((0,40),(2,64),(27,92),(51,104),(72,115)):
            line(c,[(a-6,b),(a,b+1),(a+6,b)],p[1],1)
        for a,b in ((16,81),(40,82),(63,94)):
            line(c,[(a,b),(a+2,b+17),(a+1,b+29)],p[3],1.35)
        _ink_shape(c,p[0],p[3],(-40,117),(-50,100,-41,77,-26,76),
                   (-14,77,-9,93,-4,111),(-2,120,-11,127,-18,117),(-25,106))
        if show_sleeve:_cuff(c,17,179,101,p[4])

def swipe(c,x,y,k=1,skin="BEN",sleeve=None,angle=0,facing=1,show_sleeve=True):
    p=_tones(skin,sleeve)
    with local(c,x,y,k,angle):
        c.scale(facing,1)
        _ink_shape(c,p[0],p[3],(31,191),(28,164,3,141,-1,94),(-4,69,-20,44,-18,20),
                   (-17,-5,9,-7,18,14),(36,57),(58,88,85,74,94,112),
                   (100,137,105,170,111,192))
        _nail(c,0,21,1.46,p)
        line(c,[(-7,55),(3,55),(19,48)],p[1],1.4)
        line(c,[(3,60),(15,56)],p[1],1)
        line(c,[(32,85),(50,100),(56,118)],p[1],1.35)
        if show_sleeve:_cuff(c,70,186,102,p[4])

def grasp(c,who,r,lab,d=None,n=4,k=1.):
    """Fingers of the hand r[lab] round the thing it holds. They point away from the forearm, or to d."""
    x,y=r['hands'][lab]
    if d is None:d=-1 if M._forearm_dir(r,lab)[0]<0 else 1
    if who not in ('BEN','OMAR','ROSIE'):k*=K.hand_size(who)
    u=.037*r['h']/23*k
    fill,shade,light,edge,_=_tones(who if who in ('BEN','OMAR') else K.spec(who)['skin'],None)
    with local(c,x,y,u):
        c.scale(-d,1)
        _ink_shape(c,fill,edge,(-14,-22),(2,-28,22,-20,23,2),(23,20,8,26,-12,22),(-20,8,-20,-8,-14,-22),lw=1.6)
        for i in range(n):
            L=(27,33,32,25)[i%4]
            box(c,-L,-22+11.4*i,L+6,10.8,fill,5.3,0)
            _ink_shape(c,fill,edge,(4,-21.6+11.4*i),(-L+5,-21.6+11.4*i),(-L-2,-21.6+11.4*i,-L-2,-11.6+11.4*i,-L+5,-11.6+11.4*i),(4,-11.6+11.4*i),lw=1.4)
        _ink_shape(c,fill,fill,(2,-20),(16,-20),(19,18),(2,20),(2,-20),lw=.5)

def photo_thumb(c,x,y,k=1,skin="BEN",sleeve=None,angle=0,facing=1,show_sleeve=True):
    # Foreground thumb overlaps the paper. Put the other fingers behind the print.
    swipe(c,x,y,k,skin,sleeve,angle-.39*facing,facing,show_sleeve)

def writing_hand(c,x,y,k=1,skin="BEN",sleeve=None,angle=0,facing=1,marker=False):
    p=_tones(skin,sleeve)
    with local(c,x,y,k,angle):
        c.scale(facing,1)
        _ink_shape(c,p[0],p[3],(155,-64),(118,-62),(87,-65,58,-95,35,-76),
                   (12,-57),(3,-44,0,-19,18,-17),(23,-5,34,-6,39,-8),
                   (46,3,59,3,68,0),(98,5,116,-11,154,7))
        for a in (20,40,64):
            line(c,[(a,-15),(a+9,-19),(a+13,-30)],p[1],1.2)
        if marker:
            with local(c,0,0,1,.57):
                box(c,-4,-22,8,23,"34243c",3,1)
                box(c,-10,-141,20,128,"432e4f",5,1.6)
                box(c,-10,-122,20,77,"f6cf73",2,1)
                line(c,[(-5,-137),(-5,-125)],"907690",2)
        else:pen(c,0,0,1,.57)
        _ink_shape(c,p[0],p[3],(86,-54),(69,-68,39,-93,20,-76),
                   (7,-63,-4,-28,10,-26),(21,-24,21,-45,33,-49),
                   (43,-51,49,-36,65,-32))
        _ink_shape(c,p[0],p[3],(101,-27),(83,-22,66,-30,49,-42),
                   (26,-57,13,-41,26,-28),(45,-9,72,-5,90,-9))
        with local(c,33,-36,.79,-1.08):_nail(c,0,0,1,p)
        line(c,[(16,-57),(23,-55)],p[1],1)
        with local(c,142,-29,.94,-math.pi/2):_cuff(c,0,0,99,p[4])

def marker_hand(c,x,y,k=1,skin="OMAR",sleeve=None,angle=0,facing=1):
    writing_hand(c,x,y,k,skin,sleeve,angle,facing,True)

def mitten(c,x,y,k=1,skin="OMAR",sleeve=None,angle=0,facing=1,color="a33349"):
    with local(c,x,y,k,angle):
        c.scale(facing,1)
        _cuff(c,0,140,103,sleeve or "693959")
        _ink_shape(c,color,INK,(-39,139),(-42,114),(-78,79,-76,47,-55,52),
                   (-45,54,-45,62,-39,65),(-43,17,-27,0,0,0),
                   (44,0,58,44,41,110),(38,139),(-39,139),lw=2.5)
        line(c,[(-39,64),(-32,78),(-29,94)],"68223d",2)
        for y0 in (28,48):
            line(c,[(-32,y0),(-15,y0+4),(11,y0+4),(39,y0)],"fcd8ac",5)
        for a in range(-24,35,14):
            line(c,[(a,39),(a+6,44),(a+11,39)],"ffdbbd",2.3)
        box(c,-47,118,94,30,"77243c",8,2)
        for a in range(-37,40,9):line(c,[(a,124),(a,142)],color,3)

def watch_hand(c,x,y,k=1,skin="BEN",sleeve=None,angle=0,facing=1,time="00:00"):
    p=_tones(skin,sleeve)
    with local(c,x,y,k,angle):
        c.scale(facing,1)
        _ink_shape(c,p[0],p[3],(-41,54),(-38,-31),(-44,-60,-77,-80,-80,-116),
                   (-81,-135,-68,-139,-61,-126),(-47,-105),(-51,-182),
                   (-53,-209,-29,-209,-28,-184),(-22,-130),(-23,-201),
                   (-23,-225,1,-224,2,-201),(4,-131),(6,-190),
                   (7,-213,29,-212,30,-190),(29,-123),(35,-166),
                   (38,-186,58,-181,56,-161),(53,-88),(52,-58,37,-49,38,-25),(41,54))
        for a,b in ((-40,-186),(-11,-204),(18,-192),(46,-165)):
            _nail(c,a,b,.94,p)
            line(c,[(a-6,b+31),(a,b+32),(a+6,b+31)],p[1],1)
        for a in (-32,-5,20,41):line(c,[(a-6,-107),(a,-110),(a+5,-108)],p[1],1)
        line(c,[(-47,-105),(-44,-84),(-37,-75)],p[1],1.6)
        _cuff(c,0,39,109,p[4])
        c.scale(facing,1)
        watch(c,0,0,2.75,time)

def index_up(c,x,y,k=1,skin="BEN",angle=0,facing=1,wrist=False):
    """A raised index finger that cannot be read as a rude one: the finger stands at the EDGE of a closed fist,
    the thumb lies across the folded fingers. (x,y) = fingertip, or the wrist with wrist=True."""
    p=_tones(skin,None)
    if wrist:
        a,b=40*facing,226
        x-=k*(a*math.cos(angle)-b*math.sin(angle));y-=k*(a*math.sin(angle)+b*math.cos(angle))
    with local(c,x,y,k,angle):
        c.scale(facing,1)
        _ink_shape(c,p[0],p[3],(-19,16),(-19,-6,19,-6,19,16),(20,110),(104,112),(112,150,100,192,80,238),(4,238),(0,196,-26,180,-24,130),(-19,16),lw=5)
        for i in range(3):
            a=20+i*28;b=92+i*7
            _ink_shape(c,p[0],p[3],(a,b+44),(a,b+10),(a,b-7,a+28,b-7,a+28,b+10),(a+28,b+44),(a+28,b+58,a,b+58,a,b+44),lw=4.5)
        _ink_shape(c,p[0],p[3],(-12,176),(-6,150,24,140,60,136),(82,134,84,160,62,164),(36,168,22,176,14,196),lw=4.5)
        _nail(c,0,20,1.4,p)
        line(c,[(-9,62),(9,62)],p[1],2);line(c,[(-9,86),(8,86)],p[1],2)

def bed_arm(c,x,y,k=1,mode="phone",angle=0,facing=1,*,back=True,screen=None,
            elbow=None,blanket=None,sleeve="3162ad",draw_prop=True):
    """Bed coordinates. Anchor at phone centre, fingertip or photo thumb.
    Set draw_prop=False for a prop already painted behind the hand."""
    if mode not in ("phone","eye","photo"):raise ValueError(mode)
    ex,ey=elbow or {"phone":(943,882),"eye":(1000,861),"photo":(1034,937)}[mode]
    bx,by=blanket or {"phone":(1023,853),"eye":(1023,819),"photo":(1072,932)}[mode]
    def at(a,b):
        return (x+k*(a*facing*math.cos(angle)-b*math.sin(angle)),
                y+k*(a*facing*math.sin(angle)+b*math.cos(angle)))
    hx,hy=at(*{"phone":(0,65),"eye":(5,48),"photo":(30,23)}[mode])
    # The quilt edge occludes the shoulder and the round sleeve cap.
    with local(c,0,0):
        c.rectangle(0,0,bx,1350);c.clip()
        line(c,[(bx+15,by-8),(ex,ey)],INK,34*k)
        line(c,[(bx+15,by-8),(ex,ey)],sleeve,30*k)
    with local(c,ex,ey,k,math.atan2(hy-ey,hx-ex)):
        w=math.hypot(hx-ex,hy-ey)/k
        _ink_shape(c,sleeve,INK,(0,-16),(w,-11),(w,11),(0,16),
                   (-22,16,-22,-16,0,-16),lw=2)
        line(c,[(-5,10),(w-6,6)],"254881",4)
        box(c,w-10,-12,13,24,sleeve,3,1.7)
        for a in (-6,0,6):line(c,[(w-7,a),(w,a)],"244683",1.3)
    if mode=="eye":
        index_up(c,x,y,.24*k,angle=angle,facing=facing)
        return
    if mode=="photo":
        if draw_prop:photo(c,x-56*k*facing,y-28*k,.83*k)
        oval(c,hx,hy,12*k,10*k,"ffdbb7","854e3d",1.25*k)
        photo_thumb(c,x,y,.20*k,angle=angle-.30*facing,facing=facing,show_sleeve=False)
        return
    with local(c,x,y,k,angle):
        oval(c,0,54,27,17,"ffdbb7","854e3d",1.7)
        if draw_prop:phone(c,0,0,.79,back=back,screen=screen,rot=-.15*facing)
        c.scale(facing,1)
        for j in range(3):
            oval(c,37+1.25*j,19+9*j,8,4.9,"ffdbb7","854e3d",1.25)
        _ink_shape(c,"ffdbb7","854e3d",(-23,60),(-34,54,-40,26,-30,23),
                   (-23,20,-22,38,-12,45),(-6,50,2,55,6,66),(-4,69,-18,67,-23,60))
        with local(c,-29,31,.34,-.27):_nail(c,0,0,1,_tones("BEN",None))
