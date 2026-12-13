"""One IFNation keyframe for each scripted Luck chapter."""
import math
import random

import cairo
from PIL import Image, ImageDraw, ImageFont

from lcast import (A, CAST, HERE, HEIGHT, I, K, cat, clover, coin, draw, microphone,
                   notebook, teddy, ticket)
import autoqa as QA
import camera as CM
import lsets as S
from sets_kit import box, gradient, halo, label, line, oval, poly
from lines import L

F = K.FLOOR
WORDS = {key: words for _, key, speaker, words in L if speaker != "N"}


def speak(c,key,target,x,y):
    # Select a point below the cheek, then lay out the bubble in output pixels.
    if isinstance(target,dict):
        hx,hy,r=target["head"]
        sx,sy=c.user_to_device(hx,hy)
        radius=math.dist((sx,sy),c.user_to_device(hx+r,hy))
        # End the tail just outside the head silhouette on the bubble side.
        dx,dy=x-sx,y-sy
        length=math.hypot(dx,dy) or 1
        tail=(sx+dx/length*radius*1.07,sy+dy/length*radius*1.07)
    else:
        tail=c.user_to_device(*target)
    c.save()
    c.identity_matrix()
    words=WORDS[key]
    I.bubble(c,words,len(words.split()),x,y,tail,5,size=44,maxw=640)
    c.restore()


def relaxed(d=0,emo="neutral",**over):
    p=A.merge(A.offer(d),emo=emo,reach={},mouth=0,lean=0)
    return A.merge(p,**over)


def grip(pose,**hands):
    # Reach targets use fractions of the standing height from the floor mark.
    return A.merge(pose,reach={**pose.get("reach",{}),**hands})


def ice_cream(c,x,y):
    poly(c,((x-21,y-18),(x+22,y-18),(x+3,y+54)),"d49c69")
    for offset in (-10,0,10):
        line(c,((x+offset-5,y-14),(x+4,y+41-offset)),"ae744e",2)
    for yy in (-1,10,22):
        line(c,((x-12+yy*.22,y+yy),(x+16-yy*.19,y+yy-11)),"b47d54",2)
    oval(c,x,y-25,24,19,"f2b1aa")
    oval(c,x-5,y-35,21,19,"fbc8b2")


def c01(c):
    S.braking_truck(c)
    for j in range(7):
        line(c,((1777-j*8,367+j*9),(1549+j*23,604-j*9)),"ead8dc",4)
    S.piano(c,1730,776,.72,-.51)
    K.streetlamp(c,1570,1159)
    bolt=((2133,325),(2046,378),(2093,382),(1907,459),(1948,477),
          (1784,533),(1818,555),(1634,647))
    S.lightning(c,bolt,14)
    S.lightning(c,((1948,477),(2048,493),(2050,529),(2141,542)),5)
    S.lightning(c,((1818,555),(1899,579),(1872,613)),4)
    halo(c,1634,647,160,127,"ffd2ad",.75)
    for j in range(18):
        a=j*math.tau/18
        line(c,((1634+23*math.cos(a),647+23*math.sin(a)),
                (1634+(61+j%4*10)*math.cos(a),647+76*math.sin(a))),"ffe2bb",3)
    pose=grip(relaxed(-1,"smile",look=(-.24,.22),face_yaw=-.36),l=(-.17,-.716))
    rig=draw(c,"BEN",1445,1150,pose)
    x,y=rig["hands"]["l"]
    ice_cream(c,x-7,y-28)
    I._mitten(c,CAST["BEN"],x,y,HEIGHT["BEN"],0,grip=True)


def c02(c):
    ben=draw(c,"BEN",1100,F,grip(relaxed(1,"shock",look=(.65,-.44)),r=(.32,-.55)))
    lily=draw(c,"LILY",1462,F,A.merge(A.hands_on_hips(-1),emo="angry",mouth=.49,look=(-1,-.3)))
    S.kitchen_table(c)
    S.stack_pancakes(c,1334,S.KITCHEN_TOP-3)
    S.toast(c,943,966,.7)
    K.cup(c,1002,927,"c58a79",.81)
    # The coin is in the air directly above Ben's tossing hand.
    x,y=ben["hands"]["r"]
    line(c,((x+14,y-21),(x+31,y-50)),"deb475",4)
    line(c,((x-9,y-30),(x+9,y-47)),"deb475",3)
    coin(c,x+31,y-64,21)
    speak(c,"c02_lily1",lily,1486,218)


