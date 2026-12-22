"""No Look. All clocks in local seconds, positions in plate pixels."""
import math
import warnings
from filmkit.lib import K, M, A, SL, FX, OB, X, XF
import cast
import sets

line = K._line

def oval(c,x,y,w,h,col,edge=None,lw=.025):
    c.save()
    c.translate(x,y)
    c.scale(w,h)
    c.arc(0,0,1,0,math.tau)
    c.restore()
    K._rgb(c,col)
    c.fill_preserve()
    if edge:
        K._rgb(c,edge)
        c.set_line_width(lw)
        c.stroke()
    c.new_path()

def scar(c,th):
    points=[K._sph(a,b,1,th) for a,b in ((-.38,-.84),(-.27,-.91),(-.15,-.87))]
    if points[1][2]>0:
        line(c,[p[:2] for p in points],"a05144",.047)

def baby(c,r,t=0,shut=False,look=0,upper=False):
    """Front-on Dad. Ankles hug his chest, hands grip his hair. upper=True: only arms and head (see baby_behind)."""
    x,y,R=r["head"]
    c.save()
    c.translate(x,y)
    c.scale(R,R)
    gold,ink,skin="ffba49","65363a","efb389"
    for d in (() if upper else (-1,1)):
        line(c,[(d*.58,-.69),(d*1.15,.44),(d*.92,1.24)],ink,.45)
        line(c,[(d*.58,-.69),(d*1.15,.44),(d*.92,1.24)],gold,.39)
        oval(c,d*.94,1.31,.27,.19,"e8664d",ink)
    c.translate(0,.035*math.sin(t*4))
    if not upper:
        oval(c,0,-1.25,.76,.5,gold,ink)
    for d in (-1,1):
        line(c,[(d*.48,-1.37),(d*.73,-.86)],gold,.28)
        oval(c,d*.71,-.78,.18,.16,skin,ink)
        oval(c,d*.82,-2.04,.18,.22,skin,ink)
    oval(c,0,-2.08,.88,.82,skin,ink,.04)
    oval(c,0,-1.91,.81,.59,"f8c49b")
    c.move_to(-.19,-2.77)
    c.curve_to(.64,-3.13,-.21,-3.29,.06,-2.92)
    K._rgb(c,"703a24")
    c.set_line_width(.09)
    c.stroke()
    for d in (-1,1):
        a=d*.36
        oval(c,d*.56,-1.78,.16,.075,"ef917e")
        if shut:
            line(c,[(a-.22,-2.1),(a,-2.04),(a+.22,-2.1)],ink,.055)
        else:
            oval(c,a,-2.12,.29,.32,"fffefa",ink,.04)
            a+=look*.055
            oval(c,a,-2.13,.225,.265,"302338")
            oval(c,a,-2.04,.177,.14,"965d39")
            oval(c,a,-2.16,.158,.19,"231927")
            oval(c,a-.075,-2.25,.08,.08,"ffffff")
            oval(c,a+.09,-2.08,.04,.04,"ffffff")
    oval(c,0,-1.59,.25,.15,"ed765f",ink)
    oval(c,0,-1.48,.116,.14,"ffce58",ink)
    oval(c,0,-1.47,.064,.075,"ad4744")
    oval(c,0,-1.6,.085,.065,"fff6c7")
    c.restore()

def baby_behind(c,r,t=0,shut=False,look=0):
    """child="back": the baby sits in Dad's neck. Bottom behind his head, legs over his shoulders, hands in his hair."""
    x,y,R=r["head"]
    gold,ink,skin="ffba49","65363a","efb389"
    c.save()
    c.translate(x,y)
    c.scale(R,R)
    for d in (-1,1):
        leg=[(d*.60,.55),(d*.74,1.06),(d*.70,1.72)]
        line(c,leg,ink,.44)
        line(c,leg,gold,.38)
        oval(c,d*.70,1.88,.23,.20,"e8664d",ink)
    oval(c,0,-1.02,.74,.72,gold,ink)
    c.restore()
    # Dad's own head once more in front of the child's bottom (muted for motion QA: he is one person)
    mq=K._mq()
    rec=getattr(mq,"_rec",None) if mq else None
    if rec is not None:
        mq._rec=None
    c.save()
    c.rectangle(x-1.7*R,y-1.7*R,3.4*R,2.72*R)
    c.clip()
    try:
        K.draw(c,r["who"],r["x"],r["floor"],dict(r["pose"],no_shadow=True),t,r["h"]/K.height(r["who"]),outfit=r.get("outfit"),**(r.get("wear") or {}))
    finally:
        if rec is not None:
            mq._rec=rec
    c.restore()
    baby(c,r,t,shut,look,upper=True)

