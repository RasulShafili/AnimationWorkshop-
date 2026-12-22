"""Action clips. t in seconds, x/y on floor, h = main actor height, d = ±1."""
import math
import lo_cast as CA
from lo_cast import I,C,_stroke

SOLE = .0385
ease = I.ease
clamp = I.clamp
HAND_R = .035


# ------------------------------------------------------------------ helpers (nv_moves patterns)
def seg(t, t0, t1):
    return clamp((t - t0) / (t1 - t0))


def lerp(a, b, k):
    if isinstance(a, (tuple, list)):
        return tuple(u + (v - u) * k for u, v in zip(a, b))
    return a + (b - a) * k


def kf(t, keys, curve=ease):
    if t <= keys[0][0]:
        return keys[0][1]
    for (t0, a), (t1, b) in zip(keys, keys[1:]):
        if t <= t1:
            return lerp(a, b, curve((t - t0) / (t1 - t0)) if t1 > t0 else 1.)
    return keys[-1][1]


def labs(d):
    """(near, far) labels for facing d."""
    return ("l", "r") if d > 0 else ("r", "l")


def mx(d, pt):
    return (pt[0] * d, pt[1])


def yaw_of(d, f=.65):
    return d * math.asin(min(.999, f))


def wr_(x, y, h, pt):
    """world point → floor-relative reach (Hs units)"""
    return ((pt[0] - x) / h, (pt[1] - y) / h)

def ch(who, x, y, pose, scale=1., rot=None, key=None, **kw):
    e = dict(who=who, x=x, y=y, pose=pose, scale=scale, rot=rot, key=key or who)
    e.update(kw)
    return e


def sc(who, h_main, main="BEN"):
    """scale of a partner so that the scene keeps true relative heights (main actor drawn at h_main)"""
    return h_main / CA.height(main)


def move(cast, under=(), over=(), planted=None, grip=None, air=()):
    return dict(cast=list(cast), under=list(under), over=list(over), planted=planted or {}, grip=grip or {},
                air=set(air))


def _rot_pt(pt, ang, px, py):
    dx, dy = pt[0] - px, pt[1] - py
    co, si = math.cos(ang), math.sin(ang)
    return px + dx * co - dy * si, py + dx * si + dy * co


def _rig_to_world(rig, ang, px, py):
    R = lambda q: _rot_pt(q, ang, px, py) if q is not None else None
    out = dict(rig)
    hx, hy, r = rig["head"]
    out["head"] = (*R((hx, hy)), r)
    out["hands"] = {k: R(v) for k, v in rig.get("hands", {}).items()}
    out["ankles"] = {k: R(v) for k, v in rig.get("ankles", {}).items()}
    if rig.get("collar"):
        out["collar"] = R(rig["collar"])
    out["arms"] = [(R(a), R(b), R(w), f) for a, b, w, f in rig.get("arms", [])]
    return out


def play(c, m, rigs, t=0.):
    for fn in m["under"]:
        fn(c)
    for e in m["cast"]:
        p = dict(e["pose"])
        if e["key"] in m["air"]:
            p["_mq_air"] = True
        kw = {k: e[k] for k in ("view", "ch", "stage", "aura", "line_id", "shot_id") if k in e}
        if e.get("rot"):
            p["no_shadow"] = True
            ang, px, py = e["rot"]
            c.save(); c.translate(px, py); c.rotate(ang); c.translate(-px, -py)
            rig = CA.draw(c, e["who"], e["x"], e["y"], p, t, e["scale"], **kw)
            c.restore()
            rig = _rig_to_world(rig, ang, px, py)
        else:
            rig = CA.draw(c, e["who"], e["x"], e["y"], p, t, e["scale"], **kw)
        rigs[e["key"]] = rig
    for fn in m["over"]:
        fn(c, rigs)
    return rigs
