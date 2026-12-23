"""Morning after. C02's table coordinates and spoon choreography are mirrored here."""
import math
import sn_kit as q
from sn_kit import A,K,M,SL,Frame,cut,ramp,bell,oval,text,line,_box as box
CUTS, AIR, WAIVE, NEW_TIME = [], set(), {}, set()
T,B,F,G,Z,H,KD,P = ("town:day","bakery:day","bakery:day+front","sports_hall:day","zoo:day","corridor:day","kitchen:day","page:day")

def add(lid,*parts):
    beats=[]; cues=[]
    for fn,stage,cam,size,*word in parts:
        beats.append(cut(stage,fn.__name__,cam,size))
        if word: cues.append((word[0],len(beats)/len(parts)))
    CUTS.append(("c08_"+lid,beats,cues))

def overlay(c,shot,u,t,camera):
    q.turns(c,shot,u,into=("c08_noise",))
    if shot.action=="c08_next" and u<.44:
        q.page_turn(c,.5+.5*u/.44,wavy=True,word="NO")

def move(camera,shot,u):
    if shot.action=="c08_next":
        return dict(camera,cx=1200)
    if shot.action.startswith("c08_") and shot.action not in ("c08_no","c08_breakfast"):
        return dict(camera,cx=shot.camera[0]+8*u*shot.drift)
    return camera

def argument(s):
    t=s.u
    with Frame(s) as f:
        if s.shot.action=="c08_noise":
            for i,(x,y) in enumerate([(410,1115),(674,1105),(1530,1115),(1800,1090),(2070,1190)]):
                f.on(("DRIVER","OWNER","PUPIL1","PUPIL4","PUPIL6")[i],("point","angry_talk","shout","arms_crossed","kick")[i],
                     (x,y),1 if i in (0,2) else -1,t=max(0,t-1.345) if i==4 else t,over=dict(emo="angry",mouth=.55*abs(math.sin(t*9+i))))
            def kick(c):
                u=ramp(t,1.73,2.55)
                q.OB.umbrella(c,1990-296*u,1180-80*math.sin(math.pi*u),247,view="closed",rot=-math.pi/2-.29*math.sin(math.pi*u),col="e34c46")
            f.put(1191,kick)
        if s.shot.action=="c08_hug":                               # she shouts one second longer, then she squeezes him
            k=ramp(t,.45,.80)
            f.pair("hug",("LOSTMUM","LOSTBOY"),(1080,1230),0.,-1,k=.14*ramp(t,.15,.80)+.64*ramp(t,.80,1.02)+.22*ramp(t,1.02,1.7),over={
                "LOSTMUM":dict(emo="angry" if k<.5 else "cry",mouth=.45*abs(math.sin(10*t))*(1-k)+.12*k),
                "LOSTBOY":dict(emo="angry" if k<.5 else "cry",mouth=.4*abs(math.sin(9*t+1))*(1-k)+.1*k)})
            return
        f.on("LOSTMUM","angry_talk",at=(1190,1220),d=-1,turn=.45,over=dict(emo="angry",look=(-.65,.74),mouth=.43*abs(math.sin(10*t))))
        f.on("LOSTBOY","angry_talk",(970,1240),turn=.44,over=dict(emo="angry",look=(.73,-.73)))
# Chapter dispatch names must stay distinct even when the cast is shared.
def c08_noise(s): argument(s)
def c08_hug(s): argument(s)

add("n1",(c08_noise,T,(1200,881,1.01),"wide"),(c08_hug,T,(1080,960,1.64),"medium","mood"))

def c08_five(s):
    with Frame(s) as f:
        t=s.u-f.said("five",1)
        def clock(c):
            box(c,660,302,1100,820,"edc48c",25,9)
            oval(c,1060,677,307,307,"a35643","552f34",10)
            oval(c,1060,677,280,280,"fff3d6","552f34",7)
            for i in range(12):
                a=i*math.pi/6
                text(c,1060+228*math.sin(a),677-228*math.cos(a),str(i or 12),54)
            for a,length,w,col in [(5,153,25,"54383a"),(0,192,16,"54383a"),(-.2*math.ceil(max(0,-t)),210,6,"cc4236")]:
                line(c,[(1060,677),(1060+length*math.sin(a*math.pi/6),677-length*math.cos(a*math.pi/6))],col,w)
            oval(c,1060,677,17,17,"ac3124")
            box(c,1430,577,195,281,"fff0d3")
            box(c,1472,634,106,172,"70423a")
            box(c,1481,643+65*(t>=0),88,89,"ede1cf")
            oval(c,1524,604,11,11,"ffc139" if t<0 else "714b46")
            q.pointing_hand(c,1518,850-166*ramp(t,-.65,0)+63*ramp(t,0,.16),1.16,"b45741",K.spec("BAKER")["skin"])
        f.put(1300,clock)