def costume(c,r,data,t=0,child=False,shut=False,look=0):
    x,y,R=r["head"]
    h=r["h"]
    if child=="back":
        baby_behind(c,r,t,shut,look)
    elif child:
        baby(c,r,t,shut,look)
    if r["who"]=="MAX":
        a,b=r["collar"]
        u,v=r["hip"]
        OB.mini_cam(c,a+.34*(u-a),b+.34*(v-b),h*1.15,on=data["recording"],rot=r["rot"])
    if r["who"]!="ALDER":
        return
    angle=r["rot"]+r.get("pose",{}).get("face_roll",0)
    OB.nightcap(c,x+.62*R*math.sin(angle),y-.62*R*math.cos(angle),4.05*R,rot=angle)
    if data["plaster"]:
        a,b=r["knees"]["l"]
        u,v=r["ankles"]["l"]
        pts=[(a+.15*(u-a),b+.15*(v-b)),(u,v)]
        line(c,pts,"776770",h*.084)
        line(c,pts,"fff9eb",h*.075)
        for k in (.33,.54,.75):
            line(c,[(a+k*(u-a)+j*h*.03,b+k*(v-b)+j*h*.006) for j in (-1,1)],"d7ccbf",h*.005)
    if data["crutch"]:
        a,b=r["hands"]["r"]
        m=(r["floor"]-b)/.72
        c.save()
        c.translate(a,b)
        c.rotate(-.18)
        OB.crutch(c,0,(r["floor"]-b)/math.cos(.18),m/math.cos(.18),at="tip")
        c.restore()
        oval(c,a,b,h*.027,h*.027,K.spec("ALDER")["skin"],"865949",h*.003)

def mask(c,x,y,m,needles=False,back=False):
    """Loose mask by centre. In a hand use hold=('sleep_mask','r')."""
    OB.sleep_mask(c,x,y,m,at="centre",view="back" if back else "front")
    if needles:
        for j in range(3):
            line(c,[(x+.108*m,y-.055*m),(x+(.137+.028*j)*m,y-(.145-.017*j)*m)],"264e38",m*.006)
        line(c,[(x+.083*m,y-.055*m),(x+.135*m,y-.046*m)],"dbac63",.012*m)

def umbrella(c,x,y,m,size,t):
    """Metres from the grip. Telescoping mast and a brief spring past full span."""
    k=max(0,min(1,t/.29))
    u=1-(1-k)**3+.065*math.sin(math.pi*k)
    span=(.5,1.,1.6,2.7)[size-1]
    r=.065+(span-.065)*u
    rim=.18+(.49+.30*span)*u
    rise=.89*(1-u)+(.15+.49*span)*u
    crown=rim+rise
    depth=.13*r*u
    ink="392339"
    c.save()
    c.translate(x,y)
    c.scale(m,-m)
    c.set_line_join(1)
    # Back hem and exposed stretchers.
    c.new_path()
    c.move_to(-r,rim)
    c.curve_to(-.85*r,rim+.65*rise,.85*r,rim+.65*rise,r,rim)
    K._rgb(c,"873146")
    c.fill()
    oval(c,0,rim,r,depth+.012,"873146",ink,.018)
    for i in range(-3,4):
        a=i/3
        pts=[(0,rim-.035),(r*a,rim-depth*math.sqrt(1-a*a))]
        line(c,pts,ink,.022)
        line(c,pts,"f7ac76",.009)
    shaft=.033+.01*span
    for col,w in ((ink,shaft+.022),("dda350",shaft),("fff0bc",shaft*.32)):
        line(c,[(0,0),(0,crown+.07)],col,w)
    for h in (rim-.045,.085):
        line(c,[(-shaft,h),(shaft,h)],ink,.043)
        line(c,[(-shaft,h),(shaft,h)],"ffc960",.021)
    hook=[(0,.06),(0,-.105),(-.018,-.14),(-.066,-.15),(-.095,-.12),(-.095,-.087)]
    line(c,hook,ink,.077)
    line(c,hook,"ce5940",.049)
    line(c,hook,"ffa25a",.015)

    # Each gore shares its two curved seams with its neighbours.
    def seam(a):
        end=rim+depth*(1-a*a)
        return (0,crown),(a*r*.56,crown),(a*r*.95,end+rise*.62),(a*r,end)

    stops=(-1,-.84,-.49,-.17,.17,.49,.84,1)
    for a,b,col in zip(stops,stops[1:],("bb3445","ffcf77","fc5547","fff1b8",
                                         "ef413f","ffcf77","b82a45")):
        top,p,q,left=seam(a)
        _,s,v,right=seam(b)
        c.new_path()
        c.move_to(*top)
        c.curve_to(*p,*q,*left)
        dip=.12*r*(b-a)*3
        c.curve_to(left[0]+(b-a)*r*.25,left[1]+dip,
                   right[0]-(b-a)*r*.25,right[1]+dip,*right)
        c.curve_to(*v,*s,*top)
        K._rgb(c,col)
        c.fill_preserve()
        K._rgb(c,ink)
        c.set_line_width(.008+.011*u)
        c.stroke()
    for a in stops:
        oval(c,*seam(a)[-1],.009+.014*u,.021,"ffd170",ink,.009)
    oval(c,0,crown+.035,.045,.048,"ffbe50",ink,.016)
    c.restore()

