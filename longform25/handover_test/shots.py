"""The lunar incident. World units are island classroom pixels."""
from math import pi, sin
import cast
import is_moves as M
from filmkit.core import speaking

def beat(action,x,y,z,talk=False):
    return "classroom",(x,y,z),"medium" if z>2 else "wide",action,talk

def register(r):
    r.cut("c01_n1",[beat("blackout",1430,755,1.14),beat("clock",1600,884,2.05)])
    r.cut("c01_b1",[beat("whisper",1340,882,3.65,True)])
    r.cut("c01_n2",[beat("pin",1430,946,7.5),beat("ignite",1390,710,1.31)],
          min_seconds=1.6,cues=[("and the moon",.57,-.03)])
    r.cut("c01_o1",[beat("sneeze",1616,873,4.35,True)])
    r.cut("c01_n3",[beat("secret",1480,929,2.8),beat("glance",1510,731,1.22),
                    beat("grade",1730,915,3.05)],cues=[("the teacher",.28),("omar gets",.60)])

def move(cam,shot,u):
    cam["cx"]=shot.camera[0]+shot.drift*24*u/shot.camera[2]
    return cam

def ease(x):
    x=max(0,min(1,x))
    return x*x*(3-2*x)

def ink(c,color,a=1):
    c.set_source_rgba(*(v/255 for v in bytes.fromhex(color)),a)

def box(c,x,y,w,h,col,r=3):
    r=min(r,w/2,h/2)
    c.new_path()
    for i,(a,b) in enumerate(((x+w-r,y+r),(x+w-r,y+h-r),(x+r,y+h-r),(x+r,y+r))):
        c.arc(a,b,r,(i-1)*pi/2,i*pi/2)
    c.close_path()
    ink(c,col); c.fill()

def circle(c,x,y,r,col,a=1):
    c.new_path(); c.arc(x,y,r,0,2*pi); ink(c,col,a); c.fill()

def line(c,x,y,X,Y,w,col):
    c.move_to(x,y); c.line_to(X,Y); c.set_line_width(w); ink(c,col); c.stroke()

def moon(c,light):
    box(c,745,301,823,437,"182744",8)
    box(c,730,288,853,19,"d8e0ed")
    box(c,735,730,843,12,"a5b5ca")
    if not light: return
    c.push_group()
    for i in range(62):
        circle(c,760+(i*127)%788,322+(i*i*31)%400,1+i%3,"c7edff")
    for r in range(210,142,-5): circle(c,1150,517,r,"87cbff",.045)
    circle(c,1150,517,144,"a9c6e7")
    circle(c,1135,508,132,"fff6d5")
    for x,y,r in [(1060,493,26),(1140,415,16),(1207,540,34),(1107,591,21),(1193,463,9),(1077,541,7)]:
        circle(c,x,y,r,"dccfaa"); circle(c,x+3,y+4,r-3,"ede4c1")
    c.pop_group_to_source(); c.paint_with_alpha(light)

def cart(c,t,light):
    for x in (1456,1557):
        box(c,x,982,10,167,"455477")
        circle(c,x+5,1151,10,"202535"); circle(c,x+5,1151,4,"c7d5ed")
    box(c,1449,1098,125,10,"657997")
    box(c,1426,974,166,14,"333b59")
    box(c,1426,974,166,6,"f5af55")
    box(c,1445,913,127,61,"27324c",10)
    box(c,1448,915,121,52,"eaf1fb",9)
    box(c,1448,949,121,14,"bdcce3")
    for i in range(6): box(c,1464+5*i,924,3,18,"455477")
    circle(c,1504,933,4,"47e3a4" if light else "f35454")
    for r,col in [(24,"263556"),(18,"667797"),(15,"13284e"),(10,"459dc3")]:
        circle(c,1541,939,r,col)
    if light:
        circle(c,1541,939,12,"ffffff",light)
        for r in range(15,54,4): circle(c,1541,939,r,"8bebff",.07*light)
    box(c,1444,943,8,19,"212943")
    x=1400+28*ease((t-12.75)/.8)
    c.move_to(x,953); c.curve_to(x-44,965,1390,1088,1463,1100)
    c.set_line_width(5); ink(c,"212943"); c.stroke()
    box(c,x-9,943,26,20,"df6033",4)
    box(c,x-8,945,23,5,"ffa14c",2)
    line(c,x+17,953,x+24,953,4,"d99337")
    line(c,x+24,953,x+33,953-12*(1-ease((t-11.9)/.52)),4,"ffc752")

def play(c,shot,u,t,rigs):
    light=1-ease((t-1.05)/.12)+ease((t-14.30)/.23)
    moon(c,light)
    cart(c,t,light)
    def actor(w,x,y,p,view="front"):
        p["blink"]=max(0,1-abs((t+(.73*x))%4.7-2.35)*12)
        if shot.line["who"]==w: p["mouth"]=speaking(shot,t)
        rigs[w]=cast.draw(c,w,x,y,p,t,view=view)
        return rigs[w]
    p=M.idle(t,1,emo="smile" if t>14.4 else "neutral")
    if 7<t<11.53: p=M.talk(t,1,emo="neutral")
    if 11.53<=t<15.8:
        k=ease((t-11.53)/.46)*(1-ease((t-14.53)/.6))
        p["look"]=(.6,.8)
        p["reach"]["r"]=(.13+k*(.103+.08*ease((t-12.75)/.8)),-.355-.233*k)
        p["lean"]=.05*k
        p["genius"]=k
    if t>21: p["look"]=(.9,-.25*sin(t*3))
    actor("BEN",1318,1160,p)
    d=-1 if t<10.5 else 1
    p=M.idle(t,d,"OMAR","smile" if t>20 else "neutral")
    if 1.1<t<5: p=M.surprised(t,d,"OMAR",ease((t-1.1)/.4))
    if 15.8<t<21.2: p=(M.point(t,1,"OMAR",high=True) if t<17 else M.talk(t,1,"OMAR","shock",1))
    if t>26.4: p=M.talk(t,1,"OMAR","happy",.35); p["mouth"]=.2
    o=actor("OMAR",1666,1160,p)
    if t>26.4:
        x,y=o["hands"]["r"]
        c.save(); c.translate(x,y); c.rotate(.2)
        box(c,-5,-47,39,48,"dce5f3"); box(c,-1,-42,31,39,"ffffff"); c.restore()
    p=M.idle(t,-1,"PARK","smile" if t>25 else "neutral")
    p["look"]=(-.8,-.85 if 23<t<25 else .4)
    if t>27.8: p["reach"]["l"]=(-.22,-.48)
    teacher=actor("PARK",1910,1230,p,"back" if 3.56<t<15.8 else "front")
    if t>27.8:
        x,y=teacher["hands"]["l"]
        box(c,x-55,y-76,57,80,"fef5d8")
        for i in range(3): line(c,x-48,y-25+i*7,x-10,y-25+i*7,2,"b2bdce")
        c.save(); ink(c,"cf3442"); c.select_font_face("Sans",0,1); c.set_font_size(36)
        c.move_to(x-41,y-39); c.show_text("A"); c.restore()