def run(t,x,y,h,d=1,who="BEN",speed=1.,emo="focused",sprint=False):
    # Linear support phase, then heel recovery, knee drive and flight.
    stride, duty, period = (1.27,.235,.46) if sprint else (1.04,.29,.56)
    b=CA.BODY[who]
    stride*=b["leg_len_ratio"]/.36
    period*=1+.14*b["belly"]
    cycle = t*speed/period
    bx = x+d*h*stride*cycle
    phase = (cycle+.37)%1
    bounce = math.sin(math.tau*(phase-duty/2))**2
    lean = .50 if sprint else .225
    p = dict(motion_yaw=d*1.17,face_yaw=d*.71,lean=d*(lean-.28*b["posture"]),emo=emo,
             root_y=.057-(.101+.024*b["belly"])*bounce,ankles={},face_roll=-d*lean*.72)
    planted = {}
    span = stride*duty/2
    for lab,offset in zip(labs(d),(0,.5)):
        u = (phase+offset)%1
        if u<duty:
            foot = (span-stride*u,-SOLE)
            planted[lab] = (bx+d*h*foot[0],y-SOLE*h)
        else:
            foot = kf((u-duty)/(1-duty),[(0,(-span,-SOLE)),
                (.21,(-.251,-.213)),(.39,(-.162,-.335 if sprint else -.29)),
                (.63,(.052,-.286 if sprint else -.218)),(.82,(.236,-.179)),(1,(span,-SOLE))])
        if u>=duty:
            recovery=(u-duty)/(1-duty)
            p.setdefault("foot_roll",{})[lab]=d*kf(recovery,[(0,0),(.29,1.16),(.5,.73),(.8,-.13),(1,0)])
            foot=(foot[0],-SOLE+(foot[1]+SOLE)*(b["leg_len_ratio"]/.36))
        p["ankles"][lab] = mx(d,foot)
        drive = math.cos(math.tau*(u-.39))
        p[lab+"a"] = (d*((1.0 if sprint else .95)*drive+(.32 if sprint else .26 if who=="BEN" else -.11)),d*1.84)
    p.update(travel=d*stride*cycle,stance=tuple(planted))
    return move([ch(who,bx,y,p,h/CA.height(who))],planted={who:planted},air=() if planted else (who,))


def _still(who, x, y, h, p):
    yaw=p.get("motion_yaw",0.)
    spread=.277*CA.BODY[who]["hip_w"]*math.cos(yaw)+.042*abs(math.sin(yaw))
    if who=="BEN" and CA._ben_stage.get()==5:
        spread+=(.277*(.335-CA.BODY[who]["hip_w"])+.049)*math.cos(yaw)
    feet=p.setdefault("ankles",{"l":(-spread,-SOLE),"r":(spread,-SOLE)})
    planted={k:(x+dx*h,y+dy*h) for k,(dx,dy) in feet.items() if abs(dy+SOLE)<1e-7}
    return move([ch(who,x,y,p,h/CA.height(who))],planted={who:planted})

def walk(t,x,y,h,d=1,who="BEN",speed=1.,emo="neutral"):
    b=CA.BODY[who]
    u=t*speed/(.92+.13*b["belly"])
    stride=.68*b["leg_len_ratio"]/.36
    wx=x+d*h*stride*u
    p=dict(motion_yaw=d*1.15,face_yaw=d*.75,travel=d*stride*u,emo=emo,ankles={},
           root_y=.012+(.013+.013*b["belly"])*math.cos(4*math.pi*u))
    planted={}
    for lab,off in zip(labs(d),(0,.5)):
        a=(u+off)%1
        v=seg(a,.5,1.)
        dx=stride*(.25-a+ease(v))
        dy=-SOLE-.078*math.sin(math.pi*v)
        p["ankles"][lab]=(dx*d,dy)
        if a<.5: planted[lab]=(wx+d*h*dx,y+h*dy)
        p[lab+"a"]=(d*(-.44*math.cos(math.tau*a)-.18)+(.37 if lab=="r" else -.37),d*.36)
    p["stance"]=tuple(planted)
    return move([ch(who,wx,y,p,h/CA.height(who))],planted={who:planted})

def stance(d,a,b,**kw):
    n,f=labs(d)
    return dict(motion_yaw=d*1.16,reach={n:mx(d,a),f:mx(d,b)},**kw)