def _omar_grip(c,r,hand,size,t):
    x,y=r["hands"][hand]
    m=K.PPM*r["h"]/K.height("OMAR")
    umbrella(c,x,y,m,size,t)
    # The curled fingers occlude the shaft at the rig's wrist target.
    oval(c,x,y,.051*m,.047*m,K.spec("OMAR")["skin"],"603533",.009*m)

def cat(c,x,y,m,masked=False,look=0,col="e5a059",eyes=False):
    c.save()
    c.translate(x,y)
    c.scale(1.32,1)
    OB.cat(c,0,0,m,mask=masked and not eyes,look=look,col=col)
    if masked and eyes:                                   # the two felt-tip eyes of Rosie's mask
        OB.sleep_mask(c,0,-.348*m,.92*m,at="centre",eyes=True)
    c.restore()

def plate(c,x,y,m,state="full"):
    """Centre of plate. Keep the raisin biscuit in place across the theft."""
    ben=state=="ben"
    OB.plate(c,x-.16*m,y+.005*m,m,at="grip",label="BEN" if ben else "FOR THE WIND",
             count=3 if ben else 0,chocolate=ben)
    if ben:
        return
    if state=="soaked":
        oval(c,x,y-.034*m,.13*m,.042*m,"bd8254")
        for j in range(7):
            oval(c,x+(.032*j-.094)*m,y-(.03+.011*math.sin(j*4))*m,.013*m,.008*m,"f0b776")
        return
    for j in ([1] if state=="gone" else [1,-1]):
        a,b=x+j*.052*m,y-.033*m
        oval(c,a,b,.045*m,.034*m,"edb161" if j>0 else "814631","583222",.003*m)
        for k in range(5):
            oval(c,a+.026*m*math.sin(k*1.26),b+.017*m*math.cos(k*1.26),.005*m,.005*m,"482924")

def spoons(c,r):
    for hand,d in zip("lr",(-1,1)):
        OB.spoon(c,*r["hands"][hand],r["h"]*K.PPM/K.height(r["who"]),rot=d*.45)

def puddings(c,x,y,m):
    for d in (-1,1):
        OB.bowl(c,x+d*.14*m,y,m,view="pudding",at="base")

def label(c,x,y,w,h,text,col="ffffff"):
    c.select_font_face("DejaVu Sans",0,1)
    c.set_font_size(h)
    c.set_font_size(h*min(1,w/max(.01,c.text_extents(text)[2])))
    a,b,u,v,*_=c.text_extents(text)
    c.move_to(x-a-u/2,y-b-v/2)
    K._rgb(c,col)
    c.show_text(text)

def poster(c,x,y,m):
    c.save()
    c.translate(x,y)
    c.rectangle(-.25*m,-.35*m,.5*m,.7*m)
    K._rgb(c,"ffe8a4")
    c.fill()
    OB.hot_air_balloon(c,0,.29*m,.033*m)
    label(c,0,-.25*m,.45*m,.091*m,"SKY FESTIVAL","673048")
    c.restore()

