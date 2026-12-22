"""Tuesday. No purple-world motion except the running boy and his contact props."""
import math
from filmkit.lib import M,K,FX,OB,A
import lp_kit as q
from lp_kit import Frame,cut,label,line,oval,poly,rect,INK,WHITE,GOLD,CRIM

STILL,NIGHT,HALL,FIRE="street:stop","street:night","hall:night","warehouse:night"
CUTS=[]
AIR=set()
WAIVE={}
NEW_TIME=set()


def ease(x):
    x=min(1.,max(0.,x))
    return x*x*(3-2*x)


def glow(c,x,y,r,col,a):
    """Soft light: one smooth gradient, no rings."""
    g=q.cairo.RadialGradient(x,y,0,x,y,r)
    rgb=q.R.I.C(col)
    for k in range(9):
        g.add_color_stop_rgba(k/8,*rgb,a*(1-k/8)**2)
    c.save()
    c.new_path()
    c.arc(x,y,r,0,math.tau)
    c.set_source(g)
    c.fill()
    c.restore()


def tree(c):
    """A street tree with one long branch for the cat."""
    bark,light,dark="8a5a3c","a87450","5f3d2a"
    trunk=[(1856,1052),(1893,1000),(1899,800),(1880,752),(1800,731),(1668,722),(1666,704),(1800,700),(1890,694),(1884,520),
           (2010,520),(1996,700),(1992,980),(2046,1052),(1985,1040),(1950,1058),(1915,1040)]
    poly(c,trunk,bark,6)
    line(c,[(1980,560),(1974,990)],dark,14,.45)
    line(c,[(1918,560),(1922,960)],light,9,.8)
    line(c,[(1690,711),(1800,712),(1880,722)],light,5,.8)
    for x,y in ((1935,850),(1956,920),(1940,640)):
        line(c,[(x-12,y),(x,y-7),(x+13,y)],dark,4)
    oval(c,1946,770,13,19,dark,3)
    blobs=((1700,520,118),(2190,540,130),(1830,460,150),(2060,455,158),(1945,400,170),(1770,600,82),(2120,622,92),(1950,590,96))
    for x,y,r in blobs: oval(c,x,y,r+6,r*.86+6,INK,0)
    for x,y,r in blobs: oval(c,x,y,r,r*.86,"4f8a42",0)
    for x,y,r in blobs: oval(c,x-r*.12,y-r*.16,r*.78,r*.62,"6aa650",0)
    for x,y,r in blobs: oval(c,x-r*.25,y-r*.32,r*.36,r*.24,"93c86c",0)
    for x,y in ((1682,682),(1720,690),(1752,684)):
        oval(c,x,y,20,12,"6aa650",3)


def keys(c,x,y):
    """Two door keys on a ring, held by the ring."""
    for ang,col in ((.42,"d9a02c"),(-.22,"ffcb45")):
        c.save()
        c.translate(x,y+20)
        c.rotate(ang)
        for w,k in ((6,INK),(0,col)):
            line(c,[(0,12),(0,58)],k,7+w)
            line(c,[(0,46),(13,46)],k,6+w)
            line(c,[(0,57),(15,57)],k,6+w)
        oval(c,0,8,14,13,col,3)
        oval(c,0,6,5,5,INK,0)
        c.restore()
    c.save()
    c.new_path()
    c.arc(x,y+9,13,0,math.tau)
    for w,col in ((8,INK),(4,"e6e9ee")):
        c.set_source_rgb(*q.R.I.C(col))
        c.set_line_width(w)
        c.stroke_preserve()
    c.new_path()
    c.restore()


LIT=((567,87,72,123),(691,87,72,123),(940,87,72,123),(567,341,72,87),(816,341,72,87),
     (1154,178,72,90),(1402,178,72,90),(1277,341,72,87),(1525,341,72,87),(2240,341,72,87))


