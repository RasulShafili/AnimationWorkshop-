"""The first no. All clocks are local to the shot, voice cues use the aligned line."""
import math
import sn_kit as q
from sn_kit import Frame, cut, HB, K, M, first_picture, grip_picture, ramp

CUTS, AIR, WAIVE, NEW_TIME = [], set(), {}, set()
END = "harbour:storm+end"
INSERT = (1200,675,.86)
BX = -3.8          # Ben's boat: clear of the black tyre on the wall behind his head
DX = 173           # the same .6 m in plate pixels, for the cameras

def shot(fn, stage, cam, size="medium"):
    return cut("harbour:storm+"+stage if stage!="page" else "page:day", fn.__name__, cam, size)

def line(lid, beats, *words):
    CUTS.append(("c07_"+lid, beats, [(w,(i+1)/len(beats)) for i,w in enumerate(words)]))

def c07_listen(s):
    with Frame(s) as f:
        t=s.u
        f.rosie("book")
        f.wall("BEN", 11-M.run(1,1,"BEN")["travel"]*K.height("BEN")/K.PPM if t<1 else 11, "run" if t<1 else "idle",
               over=dict(emo="scared",look=(.7,.1), **({"ra":(1.44,1.33)} if t>=1 else {})))

def c07_whistle(s):
    with Frame(s) as f:
        f.omar(blow=True,turn=.24,over=dict(blink=.9*q.bell(s.u,.4,1.6)))

def c07_sea(s):
    with Frame(s,wave=1.) as f:
        f.omar(blow=True)

line("n1",[shot(c07_listen,"end",(990,735,1.32),"wide"),shot(c07_whistle,"rock",(1220,850,3.6),"close"),
           shot(c07_sea,"wide","rock","wide")],"he has","he's been")

def c07_three_hundred(s):
    with Frame(s) as f:
        f.wall("BEN",1.3,over=dict(emo="scared",head_x=.03*math.sin(s.u*2),look=(.8,.4)))
        f.wall("MASTER",3.1,"wave")

def c07_master(s):
    def ring(c,r):
        x,y=r["arms"][1][1][:2]
        R=r["head"][2]
        for i in range(8):
            c.set_source_rgb(*((1,.35,.09) if i%2 else (1,.95,.76)))
            c.set_line_width(.33*R)
            c.arc(x+.39*R,y+.76*R,.72*R,i*math.pi/4,(i+1)*math.pi/4+.01)
            c.stroke()
    with Frame(s) as f:
        f.options.update(rows_=2,crowd="smile_still")
        f.wall("MASTER",3.1,"wave",after=ring,turn=.22,over=lambda p:dict(reach={**p.get("reach",{}),"r":(.30+.035*math.sin(6*s.u),-1.0)},elbows={}))

line("n2",[shot(c07_three_hundred,"wall",(1190,736,1.03),"wide"),
           shot(c07_master,"wall",q.wall_frame("harbour:storm+wall",("MASTER",3.1)))],"they're standing")

def c07_twice(s):
    with Frame(s,wave=1) as f:
        t=s.u
        a=f.said("waves")-.46
        x=-5.1+1.45*ramp(t,0,a)-1.45*ramp(t,a,a+.42)+1.28*ramp(t,a+.42,a+.88)-1.32*ramp(t,a+.88,a+1.32)
        f.boat("row",x,depth=13.6,emo="angry" if t>a else "focused")

def c07_over(s):
    with Frame(s,wave=1,eye=1.6) as f:
        f.omar()
        f.boat("row",-4+2.7*ramp(s.u,0,s.shot.duration),depth=11.88,t=s.u+3.2,emo="angry")

def c07_pull(s):
    with Frame(s,wave=.22) as f:
        f.pull(ben=dict(lamp=False,over=dict(emo="angry",blink=q.bell(s.u,.95,1.75))))

line("n3",[shot(c07_twice,"boat",(1180,790,1.18),"wide"),shot(c07_over,"rock",(740,715,1.19),"wide"),
           shot(c07_pull,"rock",(1100,812,3.05))],"twice","his jacket")

def c07_strain(s):
    q.insert_grip(s,"strain",t0=.6)