def window(s,bag=False):
    with Frame(s) as f:
        t=s.u-f.said("blind")
        gap=.27*ramp(s.u,.05,.38) if bag else 0.                   # the blind goes up a hand's width again
        f.options.update(blind=.93-gap if bag else .93*ramp(t,-.16,.38),light=bag or t<.38,inside=None if bag else "BAKER")
        f.on("BEN",at=(1665,1120),d=-1,turn=.55,real=.75 if bag else None,
             over=dict(emo="shock" if t>0 else "neutral",look=(-.8,.75 if bag else -.14),blink=bell(t,.22,.51)))
        if bag:
            def gift(c):
                y0=508+410*(.93-gap); k=ramp(s.u,.30,.95)
                c.save(); c.rectangle(855,y0,963,907-y0); c.clip()
                x,y=1330+165*k,905
                back=ramp(s.u,1.1,1.5)
                q.line(c,[(x-130,y-200-175*back),(x-62,y-44-175*back)],"7b3a2c",50); q.line(c,[(x-130,y-200-175*back),(x-62,y-44-175*back)],"b45741",42)
                oval(c,x-50,y-34-175*back,22,20,K.spec("BAKER")["skin"],"8a5a44",4)
                oval(c,x-8,y-92,30,17,"dd9a4e","8a5226",3); oval(c,x+20,y-88,24,15,"e8ab5e","8a5226",3)      # two rolls look out
                pts=[(x-44,y),(x-41,y-84)]+[(x-41+82*i/8,y-84-(9 if i%2 else 0)) for i in range(1,8)]+[(x+41,y-84),(x+44,y)]
                c.new_path(); [c.line_to(*w) for w in pts]; c.close_path()
                K._rgb(c,"e3ad6c"); c.fill_preserve(); K._rgb(c,"7e4f2a"); c.set_line_width(4); c.stroke()
                oval(c,x,y-40,23,22,"fff1cb"); text(c,x,y-40,"B",30,"a14b36")
                c.restore()
            if s.u>.2: f.put(1045,gift)

def c08_blind(s): window(s)
def c08_gift(s): window(s,True)
add("n2",(c08_five,B,(1200,699,1.5),"close"),(c08_blind,F,(1360,812,1.41),"wide","she pulls"),
    (c08_gift,F,(1530,850,2.35),"close","front"))

def coach(s):
    first=s.shot.action=="c08_arms"
    with Frame(s) as f:
        t=s.u
        k=0 if first else ramp(t,f.said("chest")-.13,f.said("chest")+.38)
        squeeze=0 if first else ramp(t,f.said("chest")-.85,f.said("chest")-.13)*(1-.7*k)
        lift=(.62*bell(t,.15,.95)+.38*bell(t,1.05,1.65)) if first else 0.   # they come up a little, shake, and drop
        shake=.05*math.sin(38*t)*(lift>.08)
        def beans(c,r):
            x,y=r["collar"][:2]; h=r["h"]
            q.tin(c,x,y+.215*h,h*1.75,k)
            for d in (-1,1):                                       # two chest muscles close on it
                for i,(o,w) in enumerate(((.082,.010),(.108,.006))):
                    n=[(x+d*(o-.022*squeeze+.030*math.sin(math.pi*j/10))*h,y+(.055+.017*j)*h) for j in range(11)]
                    line(c,n,"1d5f59",w*h*(1+.5*squeeze))
        f.on("PIKE",at="mat",turn=.1,over=dict(emo="confident" if k else "sad" if first else "focused",look=(0,.2 if first else .72-.8*k),
              blink=.75*(lift>.3),shrug=.02*squeeze,
              **(dict(reach={"l":(-.17-.27*lift,M.legs("PIKE")["sh_y"]+.31-.27*lift+.12*shake),"r":(.17+.27*lift,M.legs("PIKE")["sh_y"]+.31-.27*lift-.12*shake)},elbows={}) if first else {})),after=None if first else beans)
        if first:
            for i,x in enumerate((598,850,1560,1810)):             # the class shows him how
                f.on(q.cast.CLASS[i],"cheer",(x,963-i%2*36),1 if i<2 else -1,t=.2*i,over=dict(emo="neutral",mouth=0.,root_y=0.,
                     look=(.5 if i<2 else -.5,.1),lean=.03*math.sin(2.4*t+i)))