def talk(t,x,y,h,d=1,who="BEN",emo="smile",energy=.5):
    u=energy*math.sin(t*6)
    p=stance(d,(.205,-.555+.092*u),(.225,-.44),mouth=.48+.43*math.sin(t*17),
             face_yaw=d*.55,emo=emo,lean=d*.035*u)
    return _still(who,x,y,h,p)

def cry(t,x,y,h,d=1,who="BEN"):
    p=stance(d,(.13,-.695+.014*math.sin(13*t)),(.18,-.52),
             emo="cry",mouth=.3+.26*math.sin(12*t),face_yaw=d*.42,lean=d*.09)
    return _still(who,x,y,h,p)

def phone(t,x,y,h,d=1,who="BEN",action="call"):
    k=ease(seg(t,.48,1.1)) if action=="call" else 0
    p=stance(d,lerp((.23,-.555),(.055,-.718),k),(.19,-.445),hold="phone" if k>.6 else "phone_out",
             face_yaw=d*.59,prop_center=(-( .018+.052*k)*d,-.036),mouth=k*(.4+.34*math.sin(18*t)),look=(d*.6,1-k))
    return _still(who,x,y,h,p)

def hug(t,x,y,h,d=1,who="BEN",other="ROSIE"):
    k=ease(seg(t,.06,.82))
    scale=h/CA.height(who)
    ho=scale*CA.height(other)
    gap=.161*(h+ho)
    def embrace(sign,H,target):
        p=stance(sign,lerp((.15,-.475),(gap/H+.039,-(.63 if sign==d else .43)*target/H),k),
                 lerp((.21,-.57),(.185,-.55*target/H),k),lean=-sign*.052*k,
                 root_x=sign*.031*k,emo="smile",blink=.92*k)
        return p
    return move([ch(other,x+d*gap,y,embrace(-d,ho,h),scale),ch(who,x,y,embrace(d,h,ho),scale)])

def combat(t,x,y,h,d=1,who="BEN",kind="punch"):
    u=t*(1.6 if kind=="jab" else 1)
    k=kf(u,[(0,0),(.22,.09),(.42,1),(.54,1),(.95,0)])
    a,b=(.163,-.656),(.214,-.622)
    lean=.09*k
    if kind=="block":
        a=lerp(a,(.218,-.796),k);b=lerp(b,(.258,-.724),k)
    elif kind=="sumo_push":
        a=lerp(a,(.365,-.57),k);b=lerp(b,(.364,-.463),k)
        lean=.23*k
    elif kind=="hook":
        a=kf(u,[(0,a),(.23,(.19,-.5)),(.39,(.345,-.662)),(.57,(.184,-.734)),(.96,a)])
    elif kind!="karate_kick":
        a=lerp(a,(.371,-.677),k)
    p=stance(d,a,b,emo="focused",lean=d*lean,face_yaw=d*.74,root_y=.035*(1-k))
    p["ankles"]={lab:mx(d,(s*.127,-SOLE)) for s,lab in zip((-1,1),labs(d))}
    if kind=="karate_kick":
        n,f=labs(d)
        length=(CA.BODY[who]["leg_len_ratio"]-SOLE)/2
        up,lo=kf(u,[(0,(.51,-.64)),(.29,(2.11,-.28)),(.46,(2.09,1.97)),(.55,(2.09,1.97)),(.75,(2,-.33)),(1,(.51,-.64))])
        p.update(lean=-d*.26*k,root_y=.017,foot_roll={n:-d*1.1*k})
        hip=(-.277*CA.BODY[who]["hip_w"]*math.cos(1.16),.017-2*length-SOLE)
        knee=(hip[0]+length*math.sin(up),hip[1]+length*math.cos(up))
        p["knees"]={n:mx(d,knee)}
        p["ankles"]={n:mx(d,(knee[0]+length*math.sin(lo),knee[1]+length*math.cos(lo))),f:mx(d,(-.062,-SOLE))}
    return _still(who,x,y,h,p)

