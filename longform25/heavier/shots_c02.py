"""Monday. All cues are words in the final takes."""
import math
import hv_kit as q
from hv_kit import Frame, cut, ramp, bell, K, M, A, OB, box, oval, line, text, local, G
H="hv_hall:dusk"
N="hv_kitchen:night"
D="hv_kitchen:dusk"
Y="hv_yard:day"
L="hv_hill:day"
W="gorge:day+station"
PAN={"c02_lie":(-44,0,1.04),"c02_carry":(405,0,1.04),"c02_shop":(486,0,1.03),"c02_cello":(155,0,1.04)}
CUTS=[
 ("c02_n1",[cut("hv_hall:day","c02_carry",(535,808,1.54)),cut(N,"c02_shift",(868,669,3.27)),
            cut(N,"c02_distance",(1760,855,3.47),"close"),cut(L,"c02_shop",(780,972,3.71),"close"),
            cut(L,"c02_cello",(1050,810,1.38),"full")],
           [("mom",.35),("dad",.48),("so",.64),("and your",.82)]),
 ("c02_n2",[cut(L,"c02_lesson",(801,822,3.54),"close"),cut(L,"c02_jump",(1410,756,1.11),"wide"),
            cut(L,"c02_cue",(804,774,3.35),"close")],[("likes",.45),("way",.78)]),
 ("c02_n3",[cut(L,"c02_offer",(1715,742,2.94)),cut(L,"c02_lift",(1290,830,1.36),"full")],[("you",.52)]),
 ("c02_b1",[cut(L,"c02_easy",(1230,714,2.95),"close",True)])]

def bags(c,r,u,two=False):
    for side in ("lr" if two else "l"):
        x,y=r["hands"][side]
        with local(c,x,y,r["h"]/440,.075*math.sin(u*5)):
            for dx in (-56,56):
                line(c,[(0,0),(dx,63)],"79503a",9)
            box(c,-74,61,148,118,"ac6337",8,3)
            for j in range(4):
                a=-49+33*j
                b=58-16*(j%2)+4*math.sin(j+u*5)
                oval(c,a,b,22,23,"ff9026",q.PEN,2)
                oval(c,a+7,b-20,10,5,"549644")
            box(c,-78,69,156,112,"e8b664",6,3)
            line(c,[(-65,79),(-65,167),(62,167)],"ffe29e",6)
        q.fist(c,"BEN",r,side)

def c02_carry(s):
    with Frame(s) as f:
        def birthday(c):
            with local(c,385,565,1,-.06):
                box(c,-110,-85,220,170,q.PAPER,4,3)
                text(c,0,-43,"Happy 17th!",32,"c34e44")
                for j in range(17):
                    x=-88+11*j
                    line(c,[(x,5),(x,38)],"c34e44",5)
                    oval(c,x,-3,3,7,"ffaf21")
                box(c,-101,33,202,35,"ee8799",5,2)
                line(c,[(-16,-78),(19,-78)],"e2bb80",17)
        f.put(920,birthday)
        f.walk("BEN",(639,1100),(1110,1100),1.01,
               over=dict(reach={"l":(-.24,-.44),"r":(.24,-.44)},emo="focused"),
               after=lambda c,r:bags(c,r,s.u,True))

def postcard(c,x,y,k=1):
    with local(c,x,y,k,-.065):
        box(c,-126,-76,252,152,q.PAPER,5,3)
        box(c,78,-67,38,42,"eb8275",2,2)
        text(c,-111,-51,"North Sea Rig 4",19,q.PEN,align="l")
        text(c,-111,-5,"See you at the fair",23,q.PEN,slant=.18,align="l")
        text(c,-111,22,"on Saturday!",23,q.PEN,slant=.18,align="l")
        text(c,60,51,"Dad",30,q.PEN,slant=.23)
        oval(c,0,92,74,11,"3a2430",None,a=.25)
        box(c,-58,66,116,24,"8a5a38",6,3);line(c,[(-46,71),(46,71)],"c08a5c",4)   # it stands in a wooden card holder

def wristwatch(c,r):
    _,elbow,hand,_=next(a for a in r["arms"] if a[2]==r["hands"]["r"])
    x,y=[.72*h+.28*e for h,e in zip(hand,elbow)]
    oval(c,x,y,13,13,"fffada",q.PEN,4)
    line(c,[(x-6,y-5),(x,y),(x+8,y-3)],q.PEN,2)

