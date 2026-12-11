"""Finale and epilogue for Baby Leo."""
from functools import lru_cache
import math
import random

import cairo
import storyboard as B
import ysets as S
import ysh_a as O
from ycast import A, HEIGHT, I, K, relaxed
from ysets import box, label, line, oval, poly

T,F=S.TOP,S.FLOOR


def register(r):
    def cut(lid, stage, *entries):
        r.cut(lid, [(stage,(x,y,z),"wide" if "w" in flags else "medium",action,"d" in flags)
                    for action,x,y,z,*flags in entries])
    cut("c10_n1","night_script",("crawl",1170,844,1.65),("cover",1220,909,3.35,"w"),
        ("read",1060,900,3.4),("page",1220,904,3.3,"w"))
    cut("c10_n2","night_script",("page",1220,906,3.3,"w"),("imagine",1230,885,1.45,"w"),
        ("terms",1220,910,3.6,"w"),("eyes",1000,904,10.2),("anger",1050,906,3.8))
    cut("c11_n1","run_maze",("crane",1200,756,.88,"w"),("rollers",1490,970,1.7,"w"),
        ("families",730,985,1.9,"w"))
    cut("c11_n2","run_maze",("left",1090,918,2.2),("duck",1125,926,2.35),
        ("jump",1190,940,2),("gate",865,884,1.85),("splash",1235,1060,1.75,"w"),
        ("mia_run",1370,956,2.15))
    cut("c11_n3","final_tower",("rise",1210,850,1.16,"w"),("counter",1190,502,1.47,"w"),
        ("square",1285,760,4.5,"w"),("hover",1021,624,5.8,"w"))
    cut("c12_dad6","final_tower",("announce",1045,537,2.35,"d"))
    cut("c12_n1","final_tower",("throw",1145,666,2.45,"w"),("scream",1135,712,4.6),
        ("sound",1790,643,2.45),("stand",1140,704,5.1),("feet",1115,771,7.3,"w"),
        ("third",1015,681,3.8))
    cut("c12_leo1","final_tower",("stop",1028,680,4.7,"d"))
    cut("c12_n2","final_tower",("silence",1200,530,1.15,"w"),("resolve",1019,688,5))
    cut("c12_leo2","final_tower",("name",1070,682,4.6,"d"))
    cut("c12_n3","final_tower",("script",930,559,3.05),("mia_react",1315,566,3.25),
        ("release",1021,621,6.6,"w"),("off",1480,659,7.5,"w"))
    cut("c12_dad7","final_tower",("sorry",1180,636,2.13,"d"))
    cut("c13_n1","living_room",("sofa",1185,882,1.7),("reading",1102,889,2.45),
        ("thumbnail",1620,696,2.65,"w"),("views",1620,750,3.1,"w"))
    cut("c13_n2","pond",("pond",1315,887,1.06,"w"),("diaper",1130,980,2.65),
        ("laugh",1070,928,2.03),("card",1040,969,4.8,"w"))
    cut("c13_n3","pond",("ring",1360,934,2.53),("answer",1380,905,3.05),
        ("smile",1376,925,2.63),("memory",1515,822,3.45,"w"))
    cut("c13_mia3","pond",("ask",1215,929,2.45,"d"))
    cut("c13_n4","sunset",("family",1230,915,1.29,"w"),("farewell",1350,885,1.05,"w"))


def ease(v,a,b):
    p=I.clamp((v-a)/(b-a))
    return p*p*(3-2*p)


def face(u,t,d,first,second=None,**pose):
    return A.merge(O.face(t,u,relaxed(d),first,second or first,seed=9+int(d*3)),**pose)


def prop(c,rig,side,draw,*args):
    draw(c,*rig["hands"][side],*args)