def panel(c,x,y,w,h,col,r=.008):
    I.rrect(c,x,y,w,h,r);I.fill_line(c,C(col),.004,C("382d39"))

def wrestle(t,x,y,h,d=1,who="BEN",other="LILY",win=False):
    """x is table centre. The pin arcs toward the viewer, elbows stay on pads."""
    scale=h/CA.height(who)
    k=ease(seg(t,.55,1.22))
    shift=d*((1 if win else -1)*.064*k+.008*math.sin(18*t)*(1-k))
    top=y-.452*h
    grip=(x+h*shift,top-h*(.172-.135*k))
    cast=[];seats=[]
    for actor,sign in ((who,d),(other,-d)):
        H=CA.height(actor)*scale
        b=CA.BODY[actor]
        X=x-sign*.234*h
        # Short competitors stand on a solid riser.
        Y=top+.452*H
        seated=H>.84*h
        if seated:
            Y=y
            seats.append((X,Y-.213*H,H))
        n,f=labs(sign)
        el=(x-sign*.075*h,top-b["arm_thick"]*H*.41)
        p=stance(sign,(0,0),(.153,(top-Y)/H-.034),emo="focused" if k<.85 else
                 ("smile" if (sign==d)==win else "shock"),face_yaw=sign*.58)
        p["reach"][n]=wr_(X,Y,H,grip)
        p["elbows"]={n:wr_(X,Y,H,el)}
        if seated:
            p.update(no_shadow=True,seat_contact=1,root_y=b["leg_len_ratio"]-.233,
                     ankles={n:(sign*.152,-SOLE),f:(sign*.199,-SOLE)})
        elif Y<y:
            seats.append((X,Y,H));p["no_shadow"]=True
        cast.append(ch(actor,X,Y,p,scale))
    def furniture(c):
        for X,Y,H in seats:
            c.save();c.translate(X,Y);c.scale(H,H)
            panel(c,-.144,0,.288,(y-Y)/H,"905138")
            panel(c,-.152,0,.304,.036,"eda85b")
            if CA._mq(): CA._mq().seat(c,-.15,.15,0)
            c.restore()
    def table(c,rigs):
        c.save();c.translate(x,top);c.scale(h,h)
        for s in (-1,1):panel(c,s*.107-.018,.024,.036,.428,"864933")
        panel(c,-.15,0,.3,.046,"e49548")
        panel(c,-.141,.007,.282,.009,"ffcd80",.003)
        c.restore()
    return move(cast,under=[furniture],over=[table],grip={"clasp":grip})

def fall(t,x,y,h,d=1,who="BEN",reverse=False):
    # Keep the heels planted. On recovery fold at hips and knees before standing.
    k=1-ease(seg(t,.04,1.13)) if reverse else ease(seg(t,.08,.83))
    b=CA.BODY[who]
    leg=b["leg_len_ratio"]
    radius=.15*b["head_scale"]
    down=ease(seg(k,0,.64)) if reverse else ease(k)
    reach=(leg-SOLE)*(.98*ease(seg(k,.132,1)) if reverse else .98*math.sin(k*math.pi/2))
    tilt=math.acos((radius-.058)/(1-leg-radius))
    lean=kf(k,[(0,0),(.32,.38),(.55,.08),(1,-tilt)]) if reverse else -tilt*k
    X=x
    hip=lerp(-leg,-.063,down)
    p=dict(motion_yaw=d*1.16,face_yaw=d*.61,lean=d*(lean-.28*b["posture"]*math.sin(1.16)),
           root_x=-d*reach,root_y=hip+leg,emo="sad" if k>.78 else "shock",
           ankles={},foot_roll={},no_shadow=True)
    for lab,s in zip(labs(d),(-1,1)):
        p["ankles"][lab]=(d*s*.028,-SOLE-.015*ease(seg(k,.65,1)))
        p["foot_roll"][lab]=-d*ease(seg(k,.65,1))*1.36
        p[lab+"a"]=(d*(.18+s*.12+.53*math.sin(math.pi*k)),d*1.19)
    def shadow(c):
        I.ell(c,x-d*h*.43*k,y,.152*h+.393*h*k,.022*h)
        c.set_source_rgba(.15,.11,.12,.15);c.fill()
    return move([ch(who,X,y,p,h/CA.height(who))],under=[shadow])