def c07_trapped(s):
    with Frame(s) as f:
        f.omar(turn=.28,over=dict(look=(.5,.96),emo="scared",blink=q.bell(s.u,1.35,1.82)))

def c07_promise(s):
    with Frame(s) as f:
        f.omar(turn=-.25,over=dict(look=(-.85,0),emo="sad",mouth=f.voice("OMAR")))

line("n4",[shot(c07_strain,"rock",INSERT,"close"),shot(c07_trapped,"rock",(1220,850,3.6),"close")],"he's trying")
line("o1",[shot(c07_promise,"rock",(1205,826,5.1),"close")])

def c07_bargain(s):
    with Frame(s) as f:
        f.boat(x=BX,depth=13.6,over=dict(emo="shout",mouth=.55),turn=.5)
        for t in [f.said("will"), f.said("will",1)]:
            f.ask(t0=t,torn=t+.59)

def c07_helpless(s):
    with Frame(s) as f:
        f.omar(yes=[f.said("yes",i) for i in (1,2)],turn=-.25,over=dict(look=(-.8,.05)))

line("n5",[shot(c07_bargain,"boat",(1190+DX,700,2.12)),shot(c07_helpless,"rock",(1210,850,3.7),"close"),
           q.grip_cut()],"me","and nothing")

def c07_lost(s):
    with Frame(s,wave=.3) as f:
        f.boat(x=BX,depth=13.6,emo="sad",lamp=False)
        f.things.append(q.armband_afloat(s,-3.0,14.48,t=s.u))

line("n6",[q.first_cut(),shot(c07_lost,"boat",(1570+DX,1000,3.1),"close")],"one armband")

def aboard(f,mode,face=None,**boat):
    """Ben and the No Book in the boat. The book comes from the RIGHT: Rosie stands at the right end of the wall.
    arc | bonk | read | show | hold (open, low) | hug (closed, at his chest). face = fn(pose) or dict, more of his face."""
    t=f.t
    hit=mode in ("arc","bonk")
    high=mode=="show"
    k=ramp(t,0,.53)
    def pose(p):
        if mode=="arc":
            return dict(emo="sad",look=(.25,.9),blink=.25)
        if mode=="bonk":
            return dict(emo="scared",blink=q.bell(t,-.1,.42),mouth=.45,look=(.8,-.5*ramp(t,.5,.8)),
                        head_x=-.03*q.bell(t,0,.4),face_roll=-.16*q.bell(t,0,.5))
        g=M.legs("BEN")["sh_y"]
        h=g+(.36-.09*k if mode=="read" else .12-.18*k if high else .28 if mode=="hold" else .275)
        near=.27 if high else .12
        q_=dict(reach={"l":(near,h),"r":(near+(.255 if high else .285 if mode!="hug" else .15),h-.025)},emo="shout" if high else "scared",
                look=(.8,-.35) if high else (.56,.7),mouth=f.voice("BEN") if high else .13)
        q_.update(face(p) if callable(face) else face or {})
        return q_
    b=f.boat(x=BX,depth=13.6,over=pose,lamp=False,**{"turn":.42,**boat})
    def paint(c,sea):
        r=b.rig
        x,y,R=r["head"]
        m=sea.lens.m(b.d)
        if hit:
            u=t-f.s.shot.duration if mode=="arc" else t
            a=max(0,-u/1.2)
            v=ramp(u,0,.73)
            c.save()
            c.rectangle(0,0,2400,b.origin[1]-.43*m); c.clip()
            if v<.86: q.book(c,x+.30*R+2.35*m*a+.62*m*v,y-1.02*R-.10*m-.42*m*math.sin(1.9*a)+1.15*m*v*v-.30*m*math.sin(v*math.pi),
                   m*(1-.30*min(1,a)),"wavy",-u*6 if u<0 else -v*1.48)
            c.restore()
            if mode=="bonk" and t<.75:                              # three small stars where it hit
                for i in range(3):
                    w=ramp(t,0,.3); g=-2.3+.75*i
                    K._star(c,x+.2*R+(.9+.75*w)*R*math.cos(g),y-.55*R+(.9+.75*w)*R*math.sin(g),.05*m*(1-ramp(t,.45,.75)),K.C("ffd54a"))
        else:
            l,h=r["hands"]["l"]; a,z=r["hands"]["r"]
            if mode=="hug":
                q.book(c,(l+a)/2,(h+z)/2-.02*m,m,"wavy",b.pitch-.10)
            else:
                q.open_book(c,(l+a)/2,(h+z)/2-.095*m,m,rot=b.pitch)
            M._hands(c,dict(who="BEN",r=r))
    f.things.append(HB.Thing(None,paint))
    return b