def kitchen(c):
    K.draw_set(c,"kitchen","night",table=False)
    box(c,1532,511,225,568,"49516b",23)
    box(c,1547,527,186,527,"c3ecec",16)
    box(c,1560,544,158,496,"87a8b9",13)
    for y in (649,772,895):
        box(c,1560,y,158,8,"d1eeee",3)
        for j in range(3):
            box(c,1569+j*49,y-35-(j%2)*12,28,34+(j%2)*12,
                ("dbc1a1","aac4a0","b4a7cd")[j],5)
    poly(c,((1536,526),(1481,562),(1481,1043),(1536,1079)),"5a647c")
    line(c,((1492,664),(1492,746)),"a5b2c6",8)
    K.halo(c,1537,826,640,390,"9adfe9",.31)
    K.table(c,858,964,609,F,"7b697e")
    poly(c,((858,964),(911,852),(1415,852),(1467,964)),"776c87")
    for y in (868,892,918,946):
        line(c,((914-(y-850)*.25,y),(1412+(y-850)*.23,y)),"897b96",2)


def booklet(c,cover=False):
    poly(c,((1064,851),(1348,851),(1391,960),(1045,960)),"3f324f")
    poly(c,((1068,849),(1343,849),(1382,951),(1051,951)),"cab6a5")
    poly(c,((1071,846),(1343,846),(1376,946),(1055,946)),"625071" if cover else "fff0d8")
    if cover:
        label(c,"MAXIMUM FINALE",1219,875,13,"edb3d3")
        label(c,"THE MAZE",1219,907,30)
        label(c,"100 FAMILIES   /   1 WINNER",1219,931,12)
    else:
        for y,size,ink,words in (
            (864,13,"594353","PAGE 4"),
            (882,12,"4f4052","TOWER: press trapdoor under MIA"),
            (898,11,"9e344b","SPLASH"),
            (916,11,"4f4052","Tell her she's OFF THE CHANNEL. FOREVER."),
            (934,11,"9e344b","zoom on face — REAL TEARS = 200M views")):
            label(c,words,1219,y,size,ink)


def night_script(c,shot,u,t,rigs):
    a,p=shot.action,u/shot.duration
    booklet(c,a in {"cover","crawl"})
    if a=="imagine":
        c.save()
        box(c,822,632,815,463,"221f4a",24)
        c.clip()
        c.translate(410,375)
        c.scale(.72,.62)
        c.set_source_surface(background("final_tower"))
        c.paint()
        box(c,1166,T-15,244,25,"442d63",4)
        B.actor(c,"MIA",1280+21*p,T+391*min(1,p*1.28)**2,
                face(u,t,-.65,"shock","scared",reach={"l":(-.35,-.59),"r":(.32,-.69)}),
                scale=.73)
        if p>.76:
            splash(c,1290,1175,(p-.76)*3.7,1.25)
        c.set_source_rgba(.13,.20,.51,.28)
        c.paint()
        c.restore()
    elif a not in {"cover","page","terms"}:
        x=936+55*ease(p,0,1) if a=="crawl" else 1000
        mood="neutral" if a=="crawl" else "scared"
        final="angry" if a in {"eyes","anger"} else mood
        B.actor(c,"LEO",x,958,face(u,t,.65,mood,final,look=(.94,.46),
                reach={"l":(-.18,-.14),"r":(.29,-.17)}),mode="crawl" if a=="crawl" else "sit")


@lru_cache(maxsize=1)
def families():
    rng=random.Random(24)
    return tuple(sorted(((100+col*236+rng.randrange(-42,43),747+row*62+rng.randrange(-10,11),
                          rng.randrange(9),rng.random()*math.tau,rng.choice((-1,1)))
                         for row in range(10) for col in range(10) if (row,col)!=(0,0)),
                        key=lambda person: person[1]))