def c03(c):
    x=1050
    joystick=(941,F-206)
    reach=((joystick[0]-x)/HEIGHT["BEN"],(joystick[1]-F)/HEIGHT["BEN"])
    ben=draw(c,"BEN",x,F,grip(relaxed(-1,"smile",look=(-.9,.3)),l=reach))
    for xx,scale in ((908,.85),(985,1.04),(1151,.90),(1214,1.12)):
        teddy(c,xx,F,scale)
    teddy(c,1112,F,.93)


def c04(c):
    S.science_display(c)
    draw(c,"BEN",864,F,A.merge(A.offer(1,height=-.58,dist=.35),emo="smile",mouth=0))
    jay=draw(c,"JAY",1537,F,A.merge(A.refuse(.13,-1),emo="smile",mouth=.51))
    speak(c,"c04_jay1",jay,1290,100)


def c05(c):
    # The six-number match is visible on the kitchen TV and on Dad's ticket.
    S.board_screen(c,1102,490,506,213,"CITY DRAW  /  JACKPOT","")
    label(c,"04  12  23  31  49  07",1355,656,42,"a2dfb0")
    box(c,1342,702,40,61,"665766",4)
    box(c,1295,753,132,9,"705d64",3)
    dad=draw(c,"DAD",990,F,grip(relaxed(1,"happy",look=(.70,-.25)),r=(.27,-.74)))
    x,y=dad["hands"]["r"]
    ticket(c,x+21,y-9,.82)
    I._mitten(c,CAST["DAD"],x,y,HEIGHT["DAD"],0,grip=True)
    draw(c,"BEN",1510,F,A.merge(A.recoil(-1),emo="shock",look=(-.65,-.46),
                                  reach={"l":(-.28,-.58),"r":(.23,-.44)}))
    draw(c,"MOM",1790,F,A.merge(A.hands_on_head(.12,-1),emo="shock",look=(-.8,-.45)))
    speak(c,"c05_dad1",dad,403,191)


def car_key(c,x,y,s=1):
    c.save()
    c.translate(x,y)
    c.rotate(.74)
    c.scale(s,s)
    oval(c,4,0,8,8,"c2bbc3")
    oval(c,4,0,4.5,4.5,"302a39")
    box(c,9,-9,30,19,"292530",5)
    box(c,14,-5,10,10,"766f7d",3)
    poly(c,((36,-3),(59,-3),(59,6),(53,6),(53,2),(48,2),(48,6),(36,6)),"d4cdd1")
    c.restore()


def c06(c):
    S.stage_ladder(c,916,1109)
    S.mirror(c,633,1109)
    coin(c,626,1048,18)
    for x,y,d in ((510,1164,1),(660,1161,-1),(835,1170,1),(970,1177,-1),
                  (1080,1111,1),(1115,1199,-1),(1258,1180,1),(1380,1154,-1),
                  (1513,1193,1),(1663,1166,1),(1777,1172,-1),(1902,1130,1),(1929,1201,1)):
        cat(c,x,y,1.12,d)
    draw(c,"BEN",1488,1110,A.merge(A.recoil(1),emo="scared",face_yaw=.15,look=(.35,-1),
                                 reach={"l":(-.19,-.39),"r":(.28,-.55)}))
    car_key(c,1299,1141,.79)
    host=draw(c,"HOST",1798,1110,grip(relaxed(-1,"shock",look=(-.5,-.86)),l=(-.17,-.58)))
    microphone(c,*host["hands"]["l"],1.3)
    line(c,((1616,333),(1599,422),(1566,483),(1500,549)),"302735",10)
    line(c,((1693,332),(1677,402),(1652,425),(1670,452)),"302735",8)
    poly(c,((1475,532),(1536,549),(1577,614),(1508,648),(1462,589)),"514155")
    oval(c,1537,621,37,16,"ffe0ab")
    c.move_to(1501,631)
    for point in ((1576,621),(1666,1002),(1404,1002)):
        c.line_to(*point)
    c.close_path()
    beam=cairo.LinearGradient(1537,626,1540,1002)
    beam.add_color_stop_rgba(0,1,.78,.59,.45)
    beam.add_color_stop_rgba(1,1,.78,.59,0)
    c.set_source(beam)
    c.fill()
    S.lightning(c,((1653,423),(1634,437),(1655,453),(1628,472)),4)
    S.lightning(c,((1678,416),(1707,423),(1718,446)),3)
    speak(c,"c06_host2",host,659,485)