def c02_shift(s):
    with Frame(s) as f:
        f.on("MOM","idle","sink",over=dict(emo="sad",look=(.4,.8),blink=.67+.33*bell(s.u,.02,1.42),mouth=.04+.95*bell(s.u,.02,1.42),
             reach={"r":(.16,-.59)}),after=wristwatch)
        f.put(1221,lambda c:postcard(c,1701,868,.65))
c02_distance=c02_shift

def hill(s):
    a=s.shot.action
    with Frame(s) as f:
        u=s.t-s.shot.line["t0"]
        first=f.id=="c02_n1"
        joke=f.id=="c02_n2"
        turn=bell(u,2.7,3.9)+.55*bell(u,4,4.7) if joke else 0
        lift=ramp(u,2.25,3) if f.id=="c02_n3" else float(f.id=="c02_b1")
        def cargo(c,r):
            bags(c,r,u)
            x,y=r["hands"]["r"]
            with local(c,x,y,r["h"]/440,.24+.48*turn):
                q.P.cello(c,17,14)
            q.grasp(c,"BEN",r,"r")
        def carry(p):
            return dict(face_yaw=.26,look=(.85,0),emo="happy" if lift else "focused",reach={"l":(-.25,-.44-.052*lift),"r":(.29,-.46-.025*lift)})
        def book(c,r):
            x,y=r["hands"]["r"]
            with local(c,x,y,.75,-.1):
                box(c,-138,-80,141,167,"993849",5,3)
                box(c,-127,-74,124,151,q.PAPER,3,2)
                text(c,-65,-42,"CELLO",23)
                text(c,-65,-10,"Lessons",20)
                oval(c,-65,34,28,27,"f19168",q.PEN)
                text(c,-65,34,"1",31)
            q.grasp(c,"ROSIE",r,"r")
        if first:
            f.walk("BEN",(748,1100),(1260,1100),f.said("so"),over=carry,after=cargo)
            f.walk("ROSIE",(309,1060),(810,1060),f.said("so"),after=book,emo="happy",over=dict(reach={"r":(.19,-.46),"l":(-.16-.09*turn,-.35-.44*turn)}))
        else:
            f.on("BEN",at=(1260,1100),over=carry,after=cargo)
            f.on("ROSIE","point" if joke and u>3.65 else "idle",(810,1060),
                 emo="laugh" if joke and u>3.5 else "smile",after=book,over=dict(reach={"r":(.19+.085*turn,-.46-.055*turn),"l":(-.16,-.35)}))
            if joke:
                for j,x in enumerate((1770,2050)):
                    f.on("PUPIL"+str(j+8),"jump",(x,1080+42*j),-1,t=max(0,s.u-f.said("jump")-.09*j+.52),emo="shock")
            else:
                f.on("GRAN0","point" if u<1.3 and not lift else "talk",(1720,1100),-1,emo="surprise")
c02_shop=c02_cello=c02_lesson=c02_jump=c02_cue=c02_offer=c02_lift=c02_easy=hill

CUTS.extend([
 ("c02_n4",[cut(Y,"c02_fists",(1070,807,1.88)),cut(Y,"c02_scrap","wide","wide"),
            cut(Y,"c02_scale",(1120,799,1.43)),cut(Y,"c02_goose",(1070,790,2.31),"close")],
           [("his",.23),("cars",.66,-.46),("once",.82)]),
 ("c02_o1",[cut(Y,"c02_angry",(1175,743,2.03),"close",True)]),
 ("c02_n5",[cut("gorge:day+wide","c02_fair","wide","wide"),cut(W,"c02_car",(1200,561,.93),"wide")],[("you",.61)]),
 ("c02_n6",[cut(W,"c02_loves",(746,422,1.49)),cut(W,"c02_return",(1480,458,1.76)),
            cut(W,"c02_tons",(1374,815,2.24),"close")],[("there's",.24),("seven",.82)])])
PAN.update(c02_return=(-15,252,1.14),c02_fair=(72,-84,1.12))

def c02_fists(s):
    with Frame(s) as f:
        f.pair("fist_bump",("BEN","OMAR"),(1070,1080),start=.44)

