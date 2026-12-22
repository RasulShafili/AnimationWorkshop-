"""The title fight, rescue and choice. Coordinates in the two opposing arena views."""
from math import sin, pi, tan
import lo_kit as K
import lo_fx as F
from lo_kit import act, idle, talk, walking, seg, ease, lerp, H, PPM
from lo_kit_cx import beat, cue, watch, reach, flashes

R="arena+nocube"
S="arena+seats"
C="arena+cracked+nocube"
def b(name,x,y,z,stage=R,d=False):
    return beat(stage,"cx_"+name,x,y,z,d)

import shots_c01 as opening

# Inherit the cold-open lens, marks and slow-motion clock. Fit each fan to the seat height.
wide=next(bs[0] for lid,bs,*_ in opening.CUTS if lid=="c01_n1")
cold=(*wide[:3],"cx_wind",wide[4])

def wind(k):
    opening.flashes(k,14)
    opening.ben(k)
    opening.krusher(k,opening.fist_q(k))
    k.fg()  # near posts behind spectators
    marks=K.S.marks(wide[0])
    for j,key in enumerate(("front0_4","front0_5","front0_6","front0_7","front1_4","front1_5","front1_6")):
        x,y=marks["seats"][key]
        floor=marks["seat_floors"][key]
        who=f"EXTRA{j%6}"
        scale=(floor-y)/(K.I.SEAT_HEIGHT*H(who))
        duck=.02*(1+sin(j*1.7+k.u))
        pose=dict(reach={"l":(-.19,-.76-duck),"r":(.19,-.78-duck)},emo="scared")
        K.sit_front(k,who,x,floor,scale,over=pose,seat_top=y,ch=opening.CA.extra(j+3),view="back")

CUTS=[
 ("c07_nw1",[b("news",1470,542,1.19,"news_desk"),b("live",1860,436,2.23,"news_desk")],[("the world",.32)]),
 ("c07_n1",[b("crack",1200,690,2.5,S),b("roar",1200,656,3.4,S),b("carry",1200,635,.91,S),b("grip",1500,585,1.83,S)],[("you are",.31),("he walks",.55),("car",.76)]),
 ("c07_n2",[b("ready",1100,525,2.6),b("plan",1100,482,5.1),b("power",1200,675,.8)],[("one reason",.24),("ten million",.64)]),
 ("c07_n3",[cold,b("contact",1190,454,3.95),b("hair",1064,477,8.2)],[("the punch",.35),("your hair",.6)]),
 ("c07_n4",[b("drop",1180,532,3.5),b("snap",1190,180,2.55)],[("then",.46)]),
 ("c07_n5",[b("tear",1190,490,1.12,S),b("fall",1050,689,.95,S),b("danger",560,795,3.3,S)],[("it falls",.4),("toward rosie",.73)]),
 ("c07_b2",[b("call",1100,470,4.35,R,True)],None),
 ("c07_n6",[b("jump",1080,418,1.95),b("rush",1130,807,1.28,S),b("memory",1080,853,4.17,"lake:dusk")],[("catch it",.24),("so you",.67)]),
 ("c07_n7",[b("cube_save",1170,659,.94,S),b("trapped",850,836,1.42,S),b("strain",1230,869,3.45,S)],[("but forty",.44),("and you",.73)]),
 ("c07_n8",[b("steps",934,590,1.22,S),b("return",1430,733,1.67,S),b("pull",1270,886,1.26,S),b("last",1210,914,1.91,S)],[("omar",.3),("he pulls",.57),("rosie last",.81)]),
 ("c07_o1",[b("clear",1690,836,1.92,S,True)],None),
 ("c07_n9",[b("lower",1250,688,.98,S),b("hush",1200,942,2.52,S),b("cheers",1140,875,1.07,S),b("roars",1750,821,2.2,S)],[("silence",.31),("then",.54),("scream",.75)]),
 ("c07_k1",[b("offer",1335,441,3.42,C,True)],None),
 ("c07_n10",[b("sister",1560,833,4.1,S),b("friend",1820,789,4.45,S),b("hands",1100,566,9.2,C)],[("at your best",.33),("at your own",.66)]),
 ("c07_b3",[b("refuse",1140,458,4.8,C,True)],None),
 ("c07_n11",[b("tap",1170,476,3.07,C),b("finger",1180,490,8.2,C),b("slide",1390,504,2.15,C),b("stool",1630,487,2.77,C)],[("with one",.22),("he slides",.53),("down",.76)]),
 ("c07_n12",[b("win",1335,508,1.96,C),b("first",1100,470,4.6,C),b("reset",1200,675,.8,C)],[("the first",.22),("on rosie's",.51)]),
 ("c07_n13",[b("knees",1100,591,3.8,C),b("laugh",1100,480,5.5,C)],[("you have",.45)])]
