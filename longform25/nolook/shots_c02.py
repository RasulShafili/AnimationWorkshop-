"""The short ladder, the rules, and Rosie's swing."""
import math
import nl_kit as q
import nl_places as P
from nl_kit import Frame, cut, K, M, oval, line

ROOF = "school_roof:dawn"
BELOW = "school_roof:day+below"
ST = "street:day+noplates"
G = "garden:night"
CUTS = [
    ("c02_n1",[cut("roofs:dawn","six_am",(1200,650,1.18),"full"),
               cut("street:dawn+sill","curtains",(1200,555,1.08),"close"),
               cut(ROOF,"grounded",(1344,749,1.67),"full")],
     [("then the caretaker",.43),("now you",.76,-.24)]),
    ("c02_o1",[cut(BELOW,"short_ladder",(1260,760,1.02),"wide",True)]),
]
AIR = {"six_am","curtains","grounded","short_ladder"}
NEW_TIME, WAIVE = set(), {}

def ease(v):
    v = max(0,min(1,v))
    return v*v*(3-2*v)

def cue(s,word,fallback):
    return next((a-s.shot.start*s.length/(s.shot.stop-s.shot.start) for a,b,w in s.shot.line["words"]
                 if w.lower().strip(".,!?")==word),fallback*s.length)

def actor(f,who,pos,move="idle",d=1,over=None,depth=None,shut=False,t=None,**kw):
    """Raised marks, where floor perspective would change the actor's height."""
    s=f.s
    if who not in ("BEN","LBEN"):
        f.watch(who,pos["x"],d,shut)
    def draw(c):
        r=M.draw(c,move,who,**pos,d=d,t=s.u if t is None else t,
                 over=s._face(who,q.face(who,over,shut=shut)),**kw)
        s.rigs[who]=r
        q.costume(c,r,f.data,s.u)
    s.put(depth or pos["floor"],draw)

def six_am(s):
    with Frame(s,live={"extra":dict(speed=60,rise=75)}) as f:
        f.fly("glide",(850,1000),(1490,544),ground=1110)

def curtains(s):
    v=s.u/s.length
    k=ease((v-.25)*2)
    pos=P.at(s.stage,"inside")
    h=K.height("CARETAKER",pos["scale"])
    def pull(p):
        """Both fists hold the edges of the curtains until his arms are spread, then he lets go."""
        edge=600*.78*k+26
        out=ease((v-.80)/.16)
        dx=min(edge/h,.33)
        return {hand:(d*(dx*(1-out)+.15*out),-(.56-.10*min(1,k*2.5))*(1-out)-.36*out) for hand,d in (("l",-1),("r",1))}
    with Frame(s,live={"extra":dict(open=k,plate=None)}) as f:
        actor(f,"CARETAKER",dict(P.at(s.stage,"inside"),floor=1310),depth=350,shut=v<.84,
              over=lambda p:dict(look=(.65,-.85),emo="surprise" if v>.84 else "sad",reach=pull(p)))

def grounded(s):
    x,y=s.xy("land")
    with Frame(s,live={}) as f:
        t=q.X.drop_time(.5)
        if s.u<t:
            f.fly("drop",(x,y-.5*s.scale(y)*K.PPM),ground=y,metres=.5)
        else:
            a=ease((s.u-t)/.36)
            step=t+.42
            if s.u>=step:                                      # a few steps to the edge, then a look down
                w=f.walk("BEN",(x,y),(x+150,y-52),t0=step,over=dict(emo="shame",look=(.5,.9)))
                return
            f.on("BEN","look_around","land",t=s.u-t,over=dict(emo="shame",look=(-.85,.6),
                 motion_yaw=.14+.28*a,root_y=.055*math.sin(math.pi*a),
                 reach={hand:(d*(.26-.13*a),-.82+.47*a) for hand,d in [("l",-1),("r",1)]}))

def short_ladder(s):
    v=s.u/s.length
    with Frame(s,live={"extra":dict(ladder=3.2)}) as f:
        actor(f,"BEN",P.at(BELOW,"edge"),over=dict(emo="shame",look=(-.55,.9)))
        # Two loose groups. They look up at Ben first, then at Omar; two of them whisper.
        for i,(who,x,dy,d) in enumerate(((0,1010,-14,1),(5,1130,26,1),(4,1214,-20,1),(9,1660,20,-1),(13,1752,-16,-1),(10,1868,34,-1))):
            pos=P.at(BELOW,"crowd1")
            up=v<.42+i*.06
            pos.update(x=x,floor=pos["floor"]+dy,scale=pos["scale"]*(1+dy*.0016))
            actor(f,q.cast.TOWN[who],pos,"look_up" if up else ("idle","laugh","idle","idle","laugh","shrug")[i] if ("laugh" in M.MOVES and "shrug" in M.MOVES) else "idle",d=d,
                  over=dict(look=(.4*d,-.85 if up else 0)),t=s.u+i*.3)
        actor(f,"OMAR",dict(P.at(BELOW,"omar"),x=1346),"talk",1,
              over=lambda p:dict(motion_yaw=.15,face_yaw=.23,emo="focused" if v<.52 else "smile",
                  reach={"l":(-.22,-.51-.08*math.sin(v*9)),"r":(.26,-.57)}))