def lockers(t,x,y,h,d=1,who="BEN",other="TANK"):
    hit=ease(seg(t,.1,.47))
    slump=ease(seg(t,.51,1.18))
    X=x-d*.37*h*hit
    p=stance(d,(.173,-.611+.183*slump),(.236,-.534+.146*slump),
             root_y=.134*slump,emo="shock" if slump<.3 else "sad",lean=-d*.067*hit)
    p["ankles"]={n:mx(d,(.08*s+.136*slump,-SOLE-.061*math.sin(math.pi*hit))) for n,s in zip(labs(d),(-1,1))}
    def wall(c):
        c.save();c.translate(x,y);c.scale(d*h,h)
        for i in range(4):
            u=-1.74+.305*i
            panel(c,u,-1.23,.304,1.23,"48778c")
            panel(c,u+.017,-1.2,.27,1.172,"6eabb7")
            for j in range(4):panel(c,u+.064,-1.12+.036*j,.17,.013,"34596b")
            panel(c,u+.036,-.638,.034,.126,"c3d4de")
        c.restore()
    cast=[ch(who,X,y,p,h/CA.height(who))]
    if other:
        scale=h/CA.height(who)
        H=scale*CA.height(other)
        u=ease(seg(t,.42,.88))
        px=x+d*h*.431
        travel=.29*hit*h/H
        dist=d*(px-X)/H-travel-.055
        q=stance(-d,lerp((dist,-.548*h/H),(.25+travel,-.6),u),lerp((dist,-.433*h/H),(.245+travel,-.456),u),
                  root_x=-d*travel,lean=-d*.23*hit*(1-u),root_y=.041,emo="focused",face_yaw=-d*.67)
        far,near=labs(-d)
        q["ankles"]={far:mx(-d,(.059,-SOLE)),near:mx(-d,(.173+.201*hit,-SOLE-.069*math.sin(math.pi*hit)))}
        cast.append(ch(other,px,y,q,scale))
    return move(cast,under=[wall],air=(who,) if 0<hit<1 else ())