def c07(c):
    jay=draw(c,"JAY",945,F,A.merge(A.offer(1,height=-.48,dist=.35),emo="sad",mouth=.45,look=(.75,.47)))
    draw(c,"BEN",1497,F,A.merge(A.look_down_shame(-1),emo="shame",look=(-.9,.72)))
    # The open notebooks sit on the near side of the mattress in the lamp pool.
    for x,y,scale,col in ((1028,949,.87,"ba8863"),(1107,937,.69,"cd9d71"),
                          (1377,937,.91,"9e6753"),(1431,950,.68,"c78d70")):
        teddy(c,x,y,scale,col)
    for x,title in ((1101,"YOUR LUCK"),(1315,"ACCIDENTS NEAR YOU")):
        c.save()
        c.translate(x,S.BED-20)
        c.transform(cairo.Matrix(1,0,-.16,.81,0,0))
        notebook(c,0,0,1.32,title,("2","4","8"))
        c.restore()
    speak(c,"c07_jay1",jay,452,187)


def c08(c):
    x=938
    c.save()
    c.translate(x,S.hill_y(x)+93)
    c.rotate(.137)
    K.bicycle(c,0,0,.84,"9c6666")
    line(c,((15,-58),(39,-1)),"5a525f",5)
    c.restore()
    yy=S.hill_y(1398)+91
    jay=draw(c,"JAY",1408,yy,relaxed(1,"sad",mouth=.41,look=(.72,-.03)),injured=True)
    draw(c,"BEN",1720,S.hill_y(1720)+91,A.merge(A.look_down_shame(-1),emo="shame",look=(-.68,.73)))
    speak(c,"c08_jay1",jay,1046,194)


def c09(c):
    draw(c,"BEN",1021,F,A.merge(A.slump(1),emo="sad",look=(.8,.46)))
    vance=draw(c,"VANCE",1342,F,A.merge(A.talk(.21,-1),emo="smile",mouth=.52,look=(-.87,.28)))
    draw(c,"EXTRA",815,F,A.merge(A.slump(-1),emo="sad"),scale=.80,outfit="81777b")
    draw(c,"EXTRA",1711,F,A.merge(A.recoil(-1),emo="scared",
                                  reach={"l":(-.25,-.61),"r":(.19,-.52)}),scale=.79,outfit="aa9485")
    speak(c,"c09_vance2",vance,1470,527)


def c10(c):
    tx,ty=S.GARAGE_SEAT
    S.garage_stool(c)
    pose=grip(relaxed(0,"sad",look=(-.76,.53)),l=(-.17,-.33),r=(.17,-.33))
    p=K.seated_pose((tx,ty),F,HEIGHT["BEN"],pose)
    p["plant_seated_feet"]=True
    draw(c,"BEN",tx,F,p)
    halo(c,1578,S.GARAGE_BENCH-46,160,153,"f5b96e",.64)
    S.cupcake(c,1578,S.GARAGE_BENCH,.89)
    c.save()
    c.translate(1201,1109)
    c.scale(1,.42)
    clover(c,0,0,.92,True)
    c.restore()
    for x,y in ((1160,1101),(1188,1099),(1242,1102)):
        line(c,((x,y-5),(x-9,y+8)),"fce0ac",2)
    speak(c,"c10_lily1",(1195,1089),750,510)


def wheel_fault(c, pin):
    rim_x,rim_y=pin
    spark_x,spark_y=rim_x+12,rim_y+83
    halo(c,spark_x,spark_y,39,34,"ffc092",.80)
    for dx,dy in ((-23,-9),(-31,16),(16,-18),(26,5),(14,23)):
        line(c,((spark_x+dx*.37,spark_y+dy*.37),(spark_x+dx,spark_y+dy)),"ffdd99",2.5)


def lily_at_rail(c, reaching=False, facing=-1):
    height=S.CABIN_HEIGHT*.45
    pose=grip(relaxed(facing if reaching else 0,"scared",look=(facing*.65,.30),face_yaw=facing*.20),
              l=(-.28,-.54),r=(.28,-.54))
    if reaching:
        rail_hand="r" if facing<0 else "l"
        pose=A.merge(A.reach_up(facing,"scared",-.99),look=(facing*.8,-.5),
                     face_yaw=facing*.24)
        pose=grip(pose,**{rail_hand:(-facing*.18,-.60)})
    rig=draw(c,"LILY",0,68,pose,scale=height/HEIGHT["LILY"])
    if reaching:
        return lambda ctx: I._mitten(ctx,CAST["LILY"],*rig["hands"][rail_hand],
                                     height,0,grip=True)


