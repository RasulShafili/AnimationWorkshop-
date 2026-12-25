import mn_kit as q
from mn_kit import Frame, ramp as R, bell as H, local, oval, box, text, line
CUTS, AIR, WAIVE, NEW_TIME = [], set(), {}, set()
B,O="BEN","OMAR"
W=(1200,675,.81)

def row(lid,fn,*beats):
    shots=[]
    for i,(stage,cam,*cue) in enumerate(beats):
        name=CH+"_"+lid+"_"+str(i+1)
        globals()[name]=lambda s,i=i:fn(s,i,s.u,s.u/s.length)
        shots.append(q.cut(stage,name,cam,"close" if isinstance(cam,tuple) and cam[2]>3 else "medium",False))
    CUTS.append((CH+"_"+lid,shots,[(b[2],i/len(beats),*b[3:]) for i,b in enumerate(beats[1:],1)]))

def reach(s,who,pos,**hands):
    x,y=s.xy(pos)
    return lambda p:q.A.touch(dict(p,face_yaw=0,motion_yaw=0) if len(hands)==2 or pos==(1810,980) else p,who,x,y,s.scale(y),**hands)


CH="c08"
K="mn_kitchen:day"
D="mn_bedroom:night"
P="mn_park"
G="mn_phone:day+list"
a,b=(1110,1170),(1288,1173)
two=(1200,785,3.08)
def jar(c,x,y):
    box(c,x-33,y,66,75,"ad3342",9,3)
    box(c,x-36,y-5,72,16,"fff4d7",3,2)
    text(c,x,y+49,"JAM",22,"fff4d7")

def kitchen(s,i,t,u):
    with Frame(s) as f:
        start=f.id.endswith("n1")
        joke=f.id.endswith("b1")
        k=R(t,f.said("second")-.24,f.said("second")+.26) if not start and not joke else 0
        breath=H(t,0,max(.6,f.said("hi"))) if start and i else 0
        def ben(p):
            h=reach(s,B,a,r=(1152+75*k,1023-153*k))(p) if k else p
            return dict(h,ankles={"l":(-.067,-.0385),"r":(.143,-.0385)},emo="shock" if k>.5 else "neutral",mouth=f.voice(B)+.41*k,blink=.8*H(u,.21,.67) if joke else 0,look=(.75,.73 if joke and i else 0))
        def omar(p):
            h=reach(s,O,b,l=(1248-138*k,1023-106*k))(p) if k else p
            return dict(h,ankles={"l":(-.18,-.061),"r":(.057,-.0385)},emo="shock" if joke or k>.5 else "smile",mouth=.22*breath+.56*k+.55*H(t,f.said("hi"),f.said("hi")+.42) if start else .48,face_roll=-.14*breath,blink=.88*breath)
        f.on(B,at=a,over=ben)
        f.on(O,at=b,d=-1,over=omar)
        f.put(1140,bowl)
        if k:
            def clasp(c):
                r=s.rigs[B]
                q.M.redraw_arm(c,B,r,"r")
                q.detail(c,r,B,f.data)
            f.put(1175,clasp)
row("n1",kitchen,(K,(1190,835,1.5)),(K,(1215,760,3.82),"he takes"))
row("b1",kitchen,(K,two),(K,(1195,1143,6.9),"standing"))
def clock(c,time,date=None):
    with local(c,1200,675,1,-.08):
        box(c,-1700,-290,1810,580,"2360ac",85,17)
        box(c,-90,-221,1800,442,"ffdbb7",82,14)
        q.watch(c,0,0,27,time)
        if date:text(c,0,234,date,49,"fff3ca")
def today(s,i,t,u):
    if not i:return kitchen(s,i,t,u)
    with Frame(s,memory=True) as f:
        if i==1:
            f.handshake((1200,984))
            def clock_face(c):
                with local(c,1200,515,.30):
                    c.translate(-1200,-210)
                    q.P.panel(c,"12:01")
            f.put(803,clock_face)
        else:f.put(2100,lambda c:clock(c,"00:01" if u<.57 else "08:12","JAN 1"))