def c07_arc(s):
    with Frame(s) as f:
        f.omar()
        aboard(f,"arc")

def c07_bonk(s):
    with Frame(s) as f: aboard(f,"bonk")

def c07_pitcher(s):
    with Frame(s) as f:
        f.rosie("throw",t=.55+.18*s.u,turn=.38)

line("n7",[shot(c07_arc,"boat",(1480+DX,663,1.34),"wide"),shot(c07_bonk,"boat",(1230+DX,668,2.55),"close"),
           shot(c07_pitcher,"end","rosie","wide")],"the head","rosie")

def c07_read(s):
    with Frame(s) as f: aboard(f,"read")

def c07_blank(s):
    with Frame(s) as f:
        f.page(q.rows_before(413,4)+[(413,"ROSIE","","rosie")],finger=(4,"answer") if s.u>f.said("after") else None)

line("n8",[shot(c07_read,"boat",(1180+DX,723,2.34)),shot(c07_blank,"page",(1200,846,.96),"close")],"four hundred")

def c07_hint(s):
    with Frame(s) as f:
        k=ramp(s.u,.55,1.1)
        g=M.legs("ROSIE")
        f.rosie(turn=.31+.22*k*math.sin(13*s.u),over=dict(reach={"l":(-.44+.34*k,g["sh_y"]-.1*k)}))

def c07_understand(s):
    with Frame(s) as f:
        aboard(f,"hold",dict(look=(.7,.68-1.23*ramp(s.u,.6,1)),mouth=.2+.16*math.sin(17*s.u)),turn=.35)

line("n9",[shot(c07_hint,"end","rosie"),shot(c07_understand,"boat",(1150+DX,665,3.0),"close")],"nobody")

def speech(f,who,words,start,side):
    def bubble(c):
        if f.t<start: return
        x,y,r=f.s.rigs[who]["head"]
        q.I.bubble(c,words,len(words.split()),x+side*(r+208 if who=="BEN" else r+136),y-(171 if who=="BEN" else 45),(x+(1.12 if who=="BEN" else 1.36)*r*side,y+.2*r),30*(f.t-start),size=33,maxw=245)
    f.things.append(HB.Thing(None,lambda c,sea: bubble(c)))

def c07_ask(s):
    with Frame(s) as f:
        aboard(f,"show")
        speech(f,"BEN","Will you say no to me?",f.said("will"),1)
        f.things[-2:] = reversed(f.things[-2:])  # the book masks the tail

def c07_yes(s):
    with Frame(s) as f:
        f.rosie("shout",yes="voice",turn=.26)
        speech(f,"ROSIE","YES!",f.said(),-1)

line("b1",[shot(c07_ask,"boat",(1230+DX,612,1.67),"wide")])
line("r1",[shot(c07_yes,"end",(1330,717,3.1),"close")])

def c07_lips(s):
    """the smile that must not stop, as big as the picture"""
    with Frame(s) as f:
        f.rosie("fight",fight=(.35,s.shot.duration+1.3),turn=.06,over=dict(root_x=0,lean=0))

def c07_fight(s):
    with Frame(s) as f:
        f.rosie("fight",fight=(0,s.shot.duration),turn=.15)

def c07_hope(s):
    with Frame(s,crowd="smile_still") as f:
        f.rosie("fight",fight=(-1,2),turn=.27)
        f.wall("WOMAN",q.WOMAN_X,turn=.35,over=dict(look=(.94,.14)))