def crowd(c,t,frozen=False):
    colors=("c7a1db","f0ab83","ae655f","f6d875","88bec4","b6d57d","f496ac","ac8ecd","d8baaa")
    for x,y,color,phase,d in families():
        s=.57+(y-735)/930
        if not frozen:
            x+=27*math.sin(t*.95+phase)
        for i,(dx,dy) in enumerate(((-9,0),(10,3),(0,10))):
            xx,yy=x+dx*s,y+dy
            h=(22 if i==2 else 33)*s
            bob=0 if frozen else 2.6*math.sin(t*7+phase+i)
            ink=colors[(color+i)%9]
            oval(c,xx,yy,9*s,2.8*s,"658d78")
            line(c,((xx-4*s,yy-5*s),(xx-(4+d*bob)*s,yy),(xx+5*s,yy)),"524861",3.4*s)
            line(c,((xx-8*s,yy-h*.58+bob),(xx,yy-h*.45),(xx+9*s,yy-h*.63-bob)),ink,4.6*s)
            box(c,xx-5*s,yy-h*.65,10*s,h*.50,ink,3*s)
            oval(c,xx,yy-h*.77,6.5*s,6.5*s,"27243a")
            if not frozen:
                oval(c,xx+d*2*s,yy-h*.73,1.8*s,2.3*s,"ffeae1")


def roller(c,x,y,r,angle):
    oval(c,x,y+r*.93,r*1.13,r*.21,"608477")
    oval(c,x,y,r,r,"cf8d55")
    oval(c,x-r*.12,y-r*.16,r*.82,r*.76,"e9ae69")
    for j in range(3):
        a=angle+j*math.tau/3
        oval(c,x+.57*r*math.cos(a),y+.59*r*math.sin(a),r*.16,r*.11,"ffe3a5")


def splash(c,x,y,p,scale=1):
    p=I.clamp(p)
    for i in range(3):
        oval(c,x,y+i*10,(24+115*p+i*29)*scale,(5+i*4)*scale,
             ("d6f392","82b940","c9ed77")[i])
    for i in range(25):
        xx=x+(i-12)/12*(18+(117+i*3)*p)*scale
        yy=y-(33+8*(i%7))*4*p*(1-p)*scale+i%4*5
        oval(c,xx,yy,(4+i%5)*scale,(3+i%3)*scale,("e3f6ac","8cc949","b4e46b")[i%3])


def run_maze(c,shot,u,t,rigs):
    a,p=shot.action,u/shot.duration
    if a in {"crane","rollers","families"}:
        crowd(c,t)
        for i,(x,y,r) in enumerate(((450,936,68),(1435,1019,90),(1770,824,58))):
            d=p*(159 if i!=1 else 265)
            roller(c,x+d,y,r,d/r)
        x=788+110*ease(p,.12,.87)
        box(c,x,921,202,40,"bd7fd1",5)
        poly(c,((x,921),(x+32,894),(x+234,894),(x+202,921)),"dd9ae0")
        return
    if a=="gate":
        for i,(who,x,y) in enumerate((("ROCCO",773,1000),("TOM",975,969))):
            B.actor(c,who,x+125*p,y,A.merge(I.run(u*1.1+i*.18,facing=1),
                    emo="shock",motion_yaw=.62,mouth=.35))
        x=495+175*ease(p,.18,.46)
        box(c,x,707,138,286,"827597",7)
        for y in range(735,984,37):
            line(c,((x+11,y),(x+126,y)),"c2a9cc",8)
        box(c,x+12,716,114,25,"574568",5)
        label(c,"CHAOS CREW",x+69,733,12,"ffdfac")
        return
    if a=="splash":
        impact=ease(p,.32,.68)
        roller(c,770+550*p,1002,105,5.25*p)
        for i,(who,x) in enumerate((("TOM",1115),("MOM",1260),("MIA",1378))):
            y=1130+84*impact+i*6
            c.save()
            c.rectangle(825,810,740,y-57*impact)
            c.clip()
            B.actor(c,who,x+84*impact,y,face(u,t,.7,"shock","laugh",
                    reach={"l":(-.32,-.56),"r":(.32,-.65)}),scale=.73)
            c.restore()
        if p>.42:
            splash(c,1277,1163,min(.95,(p-.42)*1.8),1.2)
        return
    x=1185-164*p if a=="left" else 1130+125*p
    d=-1 if a=="left" else 1
    floor=1103
    if a=="jump":
        floor-=93*math.sin(math.pi*ease(p,.13,.86))
        box(c,1179,1081,61,35,"c596d0",5)
    run=A.merge(I.run(u*1.08,facing=d),emo="shock" if a!="mia_run" else "smile",
                motion_yaw=d*.60,mouth=.28)
    if a=="duck":
        k=math.sin(math.pi*ease(p,.13,.88))
        run.update(root_y=.16*k,lean=.11*k)
        box(c,960,728,389,31,"9abfdc",6)
        box(c,1343,732,33,337,"779dbd",6)
    if a=="mia_run":
        x-=103
    baby=A.merge(B.pointing_baby(d),emo="laugh",look=(d,.21 if a=="duck" else -.2))
    rig=B.chest_carrier(c,x,floor,run,baby)
    prop(c,rig,"r",B.vlog)
    if a in {"jump","mia_run"}:
        B.actor(c,"MIA",x+228,1107,A.merge(I.run(u*1.12+.22,facing=1),
                motion_yaw=.64,emo="laugh",mouth=.61))