INSERTS={"cx_power","cx_reset"}
AIR={"cx_jump"}
# Scripted recoil on planted soles, no strides between the tap and the corner stool.
WAIVE={"SLIDE_NO_STEPS":{"cx_slide"}}
# Inside the ropes on the ring camera, looking over them on the audience reverse.
NO_NEAR={v[3] for _,bs,_ in CUTS for v in bs if v[0] in (R,C) and v[3].startswith("cx_")}
BS=.60
BH=H("BEN")*BS
KH=H("KRUSHER")*BS
def news(k):
    act(k,"ANCHOR_M",1000,1040,talk(k,1,face_yaw=.1),.89)
    K.cover_with_set(k.c,"news_desk",600,890,1270,1100)
    def portraits(c,left,right):
        for who,(x,y,w,h),d in (("KRUSHER",left,1),("BEN",right,-1)):
            c.save()
            c.rectangle(x,y-18,w,h+18)
            c.clip()
            size=1.44*h
            K.CA.draw(c,who,x+w*.5,y+size,dict(emo="focused",outfit="fight",face_yaw=.32*d,
                      lean=d*.047*sin(k.lu*2),motion_yaw=.11*d,look=(d*.44,0)),k.t,size/H(who))
            c.restore()
    F.tv_promo(k.c,1480,220,760,430,k.lu,faces=portraits)

def entrance(k):
    flashes(k,20)
    if k.a in ("cx_crack","cx_roar"):
        m=K.mv("knuckle_crack" if k.a=="cx_crack" else "roar",k.u,1200,1145,H("KRUSHER"),1,fx=True)
        if k.a=="cx_crack":
            p=m["cast"][0]["pose"]
            p["reach"]={s:(x*1.1,y-.122) for s,(x,y) in p["reach"].items()}
    else:
        m=K.mv("heavy_walk",cue(k,"walks",5.1),987,1145,H("KRUSHER"),1)
        e=m["cast"][0]
        m=K.mv("carry_car",0,e["x"],1145,H("KRUSHER"),1,who="KRUSHER",legs=e["pose"])
        # Balance the chassis across the palms as his weight shifts.
        h=H("KRUSHER")
        p=m["cast"][0]["pose"]
        angle=.063+.022*sin(k.t*5)
        pivot=1145+h*(p["reach"]["l"][1]-.016)
        vehicle=m["under"][0]
        def tilted(c):
            c.save()
            c.translate(e["x"],pivot)
            c.rotate(angle)
            c.translate(-e["x"],-pivot)
            vehicle(c)
            c.restore()
        m["under"][0]=tilted
        for side,(dx,dy) in p["reach"].items():
            p["reach"][side]=(dx,dy+dx*tan(angle))
            m["grip"][side]=(e["x"]+dx*h,1145+p["reach"][side][1]*h)
    K.play_move(k,m,{"KRUSHER":dict(robe=True,aura=True)})

def ring(k):
    flashes(k)
    a=k.a[3:]
    if a=="power":
        F.watch_insert(k.c,2400,1350,3,"x10,000,000",t=k.t)
        return
    if a=="reset":
        watch(k,"x10,000,000","x1","one",6.2,"arena")
        return
    if a=="offer":
        act(k,"KRUSHER",1335,660,talk(k,-1,"confident",reach={"l":(-.28,-.57)}),BS,robe=False,aura=True)
        return
    p=idle(k,1,"focused",look=(.55,-.45))
    if a=="drop":
        p.update(root_y=.1*ease(seg(k.p,0,.8)),lean=-.14*k.p,emo="sad")
    if a in ("call","refuse"):
        p=talk(k,-1 if a=="call" else 1,"shock" if a=="call" else "focused",look=(-.5,-.6) if a=="call" else (.6,-.4))
    if a=="hands":
        p.update(motion_yaw=0,face_yaw=0,look=(0,.85),reach={s:(d*.185,-.57+.035*sin(k.t*4+d)) for s,d in zip("lr",(-1,1))})
    if a in ("win","first","knees","laugh"):
        if a=="win": finish(k)
        p.update(emo="shock" if a in ("win","first") else "smile",motion_yaw=.08,face_yaw=.12,look=(0,.6))
        if a=="knees":
            p.update(root_y=.05+.045*sin(k.u*16),lean=.065*sin(k.u*16))
        if a=="laugh":
            p.update(emo="laugh",mouth=.65+.31*sin(k.u*15),lean=-.12,bob=3*sin(k.u*15))
    if a=="jump":
        t=cue(k,"jump",.22)
        j=seg(t,.1,1.55)
        F.floor_crack(k.c,1100,660,150,seg(t,.08,.24))
        F.dust_burst(k.c,1100,660,150,t-.08)
        p.update(root_y=.1*max(0,1-abs(t)*8),reach={"l":(-.23,-1.02),"r":(.23,-1.02)},no_shadow=True)
        act(k,"BEN",1100,660-294*j*(1.42-.42*j),p,BS,aura=True)
        return
    act(k,"BEN",1100,660,p,BS,aura=a in ("plan","ready"),gloves=a=="hands")

