"""Chapters 7–10: birthday, midnight, and dinner again."""
from ish_a import (
    a, wide, med, close, fx, hand, plate, STREET, PORCH, K, KN, LIVING, TVSET,
)
from ish_b import MUSEUM, old_photo, coupon, bike, local_news, stair_camera
from gprops import *

NIGHT_STREET = "maple_street_night_blank"
NIGHT_LIVING = "park_living_night"
NIGHT_TVSET = "park_living_tv_night"
LEO_SEAT = a("LEO",1540,1230,-.56,(-.74,.52),height=510,sit=True,nochair=True,**LAP)
DOG_SEAT = a("BISCUIT",1750,1239,dog_pose="sit")


def family_page(alpha=1, bigger=False):
    @B
    def effect(f,c):
        old_photo(c)
        coupon(c)
        isets.drawing(c,255,671,.94,alpha,fourth_head=30 if bigger else 23)
    return effect


THREE = family_page(0)
FOUR = family_page()
BIGGER = family_page(bigger=True)


def set_plate(f,c):
    x,y=hand(f,"LEO","r")
    plate(c,x+8,y+.8)


@B
def open_cupboard(f,c):
    box(c,1730,890,138,121,"71594b",5,"553f38")
    isets.line(c,[(1734,953),(1864,953)],C("ab896e"),6)
    isets.poly(c,[(1861,891),(1926,915),(1926,1021),(1861,1009)],"e3b47e","996b4d")


def remove_plate(f,c):
    x,y=hand(f,"MOM","l")
    plate(c,x-18,y-3,.78)


def fourth(c):
    plate(c,1419,1031,.75)


def party_cake(c):
    table(c,1000,1480,1005)
    cake(c,1240,1001,0,0,s=1.36)
    box(c,1113,948,254,50,"fbe4c3",5,"b28668")
    txt(c,"HAPPY 2 MONTHS",1240,969,18)
    txt(c,"MISTER MAPLE",1240,991,18)


TOUR = [
    a("PUPIL",855,1225,.62,(.8,.36),mouth=.6,emo="smile"),
    a("CREW",1540,1235,-.56,(-.8,.33),mouth=.52,emo="smile"),
    a("PLAYER",1790,1210,-.6,(-.81,.34),mouth=.59,emo="smile"),
]
FLOOR_LEO = a("LEO",1240,1220,.5,(.88,.59),emo="sad",motion_yaw=.73,
              root_y=.326,seat_contact=1.0,lean=.13,
              ankles={"l":(.137,-.04),"r":(.203,-.04)},
              reach={"l":(-.075,-.13),"r":(.141,-.17)})
FLOOR_DOG = a("BISCUIT",1419,1222,dog_pose="rest",height=165)


def museum_night(c,w,h):
    isets.maple_museum(c,w,h)
    isets.sash(c,923,278,523,428,True)


SETS["museum_night"] = museum_night


# ---- c07
X("c07_n1",None,MUSEUM,med(1120,801),None,[a("LEO",1100,1240,-.42,(-.72,.50),emo="sad")],grade="sad")
X("c07_n2",None,K,wide(1270,735),None,[a("LEO",1520,1187,-.42,(-.84,.82),motion_yaw=-.45,reach={"r":(-.166,-.30)})],[THREE,set_plate])
X("c07_n2","Four",K,close(1165,995,2.72),None,[],[THREE,fx(fourth)],off=-.16)
X("c07_n2","Mom",K,med(1535,853,1.52),None,[a("MOM",1580,1185,.32,(.8,.72),motion_yaw=.30,
  reach_path=lambda f:{"l":(-.235+.54*ease(f.p),-.255-.122*ease(f.p))}),a("LEO",723,1230,.7,(.91,.1),emo="sad")],[THREE,open_cupboard,remove_plate])