def street_lights(f):
    """People are at home: some windows are lit, and the lamps leave warm pools on the pavement."""
    def windows(c):
        for x,y,w,h in LIT:
            glow(c,x+w/2,y+h/2,150,"ffc864",.34)
            rect(c,x+4,y+4,w-8,h-8,"ffd98a",.95)
            rect(c,x+w/2-2,y+4,4,h-8,"8a6a4c",.9)
    def pools(c):
        for x,y,r in ((1915,690,260),(640,1035,330),(1240,1035,330),(1840,1035,330)):
            c.save(); c.translate(x,y); c.scale(1,.26)
            glow(c,0,0,r,"ffd58a",.62); c.restore()
    f.still.append((300,windows))
    f.still.append((700,pools))


def tabby(s):
    with Frame(s) as f:
        f.still.append((1040,tree))
        k=ease(s.u/.87)
        f.on("BEN","jog",(1580,1050),over=dict(look=(.8,-.64),
             reach={"r":(.34-.045*k,-.81-.112*k),"l":(-.25,-.40-.05*ease(s.u-1))}))
        def lift(c):
            x,y=s.rigs["BEN"]["hands"]["r"]
            OB.cat(c,x+18,y+21,202,at="base")
            x,y=s.rigs["BEN"]["hands"]["l"]
            keys(c,x,y)
        f.movers.append((1051,lift))


def spectacles(s):
    with Frame(s,extra=dict(tram=False)) as f:
        street_lights(f)
        f.on("HOTDOG","shrug",(1435,1000),-1,over=dict(emo="shock",look=(-.7,.2)))
        def specs(c):
            a,b,r=s.rigs["HOTDOG"]["head"]
            y=b-.92*r
            line(c,[(a-r,y),(a+r,y)],INK,7)
            for i in (-1,1):
                oval(c,a+.43*r*i,y,.35*r,.26*r,"cde9ea",5)
                line(c,[(a+.43*r*i-7,y+7),(a+.43*r*i+3,y-7)],WHITE,5)
        f.still.append((1001,specs))
        f.on("BEN","jog",(1250,1032),over=dict(look=(.8,-1),emo="tired",
             reach={"r":(.295,-.89-.066*ease((s.u-1.45)*2))}))


def mileage(s):
    with Frame(s,extra=dict(tram=False)) as f:
        street_lights(f)
        f.movers.append((950,lambda c:q.Effects.run_line(c,180,727,s.u+.3,11,
            ((0,0),(1910,32),(210,134),(1910,248)),dur=2.14,night=1)))


CUTS.append(("c06_n1",[cut(STILL,"tabby",(1680,807,1.75),"full"),
    cut(STILL,"spectacles",(1360,611,2.76)),cut(NIGHT,"mileage",(1200,694,.91),"wide")],
    [("A man",.28),("You run",.74)]))


def alarm(s):
    t=s.u
    with Frame(s,extra=dict(siren=True)) as f:
        at=q.LP.high(HALL,"step2")
        f.on("BEN","sad_sit",at,seat=at["seat"],hold=("radio","r","on"),
             over=dict(emo="sad" if t<2 else "shock",blink=1-ease((t-2.05)*5),look=(.65,.9),face_yaw=.62))
        def pulse(c):
            if t>1.28:
                x,y=s.rigs["BEN"]["hands"]["r"]
                glow(c,x,y-20,300,"ffbb48",.42+.14*math.sin(t*13))
        f.movers.append((1300,pulse))


def helmet(f):
    def draw(c):
        x,y=1590,652
        oval(c,x,y-14,28,24,"dc3b39",3)
        line(c,[(x-36,y),(x+36,y)],INK,11)
        line(c,[(x-36,y),(x+36,y)],"e44536",7)
        label(c,"17",x,y-10,22,WHITE)
    f.still.append((655,draw))


SOFT=dict(soft=True)