def lift(t,x,y,h,d=1,who="BEN",bus=False,carry=False,legs=None,passengers=None):
    """Pivot on the rear axle, or carry overhead using a supplied gait.

    passengers(h) draws in vehicle-local pixels. The chassis is under[0]
    so a caller can rock it without rotating the ground shadow.
    """
    L,R=(6.32,.214) if bus else (2.61,.177)
    base=.265 if bus else .206
    k=ease(seg(t,.21,1.29))
    # A three-quarter bus view shortens the projected wheelbase.
    sx=(.86 if carry else .44) if bus else 1.
    pivot=(L-(.86 if bus else .498))*sx
    angle=0 if carry else math.radians(15 if bus else 17)*k
    co,si=math.cos(angle),math.sin(angle)
    if carry:
        p=dict(legs or {})
        X=-L*sx/2
        Y=-1.065+p.get("root_y",0)
        p.update(motion_yaw=d*.24,lean=0.,arms_front=True,
                 reach={lab:(side*.236,Y+.016) for lab,side in zip("lr",(-1,1))})
    else:
        # Rotate about the far axle. Its tyre bottom stays exactly at y.
        X=.229+pivot*(1-co)+(base-R)*si
        Y=-R-pivot*si-(base-R)*co
        p=dict(motion_yaw=d*.75,root_y=.21*(1-k),lean=d*.05*(1-k),
               emo="focused",face_yaw=d*.69,arms_front=True,
               reach={lab:mx(d,(X+u*co,Y+u*si+.016)) for lab,u in zip(labs(d),(.015,.134))})
    p["palms"]="lr"
    def shadow(c):
        c.save();c.translate(x,y);c.scale(d*h,h)
        I.ell(c,X+L*sx*co/2,0,L*sx*.49,.052)
        c.set_source_rgba(.08,.05,.12,.23);c.fill()
        c.restore()
    def vehicle(c):
        c.save();c.translate(x,y);c.scale(d*h,h)
        c.translate(X,Y);c.rotate(angle);c.scale(sx,1)
        if bus:
            panel(c,0,-1.45,L,1.45,"ffbc29",.075)
            for j in range(12):
                u=.07+.517*j
                panel(c,u,-1.32,.462,.682,"243646")
                panel(c,u+.022,-1.296,.415,.625,"a5d9ed")
                _stroke(c,[(u+.085,-.747),(u+.205,-1.2)],C("eefbff"),.065,.36)
                panel(c,u+.017,-1.11,.423,.024,"425365")
            for v in (-.57,-.385):panel(c,0,v,L,.048,"382d32")
            panel(c,.08,-.292,.16,.109,"fff9cd")
            for j in range(2):
                u=1.077+.264*j
                panel(c,u,-1.338,.264,1.29,"2a3243")
                panel(c,u+.026,-1.306,.212,.695,"7db1cc")
                panel(c,u+.026,-.571,.212,.453,"648aa3")
            for j in range(8):
                panel(c,.18+.85*j,-1.418,.098,.051,"ff7735",.023)
            for j in range(6):
                panel(c,5.91,-.315+j*.035,.281,.016,"704339")
            panel(c,L-.092,-.566,.079,.19,"cf392e")
            _stroke(c,[(.092,-1.254),(.015,-1.254),(-.056,-1.15)],C("25232b"),.026)
            panel(c,-.093,-1.158,.079,.187,"383645",.024)
            panel(c,-.08,-1.143,.048,.152,"a6c1ce",.016)
        else:
            panel(c,.51,-.66,1.61,.58,"b9362c",.24)
            for u in (.618,1.337):panel(c,u,-.614,.658,.36,"bde8ed",.105)
            panel(c,0,-.346,L,.346,"ec5242",.103)
            panel(c,.028,-.268,.249,.109,"fff2cb",.045)
            panel(c,L-.176,-.25,.16,.118,"b71930")
            for u in (1.08,1.674):panel(c,u,-.28,.147,.034,"72343a")
            for u in (.618,1.337):
                _stroke(c,[(u+.16,-.383),(u+.274,-.579)],C("ffffff"),.056,.57)
            for u in (.797,1.308,1.897):
                _stroke(c,[(u,-.34),(u,-.085)],C("9c322f"),.008)
            panel(c,.547,-.416,.167,.096,"982f32",.04)
            panel(c,.56,-.412,.146,.069,"ff6655",.03)
        panel(c,0,-.061,L,.061,"393741")
        for u in ((.78,L-.86) if bus else (.576,L-.498)):
            c.save();c.translate(u,0);c.scale(1/sx,1);c.translate(-u,0)
            for size,col in ((1,"25232b"),(.62,"acb2ba"),(.29,"494a55")):
                I.ell(c,u,base-R,R*size,R*size);I.fill_line(c,C(col),.005)
            for j in range(6):
                a=j*math.pi/3
                I.ell(c,u+.446*R*math.cos(a),base-R+.446*R*math.sin(a),.015,.015)
                I.fill_line(c,C("515263"),.003)
            c.restore()
        if passengers:
            c.scale(1/h,1/h)
            passengers(h)
        c.restore()
    return move([ch(who,x,y,p,h/CA.height(who))],under=[vehicle,shadow],
                grip={lab:(x+h*u,y+h*v) for lab,(u,v) in p["reach"].items()})

def cane_trip(t,x,y,h,d=1,who="PIM",other="BEN"):
    scale=h/CA.height(who)
    H=scale*CA.height(other)
    k=ease(seg(t,.1,.46))
    X=x+d*.595*h
    p=stance(d,(.24,-.372),(.16,-.45),emo="smile",
             cane_end=(x+d*h*(.24+.382*k),y-h*(.012+.083*k)))
    m=fall(t-.37,X,y,H,-d,other)
    m["cast"].append(ch(who,x,y,p,scale))
    return m