CUTS += [
    ("c02_n2",[cut(G,"believes",(1410,859,2.55),"close"),cut(G,"trust",(1400,843,1.82),"full"),
               cut(G,"weightless",(1410,700,3.85),"close")],[("once",.44),("lighter",.85)]),
    ("c02_n3",[cut(ST,"people_count",(765,855,2.05)),
               cut(ST,"cat_count",(893,886,2.43),"full"),
               cut(ST,"dog_exempt",(1480,768,1.58),"full")],
     [("cats",.5,-.37),("dogs",.68)]),
]
AIR.update({"trust","weightless","dog_exempt"})
NEW_TIME.update({"c02_n3_02","c02_n3_03"})

GAP=9                                                          # half the space between the two fists: Ben keeps his own hand

def friends(s,close):
    # Both hands target the same world point. Omar closes his eyes before lift.
    meet=1 if close else ease((s.u-cue(s,"held",.75)+.2)/.6)
    v=1 if close else ease((s.u-cue(s,"shoes",.92)+.36)/1.04)
    shut=close or s.u>=cue(s,"closed",.6)
    y=1050-146*v
    scale=s.scale(1050)
    with Frame(s,live={}) as f:
        if v: f.flying=1311
        for i,who in enumerate(("BEN","OMAR")):
            h=K.height(who,scale)
            d=1-2*i
            x=1400-d*82
            emo="smile"
            if i:
                emo="laugh" if close and s.u>.55 else "happy" if close and s.u>.3 else "scared" if shut else "smile"
            elif close and s.u>.55:
                emo="happy"
            pose=dict(lean=.025*math.sin(s.u*2+i)*(1-meet),emo=emo,
                      look=(d*.8,.05),no_shadow=bool(v),foot_roll={"l":.55*v,"r":.35*v},
                      reach={("l" if i else "r"):(d*(.12+meet*((82-GAP)/h-.12)),-.36-meet*(140/h-.36)),
                             ("r" if i else "l"):(-d*(.13+.045*v),-.36-.045*v)})
            actor(f,who,dict(x=x,floor=y,scale=scale),d=d,over=pose,shut=i and shut,depth=1050)

def believes(s):
    """Ben tells him, Omar nods, fists meet on "best friend", and he shuts his eyes on "believes"."""
    bump=cue(s,"best",.35)
    a=ease((s.u-bump+.25)/.3)*(1-ease((s.u-bump-.45)/.45))
    trust=cue(s,"believes",.7)
    with Frame(s,live={}) as f:
        scale=s.scale(1050)
        for i,who in enumerate(("BEN","OMAR")):
            h=K.height(who,scale)
            d=1-2*i
            x=1400-d*(82+14*(1-a))
            say=(1-a)*(1-ease((s.u-trust+.3)/.4))              # Ben's hands draw it in the air
            near=(d*(.13+a*((abs(1400-x)-11)/h-.13)),-.36-a*(196/h-.36))
            far=(-d*.13,-.36)
            if not i:
                near=(near[0]+.05*say,near[1]-say*(.13+.05*math.sin(s.u*7)))
                far=(far[0]-.05*say,far[1]-say*(.10+.05*math.sin(s.u*7+1.4)))
            nod=.035*math.sin(s.u*8)*(1-a) if i else 0
            f.on(who,"talk" if not i and say>.5 else "idle",(x,1050),d,
                 over=dict(emo="smile" if not i or s.u<bump-.2 or bump+.8<s.u<trust else "happy",look=(d*.8,.05),
                           lean=.02*math.sin(s.u*2+i)+nod,reach={("l" if i else "r"):near,("r" if i else "l"):far}))

def trust(s):
    friends(s,False)

def weightless(s):
    friends(s,True)