def punch(k):
    age=cue(k,"lands",2.54)
    j=ease(seg(age,-.4,0))
    x=1100+BH*.15
    y=660-BH*.84
    F.punch_impact(k.c,x,y,150,age,-1)
    br=act(k,"BEN",1100,660,idle(k,1,"neutral",look=(.8,-.3),noblink=True),BS)
    p=F.punch_pose(-1)
    p["reach"]["l"]=reach(1270,660,KH,(x+14+72*(1-j),y))
    act(k,"KRUSHER",1270,660,p,BS,robe=False)
    F.punch_impact(k.c,x,y,150,age,-1,layer="front")
    F.hair_wisps(k.c,*br["head"],age*.41,-1)

def rows(k,happy=False):
    seats=K.S.marks(S)["seats"]
    if not happy:
        # Gold seat, with a clear view through the empty aisle.
        x,_=seats["row0_3"]
        K.sit_front(k,"ROSIE",x,1000,.85,dict(look=(.2,-.9),emo="shock",watch="x10,000,000"))
    for i in range(14):
        if not happy and i in (3,6,7): continue
        x,_=seats["row1_"+str(i)]
        pose=K.A.cheer(k.t+i*.2,1) if happy else dict(look=(.2,-.9),blink=float(sin(k.t*5+i)>.8))
        pose.pop("root_y",None)
        pose["emo"]="happy" if happy else "shock"
        ch=K.CA.extra(i)
        if k.a=="cx_roars" and ch.hair in ("cap","beanie"):
            ch.hair="bun"
        K.sit_front(k,"EXTRA"+str(i%6),x,1160,.95,pose,ch=ch)

def falling(k):
    a=k.a[3:]
    if a=="snap":
        t=cue(k,"snaps",2.32)
        F.cables(k.c,F.cube_tops(1200,630,105),62,105,[None,t,None,None],k.t,col="9eaac0")
        F.scoreboard(k.c,1200,630,105,k.t)
        return
    rows(k)
    if a=="danger": return
    t=cue(k,"loose",1.26) if a!="rush" else 3.15+k.u*.31
    q=seg(t,-1,4)
    m=110+85*q
    x=1200-100*q+256*ease(seg(q,.61,1))
    y=432+295*q*q-.37*6*m
    ang=.21*sin(pi*q)
    F.cables(k.c,F.cube_tops(x,y,m,ang),12,m,[t+2,t+.35,t,t-.08],k.t,col="9eaac0")
    F.scoreboard(k.c,x,y,m,k.t,ang,flicker=.4)
    F.fall_streaks(k.c,170,2130,20,590,m,k.t,k=q)
    if a=="rush":
        F.slowmo_debris(k.c,1080,522,190,k.u)
        act(k,"BEN",1200,1260-90*ease(k.p),idle(k,-1,"focused",reach={"l":(-.23,-1.02),"r":(.23,-1.02)},look=(-.3,-.9)),1,aura=True)

def memory(k):
    r=act(k,"BEN",1000,1120,idle(k,1,"smile",outfit="hoodie",reach={"r":(.27,-.59)},look=(.5,.5)))
    F.fingertip_bubble(k.c,*r["hands"]["r"],.066*r["h"],34,k.t,k.u+.89,1)
    K.rect(k.c,0,0,2400,1350,"ffbf42",.15)