def stairs(c,t,pile=False):
    """Inside the burning door: the stairs break and drop. t = seconds since the first step gives way."""
    (x0,y0),(x1,y1)=q.LP.pt(FIRE,2.3,14.75,4),q.LP.pt(FIRE,7.7,14.75,0)
    c.save()
    c.rectangle(x0,y0,x1-x0,y1-y0)
    c.clip()
    glow(c,(x0+x1)/2,y1-20,430,"ff8a34",.85)
    n=9
    dx,dy=(x1-x0)/n,(y1-y0)/n
    for i in range(n):
        late=t-.09*(n-1-i)
        fall=0 if late<0 else 640*late*late
        rest=y1-6-(i*37%4)*13                      # where the broken step comes to lie
        x=x0+i*dx
        y=y1-(i+1)*dy*.98
        down=min(y+fall,rest)
        k=0 if down==y else min(1,(down-y)/max(1,rest-y))
        c.save()
        c.translate(x+dx/2,down)
        c.rotate((.9 if i%2 else -.7)*k)
        poly(c,[(-dx*.62,-7),(dx*.62,-7),(dx*.62,9),(-dx*.62,9)],"3a2530",3)
        c.restore()
        if late<0:
            line(c,[(x,y),(x,y-46)],"3a2530",6)
            if i<n-1: line(c,[(x,y-46),(x+dx,y-46-dy*.98)],"3a2530",7)
    c.restore()


def depot(s):
    with Frame(s,extra=SOFT) as f:
        helmet(f)
        t=s.u-1.0
        f.still.append((640,lambda c:stairs(c,t)))
        if 0<t-.55<.9:
            f.still.append((650,lambda c:FX.dust(c,1680,648,t-.55,330,col="8d6f6a")))


CUTS.append(("c06_n2",[cut(HALL,"alarm",(795,680,2.24)),cut(FIRE,"depot",(1330,500,1.25),"wide")],
             [("A warehouse",.54)]))


def failing(s):
    t=s.u
    clock=q.LP.Clock([(1.28,None)],[(3.01,.105),(3.47,.08)])
    with Frame(s,clock,snap_at=(1130,810)) as f:
        street_lights(f)
        # Leave the pavement and break into a struggling jog as the stops shorten.
        if t<1.55:
            f.on("BEN","run",(470,1020),path=True,trail=True)
        else:
            x=470+K.height("BEN",q.mark(NIGHT,(470,1020))["scale"])*M.pose("run",1.55)["travel"]
            f.on("BEN","jog_tired",(x,1020),over=dict(emo="sad",mouth=.7))


def soles(s):
    t=s.u
    clock=q.LP.Clock([(-1,.52)])
    with Frame(s,clock,snap_at=(1610,995)) as f:
        street_lights(f)
        if t<.52:
            f.on("BEN","jog_tired",(1610,1020),state=dict(shoes="melted"),over=dict(emo="sad",mouth=.4,look=(.2,.9)))
        else:                                        # his legs give up: he sits, out of breath, as at the start of the next shot
            p=dict(M.pose("get_up",.07,1,"BEN")); b=math.sin((t-.52)*5.2)
            p["lean"]=p.get("lean",0)+.035*b
            p["root_y"]+=.034; p["ankles"]={k:(x,y+.022) for k,(x,y) in p["ankles"].items()}      # weight on the ground
            f.on("BEN","idle",(1610,1020),p=p,state=dict(shoes="melted"),
                 over=dict(emo="sad",mouth=.34+.16*b,look=(.5,.75)))


def stumble(s):
    t=s.u
    with Frame(s,extra=dict(tram=False)) as f:
        street_lights(f)
        if t<1.1:
            f.on("BEN","get_up",(660,1020),phase=.07)
        elif t<1.89:
            at=q.mark(NIGHT,(660,1020))
            at["x"]+=at["scale"]*K.height("BEN")*M.pose("run",t-1.1)["travel"]
            f.on("BEN","run",at,phase=-1.1)
        else:
            p=M.pose("trip",t-1.89,1,"BEN")
            at=q.mark(NIGHT,(660,1020))
            at["x"]+=at["scale"]*K.height("BEN")*(M.pose("run",.79)["travel"]+p["travel"])
            f.on("BEN","idle",at,p=p)


SOOT=.5                                               # dirt on the face and smoke in the hair, from the rig, in every shot after the fire