def bob(s,x,y,events,h=.34,start=True,look=0.,m=.02):
    """Ben hovers h metres over (x, y) until a time in events drops him; (t, "up") lifts him again. True while in the air."""
    f=s._rules
    up,since=start,-9.
    for t,what in events:
        if s.u>=t: up,since=what=="up",t
    scale=s.scale(y)
    px=scale*K.PPM
    v=s.u-since
    if up:
        k=ease(v/.45) if since>-9 else 1
        f.fly("hover",(x,y-(h+m*math.sin(s.u*3))*k*px),ground=y,leaves=False)
        return True
    if v<q.X.drop_time(h):
        f.t=v                                                  # the fall has its own clock
        f.fly("drop",(x,y-h*px),ground=y,metres=h)
        f.t=s.u
        return True
    v-=q.X.drop_time(h)
    k=math.sin(math.pi*min(1,v/.3))
    f.on("BEN","idle",(x,y),t=v,over=dict(emo="shock" if v<.5 else "sad",look=(look,.1),face_yaw=.5*look,root_y=.06*k,
         reach={"l":(-.13-.12*k,-.35-.13*k),"r":(.13+.12*k,-.35-.13*k)}))
    return False

def people_count(s):
    people,cameras=cue(s,"people",.4),cue(s,"cameras",.7)
    leave=people+.52
    with Frame(s,live={}) as f:
        s._rules=f
        x,y=s.xy("hero")
        bob(s,x,y,[(people,"down"),(cameras-.62,"up"),(cameras+.06,"down")],look=.8 if s.u>cameras-.2 else -.8)
        if s.u<leave:
            f.on(q.cast.TOWN[3],"idle",(716,1002),shut=s.u<people,over=dict(look=(1,0),emo="sad" if s.u<people else "surprise"))
        else:
            f.walk(q.cast.TOWN[3],(716,1002),(420,1002),t0=leave,over=dict(emo="smile"))
        on=s.u>=cameras+.06
        def camera(c):
            ink,body="241f31","4a4560"
            def bar(a,b,w):
                line(c,[a,b],ink,w+6)
                line(c,[a,b],body,w)
            for d in [-1,1]:
                bar((1420,905),(1420+d*62,1010),9)
            bar((1420,1006),(1420,790),11)
            bar((1392,784),(1448,784),10)                      # the head it stands on
            c.save()
            c.translate(1420,744)
            K._poly(c,[(-78,-25),(-40,-19),(-40,19),(-78,25)],"37334a",ink,4)
            oval(c,-79,0,8,25,"9fc4e8",ink,4)
            oval(c,-81,-8,3,7,"ffffff")
            K._poly(c,[(-42,-34),(50,-34),(50,34),(-42,34)],body,ink,4)
            K._poly(c,[(-20,-48),(30,-48),(30,-34),(-20,-34)],"37334a",ink,4)
            K._poly(c,[(8,-20),(40,-20),(40,8),(8,8)],"2c2839",ink,3)
            if on:
                import cairo
                g=cairo.RadialGradient(-25,-18,2,-25,-18,46)
                g.add_color_stop_rgba(0,1,.25,.2,.65)
                g.add_color_stop_rgba(1,1,.25,.2,0)
                c.set_source(g)
                c.arc(-25,-18,46,0,math.tau)
                c.fill()
            oval(c,-25,-18,8,8,"ff4b3e" if on else "6b3a44",ink,3)
            c.restore()
        s.put(1010,camera)
        f.watch("tripod",1420,-1,not on)

PAN={"people_count":(407,0,1.04,"ease"),"believes":(-85,0),"trust":(-60,0),"at_seven":(-60,-75,1.42,"ease"),
     "four_years":(-85,0),"pine_arc":(0,-10,1.12),"still_true":(-8,0,1.05)}

def cat_count(s):
    cats=cue(s,"cats",.24)
    with Frame(s,live={}) as f:
        s._rules=f
        x,y=s.xy("hero")
        bob(s,x,y,[(cats,"down")],look=-.8)
        asleep=s.u<cats
        m=s.scale(1015)*K.PPM
        def dozing(c):
            q.cat(c,738,1015,m,look=1)
            if asleep:                                         # lids down: a cat in the sun
                for d in (-1,1):
                    x=738+d*.0792*m
                    oval(c,x,1015-.349*m,.050*m,.046*m,"e5a059")
                    line(c,[(x-.036*m,1015-.346*m),(x,1015-.328*m),(x+.036*m,1015-.346*m)],"442e37",.011*m)
        f.watch("cat",738,1,asleep)
        s.put(1015,dozing)

def puppy(c,t):
    c.save()
    c.translate(1555,1010)
    ink="442e37"
    def spot(x,y,w,h,col="d98946",edge=ink):
        oval(c,x,y,w,h,col,edge,4)
    def stroke(a,b,w,col):
        line(c,[a,b],ink,w+7)
        line(c,[a,b],col,w)
    stroke((46,-59),(81+21*math.sin(15*t),-100+12*math.sin(15*t)) ,15,"d98946")
    for x in (-35,37):
        stroke((x,-47),(x,-9),19,"e8a24f")
        spot(x-5,-8,16,9,"fff2ce")
    spot(1,-61,61,39)
    spot(-25,-55,29,30,"fff2ce",None)
    c.translate(-51,-108+4*math.sin(t*5))
    c.rotate(.22)
    spot(0,0,46,43)
    spot(35,-6,17,38,"874635")
    spot(-28,25,10,16,"ed7781")
    spot(-34,10,30,17,"fff2ce")
    spot(-57,3,11,8,ink)
    spot(-17,-12,7,10,ink)
    spot(-20,-16,3,3,"ffffff",None)
    c.restore()