from functools import partial
punch=partial(combat,kind="punch")
jab=partial(combat,kind="jab",who="KIP")
hook=partial(combat,kind="hook",who="KAP")
block=partial(combat,kind="block")
sumo_push=partial(combat,kind="sumo_push",who="TANK")
karate_kick=partial(combat,kind="karate_kick",who="STICKS")
get_up=partial(fall,reverse=True)
arm_wrestle_win=partial(wrestle,win=True)
arm_wrestle_lose=wrestle
lift_bus=partial(lift,bus=True)
lift_car=lift
carry_car=partial(lift,carry=True)
carry_bus=partial(lift,bus=True,carry=True)
MOVES={key:globals()[key] for key in (
    "arm_wrestle_win arm_wrestle_lose fall get_up lockers lift_bus lift_car carry_bus carry_car punch block sumo_push "
    "karate_kick jab hook cane_trip walk run talk cry hug phone").split()}


def heavy_walk(t,x,y,h,d=1,who="KRUSHER",fx=True):
    import lo_fx as FX
    m=walk(t,x,y,h,d,who,speed=.72,emo="focused")
    p=m["cast"][0]["pose"]
    period=(.92+.13*CA.BODY[who]["belly"])/.72
    age=t%(period/2)
    p["root_y"]+=.036*math.exp(-age*13)
    if fx:
        for px,_ in m["planted"][who].values():
            m["under"].append(lambda c,px=px: FX.dust_burst(c,px,y,h/2.2,age*2,.39))
    return m


def _power(t,x,y,h,d=1,who="KRUSHER",*,kind,fx=False):
    import lo_fx as FX
    k=ease(seg(t,.19,.53))
    p=dict(emo="angry",motion_yaw=0,face_yaw=d*.25,root_y=.032*math.sin(k*math.pi),
           ankles={"l":(-.15,-SOLE),"r":(.15,-SOLE)})
    if kind=="crack":
        squeeze=.012*math.sin(31*t)*k*(1-seg(t,.62,1))
        p["reach"]={lab:(s*(.31-.255*k),-.44-.076*k+s*squeeze) for lab,s in zip("lr",(-1,1))}
    elif kind=="stomp":
        rise=ease(seg(t,0,.31))*(1-ease(seg(t,.36,.53)))
        p["ankles"][labs(d)[1]]=(d*.175,-SOLE-.181*rise)
        p["root_y"]+=.046*math.exp(-12*max(0,t-.53))*k
        p.update(la=(-.86,-.81),ra=(.86,.81))
    else:
        flexing=kind=="flex"
        up=.49+k*(.94 if flexing else .47)
        bend=k*(1.97 if flexing else -.56)
        p.update(la=(-up,-bend),ra=(up,bend),mouth=0 if flexing else k)
    m=_still(who,x,y,h,p)
    if fx and kind=="stomp":
        m["under"].append(lambda c: FX.stomp_crack(c,x+d*h*.175,y,h/1.36,t-.53))
    if fx and kind=="flex":
        m["under"].append(lambda c: FX.flex_wave(c,x,y-.57*h,h,t-.45))
    return m


knuckle_crack=partial(_power,who="KRUSHER",kind="crack")
roar=partial(_power,who="KRUSHER",kind="roar")
stomp=partial(_power,who="TANK",kind="stomp")
flex=partial(_power,who="KAP",kind="flex")


def dash(t,x,y,h,d=1,who="STICKS",fx=True):
    import lo_fx as FX
    m=run(t,x,y,h,d,who,speed=1.32,sprint=True)
    p=m["cast"][0]["pose"]
    drive=math.cos(math.tau*(t*1.32/.46-.02))
    p["reach"]={lab:mx(d,(.264+s*.125*drive,-.566-s*.099*drive+p["root_y"]))
                for lab,s in zip(labs(d),(1,-1))}
    if fx:
        px=m["cast"][0]["x"]
        m["under"].append(lambda c: FX.dash_trails(c,px,y,h,t,d))
    return m


MOVES.update({key:globals()[key] for key in ("heavy_walk","knuckle_crack","roar","stomp","flex","dash")})