def c07_break(s):
    with Frame(s,crowd="smile_still") as f:
        t0=f.said()
        f.voice=lambda who: .8*(1-ramp(s.u,t0+1.35,t0+1.8))      # one word, held as long as the picture needs it
        f.rosie("shout",no=t0,turn=.15)
        def burst(c,sea):                                          # the rain jumps off her hood
            x,y,r=s.rigs["ROSIE"]["head"]; u=(s.u-t0)/.75
            if 0<u<1:
                for i in range(26):
                    g=math.pi*(1.08+.84*i/25)+.05*math.sin(7*i); w=r*(1.42+(1.1+.5*(i*7%5)/4)*ramp(u,0,1)); ln=r*.20*(1-u)
                    x0,y0=x+w*math.cos(g),y+w*math.sin(g)+.9*r*u*u
                    q.line(c,[(x0,y0),(x0+ln*math.cos(g),y0+ln*math.sin(g))],"e8f6ff",.055*r*(1-.6*u))
        f.things.append(HB.Thing(None,burst))
        speech(f,"ROSIE","NO!",t0,-1)

ROSIE=(1440,718,4.55)
WOMAN=(1210,620,4.06)
line("n10",[shot(c07_lips,"end",(1440,722,11.5),"close"),shot(c07_fight,"end",ROSIE,"close"),
            shot(c07_hope,"end",(1320,693,2.95))],"she fights","that word")
line("r2",[shot(c07_break,"end",(1376,722,4.15),"close")])

def c07_release(s):
    with Frame(s,crowd="smile_still") as f:
        ben=aboard(f,"hug",dict(look=(.63,-.46),face_roll=-.11*ramp(s.u,0,.65)),real=.34,laugh=True,turn=.25)
        f.things.append(HB.Thing(None,lambda c,sea: HB.tears(c,ben.rig,.7*ramp(s.u,.35,1.1))))

line("n11",[shot(c07_release,"boat",(1140+DX,655,3.0),"close")])

def c07_out(s):
    with Frame(s) as f:
        f.options["crowd"]=[(0,"smile_still"),(f.said("smiles"),"shock")]
        f.rosie(over=dict(emo="scared"))
        f.wall("WOMAN",q.WOMAN_X,smile=True,out=.61)

def c07_scream(s):
    with Frame(s,crowd="shock") as f:
        f.voice=lambda who: .95
        f.wall("WOMAN",q.WOMAN_X,d=-1,turn=.12,no=.16,over=dict(emo="scared"))

def c07_help(s):
    with Frame(s,crowd=[(0,"shock"),(.1,"run_help")],helpers=(s.u+1.62,.55,0.)) as f:
        f.wall("MASTER",-7.68,"throw",t=max(0,s.u-.76),over=dict(emo="scared"),
               after=lambda c,r: HB.belt(c,*r["hands"]["l"][:2],.27*r["h"]*K.PPM/K.height("MASTER")) if s.u<1.38 else None)

line("n12",[shot(c07_out,"wall",(1840,770,2.0),"wide"),shot(c07_scream,"end",WOMAN,"close"),
            shot(c07_help,"wall",(1200,850,1.08),"wide")],"then somebody","then everybody")

def c07_off(s):
    q.insert_grip(s,"open",bands=1,t0=1.03)

def swell(f,height):
    """One sea surface for the water strokes, wet masks, boat pitch and both heads."""
    def lift(c,scene):
        sea=scene.sea
        base=sea.shape
        def shape(x,d):
            return base(x,d)+height/sea.amp/sea.damp(x,d)*HB.np.exp(-((d-13.)/2.3)**2)
        sea.shape=shape
    f.things.append(HB.Thing(-12,lift))

def float_band(f,o):
    """the last armband rides on the water at his shoulder: it is what keeps his head out"""
    def band(c,x,y,m):
        q.armband(c,x,y,m,.22+.05*math.sin(3*f.t))
        q.oval(c,x,y+.085*m,.12*m,.020*m,"dbe9f4",None,1,.85)
    def go(c,sea):
        sh,el=sorted(o.rig["arms"],key=lambda a:a[0][0])[0][:2]
        m=sea.lens.m(o.d)
        HB.graded(c,sea.tod,lambda c:band(c,sh[0]+.005*m,sh[1]+.035*m,m))
    f.things.append(HB.Thing(None,go))