def c08_arms(s): coach(s)
def c08_beans(s): coach(s)
add("n3",(c08_arms,G,(1200,796,1.36),"medium"),(c08_beans,G,(1200,687,3.32),"close","but he"))

def slice_at(c,r,who,lab,d):
    x,y=r["hands"][lab][:2]
    c.save(); c.translate(x,y); c.scale(d,1)
    c.move_to(-17,-14); c.line_to(15,-26); c.line_to(60,9); c.close_path()
    K._rgb(c,"ffcc4a"); c.fill_preserve(); K._rgb(c,"7e4136"); c.set_line_width(3); c.stroke()
    line(c,[(-17,-14),(15,-26)],"b55735",10)
    for a,b in ((8,-11),(26,-6)): oval(c,a,b,6,5,"b93227")
    c.restore()
    M._hands(c,dict(who=who,r=r),lab)

def c08_cold(s):
    with Frame(s) as f:
        f.options["boxes"]=0
        week=1+round(10*ramp(s.u,.21,f.said("weeks")))
        f.put(1219,lambda c:q.PL.pizza(c,1910,956,12-week,14,False))
        for who,seat,d,lab in (("BEN","table_l",1,"r"),("MOM","table_r",-1,"r")):
            t=s.u-(0 if d>0 else f.said("eleven"))
            k=bell(t,0,1.65)
            f.seat(who,seat,d=d,turn=.4,over=dict(emo="sad" if d>0 else "neutral",look=(.4*d,.6),
                   mouth=.28*abs(math.sin(11*t)),reach={lab:(.17,-.50-.105*k)}),
                   after=lambda c,r,w=who,a=lab,side=d:slice_at(c,r,w,a,side))
        def weeks(c):                                              # the calendar on the wall
            x=1893
            for o in (9,5):
                box(c,x+o,524+o,176,196,"e9dcb8")
            box(c,x,524,176,196,"fff3d4")
            box(c,x,524,176,52,"b34545")
            for i in (38,138): oval(c,x+i,524,6,11,"d9dde2","5a4036",3)
            text(c,x+88,552,"WEEK",34,"ffefdb")
            text(c,x+88,648,str(week),108)
        f.put(830,weeks)

def c08_sunday(s):
    with Frame(s) as f:
        t=min(2.51,s.u)
        f.on("OMAR","wave",at=(1000,1171),real=2.64,turn=.46,over=dict(look=(.63,.82)))
        def visit(c):
            x,y=s.xy("kevin"); m=s.scale(y)*K.PPM
            h=.64*m
            x,y=q.PL.kevin(c,x+156-.6*h*t*(s.u>=2.51),y,h,s.u,"look" if s.u>=2.51 else "waddle",-1)
            q.armband(c,x+.24*h,y-.42*h,.88*m,1.35)
        f.put(1143,visit)
add("n4",(c08_cold,KD,(1610,800,1.80),"wide"),(c08_sunday,Z,(907,800,1.19),"wide","kevin"))

def signed(s):
    wide=s.shot.action=="c08_pride"
    with Frame(s,frame=False,boxes=0) as f:
        f.put(1219,lambda c:q.PL.pizza(c,1910,956,1,14,False))
        angle=.048*(1-ramp(s.u,.38,.71)) if wide else .048
        f.put(900,lambda c:q.framed_page(c,1796,652,262,angle))
        if wide:
            f.on("BEN",at=(1280,1150),turn=.55,over=dict(emo="smile",look=(.7,-.5)))
            f.on("ROSIE",at=(1668,1078),turn=.5,over=dict(emo="confident",look=(.6,-.65),
                 reach={"r":(.26,-1.0+.61*ramp(s.u,.7,1.3))}))