def paper_clover(c,x,y,size,rectangular=False):
    halo(c,x,y,110*size,92*size,"c5f480",.77)
    c.save()
    c.translate(x,y)
    c.rotate(-.39)
    c.scale(1,.69)
    if rectangular:
        c.scale(size,size)
        c.move_to(-65,-47)
        c.curve_to(-24,-43,22,-51,63,-47)
        c.curve_to(59,-12,69,24,56,49)
        c.curve_to(18,45,-22,48,-65,49)
        c.close_path()
        I.fill_line(c,I.C("fffdfa"),2,I.C("d1ccc0"))
        c.move_to(49,48)
        c.curve_to(55,42,58,34,58,27)
        c.curve_to(61,33,64,33,65,32)
        c.curve_to(63,40,60,46,56,49)
        c.close_path()
        I.fill_line(c,I.C("ddd5c9"),1,I.C("c9bfb2"))
        line(c,((0,0),(-2,17),(-9,29)),"507d39",4)
        for dx,dy,angle in ((-17,-12,.48),(1,-18,-.29),
                            (19,-6,-.61),(10,13,.65)):
            line(c,((0,0),(dx,dy)),"54883c",3)
            I.ell(c,dx,dy,12,8,angle)
            I.fill_line(c,I.C("79ae52"),1.5,I.C("518137"))
            for offset in (-3,0,3):
                line(c,((dx-6,dy+offset+1),(dx+6,dy+offset-1)),"639640",1.1)
    else:
        clover(c,0,0,size)
    c.restore()


TRUCK_X,TRUCK_Y,TRUCK_SCALE=1647,1152,.21
LADDER_BASE=(TRUCK_X-365*TRUCK_SCALE,TRUCK_Y-372*TRUCK_SCALE)


def ladder_tip(pin,gap):
    # Measure from the bottom of the occupied shell along the ladder axis.
    x,y=pin
    x-=S.CABIN_HEIGHT*math.sin(S.LILY_CABIN_TILT)
    y+=S.CABIN_HEIGHT*math.cos(S.LILY_CABIN_TILT)
    dx,dy=LADDER_BASE[0]-x,LADDER_BASE[1]-y
    length=math.hypot(dx,dy)
    return x+dx*gap/length,y+dy*gap/length


def c11(c):
    pin=S.wheel_point(-math.pi/2)
    rim_x,rim_y=pin
    S.lightning(c,((1710,69),(1630,103),(1638,121),(1538,122),
                   (1548,134),(1471,127),pin),6)
    S.lightning(c,((1630,103),(1596,91),(1540,87)),2.5)
    S.fair_cabins(c,lily_at_rail)
    wheel_fault(c,pin)

    S.fair_access_road(c)
    news_x,news_y,news_scale=800,S.WHEEL_GROUND,.17
    S.truck(c,news_x,news_y,news_scale,"news")
    S.truck(c,TRUCK_X,TRUCK_Y,TRUCK_SCALE,"rescue")
    ladder_x,ladder_y=LADDER_BASE
    S.rescue_ladder(c,ladder_x,ladder_y,*ladder_tip(pin,1.5*S.CABIN_HEIGHT))
    oval(c,ladder_x,ladder_y,11,8,"786b79")
    oval(c,ladder_x,ladder_y,4,4,"d8b8a5")
    cabin_x,cabin_y=rim_x+7,rim_y+50
    for x in (1455,1785):
        draw(c,"FIREFIGHTER",x,S.WHEEL_GROUND,A.merge(A.offer(-1,height=-.67,dist=.32),
             emo="scared",look=(-.7,-.95)),scale=.107)
    draw(c,"BEN",872,1244,A.merge(A.hug_self(.17,1,"cry"),look=(.75,-.93)),scale=.82)
    jay=draw(c,"JAY",1160,1244,grip(A.merge(A.reach_up(1,"scared",-1.03),look=(.7,-1)),
                                    r=(.28,-1.00)),scale=.82,injured=True)
    hx,hy=jay["hands"]["r"]
    dx,dy=cabin_x-hx,cabin_y-hy
    for i in range(1,25):
        t=i/25
        x,y=hx+dx*t-90*math.sin(math.pi*t),hy+dy*t
        halo(c,x,y,22-i*.55,22-i*.55,"c8f88d",.48)
        oval(c,x,y,4-i*.12,4-i*.12,"f4ffbd")
    t=.36
    x,y=hx+dx*t-90*math.sin(math.pi*t),hy+dy*t
    paper_clover(c,x,y,.76)
    screen_x,screen_y=news_x-445*news_scale,news_y-424*news_scale
    S.board_screen(c,screen_x-41,screen_y,82,42,"","00:08","ffb49f")
    label(c,"LIVE",screen_x,screen_y+14,13,"ffb49f")
    S.rain(c)
    speak(c,"c11_jay1",jay,560,475)