def screen(state,t=0,video=None):
    """OB.phone / tv screen callback. video(c,w,h,t) stays inside the glass."""
    def paint(c,w,h):
        c.save()
        c.rectangle(0,0,w,h)
        c.clip()
        K._rgb(c,"06070c" if state=="black" else "211931")
        c.paint()
        if state=="video" and video is None:
            accident(c,w,h,t)
        if video:
            c.save()
            video(c,w,h,t)
            c.restore()
        title,number={"prove":("PROVE IT","2,000,000"),"watch":("WATCHING NOW: 1",""),
                      "black":("40,000,000","BEST THING I NEVER SAW"),"video":("","")}[state]
        if state=="prove":
            line(c,[(.12*w,.34*h),(.88*w,.34*h)],"e64b49",.24*h)
        label(c,w*.5,h*(.71 if state=="black" else .34),.9*w,.18*h,title)
        label(c,w*.5,h*(.89 if state=="black" else .68),.9*w,.18*h,number,"ffdc83")
        if state in ("video","black"):
            y=h*(.57 if state=="black" else .88)
            line(c,[(w*.07,y),(w*.93,y)],"525062",.017*h)
            line(c,[(w*.07,y),(w*(.08+.84*(t%6)/6),y)],"ec4747",.017*h)
        c.restore()
    return paint

def rope(c,x,y,m,threads=3,h=2):
    """Suspension rope from top. Expose the remaining strands for the countdown."""
    if threads not in range(4):
        raise ValueError("0..3 intact strands")
    end=y+m*h
    a,b=end-.29*m,end-.13*m
    for lo,hi in ((y,a),(b,end)):
        line(c,[(x,lo),(x,hi)],"714534",.062*m)
        line(c,[(x,lo),(x,hi)],"d79a55",.053*m)
        for i in range(int((hi-lo)/(.044*m))):
            v=lo+.044*m*i
            line(c,[(x-.018*m,v+.024*m),(x+.018*m,v)],"ffe7ab",.009*m)
    for i in range(3):
        u=x+(i-1)*.021*m
        if i<threads:
            line(c,[(u,a),(u,b)],"ffd884",.009*m)
        else:
            for v,d in ((a,1),(b,-1)):
                line(c,[(u,v),(u+.026*m,v+.032*d*m)],"c58a53",.009*m)

def face(who,over=None,mask=None,shut=False,wind=0,t=0):
    def apply(p):
        q=dict(over(p) if callable(over) else over or {})
        if shut:
            q["blink"]=1.
        if mask is not None:
            q.update(X.wear_mask({**p,**q},up=mask))
        if who in ("BEN","LBEN"):
            def detail(c,th):
                scar(c,th)
                if wind:
                    c.save()
                    c.scale(wind,1)
                    k=.09*math.sin(13*t)
                    for i in range(3):
                        y=-.89+i*.13
                        K._poly(c,[(-.42,y-.14),(-1.23+i*.09,y+k-.09),(-.64,y+.18)],"5b3524")
                    c.restore()
            q["head_overlay"]=X.overlay({**p,**q},detail)["head_overlay"]
        return q
    return apply

def stream(c,r,d,t):
    """Wind lifts the trailing hem. Keep the rig's own two cords."""
    x,y=r["hip"]
    h=r["h"]
    c.save()
    c.translate(x,y)
    c.rotate(r["rot"])
    c.scale(h*d,h)
    lift=.015*math.sin(12*t)
    K._poly(c,[(-.064,-.080),(-.117,-.043),(-.155,lift),(-.055,-.008)],
            "2469c0","164787",.004)
    line(c,[(-.133,lift-.009),(-.08,-.026)],"5795dd",.004)
    c.restore()

def debris(c,x,y,h,t,d):
    for i in range(8):
        age=(i*.381+t*.68)%1
        c.save()
        c.translate(x-d*h*(.56+age*1.08),y+h*(.19*math.sin(i*9+age*5)+age**2*.29))
        c.rotate(i+age*10)
        a=h*.033*math.sin(math.pi*age)
        if i%3 and a>0:
            oval(c,0,0,a,a*.42,"c4a03a" if i%2 else "91ac46")
        else:
            K._poly(c,[(-a,-a),(a,-.7*a),(a,a),(-a,.6*a)],"ffefd3")
        c.restore()