# Crop a seated driver portrait once, in the same local space as cabin windows.
DRIVER_PORTRAIT=G.passenger("DRIVER",0,"focused",-1)
def c02_scrap(s):
    with Frame(s) as f:
        u=s.t-s.shot.line["t0"]
        fridge=s.u>=f.said("fridges")
        x=-425+1385*ramp(u,2.2,5.95)
        f.options["value"]=270 if fridge else 2800*ramp(u,4.1,5.95)
        f.on("OMAR","wave",(1490,1110),-1,emo="smile",t=u)
        f.on("TOWN4","idle",(554,908),emo="smile")
        f.on("TOWN6","talk",(733,920),-1)
        def load(c):
            if fridge:
                with local(c,957,1070):
                    oval(c,0,0,140,20,"393646",a=.34)
                    for j in (-100,80):box(c,j,-28,24,28,"524655",3,2)
                    box(c,-120,-451,240,429,"b3cec9",13,5)
                    for y,h in ((-449,129),(-317,293)):
                        box(c,-119,y,209,h,"fff9e7",10,4)
                        box(c,-104,y+22,14,75,"809398",6,3)
                    box(c,5,-416,51,38,"ffa141",3,2)
            else:
                OB.car(c,x,1070,215,driver=False,wheel_angle=OB.roll("car",x+425,215))
                with local(c,x+68,773,.435):
                    c.rectangle(-132,0,264,255); c.clip()
                    c.set_source_surface(DRIVER_PORTRAIT,-206,0); c.paint()
        f.put(1070,load)
c02_scale=c02_scrap

def c02_goose(s):
    with Frame(s,value=9) as f:
        def show(c,r):
            x,y=r["hands"]["l"]
            t=s.u-f.said("angry" if f.id=="c02_o1" else "goose")
            with local(c,x,y,.73,-.08*bell(t,0,.5)):
                q.snapshot(c,-164,-26,1,max(0,t))
                k=ramp(t,.15,.55) if f.id=="c02_o1" else 0
                if k: q.poly(c,[(13,-199),(13,-199+153*k),(13-112*k,-199)],"ffefbc",3)
            q.grasp(c,"OMAR",r,"l")
        f.on("OMAR","idle",(1320,1070),-1,over=dict(reach={"l":(-.27,-.57)},emo="surprise" if s.u>1.6 else "smile"),after=show)
c02_angry=c02_goose

def c02_fair(s):
    with Frame(s,t=.61+.047*s.u,rosie=None,people=[None]*12) as f:
        def banner(c):
            for x in (2050,2320):line(c,[(x,295),(x,70)],"824539",9)
            box(c,2030,78,315,104,"a7353c",7,4)
            text(c,2188,108,"WINTER FAIR",41,"fff2ca")
            text(c,2188,155,"OPENS SATURDAY",31,"fff2ca")
        f.put(400,banner)

def c02_car(s):
    with Frame(s,turn=s.u*.86) as f:
        f.on("OMAR","point" if f.id=="c02_n6" else "idle",(723,710),1,
             over=dict(emo="happy" if f.id=="c02_n6" else "smile",look=(.8,-.6)))
        if f.id=="c02_n5":
            x=1910+188*s.u
            f.put(10,lambda c:G.car(c,x,184-(x-1540)*98/920,.215,s.u,rosie=None,people=[None]*12))
c02_loves=c02_return=c02_tons=c02_car

# Cut from greeting to a separate workday montage, then to a photo.
NEW_TIME={"c02_n4_02","c02_n4_04"}
# He answers Granny on his right. The lead-only check sees just Rosie on his left.
WAIVE={"EYELINE":{"c02_easy"}}

CUTS.extend([
 ("c02_n7",[cut(D,"c02_promise",(1740,837,3.43),"close"),cut(D,"c02_practise",(1820,894,1.48)),
            cut(D,"c02_align",(1860,934,3.11),"close")],[("so",.36),("just",.79)]),
 ("c02_n8",[cut(H,"c02_post",(523,857,1.81)),cut(H,"c02_name",(496,1060,4.64),"close")],[("one",.32)]),
 ("c02_n9",[cut(H,"c02_read",(690,835,1.96)),cut(H,"c02_again",(683,760,2.83),"close"),
            cut(H,"c02_pocket",(660,935,3.96),"close")],[("you read it again",.4),("then",.68)]),
 ("c02_r1",[cut(H,"c02_question",(1650,748,3.24),"close",True)]),
 ("c02_b2",[cut(H,"c02_lie",(726,704,3.65),"close",True)]),
 ("c02_n10",[cut(H,"c02_crack",(622,1086,3.85),"close")])])