X("c07_n3",None,MUSEUM,med(1230,969,2.05),None,[],[fx(party_cake)])
X("c07_n3","tour",MUSEUM,wide(1310,789,1.1),None,TOUR,[fx(party_cake)])
X("c07_n3","Nobody",MUSEUM,close(1920,767,2.39),None,[a("LEO",1920,1219,-.7,(-.91,.2),emo="sad")],grade="sad")
X("c07_n4",None,KN,med(1210,819,1.53),None,[a("MOM",810,1240,.58,(.8,.4),sit=True,hold="cup"),a("DAD",1260,1230,-.57,(-.8,.35),sit=True,hold="cup")],[THREE],grade="night")
X("c07_n4","Theo",PORCH,med(1070,829,1.52),None,[a("THEO",1015,1205,.65,(.89,.3),act="walk",speed=.37,emo="sad")],grade="sad")
X("c07_n4","Gus","hospital",med(1250,851,1.48),None,[a("GRAVES",1250,1190,-.3,(-.38,.57),emo="sad")],
  [fx(lambda c:[isets.line(c,[(x,830),(x,1189)],C("9c9993"),13) for x in (1154,1343)])],grade="sad")
X("c07_n5",None,"museum_night",wide(1170,791,1.12),None,[FLOOR_LEO,FLOOR_DOG],grade="night")
X("c07_n5","Biscuit","museum_night",med(1321,1045,2.14),None,[FLOOR_LEO,FLOOR_DOG],grade="night")
X("c07_n6",None,K,close(367,754,4.8),None,[],[THREE],grade="sad")


# ---- c08
def timer(value):
    return B(fx(lambda c:isets.countdown_screen(c,value)))


def counting(f,c):
    sec=10-sum(f.t>=tw("c08_crowd1",word) for word in ("Nine","Eight"))
    isets.countdown_screen(c,f"00:{sec:02d}")


def final_seconds(f,c):
    isets.countdown_screen(c,f"00:{3-min(2,int(f.p*3)):02d}")


def chanting(f,c):
    for i,(x,y) in enumerate(((843,1239),(966,1265),(1086,1243),(2045,1242),(2180,1265))):
        name=("PUPIL","PLAYER","CREW")[i%3]
        active=.5+.48*math.sin(7*f.u+i)
        draw_char(c,CAST[name],x,y,195+i%2*28,
                  {"face":.53 if x<1500 else -.46,"mouth":active,
                   "ra":(1.25+.45*active,.46) if i%2==0 else (.20,.07)},f.t)


def offer(f,c):
    isets.box(c,894,912,549,31,"b98964",6,"846448")
    for x in (923,1389):
        isets.box(c,x,942,19,234,"987355",4)
    box(c,946,632,447,280,"fff6e3",8,"ab9581")
    txt(c,"THE GHOST NETWORK",1169,692,26)
    txt(c,"MISTER MAPLE",1169,749,39)
    txt(c,"LIVE AT MIDNIGHT",1169,791,26)
    txt(c,"$1,000,000",1169,859,47)


def host_mic(c,x,y,angle=0):
    c.save();c.translate(x,y);c.rotate(angle)
    box(c,-10,-38,20,51,"77717e",7,"33303c")
    isets.oval(c,0,-43,15,17,"4a4555","292737")
    c.restore()


HOST = a("HOST",1630,1140,-.48,(-.86,.05),height=533,
         motion_yaw=-.44,reach={"l":(-.115,-.64)})
ANNOUNCING_HOST = dict(HOST, x=1327, yf=1153, height=482, face_yaw=.28)
STAGE_LEO = a("LEO",1360,1145,.52,(.85,-.07),height=448,
              motion_yaw=.56,reach={"r":(.215,-.62)})
VAN_THEO = a("THEO",483,isets.VAN_ROOF_Y,.66,(.96,.03),height=446,emo="shock",ra=(1.24,.33))


def mic_to_host(f,c):
    host_mic(c,*hand(f,"HOST","l"),.14)


def mic_to_leo(f,c):
    host_mic(c,*hand(f,"LEO","r"),.11)