def open_palm(f,b):
    """fingers on the reaching hand: open, waiting"""
    def go(c,sea):
        r=b.rig; x,y=b.hand[:2]; m=sea.lens.m(b.d)
        el=min(r["arms"],key=lambda a:math.hypot(a[2][0]-x,a[2][1]-y))[1]
        g=math.atan2(y-el[1],x-el[0])
        def draw(c):
            c.save(); c.translate(x,y); c.rotate(g)
            for a,ln in ((-1.15,.095),(-.42,.125),(-.12,.135),(.18,.128),(.46,.108)):
                p=[(.03*m*math.cos(a),.05*m*math.sin(a)),(ln*m*math.cos(a),ln*m*math.sin(a))]
                q.line(c,p,"856f5a",.046*m)
            q.oval(c,.012*m,0,.062*m,.055*m,"f2c9a4","856f5a",.008*m)
            for a,ln in ((-1.15,.095),(-.42,.125),(-.12,.135),(.18,.128),(.46,.108)):
                q.line(c,[(.02*m*math.cos(a),.04*m*math.sin(a)),(ln*m*math.cos(a),ln*m*math.sin(a))],"f2c9a4",.032*m)
            c.restore()
        HB.graded(c,sea.tod,draw,.35)
    f.things.append(HB.Thing(None,go))

def c07_swept(s):
    with Frame(s,crowd="run_help",helpers=(6+s.u,.30,-1.),wave=1) as f:
        t=s.u-f.said("wave")
        swell(f,.52*q.bell(t,-1.25,.50))
        f.boat("sit",-5.0,depth=13.4,lamp=False,turn=.5,over=dict(emo="shout",mouth=.6,look=(.8,.3)))
        o=f.omar("float",x=.06-2.35*ramp(t,-.35,1.13),depth=12.25,face=-1,
               over=dict(emo="scared" if t>-.75 else "surprise",mouth=.43,look=(-.8,-.45)))
        float_band(f,o)

line("n13",[shot(c07_off,"rock",INSERT,"close"),shot(c07_swept,"rock",(700,790,1.38),"wide")],"he's free")

def adrift(s,ben=None,omar=None,gap=0,wave=0):
    with Frame(s,crowd="run_help",helpers=(4+.21*s.u,.30,-1.),wave=.7,rock_=False) as f:
        for name,settings in (("BEN",ben),("OMAR",omar)):
            if settings is not None and s.shot.line["who"]==name:
                settings.setdefault("over",{})["mouth"]=f.voice(name)
        if wave: swell(f,wave)
        if s.shot.action not in {"c07_doubt","c07_admit","c07_sorry","c07_whisper"}:
            float_band(f,f.omar("float",x=-3.6+gap,depth=13.9,d=-1,face=-1,**(omar or dict(emo="sad"))))
        if s.shot.action=="c07_again": return
        hx=-5.15+1.46
        b=f.boat("reach",-5.15,depth=13.4,lamp=False,hand=lambda sea:sea.lens.pt(hx,sea.sea.at(hx,13.4)+.50+.012*math.sin(2.3*s.u),13.4),**(ben or dict(emo="sad")))
        open_palm(f,b)
        def saved(c,sea):
            x,y=b.origin
            m=sea.lens.m(b.d)
            c.save(); c.translate(x,y); c.rotate(b.pitch)
            q.book(c,-.56*m,-.46*m,.79*m,"wavy",-.17)
            c.restore()
        f.things.append(HB.Thing(None,saved))

def c07_overboard(s):
    adrift(s,gap=1.31-.81*ramp(s.u,0,1.85))

def c07_wait(s):
    q.insert_hand(s)

def c07_doubt(s):
    adrift(s,ben=dict(over=dict(emo="scared",look=(.75,.55),mouth=.23)))

def c07_offer(s):
    adrift(s,ben=dict(emo="sad"),gap=.5)

def c07_forgot(s):
    adrift(s,omar=dict(no=.12,over=dict(emo="angry",look=(-.8,-.45))),gap=.5)