row("n2",today,(K,two),("mn_hall:night+stage",(1200,683,2.04),"you met"),(K,W,"and one"))
def hindsight(s,i,t,u):
    with Frame(s) as f:
        if not i:
            f.put(1140,bowl)
            q.LOCK(f)
            k=R(u,.48,.86)
            f.on(B,at=a,emo="ashamed",over=lambda p:dict(reach(s,B,a,l=(1011+46*k,1017-196*k),r=(1209-46*k,1017-196*k))(p),blink=k,mouth=.6*k))
        else:
            def reel(c):
                j=min(31,int(u*31)+1)
                box(c,174,86,2052,1178,"241e31",9)
                q.day_card(c,j,192,108,4.2,j==20)
                box(c,332,921,199,148,"342139",23,0,.89)
                text(c,431,995,str(j),97,"ffffff")
            f.put(2100,reel)
row("n3",hindsight,(K,(1110,767,4.14)),(G,W,"and it"))

def head(c,f,who,x,y,k,shut=0,laugh=False,look=(-.75,.19)):
    p=q.M.pose("idle",f.t,-1,who)
    p.update(face_yaw=-.17,blink=shut,look=look,mouth=f.voice(who),emo="smile" if laugh else "neutral")
    if laugh:p.update(q.expression("laughing",f.t))
    dx,dy,_=q.M.probe(who,0,0,p,f.t,k)["head"]
    q.M.draw(c,"idle",who,x-dx,y-dy,f.t,-1,k,p=p,**q.cast.clothes(who,f.id,f.s.stage))
def move(camera,shot,u):
    if shot.id=="c08_n10_03":
        x,y,z=shot.camera
        return dict(camera,cx=x,cy=y,z=z)
    return camera

def night(s,i,t,u):
    lid=s.shot.line["id"][4:]
    ring=lid=="n4"
    quiet=lid=="n7"
    talk=lid in ("o1","n9","b2")
    end=lid=="n10"
    with Frame(s,ring=ring,phone=not (talk or end or (i and ring))) as f:
        def pillow(c):
            eyes=1-R(u,.24,.61) if ring else .75*H(u,.22,.52) if lid=="o1" else .94*H(u,.12,.25)
            if end and i==2:
                box(c,728,645,613,441,"eee8fa",38)
            else:
                with local(c,961,778,1,-1.27):head(c,f,B,0,0,1,eyes)
            box(c,1044,725,494,202,"588da6",43,5)
            for x in range(1130,1502,66):line(c,[(x,740),(x,901)],"7faabd",14)
            box(c,1023,721,66,213,"b2d8dc",24,4)
            if talk:
                def screen(c):
                    box(c,-39,-80,78,160,"686593",0)
                    head(c,f,O,0,-5,.68,.68+.31*H(u,.3,.75))
                x=846-16*H(u,.43,.93)
                q.bed_arm(c,x,790,back=lid!="o1",screen=screen)
                if lid=="b2":
                    a1=H(t,f.said("one")-.22,f.said("eye")+.46)
                    a2=H(t,f.said("other")-.31,f.said("eye",1)+.35)
                    xx,yy=1049-65*a1-77*a2,877-66*a1-117*a2
                    q.bed_arm(c,min(984,xx-7),min(837,yy+6),mode="eye",angle=-.22,elbow=(1004,938),blanket=(1040,928))
            if end:
                if i==1:
                    q.bed_arm(c,816,782,elbow=(922,869))
                q.photo(c,932,892,.83)
                v=R(u,.11,.86) if i==1 else 1
                q.bed_arm(c,998-16*v,914,mode="photo",draw_prop=False,blanket=(1057,920),elbow=(1034,923))
                box(c,0,0,2400,1350,"ffac51",0,0,.09)
        if not (i and (ring or quiet)):f.put(1220,pillow)
        if i and (ring or quiet):
            def wrist(c):
                with local(c,1184,635 if ring else 470,1,-.18):
                    box(c,-1960,-190,1940,380,"3366aa",50,13)
                    box(c,-145,-144,1840,288,"ffcfac",78,11)
                    q.watch(c,0,0,16,"00:01" if ring else "00:01:0"+str(int(t)%10))
            f.put(2200,wrist)