def mic(c,x,y):
    line(c,((x-2,y+13),(x+8,y-19)),"38314c",10)
    oval(c,x+9,y-21,10,13,"5b536d")
    for j in range(3):
        line(c,((x+4,y-26+j*5),(x+13,y-26+j*5)),"92889d",1.3)


def bottle(c,x,y):
    box(c,x-9,y-15,18,35,"fff1cf",5)
    box(c,x-9,y-16,18,7,"c99ee0",3)
    oval(c,x,y-19,4,5,"eed4ba")
    for j in range(3):
        line(c,((x+3,y-4+j*5),(x+7,y-4+j*5)),"d5b68f",1)


def page_prop(c,x,y):
    poly(c,((x-29,y-14),(x+31,y-23),(x+39,y+44),(x-22,y+51)),"ffebcc")
    label(c,"PAGE 4",x+5,y+4,9,"675165")
    for j in range(4):
        line(c,((x-17,y+14+j*7),(x+22,y+8+j*7)),"ab8693",1.7)


def tower_bg(c):
    S.maze(c,True,balls=False,counter=True)
    for x in (685,1662):
        box(c,x,551,61,187,"42394e",8)
        for y in (588,644,700):
            oval(c,x+30,y,23,23,"6a5e78")
            oval(c,x+30,y,12,12,"514760")
    box(c,1024,T-7,145,14,"b595b7",3)
    line(c,((1026,T+6),(1167,T+6)),"7a628a",4)
    for x in (1040,1082,1124,1158):
        oval(c,x,T+2,2.5,2.5,"ded0dd")
    for x in (1175,1398):
        line(c,((x,T-12),(x,T-1)),"aa4159",4)
    box(c,1465,T-106,12,106,"534561",4)
    poly(c,((1471,T-38),(1448,T),(1494,T)),"534561")


def chat(c,x,y,p,frozen):
    box(c,x,y,104,78,"5a486b",6)
    box(c,x+5,y+5,94,68,"211d36",4)
    label(c,"LIVE CHAT",x+52,y+19,9,"f8acd4")
    if frozen:
        label(c,"…",x+52,y+52,24)
    else:
        words=("GO MIA!","THE MAZE!","FIRST!","LEO!")
        for j in range(3):
            label(c,words[(j+int(p*9))%4],x+52,y+34+13*j,8,"c4dcf0")