class WatcherWarning(UserWarning):
    pass

def no_watchers(shot,seconds=None):
    """Check the current Frame's declared blocking, including external layers."""
    if not isinstance(shot,Frame):
        from filmkit import core
        frames=range(shot.start,shot.stop) if seconds is None else [shot.start+round(seconds*core.FPS)]
        with warnings.catch_warnings(record=True) as seen:
            warnings.simplefilter("always",WatcherWarning)
            for index in frames:
                if not shot.start<=index<shot.stop:
                    raise ValueError("outside shot")
                core.render_frame(index,shot,qa_preview=True)
        hits=list(dict.fromkeys(str(w.message) for w in seen if w.category is WatcherWarning))
        for message in hits:
            warnings.warn(message,WatcherWarning,stacklevel=2)
        return hits
    hits=[]
    for who,x,d,closed in shot.eyes:
        if shot.flying is not None and not closed and (shot.flying-x)*d>=0:
            hits.append(who)
            warnings.warn(f"{shot.id}: {who} can see flying Ben",WatcherWarning,stacklevel=2)
    return hits

class Frame:
    """Wrap a filmkit Scene. Scene still owns depth sorting and dialogue."""
    def __init__(self,s,switch=.45,live=None):
        self.live=live
        self.s=s
        self.id=s.shot.line["id"]
        self.t=s.u
        self.data=cast.state(self.id,self.t,switch)
        self.flying=None
        self.eyes=[]

    def __enter__(self):
        return self

    def __exit__(self,exc,*args):
        if exc is None:
            if self.flying is not None and self.s.stage.startswith("nl_fest_"):
                sea=sets.fest.get(self.s.stage).sea()
                options=self.live or {}
                cues=options.get("crowd") or "look"
                if sea and cues!="none" and sea.eyes_open(self.t,cues,options.get("solo",())):
                    self.watch("festival crowd",0)
                if self.s.stage.startswith("nl_fest_tower") and cues not in ("shut","shutsmile"):
                    self.watch("tower crowd",0)
            if self.flying is not None and self.s.stage.startswith("nl_hall"):
                from nl_places_hall import cue
                opts=(self.live or {}).get("extra",{})
                eyes=opts.get("eyes","shut" if "+air" in self.s.stage else "open")
                few=opts.get("few")
                # Include every change inside the audience's .05–.8 second reaction window.
                lags=[.05,.8]
                if not isinstance(eyes,str):
                    lags.extend(self.t-a for a,_ in eyes if .05<self.t-a<.8)
                peek=any(cue(eyes,self.t,k)!="shut" for k in lags)
                if opts.get("audience",True) and (peek or few and few[1] and few[0]!="shut"):
                    self.watch("hall audience",0)
            no_watchers(self)
            if self.live is not None:
                sets.live(self.s,**self.live)

    def watch(self,who,x,d=0,closed=False):
        self.eyes.append((who,x,d,closed))

    def on(self,who,move="idle",at="center",d=1,*,shut=False,mask=None,
           child=False,baby_shut=False,look=0,over=None,after=None,side=None,**kw):
        x,y=self.s.xy(at)
        if who not in ("BEN","LBEN"):
            self.watch(who,x,d,shut or mask==0 or move=="eyes_shut")
        if who=="MAX":
            self.watch("chest lens",x,d,not self.data["recording"])
        if who=="CAMERAMAN":
            self.watch("TV lens",x,d,kw.pop("lens_down",False))
        if child:
            self.watch("BABY",x,look,baby_shut)
            over={**(over or {}),"motion_yaw":0,"face":0}
        def finish(c,r):
            costume(c,r,self.data,self.t,child,baby_shut,look)
            r["d"]=side or d
            if after:
                after(c,r)
        self.s.on(who,move,at,d,over=face(who,over,mask,shut),after=finish,**kw)

    def seat(self,who,seat,move="sofa",d=1,shut=False,mask=None,over=None,**kw):
        x=SL.seat(self.s.stage,seat)["x"]
        if who not in ("BEN","LBEN"):
            self.watch(who,x,d,shut or mask==0)
        if who=="MAX":
            self.watch("chest lens",x,d,not self.data["recording"])
        def after(c,r):
            costume(c,r,dict(self.data,crutch=False),self.t)
            r["d"]=d
        self.s.seat(who,move,seat,d=d,over=face(who,over,mask,shut),after=after,**kw)

    def walk(self,who,start,end,t0=0,shut=False,over=None,**kw):
        w=self.s.walk(who,start,end,t0,over=face(who,over,shut=shut),
                      after=lambda c,r:costume(c,r,self.data,self.t),**kw)
        x=w.at(self.t)[0]
        if who not in ("BEN","LBEN"):
            self.watch(who,x,w.d,shut)
            if who=="MAX" and self.data["recording"]:
                self.watch("chest lens",x,w.d)
        return w

    def umbrella(self,at,size=None,begin=0.,d=1):
        def open_it(c,r):
            _omar_grip(c,r,hand,size or self.data["umbrella"],self.t-begin)
        hand=M.lead(d)[0]
        self.on("OMAR",at=at,d=d,after=open_it,
                over=lambda p:{"reach":{**p.get("reach",{}),hand:(d*.245,-.58)}})

    def dialogue(self,left,right):
        for (w,p),d in zip((left,right),(1,-1)):
            self.on(w,"talk" if self.s.shot.line["who"]==w else "idle",p,d,side=d)

    def crowd(self,marks,state="closed",delay=.08,d=1):
        for i,at in enumerate(marks):
            u=self.t-delay*i
            move={"closed":"eyes_shut","open":"idle","mean":"flap","thanks":"flap_slow"}[state]
            self.on(cast.TOWN[i%len(cast.TOWN)],move if u>=0 else "idle",at,d,
                    shut=state=="closed" and u>=0,t=max(0,u)+i*.37)

    def cat(self,at,masked=False,look=0,**kw):
        x,y=self.s.xy(at)
        self.watch("cat",x,look,masked)
        self.s.put(y,lambda c:cat(c,x,y,self.s.scale(y)*K.PPM,masked,look,**kw))

    def lens(self,at,on=True,d=0):
        x,y=self.s.xy(at)
        self.watch("mini lens",x,d,not on)
        self.s.put(y,lambda c:OB.mini_cam(c,x,y,self.s.scale(y)*K.PPM,on=on))

    def fly(self,mode,start,end=None,*,who="BEN",passenger="ROSIE",ground=None,
            d=1,seconds=None,metres=1.,leaves=True,mask=None):
        """Position is airborne foot anchor, except lift_off starts on ground."""
        s,t=self.s,self.t
        x,y=s.xy(start)
        depth=ground if ground is not None else y
        scale=s.scale(depth)
        h=K.height(who,scale)
        if end is not None:
            if mode=="drop":
                raise ValueError("drop is vertical, use metres for distance")
            a,b=s.xy(end)
            u=min(1,t/(seconds or s.length))
            d=1 if a>x else -1 if a<x else d
            x,y=x+(a-x)*u,y+(b-y)*u
        pair=mode in ("hands","carry")
        if mode!="drop" and (mode!="lift_off" or t>.62):
            self.flying=x
        def draw(c):
            if leaves and mode in ("glide","hands","carry"):
                debris(c,x,y-h*.46,h,t,d)
            over=face(who,wind=d if self.flying is not None else 0,t=t)
            if pair:
                covered=passenger.endswith("ROSIE") if mask is None else mask
                if mode=="carry":
                    rigs=_carry(c,x,y,t,d,scale,who,passenger,covered,over)
                else:
                    rigs=A.pair(c,"fly_hands",x,y,t,d,scale,who=(who,passenger),mask=covered,
                                over={who:over,passenger:face(passenger,shut=not covered)})
                for name in (who,passenger):
                    s.rigs[name]=rigs[name]
                    costume(c,rigs[name],self.data,t)
            else:
                kw={}
                if mode=="glide":
                    p=M.pose(mode,t,d,who)
                    p.update(_long=(),reach={M.lead(d)[0]:(d*.18,-.46),M.lead(d)[1]:(-d*.15,-.5)})
                    kw["p"]=p
                if mode=="lift_off":
                    kw["h"]=metres*scale*K.PPM/h
                if mode=="drop" and t>=X.drop_time(metres):
                    r=M.draw(c,"face_down",who,x,y+metres*scale*K.PPM,t-X.drop_time(metres),d,scale,over=over)
                else:
                    r=M.draw(c,mode,who,x,y,t,d,scale,over=over,travel=mode!="glide",**kw)
                s.rigs[who]=r
            if self.flying is not None:
                stream(c,s.rigs[who],d,t)
        s.put(depth,draw)