def dog_exempt(s):
    with Frame(s,live={}) as f:
        f.fly("lift_off",(1288,1010),metres=.79)
        s.put(1011,lambda c:puppy(c,s.u))

CLASS="class2:day"
CUTS += [
    ("c02_n4",[cut(CLASS,"at_seven",(1200,737,1.05),"wide"),
               cut(CLASS+"+desk","desk_jump",(1200,712,1.66),"full"),
               cut(CLASS,"class_eyes",(1200,790,.94),"close")],
     [("you jumped",.42,-.34),("twenty-six",.72,-.15)]),
    ("c02_n5",[cut(CLASS,"chin",(1200,660,3.14),"close")]),
    ("c02_n5b",[cut("street:day+vane","proof_bag",(1200,560,1.16),"close"),
                cut(ST,"wind_did_it",(1324,848,1.63))],[("as proof",.55)]),
    ("c02_n6",[cut("corridor:day","bird_wave",(944,928,1.32),"wide"),
               cut("hatch:day","two_spoons",(1262,680,1.32))],[("the dinner lady",.54)]),
]
AIR.update({"at_seven","desk_jump","chin"})
PAN["two_spoons"]=(105,0,1.0,"ease")
PAN["bird_wave"]=(428,0)
NEW_TIME.add("c02_n5_01")

def at_seven(s):
    with Frame(s,live={}) as f:
        a=ease(s.u/1.1)
        actor(f,"LBEN",P.at(s.stage,"on_desk"),"talk",over=dict(emo="confident",motion_yaw=.08,face_yaw=.09,
              reach={h:(d*(.14+.16*a),-.36-.23*a) for d,h in [(-1,"l"),(1,"r")]}))

def desk_jump(s):
    with Frame(s,live={}) as f:
        t=.87*s.u/s.length
        pos=P.at(s.stage,"on_desk")
        pos["x"]+=52*ease((t-.32)/.65)
        pos["floor"]+=190*(max(0,t-.62)/.25)**2
        actor(f,"LBEN",pos,"jump",t=t,over=dict(emo="happy",no_shadow=True))

def back_wall(c):
    """The wall behind the class, seen from the teacher's desk: window, pictures, coats, shelf."""
    ink="8a6a52"
    def box(x0,y0,x1,y1,col,w=4,edge=ink):
        K._poly(c,[(x0,y0),(x1,y0),(x1,y1),(x0,y1)],col,edge,w)
    for col,top,bottom in [("fbeacb",0,520),("a9d3c6",520,735),("5a9a8c",735,744),("d9a877",744,1350)]:
        K._poly(c,[(0,top),(2400,top),(2400,bottom),(0,bottom)],col)
    line(c,[(0,520),(2400,520)],"e0b04c",13)
    for y in (850,960,1080,1210):
        line(c,[(0,y),(2400,y)],"c4925f",3)
    for x in range(-900,3400,260):
        line(c,[(1200+(x-1200)*.55,744),(x,1350)],"c4925f",3)
    for x0 in (850,1290):                                          # windows
        box(x0,95,x0+260,370,"fff6e4",5)
        box(x0+16,111,x0+244,354,"a6d8ec",3)
        K._poly(c,[(x0+16,290),(x0+90,262),(x0+170,284),(x0+244,258),(x0+244,354),(x0+16,354)],"7fb86a")
        line(c,[(x0+130,111),(x0+130,354)],"fff6e4",10)
        line(c,[(x0+16,232),(x0+244,232)],"fff6e4",10)
    box(300,110,740,400,"c79664",6)                                # pictures on cork
    for i,col in enumerate(("ef6f5a","f7c95e","5fae9f","e88aa6","6fae5c","b08ad0")):
        x,y=328+i%3*134,128+i//3*132
        box(x,y,x+112,y+112,"fffaf0",3)
        if i%2:
            K._poly(c,[(x+24,y+84),(x+24,y+52),(x+56,y+26),(x+88,y+52),(x+88,y+84)],col,ink,3)
        else:
            oval(c,x+56,y+46,24,23,col,ink,3)
        line(c,[(x+14,y+96),(x+98,y+96)],"6fae5c",8)
    box(1630,150,2140,172,"b97a4c",4)                              # coat hooks
    for i,col in enumerate(("ef8a6b","8fc7a8","f7c95e","b08ad0","c8604a")):
        x=1680+i*102
        line(c,[(x,170),(x,190)],"7a5a44",9)
        K._poly(c,[(x-14,186),(x+14,186),(x+36,222),(x+30,372),(x-30,372),(x-36,222)],col,ink,4)
        line(c,[(x,196),(x,370)],ink,3)
    for i in range(13):                                            # paper chain
        x=60+i*190
        K._poly(c,[(x,56+18*math.sin(i)),(x+70,56+18*math.sin(i)),(x+35,108+18*math.sin(i))],("ef8a6b","f7c95e","8fc7a8","7fb8c8")[i%4],ink,3)