def tower_leo(c,shot,u,t):
    a,p=shot.action,u/shot.duration
    x=1137
    mode="sit"
    mood="scared"
    posture={}
    if a in {"stand","feet","third","stop","resolve","name","silence"}:
        standing=next((start for start,_,word in shot.line["words"] if word.lower()=="stand"),0)
        lift=ease(t,standing,standing+.62) if a=="stand" else 1
        if lift>0:
            mode="stand"
            step=0.
            stride=0.
            if a=="feet":
                stride=(ease(p,.04,.36)+ease(p,.40,.69))*24
                step=math.sin(math.pi*ease(p,.04,.36))-math.sin(math.pi*ease(p,.40,.69))
            if a=="third":
                stride=48+35*ease(p,.07,.63)
                step=math.sin(math.pi*ease(p,.07,.63))
            if a in {"stop","resolve","name","silence"}:
                stride=83
            x-=stride
            posture=dict(root_y=.085+(1-lift)*.152,lean=.09*math.sin(u*7)*(1-.65*ease(p,.6,1)),
                         ankles={"l":(-.14,-.038-min(0,step)*-.09),
                                 "r":(.13,-.038-max(0,step)*.09)},
                         reach={"l":(-.38,-.40),"r":(.35,-.42)})
            mood="angry" if a in {"stop","resolve","name"} else "scared"
    if a=="throw":
        posture["reach"]={"l":(-.23,-.16),"r":(.31,-.16-.25*ease(p,.15,.42))}
    from ycore import speaking
    mouth=speaking(shot,t) if a in {"stop","name"} else .88 if a=="scream" else .16
    pose=face(u,t,-.49 if a not in {"throw","name"} else .52,mood,mouth=mouth,**posture)
    return B.actor(c,"LEO",x,T-7,pose,mode=mode)


def final_tower(c,shot,u,t,rigs):
    from ycore import speaking
    a,p=shot.action,u/shot.duration
    if a=="counter":
        K.halo(c,1200,341,250,108,"fcb5dd",.25+.15*math.sin(u*5))
        S.screen(c,950,273,500,"BABY LEO","100,000,000",145)
    if a in {"rise","counter","silence"}:
        c.save()
        c.rectangle(0,800,S.W,S.H-800)
        c.clip()
        crowd(c,t,frozen=a=="silence")
        c.restore()
    if a=="sound":
        pose=face(u,t,-.65,"smile",reach={"r":(.07,-.33),"l":(-.29,-.44)})
        rig=B.actor(c,"TOM",1796,T,pose)
        x,y=rig["hands"]["r"]
        box(c,x-129,y-28,253,68,"544c68",8)
        box(c,x-115,y+37,15,82,"484155",3)
        box(c,x+99,y+37,15,82,"484155",3)
        for j in range(6):
            dx=x-100+j*40
            line(c,((dx,y-16),(dx,y+25)),"28243a",4)
            pos=y+13-29*ease(p,.08,.77) if j==3 else y+5+(j%3)*7
            box(c,dx-9,pos,18,7,"f6cbab",2)
        line(c,((x-2,y+2),(x+19,y+13-29*ease(p,.08,.77))),"c6957e",10)
        for j in range(9):
            box(c,x-114+j*10,y-23,7,3,"e884a5" if j<2+7*p else "77728a",1)
        return
    recording=a not in {"sorry"}
    if a=="off":
        recording=p<.31
        B.vlog(c,1471,T-105,recording)
        cover=ease(p,.08,.31)-ease(p,.37,.56)
        x=1545-48*cover
        line(c,((x+56,T-131),(x+22,T-126),(x,T-135)),"b4836e",15)
        if recording:
            K.halo(c,1491,T-120,23,22,"ff4165",.6)
        return
    if a in {"rise","announce","silence","sorry","counter"}:
        B.vlog(c,1471,T-105,recording)
    if a in {"rise","counter","hover","announce","script","release","silence","sorry"}:
        x,y=S.MARKS["dad_tower"]
        if a=="sorry":
            x=1085
        if a=="rise":
            x-=85*(1-ease(p,0,.7))
        mood="smile" if a in {"rise","counter","hover","announce"} else "sad"
        pose=face(u,t,1,mood,mouth=speaking(shot,t) if a in {"announce","sorry"} else .1)
        if a=="sorry":
            pose=A.merge(pose,**{k:v for k,v in A.kneel(1,"sad",
                        hands={"l":(-.18,-.29),"r":(.29,-.40)}).items() if k!="elbow"})
        else:
            bx,by=S.MARKS["button"]
            release=ease(p,.12,.67) if a=="release" else 1 if a=="script" else 0
            pose=B.reach(pose,"DAD",x,y,l=(x-45,y-(244 if a=="announce" else 160)),
                         r=(bx-9-72*release,by-14-37*release))
            if a in {"script","release"}:
                pose.update(look=(.56,.69),face_yaw=-.31 if a=="script" and p<.55 else .54)
        if a in {"rise","counter","hover"}:
            rig=B.chest_carrier(c,x,y,pose,face(u,t,.58,"scared"))
        else:
            rig=B.actor(c,"DAD",x,y,pose)
        rigs["DAD"]=rig
        if a=="announce":
            prop(c,rig,"l",mic)
        elif a in {"script","release","silence"}:
            prop(c,rig,"l",page_prop)
        if a in {"hover","announce","release","rise"}:
            hx,hy=rig["hands"]["r"]
            line(c,((hx-4,hy-4),(hx+13,hy+7)),"c8957d",8)
    if a in {"rise","counter","square","announce","mia_react","silence","sorry"}:
        x,y=S.MARKS["mia_trap"]
        if a=="rise":
            x-=111*(1-ease(p,0,.9))
        if a=="square":
            x-=36*(1-ease(p,.10,.67))
        mood="smile" if a in {"rise","counter","square","announce"} else "sad"
        pose=face(u,t,-.64,mood,"smile" if a=="sorry" else mood,look=(-.71,.34),
                  reach={"l":(-.19,-.48),"r":(.12,-.44)})
        if a in {"rise","square"}:
            pose=A.merge(pose,ankles=I.walk(u, facing=1)["ankles"])
        mia=B.actor(c,"MIA",x,y,pose)
        rigs["MIA"]=mia
        if a=="sorry":
            hx,hy=mia["hands"]["l"]
            S.comic(c,hx+12,hy-9,.53)
    if a in {"throw","scream","stand","feet","third","stop","resolve","name","silence","announce","sorry"}:
        leo=tower_leo(c,shot,u,t)
        rigs["LEO"]=leo
        if a=="throw":
            crew=B.actor(c,"TOM",1393,T,face(u,t,-.7,"shock","smile",
                         reach={"l":(-.31,-.52),"r":(.19,-.38)}))
            sx,sy=leo["hands"]["r"]
            ex,ey=crew["hands"]["l"]
            k=I.clamp((p-.39)/.42)
            bottle(c,sx+(ex-sx)*k,sy+(ey-sy)*k-87*4*k*(1-k))
        if a in {"third","stop","resolve","name"}:
            line(c,((986,T),(1008,T),(1016,T-100)),"584565",6)
            mic(c,1019,T-109)
        if a in {"feet","third","silence"}:
            chat(c,1164,705,p,a!="feet" or p>.61)