def eyelid(c,t,night=0):
    c.save()
    FX.eyelid(c,0,0,t,night=night)
    c.restore()

def eye(c,t,kind="human"):
    def reflection(ctx,r):
        M.draw(ctx,"glide","BEN",0,.5*r,t,1,1.3*r/K.height("BEN"),travel=False,over=face("BEN"))
    c.save()
    FX.eye_insert(c,0,0,t,kind=kind,inside=reflection)
    c.restore()

def frame(key,*people,size="medium"):
    key=sets.stage(key)
    bounds=[]
    for name,p in people:
        x,y=SL.marks(key)["stand"][p] if isinstance(p,str) else p
        h=K.height(name,SL.ppm(key,y)/K.PPM)
        bounds.append((x-.34*h,x+.34*h,y-1.15*h,y+{"full":.13,"medium":-.38,"close":-.62}[size]*h))
    a,b,u,v=[fn(col) for fn,col in zip((min,max,min,max),zip(*bounds))]
    return ((a+b)/2,(u+v)/2,min(1680/(b-a),938/(v-u)))

def cut(key,action,view="medium",size="medium",dlg=False):
    from filmkit.chapters import beat
    return beat(sets.stage(key),view,action,size,dlg)

# Import these two actions and move into ONE chapter. Both lines refer to them.
def stage_ots(s):
    t=s.u
    def paint(c):
        r=K.draw(c,"BEN",955,1660,M.pose("idle",t,1,"BEN"),t,2.8,view="back")
        s.rigs["BEN"]=r
    s.put(1660,paint)