def late(s):
    with Frame(s,extra=SOFT) as f:
        helmet(f)
        f.still.append((640,lambda c:stairs(c,9.)))
        f.on("BEN","slump",(1040,1100),over=dict(emo="shock",look=(1,-.2),mouth=.24,soot=SOOT))
        def ash(c):
            rect(c,0,0,2400,1350,"f63223",.11+.08*math.sin(8*s.u))
            for i in range(115):
                oval(c,500+(i*113)%1540+16*math.sin(i+s.u),(i*97+s.u*105)%1200,4,3,"483943",0,.68)
        f.movers.append((1101,ash))
        if s.shot.action=="late" and s.u<.9:
            f.still.append((691,lambda c:FX.dust(c,1660,658,s.u,412,col="8d6f6a")))


ashes=late
AIR.add("stumble")
CUTS.extend([("c06_n3",[cut(NIGHT,"failing",(1100,820,1.17),"full"),
                         cut(NIGHT,"soles",(1610,985,4.6))],[("give up",.63)]),
    ("c06_n4",[cut(NIGHT,"stumble",(1130,800,1.38),"full"),cut(FIRE,"late",(1380,689,1.53)),
                cut(FIRE,"ashes",(1110,725,3.6))],[("You get there",.55),("too late",.8)])])

WARD="sickroom:night"
MORNING="sickroom:day"
BEDSIDE=(1270,1160)
VISIT=(1190,1160)
WINDOW=(1470,1090)


def tick(c,t):
    x,y=1107,392                                      # on the wall above the monitor
    oval(c,x,y,47,47,"eff4ef",5)
    for j in range(12):
        a=j*math.pi/6
        oval(c,x+38*math.cos(a),y+38*math.sin(a),2,2,INK,0)
    line(c,[(x-19,y-11),(x,y),(x+9,y-24)],INK,5)
    a=(int(t)+3)*math.pi/30
    line(c,[(x,y),(x+34*math.sin(a),y-34*math.cos(a))],CRIM,2)


def blanket(c,r,night):
    """The quilt goes up to his chest. Both arms lie on top of it."""
    h=r["h"]
    (hx,hy),(ax,ay)=r["hip"],r["collar"]
    ux,uy=(ax-hx),(ay-hy)
    n=math.hypot(ux,uy)
    ux,uy=ux/n,uy/n
    vx,vy=uy,-ux                                      # across the body
    if vy>0: vx,vy=-vx,-vy                           # v points up, away from the mattress
    at=lambda a,b:(hx+ux*a*h+vx*b*h,hy+uy*a*h+vy*b*h)
    col,fold=("5f97a6","c3d3ea") if night else ("6fb5b0","ffffff")
    top=[at(.24,-.15),at(.265,.0),at(.235,.115),at(.10,.15),at(-.14,.13)]
    poly(c,top+[(1130,866),(1130,930),(905,935)],col,3)
    poly(c,[at(.24,-.15),at(.265,.0),at(.235,.115),at(.17,.135),at(.195,.0),at(.17,-.16)],fold,3)
    for a in (.08,-.04):
        line(c,[at(a,.12),at(a-.02,-.02)],INK,2,.35)
    for _,el,hand,_ in r["arms"]:                      # arms again, over the quilt
        far=hand==r["hands"]["r"]
        if far:
            for w,k in ((.092,INK),(.080,"a9d8c4")):
                line(c,[el,hand],k,w*h)
            oval(c,*hand,.043*h,.043*h,SKIN,3)
        else:
            line(c,[el,(ax+.065*h,ay),hand],INK,.026*h)
            line(c,[el,(ax+.065*h,ay),hand],"f4efe5",.016*h)
            for w,k in ((.086,INK),(.074,"fff8ec"),(.009,"dccfbd")):
                line(c,[el,hand],k,w*h)


SKIN=K.spec("DAD")["skin"]