row("n4",night,(D,(887,724,1.78)),(D,W,"one minute"))
row("o1",night,(D,(914,791,4.35)))
def jam(s,i,t,u):
    with Frame(s) as f:
        k=R(u,.14,.76) if not i else 1
        v=H(u,.23,.92) if i else 0
        x=1172+63*k
        f.on(B,at=(1090,990),emo="smile",over=lambda p:dict(reach(s,B,(1090,990),r=(x-41,782))(p),blink=v,mouth=.7*v,head_x=.062*v,face_roll=.2*v))
        f.on(O,at=(1270,990),d=-1,emo="smile",over=dict(blink=v,mouth=.65*v,head_x=-.062*v,face_roll=-.2*v))
        def toast(c):
            q.P.box(c,1129,729,101,45,"77b899",0,0)          # only one jar on the table: his
            q.P.box(c,1169,743,91,13,q.P.wood)
            q.P.box(c,1129,775,101,57,"ffce8d",0,0)
            line(c,[(1129,775),(1230,775)],q.P.ink,3)
            r=s.rigs[B]
            q.M.redraw_arm(c,B,r,"r")
            q.detail(c,r,B,f.data)
            for xx in (958,1389):
                with local(c,xx,815,1.12):                   # the slice lies on the plate
                    c.scale(1,.42)
                    for scale,col in ((1,"803d27"),(.94,"d5813a"),(.78,"ffe3a2")):
                        with local(c,0,0,scale):
                            box(c,-46,-20,92,53,col,10)
                            oval(c,0,-19,53,21,col)
                    for dx,dy in ((-21,-15),(12,13),(23,9),(18,-8),(-6,19),(-22,2)):
                        oval(c,dx,dy,3,2,"dc9d50")
            jar(c,x,739)
            q.grasp(c,B,r,"r")
        f.put(1150,toast)
row("n5",jam,(K,(1170,729,2.34)),(K,(1183,695,3.02),"you're both"))
def loss(s,i,t,u):
    if not i:
        with Frame(s,phone=False) as f:
            def calendar(c):
                clock(c,"00:00")
                for j,m in enumerate(("DEC","JAN")):
                    x=1580+j*257
                    box(c,x,126,232,222,"fff4d9",13,5)
                    text(c,x+116,233,m,71)
                    v=R(t,f.said(("december","january")[j])-.12,f.said(("december","january")[j])+.38)
                    line(c,[(x+14,311),(x+14+207*v,311-151*v)],"df3354",20)
            f.put(2150,calendar)
    else:
        with Frame(s) as f:
            for j,w in enumerate(q.cast.ELDERS):f.seat(w,w.lower(),emo="angry",over=dict(mouth=0,look=(-.7,.3),face_roll=.06*j))
            f.on(B,"wave","ben",emo="waiting")
            f.put(1230,lambda c:q.dog(c,906,1188,1.64,-1))
row("n6",loss,(D,W),(P,(1200,748,.99),"the three"),(P,(843,1112,4.25),"so does"))
row("n7",night,(D,(928,748,1.62)),(D,W,"it's one"))

