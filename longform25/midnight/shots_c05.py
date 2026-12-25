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
        shots.append(q.cut(stage,name,cam,"close" if isinstance(cam,tuple) and cam[2]>3 else "medium",False,roll=name=="c05_n1_1"))
    CUTS.append((CH+"_"+lid,shots,[(b[2],i/len(beats),*b[3:]) for i,b in enumerate(beats[1:],1)]))

def reach(s,who,pos,**hands):
    x,y=s.xy(pos)
    return lambda p:q.A.touch(dict(p,face_yaw=0,motion_yaw=0) if len(hands)==2 or pos==(1810,980) else p,who,x,y,s.scale(y),**hands)


CH="c05"
S="mn_hall:dusk+stage"
F="mn_hall:dusk+face"
L="mn_phone:day+list"
a,b=(1050,980),(1350,980)
two=(1200,698,2.85)
def proud(s,i,t,u):
    with Frame(s,reaction="clap") as f:
        if i==0:
            def wrist(c):
                with local(c,1020,810+840*R(u,.36,.91),1,-.22):
                    box(c,-1500,-245,1450,490,"3985e4",85,15)
                    box(c,-260,-170,3300,340,"ffdbb8",90,10)
                    q.watch(c,0,0,23,"22:00")
            f.put(2300,wrist)
        else:
            k=R(u,.23,.76) if i==1 else 1
            def thumbs(c,r):
                for x,y in r["hands"].values():
                    oval(c,x-7,y-10*k,6,6+7*k,"d9966b","4c2e29",2)
            f.on(O,at=b,d=-1,emo="happy",over=reach(s,O,b,l=(1230,810-125*k),r=(1470,810-125*k)),after=thumbs)
row("n1",proud,("mn_hall:dusk+audience",W),(S,(1350,771,1.95),"omar"),(S,(1350,685,3.42),"he's"))

def phone(c,r,side="l",front=False,width=1):
    x,y=r["hands"][side]
    with local(c,x,y-36):
        c.scale(width,1)
        q.phone(c,0,0,.6,back=not front,screen=lambda c:q.entry(c,0,0,.16))
    q.grasp(c,O if side=="l" else B,r,side)

def page(c,shift=0,cake=False,clear=True):
    c.save()
    c.rectangle(184,94,2032,1160);c.clip()
    if clear:box(c,180,90,2040,1170,"282038",0)
    with local(c,1200+2060*shift,675,3.8):
        q.entry(c,0,0,1,24 if cake else 30)
        box(c,-211,-80,422,210,"fff3d8",0)
        if cake:
            text(c,0,-55,"Remember his birthday!",27)
            q.cake(c,0,102,1)
        else:
            text(c,0,-55,'Say "Like on the roof."',27)
            q.poly(c,[(-103,34),(0,-21),(103,34)],"b74b47",3)
            box(c,-77,34,154,81,"ecb36a",0,3)
            q.card(c,8,9,.57,7,.26)
    c.restore()
def snap(s,i,t,u):
    with Frame(s) as f:
        if not i:
            proud_pose=reach(s,O,b,l=(1230,685),r=(1470,685))
            f.on(O,at=b,d=-1,emo="happy",over=proud_pose)
            def lens(c):
                for x in (-1,1):
                    for y in (-1,1):
                        line(c,[(1350+x*156,684+y*127),(1350+x*210,684+y*127),(1350+x*210,684+y*85)],"ffffff",4)
                box(c,900,400,900,600,"ffffff",0,0,H(t,.86,1.11))
            f.put(2200,lens)
        elif i==1:
            p=R(u,0,.44);v=R(u,.45,.93)
            f.on(B,at=a,emo="smile",over=reach(s,B,a,r=(1145+55*p-32*v,702+115*v)),after=lambda c,r:phone(c,r,"r") if u<.45 else None)
            f.on(O,at=b,d=-1,emo="happy",over=reach(s,O,b,l=(1250-50*p+41*v,800-98*p+12*v)),after=lambda c,r:phone(c,r) if u>=.45 else None)
        else:
            k=R(u,.23,.53)
            def swipe(c):
                page(c,1-k)
                if k<1:
                    with local(c,1200-2050*k,675,1):
                        box(c,-665,-540,1330,1080,"fff7df",12)
                        box(c,-625,-500,1250,930,"963553",0)
                        c.rectangle(-625,-500,1250,930);c.clip()
                        c.scale(3.5,3.5);c.translate(-1350,-702)
                        pose=q.M.draw(c,"idle",O,*b,.4,-1,q.SL.ppm(S,980)/q.K.PPM,over=lambda p:dict(q.A.touch(dict(p,face_yaw=0,motion_yaw=0),O,*b,q.SL.ppm(S,980)/q.K.PPM,l=(1230,685),r=(1470,685)),emo="happy"),**q.cast.clothes(O,"c05_n2",S))
                        q.detail(c,pose,O,f.data)
                        for x,y in pose["hands"].values():oval(c,x-7,y-10,6,13,"d9966b","4c2e29",2)
                q.swipe(c,1850-1150*k,897,5.7,O,"393743")
            f.put(2050,swipe)