def c08_signature(s): signed(s)
def c08_pride(s): signed(s)
add("n5",(c08_signature,KD,(1796,655,4.3),"close"),(c08_pride,KD,(1540,798,1.71),"medium","it hangs"))

def poster(c):
    """the new banner, on two cords from the ceiling"""
    for x in (985,1335): line(c,[(x,380),(x,572)],"8a6a5a",5)
    box(c,950,566,420,96,"fff1bd",8,5)
    box(c,960,576,400,76,"a6435b",5,3)
    text(c,1160,615,"SUMMER DANCE",46,"ffe9a8")

def c08_empty(s):
    with Frame(s) as f:
        f.page(q.rows_before(413,4)+[(None,"Mia","")],finger=(4,"answer"))

def hall(s):
    action=s.shot.action
    far=action=="c08_fear"
    take=action=="c08_cream"
    t=s.u
    with Frame(s) as f:
        k=ramp(t,.46,1.28) if take else 0.
        lift=ramp(t,1.28,1.83) if take else 0.
        f.put(830,poster)
        def notes(c):
            r=s.rigs["BEN"]; x,y=r["hands"]["r"][:2]
            q.open_book(c,x-36,y-19,253,mark="")
            M._hands(c,dict(who="BEN",r=r),"r")
            if take:
                mr=s.rigs["MIA"]
                a,b=mr["hands"]["l"][:2]
                x,y=(a,b) if t>=1.28 else (x,y)
                line(c,[(x-5,y+16),(x+14,y-39)],"392b45",9)
                line(c,[(x-5,y+16),(x+14,y-39)],"ffd057",5)
                M._hands(c,dict(who="MIA" if t>=1.28 else "BEN",r=mr if t>=1.28 else r),"l" if t>=1.28 else "r")
        f.on("BEN",at=(1030,1100),turn=.35,over=dict( mouth=f.voice("BEN"),emo="scared" if far else "surprise" if take else "blush",
            look=(.79,.51-.71*ramp(t,.6,1.12) if far else .12),blink=bell(t,.68,.94),
            reach={"r":(.27,-.48),"l":(.03,-.49)}))
        f.on("MIA",at=(1410,970) if far else (1265,1100),d=-1,turn=.31,real=.05 if take else None,laugh=take,
            over=dict(mouth=f.voice("MIA"),emo="smile",look=(-.74,.38 if take and t<1.43 else -.07),face_yaw=-.33+.25*math.sin(10*t) if action=="c08_refuse" else -.33,
            **(dict(reach={"l":(-.21-.18*k+.17*lift,-.43-.08*k-.15*lift)}) if take else {})))
        f.put(1200,notes)

def c08_fear(s): hall(s)
def c08_dance(s): hall(s)
def c08_refuse(s): hall(s)
def c08_cream(s): hall(s)
add("n6",(c08_empty,P,(1200,830,.96),"close"),(c08_fear,H,(1170,800,2.42),"close","you've never"))
add("b1",(c08_dance,H,(1150,800,2.15),"medium"))
add("m1",(c08_refuse,H,(1300,812,5.55),"close"))

def c08_record(s):
    with Frame(s) as f:
        t=s.u; a=f.said("four")
        f.page(q.rows_before(413,4)+[(None,"Mia","")])
        def ink(c):
            for word,x,width,start,dur in (("NO",1612,142,.16,1.13),("414",379,181,a,.93)):
                k=min(1,max(0,(t-start)/dur))
                if k>0:
                    c.save(); c.rectangle(x-9,781,(width+18)*k,150); c.clip()
                    text(c,x,870,word,81,q.PEN,q.HAND,align="l",slant=.12)
                    c.restore()
                if 0<=t-start<dur:
                    tip=x+width*k; y=889+16*math.sin(23*t)
                    # The pencil and fingers share the nib position.
                    q.pointing_hand(c,tip+68,y+52,1.08)
                    line(c,[(tip,y),(tip+207,y+246)],"392b45",29)
                    line(c,[(tip+12,y+14),(tip+207,y+246)],"edb948",21)
                    oval(c,tip+87,y+115,39,27,"f2c9a4","8a5a44",5)
        f.put(1301,ink)