def sofa(c):
    K.room(c,"d4adba","f5d9ce","c4a0a0",seam=F)
    K.window(c,420,350,494,345,"day")
    K.window(c,1260,338,547,341,"day")
    K.halo(c,1235,948,650,340,"ffe3af",.48)
    K.shadow(c,1100,F,597)
    box(c,758,781,738,282,"92627d",49)
    box(c,785,803,682,181,"b5829c",31)
    for x in (822,1044,1266):
        box(c,x,816,206,150,"bd8da5",24)
    for x in (758,1435):
        box(c,x,921,62,132,"aa7895",19)
    box(c,795,987,657,62,"a67892",16)
    box(c,815,1045,23,55,"705165",5)
    box(c,1410,1045,23,55,"705165",5)
    box(c,1464,567,327,224,"634661",12)
    box(c,1475,578,305,198,"302239",9)
    box(c,1620,787,21,173,"705468",6)
    K.table(c,1528,969,221,F,"a47f81")


def video_page(c,p,views):
    box(c,1476,579,303,197,"f2d3ce",7)
    box(c,1484,588,287,107,"cca7d9",6)
    S.comic(c,1546,641,.57)
    label(c,"MIA'S DRAWING",1658,626,13,"614868")
    label(c,"Dad reads SUPER LEO",1656,650,12,"614868")
    label(c,"MAXIMUM",1628,686,11,"614868")
    n=982246315+int(ease(p,.09,.83)*37910411) if views else 982246315
    label(c,"SUPER LEO    "+f"{n:,}",1628,724,15,"4e3751")
    label(c,"ISLAND    1,000,000,000",1628,753,13,"76536e")