def c02_promise(s):
    u=s.t-s.shot.line["t0"]
    with Frame(s,memory=True,plates=3) as f:
        f.put(1221,lambda c:postcard(c,1701,868,.65))
        if s.shot.action=="c02_promise":return
        k=A.on_seat(q.SL,s.stage,"end_r","ROSIE")
        x,y=M.seated_at("table","ROSIE",*k["seat"][:2],k["d"],k["scale"])
        dip=ramp(u,3.34,4.25)-bell(u,4.38,5.51)
        tx=1940-17*ramp(u,5.5,6.07)
        ty=964-70*(1-dip)
        def reach(p):
            return A.touch(p,"ROSIE",x,y,k["scale"],l=(tx+24,ty-9),r=(tx+49,ty))
        f.seat("ROSIE","end_r","table",over=reach,emo="smile")
        def set_down(c):
            r=s.rigs["ROSIE"]
            q.plate(c,tx,ty)
            for lab in "lr":
                M.redraw_arm(c,"ROSIE",r,lab);q.grasp(c,"ROSIE",r,lab,-1)
        f.put(1230,set_down)
c02_practise=c02_align=c02_promise

def hall(s):
    with Frame(s,post=False) as f:
        u=s.t-s.shot.line["t0"]
        post=f.id=="c02_n8"
        read=f.id=="c02_n9"
        crack=f.id=="c02_n10"
        fold=ramp(s.u,f.said("then"),f.said("then")+.51) if read else 1
        hide=ramp(s.u,f.said("put"),f.said("pocket")+.28) if read else 1
        if post:
            def slip(c):
                a=ramp(u,.47,.79); b=ramp(u,.79,1.28)
                if b:oval(c,389+121*b,1082,82,24,"663835",a=.22*b)
                with local(c,389+121*b,790+254*a*a+27*b,1,.12*bell(u,.51,1.05)):
                    c.scale(1,.1+.9*a-.58*b)
                    if u>.47:q.envelope(c,0,0,1.13)
                if .45<u<.95:box(c,301,782-17*bell(u,.45,.95),174,17,"df9a33",3,2)
            f.put(970,slip)
        def hold(c,r):
            if not read or hide>=1:return
            x,y=r["hands"]["r"]
            with local(c,x,y,1,-.09):
                # Fold the same sheet twice, then tuck it below the pocket seam.
                width=122-65*fold-12*hide
                top=-111+90*fold
                bottom=29-43*hide
                c.rectangle(-145,-200,200,max(0,200+bottom-9*hide))
                c.clip()
                box(c,8-width,top,width,29-top,q.PAPER,3,3)
                line(c,[(12-width,(top+29)/2),(4,(top+29)/2)],"dac4ad",2)
            q.grasp(c,"BEN",r,"r")
        def ben(p):
            a={}
            if read:
                a.update(emo="sad" if u>.68 else "focused",look=(.45,.68-.91*bell(u,1.85,2.27)),
                         reach={"r":(.26-.21*hide,-.49+.119*hide),"l":(-.15,-.34)})
            elif post or crack:a.update(look=(-.6,1.),emo="surprise")
            else:a.update(emo="sad",look=(.92,.05))
            if crack:a.update(root_y=.016+.005*ramp(u,1.1,2.68))
            return a
        f.on("BEN","idle",(638,1100),over=ben,after=hold)
        if not (read or post or crack):
            def ticket(c,r):
                x,y=r["hands"]["l"]
                with local(c,x,y,.58,.12):
                    box(c,-142,-43,151,91,"a7353c",4,3)
                    text(c,-65,-17,"WINTER",27,"fff2ca")
                    text(c,-65,16,"FAIR",35,"fff2ca")
                q.grasp(c,"ROSIE",r,"l")
            f.on("ROSIE","talk" if f.id=="c02_r1" else "idle",(1770,1060),-1,
                 over=dict(reach={"l":(-.17,-.51)},emo="smile",look=(-.75,-.25),fx={"sparkle"}),after=ticket)
        if crack:
            def split(c):
                q.ground(c,638,1100,s.scale(1100),2,q.signature("c02_b2",1),None)
                q.crack(c,612,1105,1.15,.14+.86*ramp(u,1.74,2.73))
            f.put(1098,split)
c02_post=c02_name=c02_read=c02_again=c02_pocket=c02_question=c02_lie=c02_crack=hall