def patient(f,awake=0,comfort=False,hand=None):
    t=f.t
    # The bed has a raised back. Pin head centre to the pillow independently of breathing.
    p=M.lie(t,1,"DAD")
    p.update(_rot=-1.14,face_yaw=.85 if f.s.shot.action=="sees" or awake<1 else .59,blink=1-awake,
             face_roll=.29+(.18*math.sin(math.pi*ease((t-.25)/.94)) if f.s.shot.action=="knows" else 0),emo="sad" if not comfort else "smile",look=(.79,.44))
    p.pop("_off")
    z=q.LP.on_floor(f.key,1000,1047)["scale"]
    a,b,_=M.probe("DAD",0,0,p,t,z)["head"]
    if comfort:
        p["reach"]["r"]=K.local((988,772) if f.s.shot.action=="comfort" else (993,812) if hand is None else hand,"DAD",780-a,782-b,K.height("DAD",z),p)
    def draw(c):
        r=f.s.rigs["DAD"]=q.actor(c,"DAD","idle",780-a,782-b,t,1,z,f.lid,p=p,
            wear=dict(top="a9d8c4",outfit="shirt"),over=f.s._face("DAD",None))
        import ifnlib
        FAR[:]=ifnlib.LAST_EYES
        blanket(c,r,q.LP.resolve(f.key)[0].endswith("night"))
    f.still.append((1047,draw))


def family(f,awake=0,comfort=False):
    patient(f,awake,comfort)
    f.still.append((811,lambda c:tick(c,f.s.t)))
    if f.s.shot.action in ("waiting","medal_down"): return    # framed without Mom: only a sliver of her would show
    f.seat("MOM","sad_sit","chair",-1,over=dict(emo="sad",look=(-.88,.2)))


def brother(f,at=BEDSIDE,d=1,over=None,**kw):
    f.on("BEN","idle",at,d,over={**(over or {}),**(dict(soot=SOOT) if "night" in f.key else {})},**kw)


def visitors(s):
    t=s.u
    quiet=s.shot.action=="silence"
    with Frame(s) as f:
        family(f)
        # In the long silence he takes a breath, finds no words and looks at the floor.
        breath=ease((t-1.0)*4)-ease((t-1.7)*4) if quiet else 0
        down=ease((t-1.9)*2) if quiet else 0
        brother(f,VISIT,over=dict(emo="sad",look=(.77-.4*down,.55-.5*breath+.45*down),mouth=.35*breath),
                bubble=1)
        f.on("ROSIE","idle",WINDOW,-1,bubble=-1,over=dict(emo="sad",look=(-1,-.46),
             blink=1. if quiet and 2.55<t<2.68 else 0.))


def exit_pink(s):
    """Insert: his melted shoes stay, her pink shoes go. The light of the open door comes in."""
    t=s.u
    with Frame(s) as f:
        def door(c):
            k=ease((t-.55)*2.2)
            if k:
                g=q.cairo.LinearGradient(1900,0,1240,0)
                g.add_color_stop_rgba(0,1,.95,.80,.5*k)
                g.add_color_stop_rgba(1,1,.95,.80,0)
                c.new_path()
                for x,y in ((1950,1010),(1950,1300),(1290-60*k,1235),(1330,1090)): c.line_to(x,y)
                c.close_path()
                c.set_source(g)
                c.fill()
        f.still.append((1020,door))
        brother(f,VISIT,over=dict(emo="sad",look=(.77,.95)))
        f.on("ROSIE","walk",WINDOW,path=True,over=dict(emo="sad"))


ward_wide=waiting=busy=silence=visitors
CUTS.extend([("c06_n6",[cut(WARD,"ward_wide",(1250,797,1.17),"wide"),
    cut(WARD,"visitors",(1440,800,2.41))],[("Rosie",.7)]),
    ("c06_r1",[cut(WARD,"waiting",(1452,790,6.7),dlg=True)]),
    ("c06_b1",[cut(WARD,"busy",(1175,762,5.35),dlg=True)]),
    ("c06_n7",[cut(WARD,"silence",(1330,692,1.5)),
               cut(WARD,"exit_pink",(1400,1075,3.3),"full")],[("Then she",.69)])])