add("n7",(c08_record,P,(1200,830,.96),"close"))
add("m2",(c08_cream,H,(1150,851,2.92),"medium"))
def w(s, word, last=1., nth=0):
    """second in this shot at which a word of the line begins"""
    start = s.t - s.u
    hits = [a[0] - start for a in s.shot.line["words"] if a[2].lower().strip(".,!?…") == word]
    return hits[min(nth, len(hits) - 1)] if hits else last

def hands(s, who, seat, base=None, d=1, move="sofa", **to):
    """over= of a sitter: hands on points of the picture, l=(X, Y), r=(X, Y)"""
    k = A.on_seat(SL, s.stage, seat, who, d); x, fl = M.seated_at(move, who, k["seat"][0], k["seat"][1], k["d"], k["scale"])

    def over(p):
        o = dict(base(p) if callable(base) else base or {})
        n = A.touch({**p, **o}, who, x, fl, k["scale"], **{a: v for a, v in to.items() if v})
        o.update(reach=n["reach"], elbows={}); return o
    return over


# ------------------------------------------------------------------ r1, n1  breakfast: only the milk
MILK0, MILK1, TABLE = (1684, 962), (1868, 966), 268


def breakfast(s, rosie, milk_x, ben=None, reach=0.):
    """Ben at the left, Rosie at the right behind the table, one bowl each, the milk between them"""
    with Frame(s,frame=False,boxes=0) as f:
        f.put(1219,lambda c:q.PL.pizza(c,1910,956,1,14,False))
        f.put(900,lambda c:q.framed_page(c,1796,652,262))
        go = (1560 + 72 * reach, 905 - 4 * reach)
        f.seat("BEN", "table_l", "sofa", d=1, turn=.55, over=hands(s, "BEN", "table_l", ben, 1, r=go, l=(1478, 948)))
        f.seat("ROSIE", "table_r", "sofa", d=-1, over=hands(s, "ROSIE", "table_r", rosie[0], -1, **rosie[1]), turn=rosie[2])

        def top(c):
            q.bowl(c, 1540, 978, TABLE); q.bowl(c, 1772, 980, TABLE); q.milk(c, *milk_x, TABLE)
            for who in ("BEN", "ROSIE"):
                for h in "lr":
                    M.redraw_arm(c, who, s.rigs[who], h)
            x, y = s.rigs["ROSIE"]["hands"]["l"][:2]
            if rosie[3]:
                line(c, [(x - 12, y + 16), (x + 15, y - 22)], "3f4a58", 7); line(c, [(x - 12, y + 16), (x + 15, y - 22)], "e9eef2", 4); oval(c, x - 15, y + 19, 9, 6, "e9eef2", "3f4a58", 2)
                M._hands(c, dict(who="ROSIE", r=s.rigs["ROSIE"]), "l")
        s.put(1220, top)


def c08_no(s):
    """she chews and doesn't even look up"""
    t = s.u; k = ramp(t, .0, .25) * (1 - ramp(t, .3, .55))
    said = t < w(s, "no", .5) + .5
    face = dict(emo="neutral", look=(-.35, .95), blink=1. if 1.25 < t < 1.36 else .42, face_roll=.03 * math.sin(3 * t), arms_front=True)
    if not said:
        face["mouth"] = .22 * abs(math.sin(9 * t))
    breakfast(s, (face, dict(l=(1742 - 4 * k, 942 - 46 * k), r=(1822, 952)), .30, True), MILK0, dict(emo="smile", look=(.8, .4)))


def cereal(s):
    t=s.u
    final=s.shot.action=="c08_you"
    offering=s.shot.action=="c08_slide"
    lean=s.shot.action=="c08_milk"
    k=ramp(t,.16,1.12) if offering else float(final)
    x=1684-83*k
    y=962+12*math.sin(math.pi*k)
    release=ramp(t,.68,1.4) if offering else float(final)
    rosie=dict(emo="neutral",look=(-.19,.75),blink=.36,mouth=.19*abs(math.sin(t*8)))
    palm=(x+17+110*release,y-38+18*release)
    ben=dict(emo="smile",look=(.72,.53),arms_front=True)
    if final:
        g=ramp(t,.4,1.25)
        ben.update(head_x=.018*g,face_roll=-.047*g,emo="surprise",face_yaw=.42*(1-g),look=(.76*(1-g),.67-.69*g),mouth=.22*g)
    if lean:
        ben.update(mouth=.17+.2*abs(math.sin(t*10)))
    breakfast(s,(rosie,dict(l=palm if offering or final else (1744,940),r=(1822,952)),.31,not (offering or final)),
              (x,y),ben,reach=(.45 if final else .45*ramp(t,0,.46) if offering else ramp(t,0,.52) if lean else 0))