def reach_mic(f):
    k=ease(f.p/.41)
    pull=ease((f.p-.46)/.40)
    return {"r":(.18+.208*k-.158*pull,-.55-.08*k-.045*pull)}


def transfer(f,c):
    owner, side = ("HOST","l") if f.p<.42 else ("LEO","r")
    host_mic(c,*hand(f,owner,side),.06)


def live_silence(f,c, floating=False):
    def screen(c,x,y,w,h,f):
        box(c,x,y,w,h,"252735",2)
        isets.halo(c,x+w*.58,y+h*.41,h*.61,"d79568",.45)
        box(c,x+w*.16,y+h*.66,w*.69,h*.08,"786370",3)
        isets.line(c,[(x+w*.38,y+h*.39),(x+w*.38,y+h*.67)],C("9d8d91"),6)
        host_mic(c,x+w*(.61 if floating else .38),y+h*.33,.41)
        lower_third(c,x,y,w,h,"LIVE FROM MAPLE STREET")
    tv(c,767,481,826,screen,f)


def porch_exit(f,c):
    box(c,1074,708,129,202,"4c373c",4)
    isets.poly(c,[(1061,709),(1104,735),(1104,899),(1061,913)],"9c614f","64454a")
    isets.halo(c,1133,887,196,"ffd29c",.27)


MIA_PYJAMAS = Ch("Mia", "9d72b0", pants="765d8d", hair="buns", hair_col="563626")


def mia_on_step(look=(-.18,.85),emo="cry",**extra):
    return a("MIA",1845,973,-.28,look,height=365,emo=emo,wardrobe=MIA_PYJAMAS,**extra)


def mia_page(f,c):
    isets.drawing(c,1789,793,.48,0,magnet=False)


def drawing_progress(f,c):
    k=ease((f.t-tw("c08_n10","draws"))/
           max(.5,tw("c08_mia1")-tw("c08_n10","draws")))
    isets.drawing(c,1058,720,1.63,k,magnet=False)
    tip_x=1360+35*math.sin(f.u*5)
    tip_y=837+77*k
    c.save();c.translate(tip_x,tip_y);c.rotate(.48)
    box(c,-8,0,17,103,"a86bc0",4,"70507b")
    isets.poly(c,[(-8,1),(0,-18),(9,1)],"805099")
    isets.line(c,[(9,160),(5,111),(1,83)],C("9d72b0"),47)
    glossy_ball(c,1,83,30,CAST["MIA"].head,rim=False)
    c.restore()


def completed_page(f,c):
    isets.drawing(c,1789,793,.48,1,magnet=False)


PIANO_LEO=a("LEO",1420,1116,-.7,(-.92,.55),motion_yaw=-.74,reach={"r":(-.26,-.418),"l":(-.16,-.429)})
MIA_PAGE=mia_on_step(motion_yaw=-.17,reach={"l":(-.15,-.39),"r":(.15,-.39)})