def class_eyes(s):
    from nl_places_school import HL, _kidpool
    names=_kidpool()
    with Frame(s,live={"extra":dict(kids=False)}) as f:
        def reverse(c):
            back_wall(c)
            for row,n in enumerate((9,9,8)):
                h=348+row*42
                for j in range(n):
                    i=row*9+j
                    x=1200+(j-(n-1)/2)*(212+row*24)+34*math.sin(i*2.7)
                    y=735+row*210+24*math.sin(i*1.9+1)
                    k=h*(.93+.07*math.sin(i*5))
                    seat=("ef8a6b","f7c95e","8fc7a8","7fb8c8")[(i*3+row)%4]
                    oval(c,x,y+.01*h,.25*h,.035*h,"b8834f")
                    for dx in (-.155,.155):                        # back legs, back, seat, front legs
                        line(c,[(x+dx*h,y-.30*h),(x+dx*1.12*h,y-.03*h)],"66757b",9)
                    K._poly(c,[(x-.185*h,y-.60*h),(x+.185*h,y-.60*h),(x+.185*h,y-.34*h),(x-.185*h,y-.34*h)],seat,"5a4636",4)
                    for dx in (-.175,.175):
                        line(c,[(x+dx*h,y-.24*h),(x+dx*1.1*h,y+.02*h)],"8b9aa0",10)
                    K._poly(c,[(x-.18*h,y-.29*h),(x+.18*h,y-.29*h),(x+.215*h,y-.205*h),(x-.215*h,y-.205*h)],seat,"5a4636",4)
                    after=("gasp","look_up","gasp","scared","gasp","watch","scared")[(i*4+row)%7]
                    HL.pupil(c,names[i],after if s.u>.32+(i*7%26)*.022 else "look_up",
                             x,y,k,s.u+i*.31,False,.017*math.sin(s.u*3+i))
        s.put(1300,reverse)

def chin(s):
    blend=ease((s.u-cue(s,"scar",.38)+.36)/.72)
    with Frame(s,live={"extra":dict(kids=False)}) as f:
        def paint(c):
            import cairo
            c.push_group()
            for who,opacity in (("LBEN",1-blend),("BEN",blend)):
                if not opacity: continue
                scale=107/(K.height(who)*M.legs(who)["head_r"])
                p=M.pose("idle",s.u,1,who)
                p.update(face_yaw=0,motion_yaw=0,emo="sad" if s.u<2 else "shame")
                def patch(ctx,th):
                    a,b,_=K._sph(-.28,-.84,1.,th)
                    oval(ctx,a,b,.27,.112,"ffdcab","ab624c",.025)
                    oval(ctx,a,b,.09,.08,"e49870")
                p.update(q.face(who)(p) if who=="BEN" else q.X.overlay(p,patch))
                c.push_group()
                floor=647-M.probe(who,0,0,p,s.u,scale)["head"][1]
                r=M.draw(c,"idle",who,1200,floor,s.u,1,scale,p=p)
                q.costume(c,r,f.data,s.u)
                c.pop_group_to_source()
                c.set_operator(cairo.OPERATOR_ADD)
                c.paint_with_alpha(opacity)
                c.set_operator(cairo.OPERATOR_OVER)
            c.pop_group_to_source()
            c.paint()
        s.put(1299,paint)
        bird=cue(s,"bird",.82)
        def chalk(c):
            a=ease((s.u-bird+1.15)/.5)
            if not a: return
            c.save()
            c.rectangle(BOARD[0],BOARD[1],BOARD[2]-BOARD[0],BOARD[3]-BOARD[1])
            c.clip()
            K._rgb(c,"3b7a68",a)
            c.paint()
            for i,(x,y) in enumerate(((930,452),(1075,470),(920,560),(1310,450),(1360,560))):
                oval(c,x,y,70,16,"44836f")
            for word,x,at in (("BIRD",990,.75),("BOY",1165,.35)):
                k=ease((s.u-bird+at)/.3)
                if k:
                    c.save()
                    c.rectangle(x-90,412,180*k,68)
                    c.clip()
                    q.label(c,x,446,170,50,word,"f4f7ea")
                    c.restore()
            c.new_path()
            k=ease((s.u-bird+.95)/.3)
            if k:                                                  # a chalk boy with wings, still flapping
                w=.35+.5*math.sin(s.u*9)
                def l(*pts): line(c,[(1364+u,470+v) for u,v in pts],"f4f7ea",4)
                c.push_group()
                oval(c,1364,448,13,13,"3b7a68","f4f7ea",4)
                l((0,-9),(0,34),(-12,58)); l((0,34),(12,58))
                for d in (-1,1):
                    l((0,4),(d*22,4-26*w),(d*40,8-34*w),(d*30,16-14*w),(d*20,20-10*w),(0,20))
                c.pop_group_to_source()
                c.paint_with_alpha(k)
            c.restore()
        s.put(1000,chalk)