def stage_mic(s):
    def grip(c):
        k=min(1,s.u/.45)
        k=k*k*(3-2*k)
        line(c,[(260,1110),(945,830),(1155,714)],"193e76",175)
        line(c,[(260,1110),(945,830),(1155,714)],K.BLUE,158)
        oval(c,1197,700,101,84,"f2c9a4","814632",6)
        OB.mic(c,1250,690,2270,at="grip",rot=.18)
        for i in range(4):
            y=638+39*i
            x=1273-7*i
            pts=[(x+43,y+12),(x+10,y),(x-90+180*(1-k),y-54*(1-k))]
            line(c,pts,"944d39",44)
            line(c,pts,"f6cea7",37)
        line(c,[(1140,685),(1162,631),(1220,610)],"8c4c37",58)
        line(c,[(1140,685),(1162,631),(1220,610)],"ffdab2",49)
    s.put(1800,grip)

def repeats():
    return [cut("festival:night+ots","stage_ots",(1200,675,.84),"wide"),
            cut("festival:night+ots","stage_mic",(1210,620,1.64),"close")]

def move(camera,shot,u):
    if shot.action in ("stage_ots","stage_mic"):
        x,y,z=shot.camera
        return dict(camera,cx=x,cy=y,z=z*(1+.025*u))
    return camera

def overlay(c,shot,u,t,camera,*,inserts=None,close=(),open_=()):
    if shot.action in (inserts or {}):
        eye(c,u,inserts[shot.action])
    if shot.action in close:
        eyelid(c,.4+u-shot.duration)
    if shot.action in open_:
        eyelid(c,.4+u)

def _carry(c,x,y,t,d,scale,hero,passenger,covered,over):
    """Place Ben beside the passenger. Re-solve the grip for different head sizes."""
    a,b=M.lead(d)
    h=K.height(hero,scale)
    p=M.pose("hover",t,d,passenger)
    p.update(motion_yaw=d*.24,face_yaw=d*.36,blink=1.,_rot=d*.10,
             reach={a:(d*.25,-.57),b:(-d*.24,-.55)})
    if covered:
        p=X.wear_mask(p)
    y-=.03*h*math.sin(math.tau*t/3)
    target=M.probe(passenger,x,y,p,t,scale)
    hands={a:A.on_body(target,d,.076,.038),b:A.on_body(target,d,.076,-.083)}
    u,v=A.on_body(target,d,.076,0)
    q=M.pose("glide",t,d,hero,emo="focused")
    q.update(_rot=-d*.14,face_roll=d*.12,face_yaw=d*.56,_long=())
    q.update(over(q))
    hx,hy=A.at_shoulder(hero,u-d*.264*h,v-.11*h,q,scale)
    q=A.touch(q,hero,hx,hy,scale,**hands)
    r=A._out(c,t,scale,[(hero,hx,hy,q),(passenger,x,y,p)])
    M.redraw_arm(c,hero,r[hero],b)
    return r