def c11b(c):
    pin=S.wheel_point(-math.pi/2)
    x,y=pin
    S.fair_sky(c)
    S.fair_rim(c)
    S.fair_cabins(c,lambda ctx:lily_at_rail(ctx,reaching=True),low_angle=True)
    wheel_fault(c,pin)

    # The offset keeps a visible gap between the shell and the rescue ladder.
    tip_x,tip_y=x+59,y+68
    rung_x,rung_y=tip_x+8,tip_y+13
    S.rescue_ladder(c,tip_x+40,tip_y+65,tip_x,tip_y,rung_step=math.hypot(8,13),from_tip=True,
                    rail_half=9,weight=.62)
    draw(c,"FIREFIGHTER",rung_x,rung_y,grip(
        relaxed(-1,"scared",look=(-.4,-1),face_yaw=-.42),
        l=(-.25,-.25),r=(.11,-.30)),scale=.120)

    for i in range(8):
        xx,yy=x-43-i*3,y+33+i*4
        halo(c,xx,yy,9-i*.55,8-i*.50,"c8f88d",.55)
        oval(c,xx,yy,1.8-i*.12,1.8-i*.12,"f4ffbd")
    paper_clover(c,x-31,y+24,.23,rectangular=True)
    S.rain(c,seed=23,bounds=(x-340,y-95,x+315,y+290),drops=104,scale=.49)


def birthday_cake(c,x,y,lit=True):
    oval(c,x,y,97,17,"b89b99")
    box(c,x-80,y-54,160,56,"c8887f",12)
    oval(c,x,y-55,80,21,"f2cbbb")
    for j in range(13):
        oval(c,x-72+j*12,y-41+(j%3)*3,5,6,"f4d4bf")
    for j in range(12):
        xx=x-64+j*12
        yy=y-57-(j%2)*7
        box(c,xx,yy-19,5,20,"d7926e",1)
        if lit:
            oval(c,xx+2,yy-23,3,5,"ffcf72")
        else:
            line(c,((xx+2,yy-20),(xx+2,yy-24)),"72585a",2)


def c12(c):
    draw(c,"DAD",872,F,A.merge(A.cheer(.13,-1),emo="happy",look=(.65,.48),face_yaw=.45))
    draw(c,"BEN",1107,F,A.merge(A.offer(1),emo="neutral",mouth=.26,lean=.19,look=(.77,.82),
                                  reach={"r":(.17,-.53)}))
    draw(c,"LILY",1464,F,A.merge(A.clap(.14,-1),emo="happy",look=(-.75,.52)))
    draw(c,"MOM",1707,F,A.merge(A.clap(.11,-1),emo="happy",look=(-.76,.55)))
    draw(c,"JAY",1875,F,relaxed(-1,"happy",look=(-.82,.43)))
    S.kitchen_table(c)
    birthday_cake(c,1280,S.KITCHEN_TOP-3)
    for xx,yy in ((1166,873),(1188,857),(1219,854)):
        line(c,((xx,yy),(xx+21,yy+6)),"e5d8c4",3)
    S.toast(c,1005,930,.8)


def c13(c):
    draw(c,"BEN",1035,F,A.merge(A.hug_self(.17,1,"laugh"),look=(.75,.38)))
    lily=draw(c,"LILY",1375,F,grip(relaxed(-1,"smile",look=(-.63,-.66)),l=(-.33,-.70)))
    S.kitchen_table(c)
    S.toast(c,987,930,.73)
    mom=draw(c,"MOM",1665,F,grip(relaxed(-1,"smile",mouth=.16,look=(-.77,.27)),
                                  l=(-.25,-.49),r=(.17,-.43)))
    lx,ly=mom["hands"]["l"]
    rx,ry=mom["hands"]["r"]
    c.save()
    c.translate((lx+rx)/2,(ly+ry)/2-9)
    c.rotate(math.atan2(ry-ly,rx-lx))
    birthday_cake(c,0,0,lit=False)
    c.restore()
    for x,y in ((lx,ly),(rx,ry)):
        I._mitten(c,CAST["MOM"],x,y,HEIGHT["MOM"],0,grip=True)
    x,y=lily["hands"]["l"]
    coin(c,x-23,y-67,21)
    line(c,((x-5,y-25),(x-18,y-48)),"e3b36d",3)
    line(c,((x+13,y-25),(x+2,y-43)),"e3b36d",3)
    speak(c,"c13_mom1",mom,1470,186)