BOARD=(861,412,1418,602)                          # the green of the class2 blackboard on the plate

def proof_bag(s):
    gust=ease((s.u-2.1)/.5)*(1-ease((s.u-3.3)/.7))
    with Frame(s,live={"extra":dict(bag=True,turn=.92+.08*math.sin(s.u*3)-.34*gust*(.6+.4*math.sin(s.u*9)))}):
        def birds(c):
            """Three swallows circle the vane and leave on the gust."""
            for i in range(3):
                a=s.u*1.25+i*2.1
                x=1215+(330+40*i)*math.cos(a)+900*gust*(s.u-2.1)*.5
                y=300+70*i+70*math.sin(a)-60*gust
                d=1 if math.sin(a)<0 else -1
                w=math.sin(s.u*17+i*2)
                c.save()
                c.translate(x,y)
                c.scale(d,1)
                K._poly(c,[(-34,3),(-14,-6),(12,-8),(27,-3),(12,6),(-12,7)],"2c3550","1b2138",2)
                K._poly(c,[(-52,-6),(-30,1),(-50,10),(-28,6)],"2c3550")
                for col,o in (("222a44",5),("3a4668",0)):
                    K._poly(c,[(-8+o,-4),(9+o,-5),(-4+o,-13-34*w),(-24+o,-9-40*w)],col,"1b2138",2)
                oval(c,17,-1,8,5,"f3e6d2")
                c.restore()
        s.put(900,birds)

def wind_did_it(s):
    with Frame(s,live={"extra":dict(bag=True)}) as f:
        a=s.u<cue(s,"they",.35)
        f.on("BEN","talk","hero",over=dict(arms_front=True,motion_yaw=.1,emo="confident" if a else "sad",
            reach={"r":(.04,-.55),"l":(-.14,-.36)}))
        for i,x in enumerate((1290,1485,1690)):
            f.on(q.cast.TOWN[i+3],"point" if i==2 else "look_up",(x,1010+i%2*60),-1,
                 over=dict(lean=.06*math.sin(6*s.u+i),look=(-.7,-1)),**(dict(high=True) if i==2 else {}))

def bird_wave(s):
    with Frame(s,live={}) as f:
        for i,(x,y) in enumerate(((755,1150),(914,1030),(1104,935),(1310,955),(1498,1030),(1666,1140))):
            u=s.u-i*.25
            f.on(q.cast.TOWN[1+3*i],"flap" if u>0 else "idle",(x,y),1 if i<3 else -1,t=max(0,u))
        f.walk("BEN",(938,1218),(1880,1218),over=dict(emo="shame"))

def two_spoons(s):
    with Frame(s,live={"extra":dict()}) as f:
        f.on("BEN","idle",(775,s.xy("hero")[1]),over=dict(emo="sad",look=(.9,0)))
        f.on("DINNER","flap","lady",-1,after=q.spoons,over=lambda p:dict(arms_front=True,reach={hand:(x,y-.085) for hand,(x,y) in p["reach"].items()}))
        def splat(c):                                          # lopsided, with runs, on the wall beside the hatch
            v=min(1,(s.u-1.07)/.1)
            if v<=0: return
            drip=ease((s.u-1.2)/1.5)
            c.save()
            c.translate(1848,560)
            c.scale(v,v)
            pts=[]
            for i in range(40):
                a=i*math.tau/40
                w=1+.30*math.sin(3*a+.6)+.17*math.sin(7*a+2)+.10*math.sin(11*a)
                pts.append((66*w*math.cos(a)+10,47*w*math.sin(a)))
            for x,w,n in ((-30,13,58),(6,17,120),(44,11,84)):
                line(c,[(x,12),(x,30+n*drip)],"5c3218",w+6)
                oval(c,x,30+n*drip,w*.62,w*.8,"8a4f2c","5c3218",3)
            K._poly(c,pts,"8a4f2c","5c3218",4)
            for x,w,n in ((-30,13,58),(6,17,120),(44,11,84)):
                line(c,[(x,8),(x,30+n*drip)],"8a4f2c",w)
            for x,y,w,h in ((-118,-34,15,10),(-96,40,9,8),(112,-46,20,12),(140,-6,8,7),(88,-78,9,9),(-40,-82,12,9),(126,44,11,14)):
                oval(c,x,y,w,h,"8a4f2c","5c3218",3)
            oval(c,-16,-16,20,8,"b57a4e")
            c.restore()
        s.put(1179,splat)
        def gravy(c):
            for i in range(5):
                v=(s.u-.79-.017*i)/.29
                if 0<v<1:
                    oval(c,1312+530*v,606-60*v-(155+13*i)*math.sin(math.pi*v),
                         16-i,10,"884128")
        s.put(1180,gravy)