def living_room(c,shot,u,t,rigs):
    a,p=shot.action,u/shot.duration
    video_page(c,p,a=="views")
    if a in {"views","thumbnail"}:
        return
    dad=B.seated(c,"DAD",1080,983,F,face(u,t,.32,"smile",
                 mouth=.29+.23*math.sin(u*12)**2,look=(.4,.63),
                 reach={"l":(-.20,-.33),"r":(.19,-.38)}))
    x,y=dad["hands"]["l"]
    S.comic(c,x+24,y-21,.73)
    B.seated(c,"MIA",1218,977,F,face(u,t,-.59,"smile","laugh",look=(-.8,.35),
             reach={"l":(-.23,-.36),"r":(.18,-.31)}))
    B.actor(c,"LEO",1118,1013,face(u,t,-.26,"smile","laugh"),mode="sit")


def park(c,sunset=False):
    K.gradient(c,0,0,S.W,S.H,*("b39dcc","ffcc98" if sunset else "eaf2d8")
               if sunset else ("92cee2","f9edc9"))
    oval(c,1790,402,135,135,"fadd9c")
    for x in range(95,2400,123):
        oval(c,x,572,114,95+(x%5)*8,"c89a92" if sunset else "a5c694")
    box(c,0,624,S.W,726,"c8b38d" if sunset else "bdd29a",0)
    oval(c,1595,811,737,189,"ad9e96" if sunset else "8cb3a1")
    oval(c,1595,802,702,161,"bcacd3" if sunset else "8fc9d1")
    for i,x in enumerate((395,648,2130,2314)):
        y=757+(i%2)*65
        line(c,((x-10,y),(x,y-326),(x+27,y-412)),"997587" if sunset else "8b777a",26)
        for j in range(6):
            oval(c,x-94+j*38,y-335-(j%3)*36,64,71,
                 ("d5a39a","d8aa9a","ecbe9f")[j%3] if sunset else ("8eb180","aace9a","b8d398")[j%3])
    for i in range(135):
        x=(i*163)%2398
        y=918+(i*37)%404
        if 805<x<1460 and 980<y<1170:
            continue
        oval(c,x,y,3+i%4,2,"dbc19c" if sunset else ("eacb98","f5edb2","a0ba85")[i%3])
    poly(c,((821,1020),(1384,1009),(1502,1136),(748,1167)),
         "ce8799" if sunset else "c17eaa")
    for j in range(7):
        x=827+j*89
        line(c,((x,1022),(x-58+j*22,1154-j*3)),"eab5bd",4)
    for j in range(4):
        line(c,((815-19*j,1047+31*j),(1414+27*j,1031+33*j)),"eab5bd",4)


def ducks(c,t):
    for i,(x,y) in enumerate(((1510,822),(1629,851),(1690,834),(1754,814))):
        x-=37*math.sin(t*.32+i*.26)
        s=1 if i==0 else .65
        y+=2*math.sin(t*2+i)
        line(c,((x+24,y+5),(x+62,y+3),(x+91,y+9)),"dce7de",2)
        oval(c,x,y,29*s,13*s,"ffe7a5")
        oval(c,x+9*s,y,14*s,7*s,"f4cb84")
        oval(c,x-22*s,y-13*s,13*s,13*s,"ffe7a5")
        oval(c,x-36*s,y-9*s,9*s,4*s,"d88c64")
        oval(c,x-25*s,y-15*s,2*s,2*s,"47394c")


def phone(c,x,y,rings=False):
    box(c,x-19,y-28,38,56,"57425e",6)
    box(c,x-15,y-23,30,44,"f1c2d6",4)
    label(c,"Grandma",x,y+1,5,"65415f")
    if rings:
        for d in (-1,1):
            line(c,((x+d*23,y-21),(x+d*29,y-12),(x+d*27,y-3)),"fff0cc",2)