row("n2",snap,(S,(1350,688,3.38)),(S,two,"you give"),(L,W,"and he"))

def doubt(s,i,t,u):
    with Frame(s) as f:
        k=.62*R(u,.06,.39)                                   # the hand starts, then stops: he does not move
        if i:k=.62
        # Count on the red watch while the phone still shows its family case.
        f.data["time"]="22:00:0"+str(3 if i else min(3,int(t)))
        f.on(B,at=a,emo="ashamed",over=lambda p:dict(reach(s,B,a,r=(1140+54*k,838-112*k))(p),emo="shame",look=(.55,.5+.4*(1-k)),blink=.22+.64*H(u,.31,.58)*i))
        f.on(O,at=b,d=-1,emo="sad",over=reach(s,O,b,l=(1241,714)),after=phone)
row("n3",doubt,(S,(1200,701,3.22)),(F,(1050,686,4.87),"that's"))

def watch(s,i,t,u):
    with Frame(s) as f:
        if not i:
            def advance(c):
                k=R(t,f.said("then")-.13,f.said("then")+.22)
                page(c,-k)
                page(c,1-k,True,False)
                q.swipe(c,1790-860*k,944,5.7,O,"393743")
            f.put(2010,advance)
        else:
            f.on(O,at=b,d=-1,t=.15,emo="sad",over=lambda p:dict(reach(s,O,b,l=(1241,714))(p),look=(-.42,.9),blink=0,mouth=0),after=phone)
            def glow(c):
                g=q.cairo.RadialGradient(1270,701,0,1270,701,209)
                g.add_color_stop_rgba(0,.75,.95,1,.52+.23*H(u,.19,.77))
                g.add_color_stop_rgba(1,.75,.95,1,0)
                c.set_source(g);c.paint()
            f.put(1600,glow)
row("n4",watch,(L,W),(F,(1330,676,5.08),"he's"))

def roof(s,i,t,u):
    with Frame(s) as f:
        nod=f.id.endswith("n5")
        f.on(B,"nod" if nod else "idle",a,emo="ashamed")
        f.on(O,at=b,d=-1,emo="sad",over=lambda p:dict(reach(s,O,b,l=(1223,708-25*R(t,.03,.54)))(p),mouth=f.voice(O)),after=lambda c,r:phone(c,r,front=True))
row("o1",roof,(F,two))
row("n5",roof,(F,(1050,675,5.08)))

def birthday(s,i,t,u):
    with Frame(s,memory=True) as f:
        if not i:
            f.put(2010,lambda c:page(c,0,True))
            f.put(2020,lambda c:q.point(c,1560,990-295*R(u,.31,.7),6,O,"393743",-.18))
        else:
            f.on("OMUM","wave",(1055,966),emo="happy")
            f.walk(O,(2120,982),(1310,982),0,gait="run",emo="relief")
row("o2",birthday,(L,W),("mn_porch:day+out24",(1490,765,1.54),"i ran"))