def c08_breakfast(s): cereal(s)
def c08_milk(s): cereal(s)
def c08_slide(s):
    """no mouth, no tok: only two hands and the milk"""
    def go(c):
        t=s.u
        K._rgb(c,"fbe3a6"); c.paint()
        box(c,-20,120,2440,420,"2f9489",0,0)
        for i in range(6): box(c,30+400*i,160,352,340,"58aaa0",14,6,"23776f"); line(c,[(200+400*i,205),(290+400*i,205)],"e9b949",14)
        K._rgb(c,"d6a26f"); c.rectangle(-10,470,2420,900); c.fill(); line(c,[(-10,470),(2410,470)],"8a5a38",12)
        for i in range(5): line(c,[(-10,560+150*i),(800,548+154*i),(1600,572+149*i),(2410,556+152*i)],"bd8752",6,.5)
        q.bowl(c,330,1290,1750); q.bowl(c,2080,1290,1750)
        k=ramp(t,.12,1.02); x=1560-690*k+16*bell(t,1.02,1.22); y=1090
        got=ramp(t,.92,1.10); off=ramp(t,1.28,1.8)
        c.save(); c.translate(x+20,y+4); c.scale(1,.16); oval(c,0,0,170,150,"8a5a38",None,1,.35); c.restore()
        if got<.5: q.big_hand(c,470,800+8*math.sin(3*t),1.65,"open",.04,sleeve="2f7fe0",wet=False,t=t)
        q.milk(c,x,y,2300)
        # her fingers push at the glass, give it a last push, and go
        if t<1.24: q.big_hand(c,x+300,840,1.6,"hold",math.pi,skin=K.spec("ROSIE")["skin"],sleeve="f07fb2",wet=False,t=t,side=-1)
        else: q.big_hand(c,x+585+330*off,840-40*off,1.6,"open",math.pi,skin=K.spec("ROSIE")["skin"],sleeve="f07fb2",wet=False,t=t,side=-1)
        if got>=.5: q.big_hand(c,x-255,830,1.65,"hold",.03,sleeve="2f7fe0",wet=False,t=t)
    s.put(1300,go)
def c08_you(s): cereal(s)

def c08_next(s):
    with Frame(s) as f:
        f.page([(415,"YOU","")],box=(300,440,1800,900))
        def close(c):
            k=ramp(s.u,s.length-.62,s.length-.22)
            if k:
                c.save()
                c.translate(300,0); c.scale(k,1)
                box(c,0,418,1820,949,"b04038",23,14)
                box(c,128,435,67,900,"da7560")
                box(c,480,607,902,335,"fff0cd")
                text(c,931,783,"THE NO BOOK",105)
                c.restore()
        f.put(1302,close)

add("n8",(c08_breakfast,KD,(1668,850,2.35),"medium"),(c08_milk,KD,(1570,834,3.08),"medium","you ask"))
CUTS.append(("c08_r1",[cut(KD,"c08_no",(1690,826,3.2),"close",True)]))
add("n9",(c08_slide,KD,(1200,675,.86),"close"))
add("n10",(c08_you,KD,(1506,817,5.25),"close"),(c08_next,P,(1200,755,.95),"close","how would"))

# Bell stands inside the shop on its own floor, behind the glass and blind.
# The street walk polygon only describes Ben's pavement.
WAIVE["FEET_OFF_FLOOR"]={"c08_blind","c08_gift"}
# Deliberate cut down to the passing hands, the two bowls and the milk.
WAIVE["HEAD_EDGE"]={"c08_slide"}
# Mrs. Bell is behind the closed blind when this shot begins; only her hand comes out under it.
WAIVE["CUT_GONE"]={"c08_gift"}