def hold(k):
    lowering=k.a in ("cx_lower","cx_hush")
    if not lowering: rows(k)
    else: K.oval(k.c,1200,1148,712,29,"07091b",0,.64)
    j=1 if k.a=="cx_hush" else ease(seg(k.u,.08,2.03)) if lowering else 0
    q=seg(k.lu,0,.32) if not lowering else 1
    shake=2.4*sin(k.t*32)*(1-j)
    floor=1170
    base=floor-1.075*H("BEN")+shake-84*(1-q)**3
    bottom=lerp(base,1145,j)
    size=6*218
    F.scoreboard(k.c,1200+.12*size,bottom-.37*size,218,k.t)
    hand=lerp(floor-1.113*H("BEN")+shake,996,j)
    p=dict(palms="lr",emo="focused" if j<.99 else "neutral",look=(0,-.9+j),root_y=.05*sin(pi*j),
           reach={s:reach(1200,floor,H("BEN"),(1200+d*87,hand)) for s,d in zip("lr",(-1,1))})
    if k.a=="cx_strain":
        p.update(emo="angry",_snarl=True,noblink=True,blink=0,
                 reach={s:reach(1200,floor,H("BEN"),(1200+d*87,bottom-4)) for s,d in zip("lr",(-1,1))})
    act(k,"BEN",1200,floor,p)
    if k.a=="cx_cube_save": F.slowmo_debris(k.c,1200,699,160,k.u,k=1-k.p)

def banner(k):
    K.rect(k.c,-100,753,2600,64,"0d1232")
    for x in (240,1440):
        K.label(k.c,"WORLD CHAMPIONSHIP",x,787,30,"ffe29c")
        K.label(k.c,"LIVE",x+530,787,30,"ffe29c")

def steps(k):
    banner(k)
    # A tread per footfall. The fixed shoe stays on its own step through support.
    t=k.lu
    h=H("OMAR")*.86
    width=h*.58*sin(.65)/2
    rise=width*49/113
    phase=t*.85/.4
    x=494+2*phase*width
    tread=int(2*phase)
    y=502+tread*rise
    for i in range(24):
        left=494+(i-.11)*width
        top=502+i*rise
        K.rect(k.c,left,top,width+1,1175-top,"1a2144")
        K.poly(k.c,[(left,top),(left+24,top-15),(left+width+24,top-15),(left+width,top)],"7484aa",1)
        K.poly(k.c,[(left+width,top),(left+width+24,top-15),(left+width+24,top+rise-15),(left+width,top+rise)],"414b72",1)
        K.rect(k.c,left,top,width,5,"f9bf54")
        K.box(k.c,left+6,top+10,width-12,7,"080e26",2,1)
        K.rect(k.c,left+10,top+12,width-20,3,"ffdf9e")
        K.line(k.c,[(left,top+rise),(left+width,top+rise)],"343c62",2)
    p=K.I.run(t,.85,facing=1)
    p["root_y"]+=((2*phase-tread)*rise-9)/h
    p["_mq_air"]=not p["stance"]
    p.update(emo="focused",reach={"r":(.21,-.54+.11*sin(13*t)),"l":(-.04,-.53-.10*sin(13*t))})
    for side,offset in (("l",0),("r",.5)):
        u=(phase+offset)%1
        swing=seg(u,.5,1)
        step=2*(phase-u+ease(swing))
        dx=(step+.39)*width+494-x
        dy=502+step*rise-y-61*sin(pi*swing)
        p["ankles"][side]=(dx/h,dy/h-K.MV.SOLE)
    act(k,"OMAR",x,y,p,.86)

def pull(k):
    last=k.a=="cx_last"
    # Reverse angle along the evacuation lane, the hanging edge still overhead.
    F.scoreboard(k.c,820,295,181,k.t)
    h=H("OMAR")
    x=K.walk_from(k,h,1050,1,.63,run=True)
    p=walking(k,1,.63,"focused",True,face_yaw=-.3)
    victim="ROSIE" if last else "EXTRA2"
    v=walking(k,1,.63,"shock",True,reach={"r":(.22,-.54)})
    r=act(k,victim,x-210,1150,v,watch=False) if last else act(k,victim,x-210,1150,v,ch=K.CA.extra(2))
    p.update(motion_yaw=.11,reach={"l":reach(x,1150,h,r["hands"]["r"]),
                                  "r":(.19,-.63)})
    act(k,"OMAR",x,1150,p)