def sorry(s,i,t,u):
    with Frame(s) as f:
        if not i:
            q.LOCK(f)
            f.on(B,at=a,emo="ashamed",over=dict(face_yaw=0,blink=.8*H(t,2,2.35),mouth=sum(.38*H(t,v,v+.28) for v in (1.29,1.85,2.73,3.5)),look=(0,.58*R(t,1,2))))
        else:
            k=R(u,.11,.46);m=R(u,.46,.85)
            width=.12+.88*abs(q.math.cos(q.math.pi*R(u,.35,.57)))
            f.on(B,at=a,emo="ashamed",over=reach(s,B,a,r=(1150+50*k-52*m,805-65*k+90*m)),after=lambda c,r:phone(c,r,"r",width=width) if u>=.46 else None)
            f.on(O,at=b,d=-1,emo="sad",over=reach(s,O,b,l=(1223-23*k+57*m,683+57*k+90*m)),after=lambda c,r:phone(c,r,front=True,width=width) if u<.46 else None)
row("n6",sorry,(F,(1050,674,5.07)),(F,(1198,719,2.65),"they're"))

def hurt(s,i,t,u):
    with Frame(s) as f:
        v=R(t,f.said("pretends")-.35,f.said("pretends")+.12) if i else 0
        def wet(p):
            def tear(c):
                for side,x,y,rx,ry,_ in q.I.eye_geom(pose)[1]:
                    x+=side*rx*.74
                    oval(c,x,y+.13,.083,.036,"c3efff",a=.86)
                    if side>0:
                        h=.24*(1 if i else R(u,.34,.69))
                        line(c,[(x,y+.13),(x,y+.13+h)],"b9e6ff",.091,.96)
                        oval(c,x,y+.14+h,.068,.086,"cbf6ff")
            pose=dict(p,emo="sad",mouth=f.voice(O),face_roll=.05*u,face_yaw=-.24+.65*v,look=(-.8+1.6*v,.6*v),blink=.87*H(v,.06,.96),head_overlay=tear)
            return pose
        f.on(O,at=b,d=-1,t=t*.4,over=wet)
row("o3",hurt,(F,(1340,681,4.96)),(F,(1356,677,5.53),"but"))

def leave(s,i,t,u):
    with Frame(s,memory=True,ben_crossed=False) as f:
        if not i:
            def pack(c,r):
                x,y=r["hands"]["r"]
                q.magic_box(c,x-28,y+38,.83)
                q.grasp(c,O,r,"r")
                x,y=r["hands"]["l"]
                q.pen(c,x,y,.68)
                q.grasp(c,O,r,"l")
            k=R(u,.12,.57)
            f.on(O,at=(1810,980),d=-1,emo="sad",over=reach(s,O,(1810,980),r=(2013-64*k,747+53*k),l=(1700,794-100*R(u,.52,.84))),after=pack)
        else:
            def cross(c):
                v=R(u,.08,.91)
                # Trace back along the first stroke without teleporting the marker.
                p=R(v,0,.47)
                x,y=363+200*p,748-68*p
                if p:line(c,[(363,748),(x,y)],"ff5340",12)
                if v>.47:
                    p=R(v,.47,1)
                    x,y=563-200*p,680+81*p
                    line(c,[(563,680),(x,y)],"ff5340",12)
                q.marker_hand(c,x,y+112*R(u,.91,1),.72,O,"393743",.74)
            f.put(1590,cross)
row("n7",leave,(S+"+nobox",(1835,702,2.82)),("mn_hall:dusk+poster","poster","and"))

# The photograph slides in the clipped phone gallery. Its subject stays still in photo space.
# The singles exclude the listener.
# Watch digits are clipped to 22 local units inside 24. QA compares rotated bounding boxes.
WAIVE.update(SLIDE_NO_STEPS={"c05_n2_03"}, HEAD_EDGE={"c05_n2_03","c05_n3_02"},
             TEXT_OUT={"c05_n2_02","c05_n3_01","c05_n3_02"})
# Omar holds his body still through "forgets me". Only the voice, eyes and stalled tear move.
WAIVE["FROZEN"]={"c05_o3_01"}