def tray(f,place=False):
    def table(c):
        # A wheeled overbed table with a low lip and a glass of water.
        for x in (1003,1146):
            line(c,[(x,886),(x,1144)],"9da7b2",12)
            oval(c,x,1149,12,11,INK,1)
        poly(c,[(974,886),(994,841),(1168,841),(1184,886)],"f1d09f")
        rect(c,974,885,210,16,"b07c52")
        poly(c,[(996,805),(1042,805),(1037,864),(1002,864)],"d6eff5")
        rect(c,1005,828,30,31,"8fc3dd")
        line(c,[(1008,819),(1011,849)],WHITE,3)
    def award(c):
        if place:
            x,y=f.s.rigs["BEN"]["hands"]["l"]
            k=ease((f.t-2.53)*3)
            x,y=x+(1108-x)*k,y+(857-y)*k                # he lets go of it
        else:
            x,y=1108,857
        line(c,[(x-3,y-12),(x-38,y-19),(x-31,y-33),(x+7,y-25)],"8f462e",4)
        q.medal(c,x,y,66)
    f.still.append((1150,table))
    f.movers.append((1162,award))


def medal_down(s):
    k=ease((s.u-1.33)/1.28)
    with Frame(s) as f:
        family(f)
        brother(f,d=-1,over=dict(emo="sad",look=(-.6,.9),reach={"l":(-.08-.23*k,-.60-.10*math.sin(math.pi*k)+.0*k)}))
        tray(f,True)


def one_eye(f):
    """The far eye stays shut."""
    def lid(c):
        import ifnlib as I
        x,y,z=f.s.rigs["DAD"]["head"]
        eyes=[(e[0],*c.device_to_user(e[1],e[2]),c.device_to_user_distance(e[3],0)[0]) for e in FAR]
        if len(eyes)<2: return
        _,a,b,_=min(eyes,key=lambda e:abs(e[3]))
        w=max(abs(e[3]) for e in eyes)               # the far eye is foreshortened: size from the near one
        c.save()
        c.new_path()
        c.arc(x,y,z*.955,0,math.tau)
        c.clip()
        c.translate(a,b)
        c.rotate(-1.14+.29)
        oval(c,0,-w*.35,w*1.15,w*2.0,SKIN,0)
        line(c,[(-w*.75,w*.25),(-w*.3,w*.6),(w*.3,w*.6),(w*.75,w*.25)],INK,z*.05)
        c.restore()
    f.still.append((1048,lid))


FAR=[]


def sees(s):
    with Frame(s) as f:
        family(f,ease((s.u-.28)*3) if s.shot.action=="sees" else 1)
        if s.shot.action=="sees" and s.u>.3: one_eye(f)
        brother(f,d=-1,over=dict(emo="sad",look=(-1,.1)))
        tray(f)


knows=sees
CUTS.extend([("c06_n8",[cut(WARD,"medal_down",(1120,790,2.3)),cut(WARD,"sees",(823,770,3.85))],
              [("He opens",.68)]),("c06_d1",[cut(WARD,"knows",(1090,908,1.78),dlg=True)])])

# Ben raises his outside elbow as he lifts the keys, with the forearm down.
WAIVE["ELBOW"]={"tabby"}
# Driver appears inside the clipped tram window at the following cut, not on the road.
WAIVE["POP"]={"mileage"}


def memory(s):
    t=s.u
    with Frame(s) as f:
        def carry(c):
            u=max(0,t-.7)
            walk=A.M.walk                             # the library frowns while he carries; here he is tender
            A.M.walk=lambda *a,**k:walk(*a,**{**k,"emo":"smile"})
            try:
                r=A.carry_arms(c,1040,991-55*ease((u-.31)/.33)-109*ease((u-.94)/.35)-55*ease((u-1.61)/.36),u,-1,1.06,("DAD","LBEN"),walk=True,emo="happy")
            finally:
                A.M.walk=walk
            for x,y in r["LBEN"]["ankles"].values():
                q.Effects.hot_soles(c,x,y,t,25,d=-1)
        f.still.append((991,carry))
        f.movers.append((1250,lambda c:rect(c,0,0,2400,1350,"ffc880",.16)))