PANELS = [
    ("c01","A truck, a piano and lightning miss Ben by an inch.","street",c01,CM.cam(1230,735,1.04),"wide"),
    ("c02","Lily challenges Ben to flip heads again.","kitchen",c02,CM.cam(1256,838,1.66),"medium"),
    ("c03","The arcade keeps paying out in teddy bears.","arcade",c03,CM.cam(1050,840,1.52),"full"),
    ("c04","Jay refuses a lucky touch at the science fair.","classroom",c04,CM.two_shot(864,1537,F,HEIGHT["JAY"],"medium"),"medium"),
    ("c05","Every lottery number matches Dad's ticket.","kitchen",c05,CM.cam(1330,782,1.32),"full"),
    ("c06","The stage light tears loose on live TV.","studio",c06,CM.cam(1202,753,1.14),"wide"),
    ("c07","Jay's two graphs trace the same rise.","bedroom_night",c07,CM.cam(1235,851,2.25),"medium"),
    ("c08","Jay tries to reassure Ben after the crash.","hill",c08,CM.cam(1390,992,1.53),"medium"),
    ("c09","Vance wins while the whole market falls.","market",c09,CM.cam(1238,701,1.23),"full"),
    ("c10","Lily slides the taped clover into the garage.","garage",c10,CM.cam(1247,834,1.37),"medium"),
    ("c11a","Jay throws the clover toward Lily's cabin.","fair",c11,CM.cam(1195,637,1.02),"wide"),
    ("c11b","Lily reaches for the flying clover.", "fair",c11b,CM.cam(1397,193,11.45,-.055),"full"),
    ("c12","Ben gets a birthday with his family around him.","kitchen",c12,CM.cam(1373,846,1.35),"medium"),
    ("c13","Lily flips heads and gives Ben a knowing smile.","kitchen",c13,CM.cam(1342,858,1.58),"medium"),
]


def panel(p):
    sid,caption,set_name,scene,camera,size=p
    QA.begin(sid,wide=size=="wide")
    foreground=S.fair_foreground_rain if sid=="c11a" else None
    image=CM.render_shot(S.bake(set_name),camera,scene,size=size,fg=foreground)
    return image,QA.end()


def sheet():
    QA.watch(I,heights=HEIGHT)
    width,height,gap=512,288,12
    rows=math.ceil(len(PANELS)/3)
    sheet=Image.new("RGB",(gap+3*(width+gap),44+rows*334),"#211d2b")
    labels=ImageDraw.Draw(sheet)
    headline=ImageFont.truetype("DejaVuSans-Bold.ttf",17)
    caption_font=ImageFont.truetype("DejaVuSans-Bold.ttf",15)
    labels.text((gap,12),"WHAT IF YOUR LUCK DOUBLED EVERY DAY?",font=headline,fill="#fff3ea")
    issues=[]
    for i,p in enumerate(PANELS):
        sid,caption,*_=p
        image,hits=panel(p)
        issues.extend((sid,*hit) for hit in hits)
        if sid in ("c11a","c11b"):
            filename="c11_big.jpg" if sid=="c11a" else "c11b_big.jpg"
            image.resize((1280,720),Image.Resampling.LANCZOS).save(HERE/"out"/filename,quality=95)
        row,col=divmod(i,3)
        x,y=gap+col*(width+gap),44+row*334
        sheet.paste(image.resize((width,height),Image.Resampling.LANCZOS),(x,y))
        labels.text((x+3,y+height+8),f"{sid}  {caption}",font=caption_font,fill="#fff3ea")
        print(f"{sid}: {len(hits)} autoqa hits")
    sheet.save(HERE/"out/storyboard.jpg",quality=95)
    for hit in issues:
        print(*hit)
    print(f"Storyboard {sheet.size}, {len(PANELS)} panels, {len(issues)} autoqa issues")
    return not issues


if __name__=="__main__":
    raise SystemExit(0 if sheet() else 1)