def c07_admit(s):
    adrift(s,ben=dict(over=dict(emo="sad",face_roll=.19*q.bell(s.u,.25,1.3),
             look=(.78,.32+.53*q.bell(s.u,.25,1.3)),mouth=.2*(1-ramp(s.u,.18,.48)))))

def c07_hold(s):
    q.insert_hand(s,wave=.06)

def c07_sorry(s):
    adrift(s,ben=dict(emo="sad",turn=.42))

def c07_again(s):
    adrift(s,gap=.5*(1-ramp(s.u,.25,1.75)),omar=dict(emo="sad",turn=.36))

def c07_whisper(s):
    adrift(s,ben=dict(emo="sad",turn=.38))

def c07_one_wave(s):
    adrift(s,wave=.63*q.bell(s.u,.04,s.shot.duration))

def c07_take(s):
    q.insert_hand(s,"grip")

BEN=(1240,650,3.92)
line("n14",[shot(c07_overboard,"boat",(1290,810,1.25),"wide"),shot(c07_wait,"boat",INSERT,"close"),
            shot(c07_doubt,"boat",BEN,"close")],"and you hold","and now")
line("b2",[shot(c07_offer,"boat",(1350,801,1.94))])
line("o2",[shot(c07_forgot,"boat",(1590,862,3.65),"close")])
line("n15",[shot(c07_admit,"boat",BEN,"close"),shot(c07_hold,"boat",INSERT,"close")],"you just")
line("b3",[shot(c07_sorry,"boat",(1210,650,3.08))])
line("o3",[shot(c07_again,"boat",(1530,862,3.83),"close")])
line("b4",[shot(c07_whisper,"boat",BEN,"close")])
line("n16",[shot(c07_one_wave,"boat",(1150,687,1.32),"wide"),shot(c07_take,"boat",INSERT,"close")],"then he")

def c07_mine(s):
    with Frame(s,crowd="run_help",helpers=(12+s.u,.30,-2.4),wave=.42,rock_=False) as f:
        b=f.boat("sit",BX,depth=13.6,lamp=False,turn=.34,real=1.,
                 over=dict(head_x=-.04,look=(.84,.04),reach={"r":(.445,-.485)}))
        face=f.face("OMAR",-1,real=.48,turn=.4,over=dict(look=(-.74,0)))
        def friend(c,sea):
            m=sea.lens.m(b.d)
            c.save(); c.translate(*b.origin); c.rotate(b.pitch)
            x,y=M.seated_at("sit","OMAR",.42*m,-.34*m,-1,m/K.PPM)
            p=M.pose("sit",s.u,-1,"OMAR")
            p.update(no_shadow=True)
            p.update(s._face("OMAR",face)(p))
            def draw(c):
                r=K.draw(c,"OMAR",x,y,p,s.u,m/K.PPM,**f._wear("OMAR"))
                HB.armbands(c,r,m,1)
                return r
            HB.graded(c,sea.tod,draw)
            c.restore()
            HB.graded(c,sea.tod,lambda c: M.redraw_arm(c,"BEN",b.rig,"r"))
            c.save(); c.translate(*b.origin); c.rotate(b.pitch)
            HB._hull_out(c,m,sea.tod,1)
            c.restore()
        f.things.append(HB.Thing(None,friend))

line("o4",[shot(c07_mine,"boat",(1200+DX,688,2.36))])

def overlay(c,shot,u,t,camera):
    q.turns(c,shot,u,out=("c07_mine",))

def move(camera,shot,u):
    if shot.action in ("c07_blank","c07_again","c07_read","c07_ask","c07_fight","c07_hope","c07_lips","c07_scream"):
        return dict(camera,cx=shot.camera[0])
    return camera

# The insert of the lips deliberately cuts the head. The book label turns with its
# cover, whose local bounding box is axis-aligned only before the spin.
WAIVE.update(HEAD_EDGE={"c07_lips"}, TEXT_OUT={"c07_arc","c07_bonk"})
# The harbour master winds up over his shoulder to launch the second rope.
WAIVE["ELBOW"]={"c07_help"}