def comfort(s):
    with Frame(s) as f:
        family(f,1,True)
        f.on("BEN","kneel",(1080,1114),-1,over=dict(emo="sad",look=(-1,-.35),soot=SOOT,root_y=.22))
        def pat(c):                                    # his good hand rests on Ben's hair
            r=s.rigs["DAD"]
            h=r["h"]
            el,hand=next((a[1],a[2]) for a in r["arms"] if a[2]==r["hands"]["r"])
            x,y=hand[0]+26,hand[1]-6
            for w,col in ((.092,INK),(.080,"a9d8c4")):
                line(c,[el,(x-6,y-3)],col,w*h)
            for i in range(3):
                line(c,[(x+4,y-8+8*i),(x+24,y-3+8*i)],INK,13)
            for i in range(3):
                line(c,[(x+4,y-8+8*i),(x+24,y-3+8*i)],SKIN,9)
            oval(c,x,y,.045*h,.045*h,SKIN,3)
        f.movers.append((1116,pat))


def returned(s):
    """The loop goes up over his hair and comes down on his neck."""
    k=ease((s.u-.45)/1.1)
    with Frame(s) as f:
        # Ben's head: centre 1056,812 and about 62 px radius while he kneels (measured from the rig below).
        f.on("BEN","kneel",(1080,1114),-1,state=dict(medal="under"),
             over=dict(emo="sad" if k<.7 else "smile",look=(-.9,-.3-.4*(1-k)),root_y=.22))
        patient(f,1,True,hand=(990,735+85*k))
        f.on("MOM","offer",(1420,1120),-1,hold=("shoes","l"),over=dict(emo="smile"))
        def ribbon(c):
            r=s.rigs["BEN"]
            hx,hy,z=r["head"]
            x,y=r["collar"]
            top=(hy-1.35*z)*(1-k)+y*k                 # height of the loop
            half=1.12*z*(1-k)+34*k
            cx=hx*(1-k)+x*k
            low=(hy+1.5*z)*(1-k)+(y+53)*k
            side=max(top,min(low-6,hy+.6*z)) if k<.98 else top
            c.save()                                  # the band runs round the back of his head, never over the face
            c.rectangle(0,0,2400,1350)
            c.new_sub_path()
            c.arc(hx,hy,z*1.0,0,math.tau)
            c.set_fill_rule(q.cairo.FILL_RULE_EVEN_ODD)
            c.clip()
            for w,col in ((9,INK),(6,"b3473c")):
                loop=[(cx-half*math.cos(math.pi*i/16),side-(side-top)*math.sin(math.pi*i/16)) for i in range(17)]
                if k<.75: line(c,loop,col,w)
                line(c,[(cx-half,side),(cx,low),(cx+half,side)],col,w)
            c.restore()
            q.medal(c,cx,low,60)
        f.movers.append((1150,ribbon))


AIR.update({"comfort","returned"})
CUTS.extend([("c06_n9",[cut(HALL,"memory",(874,690,1.56),"wide")]),
             ("c06_d2",[cut(WARD,"comfort",(922,817,2.87),dlg=True)])])


TRACK="track:day+bench"


def give_back(s):
    close=s.shot.action=="accept"
    t=3.04+s.u if close else s.u
    with Frame(s) as f:
        z=q.mark(TRACK,(1200,907))["scale"]
        m=K.PPM*z
        h=K.height("BEN",z)
        x=1030+h*(M.pose("walk",min(t,1.77))["travel"]-M.pose("walk",1.77)["travel"])
        f.on("BEN","walk" if t<1.77 else "idle",(x,907),
             over=dict(look=(.96,.21),emo="sad",reach={"r":(.31,-.93*m/h+.24*ease((t-1.77)/.48))}))
        cx=x+.31*h+.52*m
        f.thing("trolley",(cx,907),"single")
        # Front grab bar, opposite the push handle.
        def grip(c):
            line(c,[(cx+.39*m,907-.80*m),(cx+.45*m,907-.91*m),(cx+.58*m,907-.91*m)],INK,13)
            line(c,[(cx+.39*m,907-.80*m),(cx+.45*m,907-.91*m),(cx+.58*m,907-.91*m)],CRIM,8)
        f.still.append((907,grip))
        k=ease((t-3.80)/.36)
        ox=1452
        H=K.height("OMAR",z)
        f.on("OMAR","idle",(ox,907),-1,over=dict(emo="sad",look=(-.78,.69),
             reach={"l":(-.16+((1030+.31*h+1.03*m-ox)/H+.16)*k,-.32+(-.91*m/H+.32)*k)}))