def ink(s,i,t,u):
    if not i:return night(s,i,t,u)
    with Frame(s,phone=False) as f:
        def hand(c):
            box(c,0,0,2400,1350,"141335",0,0,.43)
            if i==1:
                q.palm(c,1200,770-110*R(u,0,.21),5.6,call=True,rot=-.1)
                box(c,0,0,2400,1350,"181632",0,0,.55*(1-R(u,.04,.32)))
            else:
                keys="5550142"
                n=min(7,int(u*9))
                def digit(d):
                    a=int(d)-1
                    return ((a%3-1)*21,-18+20*(a//3)) if d!="0" else (0,42)
                def dial(c):
                    text(c,0,-49,keys[:n],12,"fff8ed")
                    for d in "1234567890":
                        x,y=digit(d)
                        oval(c,x,y,8,8,"574d72")
                        text(c,x,y,d,10,"ffffff")
                    box(c,-17,54,34,13,"48b886",6,0)
                    text(c,0,60,"CALL",7,"ffffff")
                q.phone(c,1200,675,8.1,back=False,screen=dial)
                x,y=digit(keys[n]) if n<7 else (0,60)
                if n:
                    px,py=digit(keys[n-1])
                    v=R(u*9-n,0,.65)
                    x,y=px+(x-px)*v,py+(y-py)*v
                q.point(c,1200+8.1*x,675+8.1*y,4.6,angle=-.71)
        f.put(2100,hand)
row("n8",ink,(D,(974,770,4.38)),(D,W,"then you"),(D,W,"and a number"))
def answer(s,i,t,u):
    if s.stage==D:return night(s,i,t,u)
    with Frame(s) as f:
        def pillow(c):
            c.save()
            c.rectangle(182,92,2036,1166);c.clip()
            box(c,170,70,2060,1200,"473d67",0)
            with local(c,1190,640,5.9,-.12):
                box(c,-145,-78,291,197,"e6cdeb",43,3)
                laugh=f.id.endswith("n10")
                glance=0 if laugh else H(u,.43,.94)
                head(c,f,O,0,0,1,1-.57*R(u,.09,.49),laugh and u>.42,(-.75+1.58*glance,.19-.65*glance))
                box(c,-193,78,376,141,"306958",32,3)
                line(c,[(-175,96),(176,96)],"88bf99",9)
            c.restore()
        f.put(2130,pillow)
row("n9",answer,(D,(932,781,4.14)),(G,W,"somebody"))
row("b2",night,(D,(949,790,4.35)))
row("n10",answer,(G,W),(D,(988,829,3.48),"the cleverest"),(D,(930,888,8.62),"or yesterday"))

# Ben lies on the pillow, rotated in Cairo. The projected ankle is under the quilt,
# and the standing rig's arms are hidden. Only the separately painted sleeve is visible.
bed={"c08_n4_01","c08_o1_01","c08_n7_01","c08_n8_01","c08_n9_01","c08_b2_01","c08_n10_02"}
for rule in ("ELBOW","ARM_DIR","FEET_OFF_FLOOR"):
    WAIVE[rule]=bed
# The call introduces a miniature remote face on a screen. No shared depth or physical eyeline.
for rule in ("DEPTH_SCALE","EYELINE","CUT_GONE"):
    WAIVE[rule]={"c08_o1_01"}
# Pillow close-up excludes the covered body.
WAIVE["EDGE_CUT"]={"c08_o1_01","c08_b2_01","c08_n10_02","c08_n9_01"}

def bowl(c):
    # Restore the central cabinet and table edge. Jam sits by the far plate.
    q.P.box(c,1129,729,101,45,"77b899",0,0)
    q.P.box(c,1169,743,91,13,q.P.wood)
    q.P.box(c,1129,775,101,57,"ffce8d",0,0)
    line(c,[(1129,775),(1230,775)],q.P.ink,3)
    jar(c,1592,749)
    oval(c,944,800,78,34,"ad423d",q.INK,3)
    oval(c,944,782,78,19,"fff7db",q.INK,3)
    for j in range(16):oval(c,890+15*(j%8),776+11*(j//8),6,5,"cd8544")