X("c08_n1",None,NIGHT_LIVING,wide(1130,754),None,[a("MOM",1400,1220,-.36,(-.5,.58),hold="book"),a("DAD",1010,1215,.55,(.8,.46))],grade="midnight")
X("c08_n1","Mister",NIGHT_LIVING,close(1169,773,2.51),None,[],[offer],grade="midnight")
X("c08_n1","million",NIGHT_LIVING,close(1169,854,3.64),None,[],[offer],grade="midnight")
X("c08_n2",None,NIGHT_STREET,wide(1250,716),None,[ANNOUNCING_HOST],[timer("05:00"),mic_to_host],grade="night")
X("c08_n2","giant",NIGHT_STREET,med(1620,762,1.87),None,[],[timer("05:00")],grade="night")
X("c08_n2","Thirty",NIGHT_LIVING,med(1180,739,1.81),None,[],[live_silence],grade="midnight")
X("c08_host1",None,NIGHT_STREET,med(1570,825,1.61),None,[ANNOUNCING_HOST],[timer("05:00"),mic_to_host],grade="night")
X("c08_n3",None,NIGHT_TVSET,med(1370,825,1.61),None,[PIANO_LEO],grade="midnight")
X("c08_n3","chandelier",NIGHT_LIVING,close(1130,251,2.32),None,[],grade="midnight")
X("c08_n3","million",NIGHT_LIVING,close(1169,854,3.12),None,[],[offer],grade="midnight")
X("c08_n4",None,NIGHT_LIVING,wide(1490,696,1.07),None,[dict(PIANO_LEO,look=(.9,-.6),face_yaw=.6),MIA_PAGE],[mia_page],grade="midnight")
X("c08_n4","pajamas",NIGHT_LIVING,med(1820,735,1.77),None,[MIA_PAGE],[mia_page],grade="midnight")
X("c08_n4","crying",NIGHT_LIVING,close(1845,667,2.8),None,[MIA_PAGE],[mia_page],grade="midnight")
X("c08_n5",None,NIGHT_STREET,med(1620,762,1.91),None,[],[timer("01:00")],grade="night")
X("c08_n5","hands",NIGHT_LIVING,med(1330,906,2.07),None,[PIANO_LEO],grade="midnight")
X("c08_crowd1",None,NIGHT_STREET,wide(1340,772),None,[],[B(counting),chanting],grade="night")
X("c08_n6",None,NIGHT_LIVING,med(1360,827,1.64),None,[dict(PIANO_LEO,reach_path=lambda f:{"r":(-.26+.18*ease(f.u/.6),-.418+.07*ease(f.u/.6)),
  "l":(-.16+.10*ease(f.u/.6),-.429+.08*ease(f.u/.6))})],grade="midnight")
X("c08_n6","walk",NIGHT_STREET,wide(1170,734,1.13),None,[a("LEO",1080,1000,.63,(.8,.15),height=330,act="walk",speed=.55)],[B(porch_exit),timer("00:08")],grade="night")
X("c08_n6","cameras",NIGHT_STREET,med(1520,878,1.62),None,[STAGE_LEO,HOST],[timer("00:07"),mic_to_host],grade="night")
X("c08_n6","grab",NIGHT_STREET,med(1500,832,1.74),None,[dict(STAGE_LEO,x=1395,reach_path=reach_mic),HOST],[timer("00:07"),transfer],grade="night")
X("c08_leo1",None,NIGHT_STREET,close(1414,812,2.27),None,[dict(STAGE_LEO,face_yaw=-.25),HOST],[timer("00:07"),mic_to_leo],grade="night")
X("c08_n7",None,NIGHT_LIVING,med(1180,735,1.79),None,[],[lambda f,c:live_silence(f,c,True)],grade="midnight")
X("c08_n7","But",NIGHT_STREET,wide(1350,757,1.07),None,[STAGE_LEO,HOST],[timer("00:06"),mic_to_leo],grade="night")
X("c08_theo1",None,NIGHT_STREET,med(574,609,1.7),None,[VAN_THEO],[timer("00:06")],grade="night")
X("c08_n8",None,NIGHT_STREET,wide(930,721,1.09),None,[VAN_THEO],[timer("00:05")],grade="night")
X("c08_n8","Shouting",NIGHT_STREET,close(490,535,2.42),None,[dict(VAN_THEO,mouth=.82)],[timer("00:05")],grade="night")
X("c08_n9",None,NIGHT_STREET,wide(1280,743),None,[VAN_THEO,STAGE_LEO],[timer("00:04"),mic_to_leo,chanting],grade="night")
X("c08_n9","rolls",NIGHT_STREET,med(1432,815,1.30),None,[],[B(porch_exit),B(final_seconds)],grade="night")
X("c08_n10",None,NIGHT_LIVING,med(1820,720,1.67),None,[MIA_PAGE],[mia_page],grade="midnight")
X("c08_n10","picks",NIGHT_LIVING,close(1250,859,2.5),None,[],[drawing_progress],grade="midnight")
X("c08_n10","Blue",NIGHT_LIVING,close(1334,857,3.6),None,[],[drawing_progress],grade="midnight")
X("c08_mia1",None,NIGHT_LIVING,med(1815,680,1.94),None,[dict(MIA_PAGE,emo="sad")],[completed_page],grade="midnight")
X("c08_n11",None,NIGHT_LIVING,wide(1570,715,1.15),None,[
  mia_on_step((-.97,.37),"shock",face_yaw=-.75,motion_yaw=-.6),
  a("LEO",1480,1180,.72,(.95,-.45),emo="shock")],[completed_page],grade="midnight")


