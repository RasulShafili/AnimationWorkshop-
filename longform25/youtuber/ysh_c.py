"""Finale and epilogue for Baby Leo."""
from functools import lru_cache
import math
import random

import cairo
import storyboard as B
import ysets as S
import ysh_a as O
from ycast import A, CAST, HEIGHT, I, K, relaxed
from ysets import box, label, line, oval, poly
from timeline import FPS

T,F=S.TOP,S.FLOOR
FALLING_FAMILY=(
    I.Ch("RACER","965b69",hair="curly",hair_col="795044"),
    I.Ch("RACER","c29854",hair="bun",hair_col="694c46"),
    I.Ch("RACER","86a56b",hair="swept",hair_col="a47850"),
)


def register(r):
    def cut(lid, stage, *entries, cues=None):
        r.cut(lid, [(stage,(x,y,z),"wide" if "w" in flags else "medium",action,"d" in flags)
                    for action,x,y,z,*flags in entries], cues=cues)
    cut("c10_n1","night_script",("crawl",1170,844,1.65,"w"),("cover",1220,909,3.35,"w"),
        ("read",1062,900,3.25),("page",1220,904,3.3,"w"))
    cut("c10_n2","night_script",("page",1220,906,3.3,"w"),("imagine",1230,885,1.45,"w"),
        ("terms",1220,910,3.6,"w"),("eyes",1000,904,10.2),("anger",1013,885,5.0))
    cut("c11_n1","run_maze",("crane",1200,811,.88,"w"),("rollers",1500,891,1.49,"w"),
        ("families",685,883,1.48,"w"))
    cut("c11_n2","run_maze",("guide",1170,852,1.63,"w"),
        ("gate",910,834,1.77),("splash",1230,1035,1.62,"w"),("mia_run",1370,873,1.78),
        cues=[("a wall",.34),("a giant ball",.51),("mia runs",.73)])
    cut("c11_n3","final_tower",("rise",1210,1100,1.62,"w"),("counter",1250,545,1.18,"w"),
        ("square",1285,645,3.22,"w"),("hover",1021,622,5.8,"w"))
    cut("c12_dad6","final_tower",("announce",1073,664,1.68,"d"))
    cut("c12_n1","final_tower",("throw",1250,632,1.85,"w"),("scream",1137,735,6.3),
        ("sound",1790,607,2.4),("stand",1190,629,1.95,"w"),("feet",1124,765,8.4,"w"),
        ("third",1072,716,4.4),
        cues=[("you scream",.18,-1.45),("they turn",.24,-.42),("and then",.33),("one step",.56),
              ("three steps",.78)])
    cut("c12_leo1","final_tower",("stop",1045,715,4.7,"d"))
    cut("c12_n2","final_tower",("silence",1200,530,1.15,"w"),("resolve",1044,715,5))
    cut("c12_leo2","final_tower",("name",1045,715,4.6,"d"))
    cut("c12_n3","final_tower",("script",930,584,2.45),("mia_react",1315,659,2.47),
        ("release",1021,621,6.6,"w"),("off",1480,659,7.5,"w"),
        cues=[("then at mia",.24),("he takes",.48),("and he turns",.72)])
    cut("c12_dad7","final_tower",("sorry",1180,636,2.13,"d"))
    cut("c13_n1","living_room",("sofa",1185,820,1.7),("reading",1102,815,2.45),
        ("thumbnail",1620,870,3.5,"w"),("views",1620,880,4.2,"w"))
    cut("c13_n2","pond",("pond",1315,887,1.06,"w"),("diaper",1100,962,2.35),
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


def kitchen(c, cover=False):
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
    c.save()
    c.translate(1219,956)
    c.scale(1,.91)
    c.translate(-1219,-960)
    booklet(c,cover)
    c.restore()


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
    from motionqa import mark
    mark(c,"table edge",(858,964))
    mark(c,"booklet corner",(1064,856.8))
    if a=="imagine":
        c.save()
        box(c,822,632,815,463,"221f4a",24)
        c.rectangle(831,641,797,445)
        c.clip()
        c.translate(330,372)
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
        pose=face(u,t,.65,mood,final,look=(.94,.46),
                  reach={"l":(-.18,-.14),"r":(.29,-.17)})
        if a=="crawl":
            from ysh_b import crawl
            crawl(c,x,958,pose,u,distance=x-936)
        else:
            B.actor(c,"LEO",x,958,pose,mode="sit")



RACERS = tuple(I.Ch("RACER", color, hair=hair, hair_col="765448", head=skin)
               for color, hair, skin in zip(
                   ("bc687f","b48d62","9c719e","749b66","d79376","cab06e","736d83","738b78"),
                   ("bun","curly","swept","cap","curly","bun","swept","cap"),
                   ("30252d","38282b","28232d","35282e")*2))


@lru_cache(maxsize=1)
def families():
    rng=random.Random(24)
    rows=((751,14,19),(792,15,26),(855,14,34),(915,13,44),
          (975,12,54),(1061,11,67),(1141,10,82),(1271,10,98))
    return tuple((x,y,h,rng.randrange(8),rng.random()*math.tau,rng.choice((-1,1)))
                 for y,n,h in rows for x in
                 (65+(S.W-120)*(i+.5*(int(y)%2))/n+rng.randrange(-12,13) for i in range(n)))


def crowd(c,t,frozen=False,exclude_tower=False):
    for x,y,h,color,phase,d in families():
        if exclude_tower and 790<x<1630 and y<1250:
            continue
        age=0 if frozen else t
        dx=h*.26*math.sin(age*3+phase)
        for i,(offset,depth,scale) in enumerate(((-.44,0,1),(.04,3,.67),(.48,0,.93))):
            xx,yy=x+dx+offset*h,y+depth
            pose=relaxed(d)
            swing=math.sin(age*12+phase+i*2)
            pose.update(reach={"l":(-.23,-.62+swing*.08),
                               "r":(.24,-.57-swing*.10)})
            pose.update(emo="shock" if not frozen else "neutral",mouth=.65 if not frozen else 0)
            K.shadow(c,xx,yy,.48*h)
            I.draw_char(c,RACERS[(color+i)%8],xx,yy,h*scale,pose)


def stadium(c, platform=False):
    S.maze(c,False,balls=False,counter=False)
    for row in range(7):
        y=334+row*47
        for x in range(15,S.W,25):
            xx=x+9*(row%2)
            color="%02x%02x%02x"%tuple(int(v*255) for v in RACERS[(x//25+row*3)%8].top)
            oval(c,xx,y+23,7,7,color)
            oval(c,xx,y+14,5.4,5.4,"292535")
        for x in (220,553,1850,2183):
            box(c,x,y,22,42,"8586a7",1)
            line(c,((x,y+39),(x+22,y+39)),"b7b5cc",2)
    line(c,((0,654),(S.W,654)),"d2a7cc",10)
    if platform:
        scaffold(c)
    else:
        c.save()
        c.translate(1135,444)
        c.scale(.39,.56)
        scaffold(c)
        c.restore()
        S.screen(c,950,273,500,"BABY LEO","100,000,000",145)


def roller(c,x,y,r,angle,*,grounded=True):
    if grounded:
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
    crown=4*p*(1-p)
    if crown>.12:
        points=[(x-146*scale,y+8*scale)]
        for j in range(15):
            dx=(j-7)*20
            dy=(9+(j*47)%68)*crown
            points.append((x+dx*scale,y-dy*scale))
        points.append((x+146*scale,y+8*scale))
        poly(c,points,"a9dc56")
    for i in range(25):
        xx=x+(i-12)/12*(18+(117+i*3)*p)*scale
        yy=y-(33+8*(i%7))*4*p*(1-p)*scale+i%4*5
        oval(c,xx,yy,(4+i%5)*scale,(3+i%3)*scale,("e3f6ac","8cc949","b4e46b")[i%3])


def carrier(c,x,floor,pose,baby):
    # Move the pouch with the torso during the stride and crouch.
    shift=pose.get("root_y",0)*HEIGHT["DAD"]
    bend=math.sin(pose.get("lean",0))*81
    rig=B.actor(c,"DAD",x,floor,pose)
    x+=bend
    floor+=shift
    for side in (-1,1):
        line(c,((x+side*34,floor-258),(x+side*27,floor-169)),"453449",13)
        line(c,((x+side*34,floor-258),(x+side*27,floor-169)),"b48b9a",6)
    B.actor(c,"LEO",x,floor-146,A.merge(baby,contact_frame="carrier"),mode="sit")
    poly(c,((x-34,floor-188),(x+34,floor-188),(x+27,floor-150),
            (x,floor-141),(x-25,floor-150)),"956e87")
    line(c,((x-32,floor-187),(x+32,floor-187)),"c49aab",3)
    hx,hy=rig["hands"]["r"]
    oval(c,hx,hy,10,9,"29252e")


def gate_rocco(c,x,y,pose):
    rig=I.draw_char(c,CAST["ROCCO"],x,y,HEIGHT["ROCCO"],pose,.2)
    hx,hy,r=rig["head"]
    turn=1.28*math.sin(pose.get("face_yaw",pose["motion_yaw"]))
    ey=-.093+abs(turn)*.042
    angles=(.93*turn-.35,.93*turn+.35)
    lenses=[(.95*math.sin(a),.285*math.cos(a)) for a in angles]
    c.save()
    c.translate(hx,hy)
    c.scale(r,r)
    I.ell(c,0,0,.984,.984)
    c.clip()
    (lx,lr),(rx,rr)=lenses
    for ends in (((-.99,ey-.17),(lx-lr,ey-.13)),
                 ((lx+lr,ey-.15),(rx-rr,ey-.15)),
                 ((rx+rr,ey-.13),(.99,ey-.17))):
        line(c,ends,"58435e",.041)
    for center,width in lenses:
        I.ell(c,center,ey,width,.355)
        c.set_source_rgba(.24,.16,.29,.11)
        c.fill_preserve()
        c.set_source_rgb(*I.C("58435e"))
        c.set_line_width(.043)
        c.stroke()
    c.restore()


def run_maze(c,shot,u,t,rigs):
    a,p=shot.action,u/shot.duration
    if a in {"crane","rollers","families"}:
        crowd(c,t,exclude_tower=True)
        for i,(x,y,r) in enumerate(((402,942,54),(1450,1032,88),(1780,829,51))):
            d=p*(135 if i!=1 else 245)
            roller(c,x+d,y,r,d/r)
        x=658+136*ease(p,.12,.87)
        box(c,x,921,202,40,"bd7fd1",5)
        poly(c,((x,921),(x+32,894),(x+234,894),(x+202,921)),"dd9ae0")
        return
    # These are the foreground lanes. Their edges occlude the distant facade.
    poly(c,((0,1002),(S.W,883),(S.W,1256),(0,1349)),"739c81")
    for i in range(12):
        xx=150+i*202
        line(c,((xx,1136-i*8),(xx+67,1132-i*8)),"a9c6a1",5)
    if a=="gate":
        for i,(who,x,y) in enumerate((("ROCCO",990,981),("TOM",1164,951))):
            retreat=ease(p,.22,.45)-ease(p,.56,.86)*.35
            pose=face(u,t,-.65,"shock",mouth=.65,
                      reach={"l":(-.34,-.53),"r":(.26,-.66)},
                      face_yaw=-.24+.47*ease(p,.41,.81))
            if who=="ROCCO":
                gate_rocco(c,x+80*retreat,y,pose)
            else:
                B.actor(c,who,x+80*retreat,y,pose)
        x=502+260*ease(p,.16,.33)
        box(c,520,967,464,14,"565168",4)
        box(c,x,679,215,290,"746788",7)
        for y in range(702,958,34):
            line(c,((x+12,y),(x+203,y)),"a699b8",6)
        box(c,x+68,700,115,27,"44394f",3)
        label(c,"EXIT",x+126,718,14)
        box(c,970,670,20,308,"4a4560",4)
        k=ease(p,.32,.36)-ease(p,.36,.46)
        for j in range(5):
            y=742+j*41
            line(c,((990,y),(990+k*(15+j*3),y-17*k)),"ffdb9c",2+k*4)
        return
    if a=="splash":
        impact=ease(p,.24,.56)
        c.save()
        oval(c,1250,1120,390,115,"386d63")
        oval(c,1250,1110,366,90,"6aa740")
        oval(c,1250,1115,335,74,"a5ce56")
        roller(c,565+525*ease(p,0,.53),990,108,4.9*p)
        for i,(actor,x) in enumerate(zip(FALLING_FAMILY,(877,1029,1170))):
            xx=x+238*impact
            y=1026+123*impact-math.sin(math.pi*impact)*75+i*7
            c.save()
            c.rectangle(810,770,800,1104+i*7-770)
            c.clip()
            h=(249,230,163)[i]
            pose=face(u,t,0,"shock" if p<.49 else "laugh",mouth=.83,
                      lean=.26*math.sin(math.pi*impact),
                      reach={"l":(-.33,-.50),"r":(.35,-.55)})
            pose.update(root_y=.21*impact,seat_contact=impact,
                        ankles={"l":(-.13,-.038),"r":(.13,-.038)})
            rig=I.draw_char(c,actor,xx,y,h,pose)
            if p>.48:
                hx,hy,r=rig["head"]
                for j in (-1,1):
                    drip=6+7*math.sin(t*6+i+j)
                    line(c,((hx+j*r*.72,hy+r*.50),(hx+j*r*.72,hy+r*.83+drip)),"a3d755",5)
            c.restore()
        if p>.46:
            for j in range(3):
                oval(c,1152+j*156,1108+j*6,57,7,"b9df6b")
                oval(c,1152+j*156,1108+j*6,42,3,"8fbd4c")
        if p>.31:
            splash(c,1263,1120,ease(p,.31,.77),1.48)
        c.restore()
        return
    if a=="guide":
        cues={word.lower().strip(".,!?"): start for start,_,word in shot.line["words"]}
        left=cues.get("left",shot.start/FPS+2.5)
        duck=cues.get("duck",left+.7)
        jump=cues.get("jump",duck+.5)
        crouch=math.sin(math.pi*ease(t,duck-.13,jump))
        leap=math.sin(math.pi*ease(t,jump-.04,jump+.63))
        travel=ease(t,left-.3,jump+.7)
        x=1140-80*ease(t,left-.27,duck)+144*travel
        floor=1057-95*leap
        run=I.run(abs(x-1140)/(.47*HEIGHT["DAD"]),view="profile",facing=1)
        run.update(root_y=.21*crouch,lean=.29*crouch,emo="shock",
                   mouth=.28,reach={"r":(.08,-.48)})
        point=ease(t,left-.24,left)-ease(t,left+.18,duck+.04)
        up=ease(t,jump-.15,jump)-ease(t,jump+.12,jump+.46)
        baby=face(u,t,0,"happy",look=(-point,.48*crouch-.5*up),
                  reach={"l":(-.20-.26*point,-.17),"r":(.20+.15*up,-.15-.37*up)})
        roller_x=1040+242*ease(t,duck-.26,jump+.42)
        line(c,((1210,568),(roller_x,766)),"605571",9)
        roller(c,roller_x,766,55,4*travel,grounded=False)
        poly(c,((1240,963),(1288,958),(1345,1126),(1269,1135)),"a6dc54")
        K.shadow(c,x,1057,112)
        carrier(c,x,floor,run,baby)
        return
    insert=a.startswith("point_")
    cue=a.removeprefix("point_")
    d=-1 if cue=="left" else 1
    x=1137 if insert else (1182-165*p if d<0 else 1090+145*p)
    floor=1057
    run=I.run(abs(x-(1182 if d<0 else 1090))/(.47*HEIGHT["DAD"]),view="profile",facing=d)
    if insert:
        run.update(root_y=0,lean=.045*d,ankles={"l":(-.07,-.038),"r":(.07,-.038)})
    elif a=="duck":
        k=math.sin(math.pi*ease(p,.04,.92))
        run.update(root_y=.25*k,lean=.44*k)
        pivot=(1210,568)
        bx=1030+245*p
        by=739+55*math.sin(math.pi*p)
        line(c,(pivot,(bx,by)),"605571",9)
        roller(c,bx,by,55,4*p,grounded=False)
    elif a=="jump":
        poly(c,((1136,950),(1203,945),(1263,1134),(1172,1145)),"3b6d5c")
        poly(c,((1143,963),(1198,958),(1248,1126),(1178,1135)),"a6dc54")
        x=1057+225*p
        floor-=113*math.sin(math.pi*ease(p,.09,.88))
    elif a=="mia_run":
        x+=90
    run.update(emo="shock",mouth=.28,reach={"r":(.08,-.48)})
    baby=face(u,t,0,"happy",look=(d,.5 if cue=="duck" else -.4))
    if insert:
        baby.update(emo="neutral",reach={"l":(-.46,-.25 if cue=="left" else -.16),
                           "r":(.20 if cue=="left" else .36,
                                -.17 if cue=="left" else -.07 if cue=="duck" else -.52)})
        if cue!="left":
            baby["reach"]["l"]=(-.20,-.15)
    K.shadow(c,x,1057,112)
    carrier(c,x,floor,run,baby)
    if a in {"jump","mia_run"}:
        B.actor(c,"MIA",x+221,1068,A.merge(I.run(.22+abs(x-1090)/(.47*HEIGHT["MIA"]),view="profile",facing=1),
                emo="laugh",mouth=.61,
                reach={"l":(-.24,-.54+.10*math.sin(u*15)),
                       "r":(.24,-.55-.10*math.sin(u*15))}))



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


def vlog_grip(c,x,y):
    c.save()
    c.translate(x,y)
    c.scale(.64,.64)
    B.vlog(c,0,0)
    c.restore()


def page_prop(c,x,y):
    poly(c,((x-29,y-14),(x+31,y-23),(x+39,y+44),(x-22,y+51)),"ffebcc")
    label(c,"PAGE 4",x+5,y+4,9,"675165")
    for j in range(4):
        line(c,((x-17,y+14+j*7),(x+22,y+8+j*7)),"ab8693",1.7)


def scaffold(c):
    for x in (873,1496):
        poly(c,((x-14,T),(x+13,T),(x+46,T+466),(x+11,T+466)),"6f607f")
        line(c,((x-7,T),(x+19,T+463)),"b4a0bf",9)
    for y in range(T+33,T+432,92):
        line(c,((885,y),(1513,y+90)),"8a7898",10)
        line(c,((1513,y),(885,y+90)),"9f87ac",10)
    for x in (1374,1446):
        line(c,((x,T-28),(x+20,1246)),"e0bba2",8)
    for j in range(19):
        y=T+j*24
        line(c,((1374+j, y),(1446+j,y)),"c7a2a5",5)
    box(c,818,T,199,36,"a784ac",5)
    box(c,1164,T,430,37,"a784ac",5)
    box(c,982,T-7,212,20,"c1a0bd",4)
    line(c,((985,T+11),(1192,T+11)),"6e547a",4)
    for x in range(988,1189,18):
        line(c,((x,T-4),(x+5,T-4)),"755c84",2)
    poly(c,((1192,T-12),(1345,T-12),(1409,T-40),(1247,T-40)),"d86883")
    box(c,1192,T-12,153,17,"b64e66",3)
    for x in (1220,1316):
        line(c,((x,T-12),(x+15,T-19)),"8b405d",3)
    box(c,990,T-138,65,138,"6f5c81")
    box(c,978,T-152,88,22,"b7a0bd",4)
    oval(c,1021,T-157,29,13,"ef496d")


def tower_bg(c):
    stadium(c,True)
    for x in (685,1662):
        box(c,x,551,61,187,"42394e",8)
        for y in (588,644,700):
            oval(c,x+30,y,23,23,"6a5e78")
            oval(c,x+30,y,12,12,"514760")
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
        lift_start=max(standing,shot.start/FPS+.20)
        lift=ease(t,lift_start,lift_start+.68) if a=="stand" else 1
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
            moving=a in {"stand","feet","third"}
            lean=.29*math.sin(u*8)*(1-.72*ease(p,.69,1)) if moving else .035
            brace=math.sin(math.pi*ease(p,.28,.61)) if a=="third" else 0
            posture=dict(root_y=.204+(1-lift)*.085+.027*brace,
                         lean=lean-.19*brace,
                         ankles={"l":(-.095-max(0,-step)*.065,-.038-max(0,-step)*.067),
                                 "r":(.09+max(0,step)*.065,-.038-max(0,step)*.067)},
                         reach={"l":(-.34,-.36),"r":(.34,-.36)})
            mood="angry" if a in {"stop","resolve","name"} else "scared"
    if a=="sorry":
        x=1492
        mood="smile"
    if a=="scream":
        posture["reach"]={"l":(-.29,-.30),"r":(.29,-.30)}
    if a=="throw":
        posture["reach"]={"l":(-.23,-.16),"r":(.31,-.16-.25*ease(p,.15,.42))}
    from ycore import speaking
    mouth=speaking(shot,t) if a in {"stop","name"} else .88 if a=="scream" else .16
    pose=face(u,t,-.49 if a not in {"throw","name"} else .52,mood,mouth=mouth,**posture)
    if mode=="sit":
        return B.actor(c,"LEO",x,T-7,pose,mode=mode)
    return standing_baby(c,x,T-7,pose)


def standing_baby(c,x,floor,pose):
    h=HEIGHT["LEO"]
    hip=floor+h*(pose["root_y"]-.36)
    K.shadow(c,x,floor,36)
    for side,key in ((-1,"l"),(1,"r")):
        dx,dy=pose["ankles"][key]
        # Plant a stance sole on the beam throughout the opposite foot's swing.
        sole=floor+h*(dy+.038)
        foot=(x+h*dx,sole-4)
        knee=(x+side*10-4*abs(dx)/.14,min(sole-6,hip+10))
        path=((x+side*7,hip-3),knee,foot)
        line(c,path,"bd861f",14)
        line(c,path,"ffcd36",11)
        box(c,foot[0]-10,sole-7,17,7,"8c7647",3)
        box(c,foot[0]-9,sole-7,15,5,"fff4d8",2)
    oval(c,x,hip-4,18,12,"dd9e24")
    oval(c,x-1,hip-4,15,9,"ffd747")
    c.save()
    c.rectangle(x-108,floor-170,216,hip-floor+167)
    c.clip()
    rig=B.actor(c,"LEO",x,floor,pose)
    c.restore()
    return rig


def final_tower(c,shot,u,t,rigs):
    from ycore import speaking
    a,p=shot.action,u/shot.duration
    if a in {"counter","silence"}:
        if a=="counter":
            K.halo(c,1200,341,250,108,"fcb5dd",.25+.15*math.sin(u*5))
        S.screen(c,950,273,500,"BABY LEO","100,000,000",145)
    if a in {"rise","counter","silence"}:
        c.save()
        c.rectangle(0,800,S.W,S.H-800)
        c.clip()
        crowd(c,t,frozen=a=="silence",exclude_tower=True)
        c.restore()
    if a=="rise":
        return
    if a=="sound":
        box(c,1639,T,419,32,"a784ac",5)
        line(c,((1681,T+31),(1681,T+154),(2000,T+31),(2000,T+154)),"93749c",12)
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
        fade=ease(u,.26,max(.48,shot.duration-1.04))
        B.vlog(c,1471,T-105,False)
        box(c,1479,T-134,58,28,"1b1728",4)
        if fade<1:
            K.halo(c,1491,T-120,18,18,"ff4165",.54*(1-fade))
        color=tuple(int(a+(b-a)*fade) for a,b in zip((255,65,101),(63,52,70)))
        oval(c,1491,T-120,4,4,"%02x%02x%02x"%color)
        label(c,"OFF" if fade>=1 else "REC",1515,T-115,13,"efe1ed")
        return
    if a=="release":
        lift=ease(p,.21,.77)
        hx,hy=1022-34*lift,T-169-46*lift
        line(c,((850,T-236),(hx-31,hy-6)),"25232b",32)
        oval(c,hx-12,hy-4,19,13,"a96f59")
        for i in range(4):
            line(c,((hx-5,hy-10+i*5),(hx+16-i*2,hy-8+i*6),
                    (hx+21-i*2,hy-4+i*6)),"c68d73",5)
        line(c,((hx-15,hy+3),(hx+1,hy+14),(hx+10,hy+10)),"b77c63",6)
        return
    if a=="stand":
        B.actor(c,"MIA",1285,T-13,face(u,t,-.56,"shock"))
        B.actor(c,"TOM",1439,T,face(u,t,-.8,"shock"))
    if a in {"announce","silence","sorry","counter"}:
        B.vlog(c,1471,T-105,recording)
    if a in {"counter","hover","announce","script","silence","sorry"}:
        x,y=S.MARKS["dad_tower"]
        if a=="sorry":
            x=1085
        mood="smile" if a in {"counter","hover","announce"} else "sad"
        pose=face(u,t,1,mood,mouth=speaking(shot,t) if a in {"announce","sorry"} else .1)
        if a=="sorry":
            pose=A.merge(pose,**{k:v for k,v in A.kneel(1,"sad",
                        hands={"l":(-.18,-.29),"r":(.29,-.40)}).items() if k!="elbow"})
            pose.update(root_y=.224,lean=.01,
                        reach={"l":(-.20,-.28),"r":(.33,-.39)})
        else:
            bx,by=S.MARKS["button"]
            pose=B.reach(pose,"DAD",x,y,l=(x-45,y-(244 if a=="announce" else 160)),
                         r=(bx-9,by-14))
            if a=="script":
                pose.update(look=(.56,.69),face_yaw=-.31 if a=="script" and p<.55 else .54)
        if a in {"counter","hover"}:
            rig=B.chest_carrier(c,x,y,pose,face(u,t,.58,"scared"))
        elif a=="sorry":
            rig=supported_dad(c,x,y,pose,kneeling=True)
        else:
            rig=B.actor(c,"DAD",x,y,pose)
        rigs["DAD"]=rig
        if a=="announce":
            prop(c,rig,"l",mic)
        elif a in {"script","silence"}:
            prop(c,rig,"l",page_prop)
        if a in {"hover","announce"}:
            hx,hy=rig["hands"]["r"]
            line(c,((hx-4,hy-4),(hx+13,hy+7)),"c8957d",8)
    if a in {"counter","square","announce","mia_react","silence","sorry"}:
        x,y=S.MARKS["mia_trap"]
        if a=="square":
            x-=36*(1-ease(p,.10,.67))
        mood="smile" if a in {"counter","square","announce"} else "sad"
        pose=face(u,t,-.64,mood,"smile" if a=="sorry" else mood,look=(-.71,.34),
                  reach={"l":(-.19,-.48),"r":(.12,-.44)})
        if a=="square" and p<.66:
            pose=A.merge(pose,ankles=I.walk((36*ease(p,.10,.67))/(.43*HEIGHT["MIA"]), facing=1)["ankles"])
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
                         reach={"l":(-.25,-.57),"r":(-.16,-.53)}))
            sx,sy=leo["hands"]["r"]
            left,right=crew["hands"]["l"],crew["hands"]["r"]
            ex,ey=(left[0]+right[0])/2,(left[1]+right[1])/2
            k=ease(p,.31,.68)
            bottle(c,sx+(ex-sx)*k,sy+(ey-sy)*k-87*4*k*(1-k))
        if a in {"stand","feet","third","stop","resolve","name"}:
            line(c,((1000,T-7),(1000,T-61)),"584565",6)
            line(c,((989,T-7),(1011,T-7)),"584565",5)
            mic(c,1000,T-64)
        if a in {"feet","third","silence"}:
            chat(c,1149,700,p,a!="feet" or p>.51)


def supported_dad(c,x,y,pose,*,kneeling=False):
    """Draw the weight-bearing leg silhouette below the rigged upper body."""
    h=HEIGHT["DAD"]
    hip=y-h*(.36-pose["root_y"])
    if kneeling:
        legs=(((x-12,hip),(x-21,y-15),(x-78,y-13)),
              ((x+12,hip),(x+68,y-75),(x+77,y-12)))
    else:
        legs=(((x-19,hip),(x-70,y-36),(x+24,y-12)),
              ((x+19,hip),(x+70,y-35),(x-24,y-12)))
    for j,(start,knee,ankle) in enumerate(legs):
        line(c,(start,knee,ankle),"222235",30)
        line(c,(start,knee,ankle),("343349","414059")[j],24)
        dx=10 if kneeling else (-8 if j else 9)
        box(c,ankle[0]+dx-19,y-15,37,15,"ddd9df",6)
        box(c,ankle[0]+dx-19,y-17,36,12,"fff7ed",6)
    c.save()
    c.rectangle(x-250,y-500,500,500+hip-y+14)
    c.clip()
    rig=B.actor(c,"DAD",x,y,pose)
    c.restore()
    return rig


def open_comic(c,left,right):
    x=(left[0]+right[0])/2
    y=(left[1]+right[1])/2-13
    width=max(26,abs(right[0]-left[0])/2)
    poly(c,((x-width,y-34),(x-4,y-23),(x+width,y-36),(x+width,y+19),
            (x,y+28),(x-width,y+18)),"815679")
    poly(c,((x-width+3,y-31),(x-2,y-20),(x-2,y+24),(x-width+3,y+15)),"ffe6c4")
    poly(c,((x+2,y-20),(x+width-3,y-33),(x+width-3,y+16),(x+2,y+24)),"ffefd7")
    label(c,"SUPER",x-width*.52,y-8,9,"a45677")
    label(c,"LEO",x-width*.55,y+4,10,"a45677")
    for j in range(3):
        line(c,((x+8,y+j*8),(x+width-8,y-8+j*8)),"b18c9a",1.5)
    for hx,hy in (left,right):
        oval(c,hx,hy,9,8,"29252d")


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
    poly(c,((820,955),(1433,955),(1452,992),(795,992)),"c491a9")
    for x in (1027,1248):
        line(c,((x,957),(x+12,990)),"a5738f",3)
    box(c,795,987,657,62,"a67892",16)
    box(c,815,1045,23,55,"705165",5)
    box(c,1410,1045,23,55,"705165",5)
    K.table(c,1473,976,300,F,"a47f81")
    box(c,1492,778,262,182,"634661",10)
    box(c,1502,788,242,162,"302239",6)
    poly(c,((1493,956),(1753,956),(1783,975),(1463,975)),"8a748e")
    box(c,1463,975,320,8,"53445e",3)
    line(c,((1564,970),(1681,970)),"c7b1bd",2)


def video_page(c,p,views):
    box(c,1504,790,238,158,"f2d3ce",5)
    box(c,1511,796,223,91,"cca7d9",4)
    S.comic(c,1561,840,.50)
    label(c,"Dad reads",1654,833,16,"54374e")
    label(c,"SUPER LEO",1654,856,15,"54374e")
    n=982246315+int(ease(p,.09,.83)*37910411) if views else 982246315
    label(c,f"{n:,} views",1623,908,17,"4e3751")
    label(c,"ISLAND   1,000,000,000",1623,933,13,"76536e")


def couch_sitter(c,who,x,seat,floor,pose):
    h=HEIGHT[who]
    pose=K.seated_pose((x,seat),floor,h,pose)
    hip=seat-.027*h
    for j,side in enumerate((-1,1)):
        sx=x+side*.071*h
        knee=(sx+21,seat+20)
        foot=(sx+12,floor-7)
        path=((sx-22,hip-3),knee,foot)
        line(c,path,"2a2539",h*.075)
        line(c,path,("353346","45425a")[j],h*.060)
        box(c,foot[0]-11,floor-12,31,12,"e6dce1",5)
        box(c,foot[0]-10,floor-12,29,8,"fff7ed",4)
    c.save()
    c.rectangle(x-190,seat-390,380,391)
    c.clip()
    rig=B.actor(c,who,x,floor,pose)
    c.restore()
    return rig


def living_room(c,shot,u,t,rigs):
    a,p=shot.action,u/shot.duration
    video_page(c,p,a=="views")
    if a in {"views","thumbnail"}:
        return
    dad=couch_sitter(c,"DAD",1029,973,1100,face(u,t,0,"smile",
                     mouth=.29+.23*math.sin(u*12)**2,look=(.4,.63),
                     reach={"l":(-.24,-.35),"r":(.22,-.34)}))
    couch_sitter(c,"MIA",1202,966,1100,face(u,t,-.59,"smile","laugh",look=(-.8,.35),
                 lean=-.16,reach={"l":(-.16,-.58),"r":(.17,-.58)}))
    B.actor(c,"LEO",1085,954,face(u,t,-.26,"smile","laugh"),mode="sit")
    open_comic(c,dad["hands"]["l"],dad["hands"]["r"])


def park(c,sunset=False):
    sky=("b39dcc","ffcc98") if sunset else ("92cee2","f9edc9")
    K.gradient(c,0,0,S.W,S.H,*sky)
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
    c.save()
    I.ell(c,1595,802,702,161)
    c.clip()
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
    c.restore()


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
        pose=face(u,t,0,"smile","laugh",root_y=.255,
                  reach={"l":(-.20,-.30),"r":(.32,-.32 if a=="diaper" else -.31)})
        dad=supported_dad(c,958,1103,pose)
        if a=="card":
            prop(c,dad,"r",card)
            return
        if a in {"diaper","laugh"}:
            hx,hy=dad["hands"]["r"]
            poly(c,((hx-20,hy-31),(hx+22,hy-24),(hx+12,hy-6),(hx+25,hy+12),
                    (hx-18,hy+18),(hx-8,hy-4)),"fff4db")
            line(c,((hx-13,hy-25),(hx+17,hy-20)),"a4c5d4",4)
            if a=="diaper":
                for j in range(12):
                    k=ease(p,.13,.69)
                    K.halo(c,1104+j*7*k,1021-(j%5)*13*k,15+k*(j%5)*9,
                           12+k*(j%5)*8,"fff5e4",.40*(1-k*.35))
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
        if a=="smile":
            hx,hy,rr=mom["head"]
            tail=c.user_to_device(hx-rr,hy)
            c.save()
            c.identity_matrix()
            I.bubble(c,"Come over.",2,850,190,tail,u*30,40,520)
            c.restore()
        if a in {"ring","answer","smile"}:
            hx,hy=mom["hands"]["r"]
            phone(c,hx-7,hy-8,a=="ring" and p<.38)
    if a=="diaper":
        box(c,1029,1017,206,86,"eed9d1",12)
        box(c,1044,1023,74,71,"fff0df",11)
        O.recline(c,"LEO",(1200,1061),133,face(u,t,0,"laugh",mouth=.52,
                  reach={"l":(-.25,-.50),"r":(.25,-.54)}))
    elif a not in {"ring","answer","smile"}:
        B.actor(c,"LEO",1277,1101,
                face(u,t,-.6,"smile","laugh",mouth=.55+.16*math.sin(u*9)),
                mode="sit")


STAGES={
    "night_script":kitchen,
    "night_script_cover":lambda c:kitchen(c,cover=True),
    "run_maze":stadium,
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