# The two ages of the same boy overlap only during the plaster-to-scar dissolve.
WAIVE.update({"POP":{"chin"},"LOOKALIKE":{"chin"}})

DUSK="garden:dusk"
CUTS += [
    ("c02_n7",[cut(G,"four_years",(1385,923,3.03)),
               cut(G,"first_flight",(1480,763,1.74),"full"),
               cut(G+"+above","pine_arc",(1250,560,1.22),"wide")],
     [("sleep mask",.54,.38),("around",.77)]),
    ("c02_n8",[cut(G,"ink_eyes",(1450,938,5.9),"close"),
               cut("garden:day","one_push",(985,866,2.55))],[("now she's",.56)]),
    ("c02_r1",[cut(DUSK,"rosie_asks",(1100,856,2.41),"medium",True)]),
    ("c02_b1",[cut(DUSK,"still_true",(1210,804,4.55),"close",True)]),
    ("c02_n9",[cut(DUSK,"on_the_fence",(1220,737,.95),"wide")])
]
AIR.update({"first_flight","pine_arc"})
NEW_TIME.update({"c02_n7_02","c02_n8_01","c02_r1_01"})

def four_years(s):
    with Frame(s,live={"extra":dict(ang=0)}) as f:
        f.on("LBEN","talk",(1290,1050),over=dict(emo="smile",look=(.8,.55)))
        put=s.u-cue(s,"put",.8)-.05
        joy=dict(emo="happy" if .5<s.u<1.3 else "smile",look=(-.7,-.45),lean=.05*math.sin(s.u*7)*(1-ease(s.u/2.4)))
        if put<0:                                              # she waves the mask she brought
            u=.5+.5*math.sin(s.u*7)
            f.on("LROSIE","idle",(1450,1050),-1,hold=("sleep_mask","l"),over=dict(joy,arms_front=True,
                 reach={"l":(-.20,-.44-.05*u),"r":(.17,-.40-.03*u)}))
        else:
            f.on("LROSIE","mask_on",(1450,1050),-1,t=put+.20,over=dict(emo="smile"),
                 **(dict(hold=("sleep_mask","l")) if put+.20<.44 else {}))   # in the fist until it is on her face

def first_flight(s):
    with Frame(s,live={"extra":dict(ang=0)}) as f:
        f.fly("carry",(1450,1030),(1670,682),ground=1050,who="LBEN",passenger="LROSIE")

def pine_arc(s):
    from nl_places_home import circle
    pos,front=circle(2.38+1.61*s.u/s.length,period=4.2,r=1.21)
    with Frame(s,live={"extra":dict(ang=0)}) as f:
        f.flying=pos["x"]
        def carry(c):
            big=pos["scale"]*1.75
            x,y=pos["x"],pos["floor"]+60
            oval(c,x+120,y+95,70,24,"17443f")                  # their shadow far below on the lawn
            c.save()
            c.translate(x,y-90)
            c.rotate(.62-.25*math.cos((s.u/s.length)*math.pi))
            c.translate(-x,90-y)
            rigs=q._carry(c,x,y,s.u,1,big,"LBEN","LROSIE",True,q.face("LBEN"))
            c.restore()
            s.rigs.update(rigs)
        s.put(1100 if front else 610,carry)