MOM_SEES=a("MOM",1470,1214,-.55,(-.93,.20),emo="shock",motion_yaw=-.58,reach={"l":(-.13,-.47)})
DAD_SEES=a("DAD",1800,1200,-.59,(-.95,.28),emo="shock")
LEO_SEEN=a("LEO",1140,1220,.69,(.95,-.28),emo="shock")


def dropped_remote(f,c):
    x,y=hand(f,"MOM","l")
    k=clamp((f.u-.25)/.68)
    c.save();c.translate(x-20*k,y+(1202-y)*k*k);c.rotate(-k*1.45)
    box(c,-12,-25,24,51,"52505e",6,"302d3c")
    for j in range(3):
        isets.oval(c,0,-13+11*j,4,3,("c17c74","a2a0a8","a2a0a8")[j])
    c.restore()


def loose_glasses(f,c):
    k=clamp((f.u-.16)/.57)
    c.save();c.translate(1765-22*k,665+74*k);c.rotate(-.38*k)
    for x in (-24,24):
        rrect(c,x-20,-14,40,28,7)
        c.set_source_rgb(*C("3c3540"));c.set_line_width(4);c.stroke()
    isets.line(c,[(-5,-6),(5,-6)],C("3c3540"),4)
    c.restore()


def family_hug_pair(who,x,height,role,floor=1216):
    return a(who,x,floor,height=height,act="hug",role=role,duration=1.45)


HUG=[family_hug_pair("LEO",1170,530,0),family_hug_pair("MOM",1450,575,1),
     a("MIA",955,1222,.72,(.9,-.55),emo="smile",ra=(1.04,.35)),
     a("DAD",1663,1210,-.64,(-.88,.32),emo="smile",la=(-.99,-.4)),
     a("BISCUIT",742,1230,dog_pose="wag")]

X("c08_n12",None,NIGHT_LIVING,med(1450,888,1.52),None,[LEO_SEEN,MOM_SEES],[dropped_remote],grade="midnight")
X("c08_n12","glasses",NIGHT_LIVING,close(1780,674,2.47),None,[dict(DAD_SEES,glasses=False)],[loose_glasses],grade="midnight")
X("c08_n12","first",NIGHT_LIVING,wide(1430,782,1.13),None,[LEO_SEEN,MOM_SEES,DAD_SEES],grade="midnight")
X("c08_mom1",None,NIGHT_LIVING,med(1300,785,1.69),None,[LEO_SEEN,dict(MOM_SEES,emo="sad")],grade="midnight")
X("c08_leo2",None,NIGHT_LIVING,med(1260,801,1.63),None,[dict(LEO_SEEN,emo="smile"),MOM_SEES],grade="midnight")
X("c08_n13",None,NIGHT_STREET,med(1620,800,1.66),None,[],[timer("00:00")],grade="night")
X("c08_n13","piano",NIGHT_LIVING,med(1170,788,1.61),None,[],grade="midnight")
X("c08_n13","chandelier",NIGHT_LIVING,close(1130,246,2.41),None,[],grade="midnight")
X("c08_n13","Nobody",NIGHT_LIVING,wide(1220,795,1.30),None,HUG,grade="midnight")


# ---- c09 / life after midnight
@B
def four_plates(f,c):
    fourth(c)