def card(c,x,y):
    box(c,x-70,y-53,140,106,"fff0d1",8)
    label(c,"from CHAOS CREW",x,y-27,11,"8f4557")
    oval(c,x,y+7,27,20,"f49b65")
    for d in (-1,1):
        oval(c,x+10*d,y+2,8,6,"574262")
    line(c,((x-10,y+14),(x,y+19),(x+10,y+14)),"743e51",2)


def pond(c,shot,u,t,rigs):
    from ycore import speaking
    a,p=shot.action,u/shot.duration
    if a=="memory":
        c.set_source_surface(O.background("edit"))
        c.paint()
        O.edit(c, type("Memory",(),{"action":"phone"})(),u,t,rigs)
        c.set_source_rgba(.25,.38,.66,.19)
        c.paint()
        return
    ducks(c,t)
    if a=="pond":
        K.halo(c,1470,827,280,115,"fdf1c8",.26)
    if a not in {"ring","answer","smile","ask"}:
        kneel=A.kneel(1,"laugh",hands={"l":(-.19,-.24),"r":(.31,-.32)})
        kneel.pop("elbow",None)
        dad=B.actor(c,"DAD",958,1103,face(u,t,.65,"smile","laugh",**kneel))
        if a=="card":
            prop(c,dad,"r",card)
            return
        if a in {"diaper","laugh"}:
            hx,hy=dad["hands"]["r"]
            box(c,hx-18,hy-9,33,19,"fff4db",4)
            box(c,1009,1087,75,29,"aecaeb",6)
            label(c,"WIPES",1046,1106,9,"685678")
            for j in range(9):
                q=(p+j*.11)%1
                x=hx+q*(40+15*j)
                y=hy-4*q*(1-q)*(42+12*j)+q*46
                if j%3==0:
                    poly(c,((x-8,y),(x+8,y-4),(x+16,y+10),(x,y+9)),"fff8e1")
                else:
                    oval(c,x,y,4+q*10,2+q*5,"f8e8d8")
    if a not in {"diaper","card"}:
        mia=B.actor(c,"MIA",1158,1085,face(u,t,.52,"smile","laugh",
                    mouth=speaking(shot,t) if a=="ask" else .24,
                    reach={"l":(-.23,-.18),"r":(.29,-.23)}),mode="stand",
                    ) if a=="ask" else B.seated(c,"MIA",1158,1076,1098,
                    face(u,t,.52,"smile","laugh",reach={"l":(-.25,-.15),"r":(.30,-.23)}))
        if a=="ask":
            rigs["MIA"]=mia
        prop(c,mia,"r",S.comic,.48)
    if a not in {"ask","diaper"}:
        mom_pose=face(u,t,-.60,"smile","laugh",look=(-.64,.30),
                      reach={"l":(-.27,-.18),"r":(.19,-.26)})
        if a in {"ring","answer","smile"}:
            lift=ease(p,.18,.58) if a=="ring" else 1.
            mom_pose.update(reach={"l":(-.19,-.21),"r":(.20,-.22-.42*lift)},
                            mouth=.31+.25*math.sin(u*9)**2 if a=="answer" else .11)
        mom=B.seated(c,"MOM",1362,1070,1100,mom_pose)
        if a in {"ring","answer","smile"}:
            prop(c,mom,"r",phone,a=="ring" and p<.45)
    if a not in {"ring","answer","smile"}:
        B.actor(c,"LEO",1081 if a=="diaper" else 1277,1101,
                face(u,t,-.6,"smile","laugh",mouth=.55+.16*math.sin(u*9)),
                mode="sit")


STAGES={
    "night_script":kitchen,
    "run_maze":lambda c:S.maze(c,False,balls=False,counter=True),
    "final_tower":tower_bg,
    "living_room":sofa,
    "pond":park,
    "sunset":lambda c:park(c,True),
}


@lru_cache(maxsize=None)
def background(stage):
    surface=I.surf(S.W,S.H)
    STAGES[stage](cairo.Context(surface))
    return surface


def play(c,shot,u,t,rigs):
    {"night_script":night_script,"run_maze":run_maze,"final_tower":final_tower,
     "living_room":living_room,"pond":pond,"sunset":pond}[shot.stage](c,shot,u,t,rigs)