def ink_eyes(s):
    with Frame(s,live={"extra":dict(ang=0)}) as f:
        def felt_pen(c,rig):
            hx,hy=rig["hands"]["r"]
            c.save()
            c.translate(hx,hy)
            c.rotate(.42+.10*math.sin(s.u*5))
            K._poly(c,[(-4.2,6),(4.2,6),(4.2,-22),(-4.2,-22)],"2b2436","15101c",1.4)
            K._poly(c,[(-4.2,-7),(4.2,-7),(4.2,-10),(-4.2,-10)],"f7c95e")
            K._poly(c,[(-3,-22),(3,-22),(1.3,-30),(-1.3,-30)],"15101c")
            c.restore()
            oval(c,hx,hy,rig["h"]*.031,rig["h"]*.029,K.spec("LROSIE")["skin"],"865949",1.1)
        f.on("LROSIE","idle",(1450,1050),mask=0,after=felt_pen,over=dict(motion_yaw=0,arms_front=True,
             reach={"r":(.27,-.47+.02*math.sin(s.u*5)),"l":(-.15,-.36)},
             face_yaw=.15*math.sin(s.u*2),emo="smile",lean=.035*math.sin(s.u*2)))

def one_push(s):
    from nl_places_home import _SX,_SY,_sg
    t=s.u-.87
    ang=-.11*math.sin(3*t)*math.exp(-.47*t) if t>0 else 0
    q.sets.live(s,extra=dict(ang=ang,wings=True))  # butterflies behind her hand and face
    with Frame(s) as f:
        h=K.height("ROSIE",s.scale(1040))
        v=ease(s.u/.86)-ease((s.u-.96)/.49)
        x=_SX+.42*_sg+61
        f.on("ROSIE","idle",(x,1040),-1,over=dict(emo="sad",look=(-.7,.65),
              reach={"l":(-.12+v*(.12-61/h),-.36+v*((_SY-.44*_sg-1040)/h+.36)),
                     "r":(.14,-.37)}))

def swing_talk(s):
    with Frame(s,live={"extra":dict(ang=0,no_flies=((1180,690,1310,900),(880,700,1010,900)))}) as f:
        speaking=s.shot.line["who"]=="ROSIE"
        f.seat("ROSIE","swing",over=dict(face_yaw=.52,look=(.8,-.55),emo="sad" if s.u/s.length>.45 else "focused"))
        f.on("BEN","idle" if speaking else "talk",(1243,1044),-1,
             over=dict(lean=-.13+.016*math.sin(2*s.u),look=(-.8,.55),emo="sad" if speaking else "neutral"))

def rosie_asks(s):
    swing_talk(s)

def still_true(s):
    swing_talk(s)

def on_the_fence(s):
    from nl_places_home import poster
    with Frame(s,live={"extra":dict(ang=0)}) as f:
        f.seat("ROSIE","swing",over=dict(look=(.8,-.55),emo="sad",mouth=0))
        f.on("BEN","idle",(1243,1044),-1,over=dict(lean=-.13,look=(-.8,.55),emo="sad"))
        def wind(c):
            for x in (1884,1980):                              # two garden stakes carry the board
                line(c,[(x,614),(x,908)],"5a3526",15)
                line(c,[(x,614),(x,906)],"b97a4c",10)
            c.save()
            c.translate(1932,690)
            c.rotate(.038*math.sin(4*s.u))
            poster(c,0,86,135)
            c.restore()
        s.put(891,wind)

def move(camera,shot,u):
    if shot.action=="proof_bag":                               # the whole church tower first, then up to the bag
        k=ease((u-.45)/1.7)
        up=ease((u-.45)/1.0)
        return dict(camera,cx=1200-55*k,cy=645*(1-up)+345*up,z=(1.0*(1-k)+2.35*k)*(1+.012*u))
    if shot.action=="short_ladder":                            # Omar and his ladder, then how high the roof is
        k=ease((u-.75)/1.35)
        return dict(camera,cx=1440*(1-k)+1300*k,cy=1068*(1-k)+758*k,z=(2.35*(1-k)+1.06*k)*(1+.01*u))
    if shot.action=="chin":                                    # from the plaster back to the name over his head
        k=ease((u-1.75)/1.5)
        return dict(camera,cx=camera["cx"]*(1-k)+1188*k,cy=660-32*k,z=camera["z"]*(1-k)+2.34*k*(1+.01*u))
    if shot.action=="rosie_asks":
        return dict(camera,cx=1080+12*u/shot.duration,cy=831,z=2.54*(1+.022*u))
    if shot.action=="still_true":
        return dict(camera,cx=1222,cy=818)
    if shot.action=="on_the_fence":
        v=ease((u/shot.duration-.09)/.88)
        return dict(camera,cx=1220+705*v,cy=737+39*v,z=.95+2.77*v)
    return camera

# The unbroken pan leaves both stationary siblings behind at the swing.
# The tilt from Omar up to the roof lets Ben enter through the top edge.
WAIVE["HEAD_EDGE"]={"on_the_fence","short_ladder"}
# The pair is turned into the flight as one drawing; the test reads the turned arm as upright.
WAIVE["ELBOW_BACKWARD"]={"pine_arc"}