def ladder_hold(f,c):
    isets.stair_ladder(c)


def interview_closer(f,c):
    x,y=hand(f,"GRAVES","l")
    host_mic(c,x,y,-1.12)


def grave_channel(f,c):
    def inside(c,x,y,w,h,f):
        box(c,x,y,w,h,"89898a",0)
        for j in range(3):
            isets.line(c,[(x+w*.65+j*19,y+h*.07),(x+w*.81+j*19,y+h*.89)],C("b4b4b1"),7)
        draw_char(c,CAST["GRAVES"],x+w*.37,y+h*.83,h*.72,{"face":.7,"mouth":.41},f.t)
    local_news("GRAVES IS BACK",inside)(f,c)


def door_knock(f):
    return {"r":(.22+.022*math.sin(10*f.u),-.61)}


def fresh_merch(f,c):
    box(c,1104,865,456,65,"fcf0d4",6,"ae8d68")
    txt(c,"I SAW LEO",1331,908,35)
    for x,col in ((1245,"bbaf97"),(1333,"828184"),(1425,"d4b068")):
        isets.shirt(c,x,970,.68,col)


INTERVIEW_LEO=a("LEO",1290,1214,.61,(.89,-.05),mouth=.48,emo="sad")
INTERVIEW_GRAVES=a("GRAVES",1685,1205,-.66,(-.94,.05),motion_yaw=-.55,reach={"l":(-.26,-.62)})
MORNING_MOM=a("MOM",1900,1222,-.63,(-.94,.23),emo="smile")
MORNING_LEO=a("LEO",1500,1225,.71,(.93,-.36),emo="smile")
DINNER_MOM=a("MOM",1000,1230,.64,(.92,.16),sit=True,hold="cup",emo="smile")
DINNER_DAD=a("DAD",700,1226,.72,(.98,.10),sit=True,hold="cup")
DINNER_MIA=a("MIA",1920,1218,-.68,(-.95,-.12),sit=True,emo="smile",**LAP)
NOW_DINNER=[DINNER_MOM,DINNER_DAD,dict(LEO_SEAT,face=-.72,look=(-.9,-.12),emo="smile"),DOG_SEAT,DINNER_MIA]
X("c09_n1",None,K,close(1170,1002,2.52),None,[],[BIGGER,four_plates],grade="warm")
X("c09_n2",None,TVSET,wide(1270,777,1.16),None,[INTERVIEW_LEO,INTERVIEW_GRAVES],[interview_closer],grade="warm")
X("c09_n2","pushed",TVSET,close(1290,783,2.30),None,[dict(INTERVIEW_LEO,mouth=.27),INTERVIEW_GRAVES],[interview_closer],grade="warm")
X("c09_n2","show",LIVING,close(1170,807,2.16),None,[],[grave_channel],grade="warm")
X("c09_n2","hold",TVSET,wide(1650,709,1.1),None,[
  a("LEO",1728,1123,.7,(.94,-.45),motion_yaw=.55,reach={"l":(.18,-.33),"r":(.23,-.38)}),
  a("GRAVES",1917,694,.39,(.82,-.1),height=480,motion_yaw=.58,reach={"r":(.17,-.62)})
],[stair_camera],grade="warm")
X("c09_n3",None,"school_gate",wide(1210,756,1.12),None,[
  a("THEO",1265,1200,-.55,(-.8,.08),emo="smile"),a("PUPIL",970,1190,.64,(.94,.05),act="wave"),
  a("PLAYER",1580,1200,-.59,(-.95,.1),emo="smile")],grade="warm")
X("c09_n3","bike","school_gate",med(1195,930,1.56),None,[
  a("THEO",1545,1180,-.49,(-.83,.58),emo="smile"),a("LEO",930,1190,.50,(.89,.53),emo="smile")],
  [fx(lambda c:bike(c,egged=False))],grade="warm",off=-.025)