def safe(k):
    a=k.a[3:]
    if a in ("clear","roars"):
        banner(k)
    if a in ("cheers","roars"):
        rows(k,True)
        flashes(k,33)
        return
    if a!="friend":
        act(k,"ROSIE",1560,1150,idle(k,-1,"smile",look=(-.55,0),watch="x10,000,000"))
    if a!="sister":
        act(k,"OMAR",1820,1150,talk(k,-1,"happy",reach={"l":(-.28,-.67)}) if a=="clear" else idle(k,-1,"smile",look=(-.6,0)))

def finish(k):
    a=k.a[3:]
    t=4+k.u if a=="win" else cue(k,"slides",4.32)
    j=K.eout(seg(t,-.12,1.27))
    sit=ease(seg(t,1.28,1.85))
    x=lerp(1255,1640,j)
    floor=lerp(660,627,j)
    scale=lerp(BS,.55,j)
    h=H("KRUSHER")*scale
    p=idle(k,-1,"shock",blink=1 if 2.2<t<2.35 or 2.66<t<2.8 else 0,
           motion_yaw=-.12,ankles={"l":(-.05-.15*sit,-.0385),"r":(.05-.024*sit,-.0385)},lean=-.12*j*(1-sit),root_y=(K.CA.BODY["KRUSHER"]["leg_len_ratio"]-86/h)*sit,
           seat_contact=float(sit>.96),reach={"l":(-.279,-.47+.13*sit),"r":(.279,-.47+.13*sit)},elbows={"l":(-.32,-.54+.14*sit),"r":(.32,-.54+.14*sit)})
    # Match the padded seat to the back corner of the ring.
    for side in (-1,1):
        leg=[(1640+side*44,550),(1640+side*55,627)]
        K.line(k.c,leg,"10142b",14)
        K.line(k.c,leg,"c7cce1",8)
    K.box(k.c,1599,554,82,64,"26223c",5,2)
    K.line(k.c,[(1591,601),(1689,601)],"a2a8bd",6)
    K.box(k.c,1574,541,132,23,"981e39",8,3)
    K.box(k.c,1576,541,128,9,"ff7056",4,1)
    K.rect(k.c,1580,556,120,3,"ffd16b")
    if sit>.96: K._mq_seat(k.c,1574,1706,541)
    if 0<j<1:
        F.dust_burst(k.c,x-39,floor,142,t)
        for i in range(4):
            K.line(k.c,[(x-246,floor-140-i*22),(x-80,floor-140-i*22)],"ffdea1",3,1-j)
    act(k,"KRUSHER",x,floor,p,scale,robe=False)
    if a in ("stool","win"): return
    tip=(1255-.112*KH,660-.59*KH)
    j= ease(seg(k.lu,.32,1.22))*(1-ease(seg(t,0,.58)))
    end=lerp((1135,552),(tip[0]-27,tip[1]),j)
    r=act(k,"BEN",1100,660,idle(k,1,"smile",reach={"r":reach(1100,660,BH,end)}),BS)
    hx,hy=r["hands"]["r"]
    extend=ease(seg(j,.32,.92))
    if extend<.01: return
    K.line(k.c,[(hx+6,hy),(hx+6+21*extend,hy)],"14141f",8)
    K.line(k.c,[(hx+7,hy-2),(hx+7+18*extend,hy-2)],"747182",1.5)
    if j>.995 and a=="finger":
        F.sparkle(k.c,*tip,14,.36+.64*sin(pi*k.p)**2)

ACT={}
for fn,names in [(news,"news live"),(entrance,"crack roar carry grip"),(ring,"ready plan power drop call jump offer hands refuse win first reset knees laugh"),
                 (wind,"wind"),(punch,"contact hair"),(falling,"snap tear fall danger rush"),(memory,"memory"),(hold,"cube_save trapped strain lower hush"),
                 (steps,"steps return"),(pull,"pull last"),(safe,"clear cheers roars sister friend"),(finish,"tap finger slide stool")]:
    ACT.update({"cx_"+n:fn for n in names.split()})


def move(cam,shot,u):
    if shot.action in ("cx_carry","cx_grip"):
        start=next((a for a,_,w in shot.line["words"] if w.lower().strip(".,!?")=="walks"),shot.line["t0"]+5.1)
        age=shot.start/30+u-start
        cam=dict(cam)
        cam["cx"]=K.mv("heavy_walk",age,987,1145,H("KRUSHER"),1,fx=False)["cast"][0]["x"]
    if shot.action=="cx_wind":
        return opening.CAM[wide[3]](cam,u,shot.duration)
    if shot.action=="cx_live":
        cam=dict(cam)
        cam["cx"]-=57*shot.drift*u/cam["z"]
    return cam