accept=give_back


def hairline(s):
    with Frame(s,hide=("crowd_a",)) as f:
        def banner(c):
            y=1120-140*ease(s.u/1.2)
            for x in (895,1505):
                line(c,[(x,0),(x,y+12)],INK,6)
            rect(c,880,y,640,130,"1c7976")
            for b in (y+6,y+120):line(c,[(882,b),(1518,b)],GOLD,8)
            label(c,"CITY FINAL",1200,y+91,86,WHITE)
        f.still.append((1330,banner))
        def tick_(c):                                  # the crack catches the light once
            g=math.sin(math.pi*min(1,max(0,(s.u-1.0)/.5)))
            if g>0:
                glow(c,1508,300,90,"ffffff",.8*g)
                q.R.star(c,1508,300,30*g,WHITE,0,.18)
        f.still.append((1331,tick_))
        for i,x in enumerate((800,1600)):
            d=1-2*i
            f.on(("CLEANER","HOTDOG")[i],"pull",dict(x=x,floor=1302,scale=.78),d,
                 wear=dict(outfit="worker",hat="hardhat",hat_col="edaa2c",top="bb713d"),
                 over=dict(look=(d*.5,-.85),reach={"r" if d==1 else "l":(d*.31,-.66)}))


CUTS.append(("c06_n10",[cut(MORNING,"returned",(1090,807,1.78)),
    cut(TRACK,"give_back",(1095,746,1.65),"full"),cut(TRACK,"accept",(1402,732,3.2)),
    cut("arena:dusk+roof+withcrack","hairline",(1200,900,1.3),"wide")],
    [("on saturday",.33),("he says",.63),("takes it",.86)]))
# The static set preview invokes the clipped tram driver's rig even when tram=False.
# No driver is on the actual street. Checked all four samples.
WAIVE["POP"].update({"spectacles","stumble"})
WAIVE["FEET_OFF_FLOOR"]={"spectacles"}
# Face-down impact, arms braced against ground, rotated body as in c05 training.
WAIVE["ELBOW"].add("stumble")


def move(camera,shot,u):
    if shot.action=="knows":
        camera.update(cx=982+6*u,cy=903,z=1.72+.024*u)
    if shot.action=="memory":
        k=ease((u-.56)/2.45)
        camera.update(cx=932-357*k,cy=721-188*k,z=1.55+.04*u)
    if shot.action=="failing":
        camera["cx"]=880+585*ease(u/1.7)+9*u
    if shot.action=="soles":                         # shoes first, then the whole boy on his knees
        k=ease((u-.45)/.75)
        camera.update(cx=1610+15*k,cy=985-95*k,z=4.6-1.9*k+.07*max(0,u-1.2))
    if shot.action=="stumble":                       # goes with him, so the fall stays in the picture
        camera.update(cx=800+800*ease((u-1.05)/1.15),cy=845,z=1.9)
    if shot.action=="hairline":                      # from the banner up to the thin line in the glass
        k=ease((u-.35)/.8)
        camera.update(cx=1200,cy=890-505*k,z=1.3+.14*k)
    if shot.action in STEADY:
        camera["cx"]=STEADY[shot.action]+3*u
    return camera


STEADY=dict(waiting=1449,busy=1203,exit_pink=1398,medal_down=1052,silence=1258)
# Driver behind the glass has a cab floor above street level.
WAIVE["FEET_OFF_FLOOR"].add("failing")
# Close on his opening eye. Cropping the far end of the bed is deliberate.
WAIVE["EDGE_CUT"]={"sees"}
# Propped against the pillow with a hand on Ben's hood. Only the face speaks.
WAIVE["FROZEN"]={"comfort"}
# Carry uses la_acting.carry_arms(walk=True) with a real alternating gait.
# The steps are the walking surface here, not an occluding prop.
WAIVE["ON_PROP"]={"memory"}
WAIVE["SLIDE_NO_STEPS"]={"memory"}
# Pull-back from his shoes to the whole boy: the head has to cross the top edge for a few frames.
WAIVE["HEAD_EDGE"]={"soles"}