X("c09_n3","chores",K,med(1425,867,1.6),None,[a("LEO",1450,1150,-.42,(-.65,.84),motion_yaw=-.48,reach={"l":(-.24,-.56)})],
  [BIGGER,lambda f,c:plate(c,*hand(f,"LEO","l"),.65)],grade="warm",off=-.07)
X("c09_n4",None,"hospital",med(1320,821,1.51),None,[a("MOM",1250,1195,.59,(.87,.15),act="walk",speed=.35,hold="box")],grade="night")
X("c09_n4","morning","leo_room",med(1880,802,1.53),None,[
  dict(MORNING_MOM,x=1925,face=.55,look=(.92,.12),motion_yaw=.56,reach_path=door_knock)
],grade="warm")
X("c09_n4","says","leo_room",med(1680,794,1.63),None,[MORNING_LEO,MORNING_MOM],grade="warm")
X("c09_mom1",None,"leo_room",med(1720,806,1.77),None,[MORNING_LEO,MORNING_MOM],grade="warm")
X("c09_n5",None,"maple_street_day",med(1370,855,1.63),None,[a("DAD",1600,1211,-.51,(-.91,.43),emo="sad")],[fresh_merch],grade="warm")
X("c09_n5","sell","maple_street_day",wide(1200,769),None,[a("DAD",1620,1201,-.29,(-.24,.31))],[fresh_merch],grade="warm")
X("c09_n6",None,K,close(365,746,4.72),None,[],[BIGGER],grade="warm")
X("c09_n6","head",K,close(420,757,6.3),None,[],[BIGGER],grade="warm")
X("c09_n6","purpose",K,med(565,919,1.69),None,[
  a("MIA",560,1193,.71,(.94,-.24),emo="smile"),a("LEO",896,1215,-.64,(-.93,.38),emo="smile")
],[BIGGER],grade="warm")
X("c09_n7",None,K,med(1635,996,1.98),None,[dict(LEO_SEAT,face=.62,look=(.92,.75),emo="smile"),DOG_SEAT],[BIGGER,four_plates],grade="warm")
X("c09_n7","share",K,wide(1270,791,1.13),None,NOW_DINNER,[BIGGER,four_plates],grade="warm")


# ---- c10 / same kitchen and camera as the opening
def fifth(c):
    plate(c,1198,1030,.78)


def place_fifth(f,c):
    x,y=hand(f,"MOM","l")
    if f.p>=.85:
        fifth(c)
    else:
        plate(c,x,y+3,.78)


MIRROR_MOM=a("MOM",1455,1189,-.22,(0,.95))
X("c10_n1",None,K,wide(1270,735),None,[
  a("LEO",590,1190,act="walk",speed=.56),MIRROR_MOM],[BIGGER,four_plates],grade="warm")
X("c10_n1","Mom",K,med(1380,867,1.5),None,[
  a("MOM",1628,1198,-.45,(-.7,.9),motion_yaw=-.43,reach={"l":(-.4,-.311)})
],[BIGGER,four_plates],grade="warm")
X("c10_n1","One",K,close(1105,975,2.75),None,[],[BIGGER,four_plates],grade="warm")
X("c10_n1","Then",K,med(1230,930,1.63),None,[
  a("MOM",1440,1177,-.53,(-.93,.68),motion_yaw=-.61,
    reach_path=lambda f:{"l":(-.16-.235*ease(f.p/.85),-.33+.08*ease(f.p/.85))})
],[BIGGER,four_plates,place_fifth],grade="warm")
X("c10_mom1",None,K,med(1330,832,1.57),None,[
  a("MOM",1435,1175,-.68,(-.96,.31),emo="smile"),
  a("LEO",1020,1220,.66,(.94,-.33),emo="smile")
],[BIGGER,four_plates,B(fx(fifth))],grade="warm")
X("c10_n2",None,K,wide(1270,765,1.16),None,NOW_DINNER,[BIGGER,four_plates,B(fx(fifth))],grade="warm")