def accident(c,w,h,t):
    """The night-camera clip on Max's phone, cropped to the two fallen figures."""
    scale=min(w/600,h/395)
    c.save()
    c.translate(w*.55,h*.78)
    c.scale(scale,scale)
    K._rgb(c,"173634")
    c.paint()
    for i in range(35):
        x,y=(i*137)%532-266,(i*67)%155-100
        line(c,[(x-4,y-7),(x,y),(x+3,y-10)],"285247",3)
    r=M.draw(c,"lie_back","ALDER",15,0,t,1,.94,thumb=False,over={"emo":"sad"})
    costume(c,r,cast.state("c04_n5"))
    M.draw(c,"face_down","BEN",12,-77,t,1,.9,over=face("BEN"))
    K._rgb(c,"31b380",.27)
    c.paint()
    c.restore()

def _check(command):
    """Standalone smoke test. No timeline or chapter writes, no worker pool."""
    from pathlib import Path
    from types import ModuleType
    from filmkit import film, core, timeline
    from PIL import Image
    import re

    here=Path(__file__).resolve().parent
    film.load(here,"/tmp/nolook-kit-check")
    SL.R.CACHE=Path("/tmp/nlkcache")
    if command=="sets":
        keys=sorted(set(re.findall(r"^\| c\S+ \| (\S+) \|",(here/"storyboard.md").read_text(),re.M)))
        for key in keys:
            real=sets.stage(key)
            assert sets.stage(real)==real,real
            im=sets.bake(key)
            assert im.mode=="RGB" and im.size==(2400,1350),key
            assert SL.marks(real)["stand"],real
            print(key,real,flush=True)
            SL._bake.cache_clear()
            SL.R._stack.cache_clear()
        print(len(keys),"keys. Stand-ins",sorted(sets.MISSING))
        return
    if command not in ("examples","qa"):
        raise SystemExit("usage: python3 nl_kit.py sets|examples|qa")
    from filmkit import chapters
    m=ModuleType("kit_examples")
    source=(here/"KIT.md").read_text().split("```python",1)[1].split("```",1)[0]
    exec(compile(source,"KIT.md","exec"),vars(m))
    chapters.CH[:]=[m]
    chapters.AIR.update(m.AIR)
    assert len(m.CUTS)==10
    if command=="qa":
        warnings.simplefilter("error",WatcherWarning)
        import motionqa as mq
        import motionqa_cfg as cfg
        mq.install(cfg)
    page=Image.new("RGB",(1440,2025))
    hits=[]
    for i,(lid,[b]) in enumerate(m.CUTS):
        key,cam,size,action,dlg=b
        _,_,who,txt=cast.L[cast.ORDER[lid]]
        data=dict(id=lid,text=txt,who=who if dlg else "",t0=0.,t1=1.9,
                  words=list(timeline.estimated_words(txt,0.,1.9)))
        shot=core.Shot(lid+"_01",data,0,round(2*core.FPS),key,cam,size,action,0,dlg)
        if command=="qa":
            records=[]
            for index in range(shot.stop):
                mq.begin(index,shot)
                core.render_frame(index,shot,qa_preview=True)
                records.append(mq.end())
            hits.extend(mq.analyse(records,[shot],cfg,stride=1))
        else:
            im=core.render_frame(round(core.FPS*1.32),shot)
            page.paste(im.resize((720,405)),(i%2*720,i//2*405))
        print(lid,action,key,flush=True)
        core.background.cache_clear()
        SL._bake.cache_clear()
        SL.R._stack.cache_clear()
    if hits:
        raise SystemExit(str(hits[:10]))
    if command=="examples":
        page.save(here/"assets"/"kit_examples.jpg",quality=91)

if __name__=="__main__":
    import sys
    sys.modules["nl_kit"]=sys.modules[__name__]
    _check(sys.argv[1] if len(sys.argv)>1 else "examples")
