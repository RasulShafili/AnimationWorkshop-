"""Finale and epilogue for Baby Leo."""
from dataclasses import replace
from functools import lru_cache
import math

import cairo
import storyboard as B
import ysets as S
import ysh_a as O
from ycast import A, CAST, HEIGHT, I, K, mark_stance, relaxed, traveled_run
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
    cut("c11_n2","run_maze",("guide",1150,859,1.47,"w"),
        ("gate",910,834,1.77),("splash",1220,1010,1.43,"w"),("mia_run",1270,906,1.62,"w"),
        cues=[("a wall",.34),("a giant ball",.51),("mia runs",.73)])
    cut("c11_n3","final_tower",("rise",1210,1100,1.62,"w"),("counter",1250,545,1.18,"w"),
        ("square",1285,645,3.22,"w"),("hover",1021,622,5.8,"w"))
    cut("c12_dad6","final_tower",("announce",1073,664,1.68,"d"))
    cut("c12_n1","final_tower",("throw",1250,632,1.85,"w"),("scream",1137,735,6.3),
        ("sound",1790,607,2.4),("stand",1127,706,4.05,"w"),("feet",1110,765,10.2,"w"),
        ("second",1140,900,1.40,"w"),("third",1074,798,2.62,"w"),
        cues=[("you scream",.18,-1.45),("they turn",.24,-.42),("and then",.33),("one step",.56,-.65),
              ("two",.66,-.12),("three steps",.78,-.13)])
    cut("c12_leo1","final_tower",("stop",1044,713,6.0,"d"))
    cut("c12_n2","final_tower",("silence",1200,530,1.15,"w"),("resolve",1044,713,5.7))
    cut("c12_leo2","final_tower",("name",1044,713,6.0,"d"))
    cut("c12_n3","final_tower",("script",930,584,2.45),("mia_react",1315,659,2.47),
        ("release",970,567,2.43,"w"),("off",1480,659,7.5,"w"),
        cues=[("then at mia",.24),("he takes",.48),("and he turns",.72)])
    cut("c12_dad7","final_tower",("sorry",1180,636,2.13,"d"))
    cut("c13_n1","living_room",("sofa",1185,820,1.7),("reading",1102,815,2.45),
        ("thumbnail",1620,870,3.5,"w"),("views",1620,880,4.2,"w"))
    cut("c13_n2","pond",("pond",1315,887,1.06,"w"),("diaper",1100,962,2.35),
        ("laugh",1070,928,2.03),("card",1040,969,4.8,"w"))
    cut("c13_n3","pond",("ring",1360,934,2.53),("answer",1380,905,3.05),
        ("smile",1376,925,2.63),("memory",1515,822,3.45,"w"))
    cut("c13_mia3","pond",("ask",1215,929,2.45,"d"))
    cut("c13_n4","sunset",("family",1240,843,1.13,"w"),("farewell",1350,832,1.02,"w"))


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
    K.window(c,1086,565,329,197,"night",trim="746784")
    K.seat(c,791,918,F,107,"9f7e97")
    box(c,716,897,147,22,"b3a1b4",8)
    line(c,((751,967),(825,967)),"a591a6",6)
    for i,(color,height) in enumerate((("c7a394",32),("b9c7ae",48),("9ca6ba",26))):
        x=666+i*36
        box(c,x,820-height,25,height,color,4)
        box(c,x+2,817-height,21,6,"ded0be",2)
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
    poly(c,((1067,849),(1345,849),(1382,952),(1052,952)),"63586e")
    poly(c,((1070,848),(1344,848),(1378,949),(1054,949)),"cab6a5")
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
    c.save()
    c.translate(1219,956)
    c.scale(1,.91)
    c.translate(-1219,-960)
    mark(c,"script sheet",(1071,846))
    mark(c,"script ink",(1219,898))
    c.restore()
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
    crest=4*p*(1-p)
    for i in range(3):
        width=(20+100*p+i*15)*scale
        oval(c,x,y+i*4,width,(2+i*2)*scale,("d6f392","82b940","c9ed77")[i])
    for i in range(9):
        d=(i-4)/4
        dx=(24+96*p)*d*scale
        dy=(18+i*31%52)*crest*scale
        if dy>4:
            tip=(x+dx,y-dy)
            start=(x+dx*.26,y+3)
            line(c,(start,(x+dx*.66,y-dy*.53),tip),"a9dc56",scale*(4+i%3))
            oval(c,*tip,4*scale,3*scale,"d6f392")
    for i in range(17):
        phase=p+i*.011
        if phase<1:
            xx=x+(i-8)/8*(16+123*phase)*scale
            yy=y-(22+8*(i%5))*4*phase*(1-phase)*scale
            oval(c,xx,yy,(2+i%4)*scale,(2+i%3)*scale,("e3f6ac","8cc949","b4e46b")[i%3])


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
    return rig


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


def corridor(c):
    S.hook_arena(c)
    poly(c,((112,1350),(2250,1350),(1501,746),(874,746)),"597f7b")
    poly(c,((248,1350),(2129,1350),(1474,754),(902,754)),"719e92")
    for y in range(813,1350,78):
        w=(y-700)*.83
        line(c,((1192-w,y),(1192+w,y)),"648d85",3)
    for d in (-1,1):
        x=1192
        inner=x+d*317
        close=x+d*860
        outside=x+d*1270
        colors=("84769e","a091bd","b9a7cb") if d<0 else ("b47b8f","cb91a1","e1aab0")
        poly(c,((inner,767),(close,1235),(outside,1316),(inner+d*147,765)),colors[0])
        poly(c,((inner,573),(close,615),(close,1235),(inner,767)),colors[1])
        poly(c,((inner,573),(close,615),(outside,525),(inner+d*154,536)),colors[2])
        for j in range(1,8):
            q=(j/7)**1.65
            seam=inner+(close-inner)*q
            yt=573+42*q
            yb=767+468*q
            line(c,((seam,yt),(seam,yb)),colors[0],4+4*q)
            line(c,((seam+d*6,yt),(seam+d*6,yb)),colors[2],3)
            line(c,((seam,yt+(.63*(yb-yt))),(inner+(close-inner)*(q-.08),yt+(.58*(yb-yt)))),colors[0],2)
    for i in range(5):
        y=828+i*89
        x=1190
        poly(c,((x-68,y+15),(x,y-7),(x+68,y+15),(x+36,y+15),(x,y+4),(x-36,y+15)),"adbd9b")


def corridor_runners(c,u):
    for i,(base,ground,h,d) in enumerate(((843,913,86,-1),(930,937,79,-1),
                                         (1499,935,91,1),(1603,1008,105,1))):
        distance=u*(38+i*5)
        x=base+d*distance
        pose=A.merge(traveled_run(distance,h,d,view="three_quarter"),emo="shock",
                     reach={"l":(-.21,-.43+.05*math.sin(u*10+i)),
                            "r":(.22,-.48-.05*math.sin(u*10+i))})
        rig=I.draw_char(c,RACERS[i%len(RACERS)],x,ground,h,pose)
        mark_stance(("maze corridor",i),rig,pose)
    r=72
    roller(c,960+u*84,886-r,r,u*84/r)


def run_maze(c,shot,u,t,rigs):
    a,p=shot.action,u/shot.duration
    if a in {"crane","rollers","families"}:
        O.maze(c,replace(shot,action="lanes"),u,u,rigs)
        return
    if a in {"guide","mia_run"}:
        corridor(c)
        corridor_runners(c,u)
    else:
        poly(c,((0,980),(S.W,980),(S.W,1256),(0,1349)),"689287")
        for x,width,palette in ((-100,497,0),(479,367,1),(1540,294,3),(1916,447,2)):
            S.foam_wall(c,x,995,width,136,S.FOAM[palette])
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
        x=502+204*ease(p,.16,.33)
        box(c,520,967,464,14,"565168",4)
        S.foam_wall(c,x,969,215,290,S.FOAM[1])
        box(c,x+68,700,115,27,"44394f",3)
        label(c,"EXIT",x+126,718,14)
        box(c,925,670,16,308,"4a4560",4)
        k=ease(p,.32,.36)-ease(p,.36,.46)
        for j in range(5):
            y=742+j*41
            line(c,((941,y),(941+k*(15+j*3),y-17*k)),"ffdb9c",2+k*4)
        return
    if a=="splash":
        # Raised padded coping and a dark inner wall show the drop to the slime.
        oval(c,1300,1116,448,138,"486666")
        oval(c,1300,1100,432,130,"bd91ab")
        oval(c,1300,1102,405,108,"57475e")
        oval(c,1300,1122,386,85,"709f47")
        oval(c,1300,1129,362,67,"a8cf59")
        for j in range(12):
            xx=1000+j*53
            line(c,((xx,1144+j%3*9),(xx+19,1140+j%3*9)),"c4e17e",3)
        roll=ease(p,0,.43)
        roller(c,534+457*roll,932,115,457*roll/115)
        impact=ease(p,.23,.63)
        for i,actor in enumerate(FALLING_FAMILY):
            xx=895+i*137+(230-i*19)*impact
            surface=1122+i*4
            y=1045+(surface-1045+47)*impact-101*math.sin(math.pi*impact)
            h=(249,226,167)[i]
            crouch=ease(p,.47,.67)
            pose=face(u,t,0,"shock" if p<.54 else "laugh",mouth=.88,
                      lean=(.34+i*.03)*math.sin(math.pi*impact),
                      root_y=.22*crouch,seat_contact=crouch,
                      reach={"l":(-.31,-.50),"r":(.35,-.55)},
                      ankles={"l":(-.13,-.038),"r":(.13,-.038)})
            c.save()
            c.rectangle(720,700,1000,surface-700)
            c.clip()
            rig=I.draw_char(c,actor,xx,y,h,pose)
            if p>.53:
                hx,hy,r=rig["head"]
                for d in (-1,1):
                    yy=hy+r*.85+4*math.sin(u*5+i+d)
                    line(c,((hx+d*r*.73,hy+r*.39),(hx+d*r*.75,yy)),"b3dc62",6)
                    oval(c,hx+d*r*.75,yy,3,5,"b3dc62")
            c.restore()
            if p>.47:
                oval(c,xx,surface,53,7,"c8e682")
                oval(c,xx,surface-2,40,4,"92be51")
        if p>.33:
            splash(c,1272,1119,ease(p,.33,.76),2.25)
        return
    if a=="guide":
        cues={word.lower().strip(".,!?"): start for start,_,word in shot.line["words"]}
        left=cues.get("left",shot.start/FPS+2.5)
        duck=cues.get("duck",left+.7)
        jump=cues.get("jump",duck+.5)
        crouch=math.sin(math.pi*ease(t,duck-.13,jump))
        leap=math.sin(math.pi*ease(t,jump-.04,jump+.63))
        travel=ease(t,left-.3,jump+.7)
        x=958+104*p+110*travel
        floor=1057-95*leap
        run=traveled_run(x-958,HEIGHT["DAD"],1)
        run.update(root_y=.21*crouch,lean=.29*crouch,emo="shock",
                   mouth=.28,reach={"r":(.08,-.48)})
        point=ease(t,left-.24,left)-ease(t,left+.18,duck+.04)
        up=ease(t,jump-.15,jump)-ease(t,jump+.12,jump+.46)
        baby=face(u,t,0,"happy",look=(-point,.48*crouch-.5*up),
                  reach={"l":(-.20-.26*point,-.17),"r":(.20+.15*up,-.15-.37*up)})
        swing=ease(t,duck-.28,jump+.21)
        if swing>0:
            roller_x=842+523*swing
            line(c,((1210,568),(roller_x,758)),"605571",9)
            roller(c,roller_x,758,51,4*swing,grounded=False)
        poly(c,((1240,963),(1288,958),(1345,1126),(1269,1135)),"496e64")
        poly(c,((1245,976),(1287,971),(1335,1117),(1274,1126)),"a6c65c")
        K.shadow(c,x,1057,112)
        rig=carrier(c,x,floor,run,baby)
        if not leap:
            mark_stance("Dad guide",rig,run)
        return
    insert=a.startswith("point_")
    cue=a.removeprefix("point_")
    d=-1 if cue=="left" else 1
    x=1137 if insert else (1182-165*p if d<0 else 1090+145*p)
    floor=1057
    run=traveled_run(abs(x-(1182 if d<0 else 1090)),HEIGHT["DAD"],d)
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
    rig=carrier(c,x,floor,run,baby)
    if a=="mia_run":
        mark_stance("Dad with Mia",rig,run)
        mia_pose=A.merge(traveled_run(x-1180,HEIGHT["MIA"],1),emo="laugh",mouth=.61,
                         reach={"l":(-.24,-.54+.10*math.sin(u*15)),
                                "r":(.24,-.55-.10*math.sin(u*15))})
        mia=B.actor(c,"MIA",x+201,1068,mia_pose)
        mark_stance("Mia maze",mia,mia_pose)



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
    S.hook_arena(c)
    S.hook_floor(c)
    scaffold(c)
    for x1,x2 in ((822,979),(1195,1578)):
        for x in range(x1,x2+1,125):
            line(c,((x,T),(x,T-78)),"c7b7ce",7)
        for y in (T-77,T-40):
            line(c,((x1,y),(x2,y)),"c7b7ce",7)
    S.screen(c,950,273,500,"BABY LEO","100,000,000",145)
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
    from motionqa import contact
    from ycore import speaking

    a=shot.action
    floor=T-7
    walk=a in {"stand","feet","second","third","stop","resolve","name","silence"}
    if not walk:
        x=1492 if a=="sorry" else 1116
        reach={"l":(-.24,-.22),"r":(.24,-.22)}
        if a=="throw":
            reach["r"]=(.31,-.16-.25*ease(u/shot.duration,.15,.42))
        return B.actor(c,"LEO",x,floor,face(u,t,-.49,"smile" if a=="sorry" else "scared",
                       mouth=.88 if a=="scream" else .16,reach=reach),mode="sit")

    words={word.lower().strip(".,!?"): start for start,_,word in shot.line["words"]}
    lift=ease(t,words.get("stand",t),words.get("stand",t)+.86) if a=="stand" else 1.
    if not lift:
        plant=ease(t,words["stand"]-.27,words["stand"])
        hand_y=-.12+.08*plant
        pose=face(u,t,-.44,"scared",lean=-.16*plant,
                  reach={"l":(-.22,hand_y),"r":(.22,hand_y)})
        return B.actor(c,"LEO",1116,floor,pose,mode="sit")

    def step(name,duration,advance):
        start=words.get(name,shot.start/FPS)-advance
        return ease(t,start,start+duration)

    if a in {"stand","feet","second","third"}:
        first=step("one",.48,.12)
        second=step("two",.52,.05)
        third=step("three",.71,.05)
    else:
        first=second=third=1.
    stride=16*first+27*second+31*third
    x=1116-stride
    h=HEIGHT["LEO"]
    ankles={
        "l":((-8-22*first-52*third+stride)/h,
             -.038-(9*math.sin(math.pi*first)+10*math.sin(math.pi*third))/h),
        "r":((8-65*second+stride)/h,-.038-9*math.sin(math.pi*second)/h),
    }
    lift_wobble=.17*math.sin((t-words.get("stand",t))*9)*lift*(1-.59*first)
    lean=lift_wobble-.16*(1-lift) if a in {"stand","feet","second","third"} else -.03
    arm=ease(lift,.26,.91)
    reach={"l":(-.22-.15*arm,-.04-.42*arm),
           "r":(.22+.15*arm,-.04-.42*arm)}
    if a in {"stop","resolve","name","silence"}:
        reach={"l":(-.27,-.40),"r":(.27,-.36)}
    mood="angry" if a=="stop" else "sad" if a in {"resolve","name"} else "scared"
    pose=face(u,t,-.71 if a in {"feet","second","third"} else -.43,mood,
              mouth=speaking(shot,t) if a in {"stop","name"} else .10,
              root_y=.102+.213*(1-lift),lean=lean,ankles=ankles,
              seat_contact=1-ease(lift,.08,.54),reach=reach)
    K.shadow(c,x,floor,49)
    rig=B.actor(c,"LEO",x,floor,pose)
    for side,point in rig["ankles"].items():
        contact(("Leo beam sole",side),point,ankles[side][1]>=-.03801)
    return rig


def final_tower(c,shot,u,t,rigs):
    from ycore import speaking
    a,p=shot.action,u/shot.duration
    if a in {"counter","silence"}:
        if a=="counter":
            K.halo(c,1200,341,250,108,"fcb5dd",.25+.15*math.sin(u*5))
        chat(c,1474,279,p,a=="silence")
    if a=="rise":
        return
    if a=="sound":
        box(c,1639,T,419,32,"a784ac",5)
        line(c,((1681,T+31),(1681,T+154),(2000,T+31),(2000,T+154)),"93749c",12)
        x,y=1817,T-106
        fader=y+13-29*ease(p,.08,.77)
        pose=B.reach(face(u,t,-.65,"smile"),"TOM",1796,T,
                     l=(1707,T-135),r=(x+20,fader-7))
        rig=B.actor(c,"TOM",1796,T,pose)
        box(c,x-129,y-28,253,68,"544c68",8)
        box(c,x-115,y+37,15,82,"484155",3)
        box(c,x+99,y+37,15,82,"484155",3)
        for j in range(6):
            dx=x-100+j*40
            line(c,((dx,y-16),(dx,y+25)),"28243a",4)
            pos=fader if j==3 else y+5+(j%3)*7
            box(c,dx-9,pos,18,7,"f6cbab",2)
        I.glossy_ball(c,*rig["hands"]["r"],9)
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
        if fade<.96 or u>=shot.duration-.63:
            label(c,"OFF" if u>=shot.duration-.63 else "REC",1515,T-115,13,"efe1ed")
        return
    if a=="release":
        lift=ease(p,.19,.87)
        x,y=906,T
        hx,hy=1019-32*lift,T-172-35*lift
        pose=B.reach(face(u,t,.76,"sad",look=(.77,.45)),"DAD",x,y,
                     l=(x-39,y-174),r=(hx,hy))
        rig=B.actor(c,"DAD",x,y,pose)
        prop(c,rig,"l",page_prop)
        px,py=rig["hands"]["r"]
        oval(c,px+5,py+2,12,7,"c8957d")
        line(c,((px+6,py),(px+17,py+2),(px+20,py+5)),"c8957d",5)
        return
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
                pose.update(look=(.56,.69),face_yaw=-.31+.85*ease(p,.45,.66))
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
    if a in {"throw","scream","stand","feet","second","third","stop","resolve","name","silence","announce","sorry"}:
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
        if a in {"stand","feet","second","third","stop","resolve","name","silence"}:
            line(c,((995,T-7),(995,T-65)),"584565",6)
            line(c,((984,T-7),(1006,T-7)),"584565",5)
            mic(c,995,T-68)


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
    K.plant(c,678,F,.94)
    for i,(x,color) in enumerate(((994,"be869d"),(1090,"b198b6"))):
        box(c,x,577-i*32,76,98,"8c667b",5)
        box(c,x+6,583-i*32,64,86,color,3)
        oval(c,x+37,610-i*32,11,11,"f4ca9b")
        poly(c,((x+9,657-i*32),(x+33,620-i*32),(x+66,657-i*32)),"8b738f")
    oval(c,1093,1119,428,49,"a67d91")
    oval(c,1093,1118,395,37,"dcacb8")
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


PARK_TREES = ((395,757),(648,822),(2120,649),(2350,822))


def park(c,sunset=False):
    sky=("b39dcc","ffcc98") if sunset else ("92cee2","f9edc9")
    K.gradient(c,0,0,S.W,S.H,*sky)
    oval(c,1790,402,135,135,"fadd9c")
    for x in range(95,2400,123):
        oval(c,x,572,114,95+(x%5)*8,"c89a92" if sunset else "a5c694")
    box(c,0,624,S.W,726,"c8b38d" if sunset else "bdd29a",0)
    oval(c,1595,811,737,189,"ad9e96" if sunset else "8cb3a1")
    oval(c,1595,802,702,161,"bcacd3" if sunset else "8fc9d1")
    for x,y in PARK_TREES:
        line(c,((x-10,y),(x,y-326),(x+27,y-412)),"997587" if sunset else "8b777a",26)
        for j in range(6):
            oval(c,x-94+j*38,y-335-(j%3)*36,64,71,
                 ("d5a39a","d8aa9a","ecbe9f")[j%3] if sunset else ("8eb180","aace9a","b8d398")[j%3])
    for y in (953,970,985):
        box(c,1750,y,167,13,"a68276",4)
        line(c,((1757,y+3),(1908,y+3)),"c09983",2)
    for x in (1765,1901):
        line(c,((x,947),(x,1009)),"65596c",6)
        line(c,((x-9,1009),(x+14,1009)),"65596c",5)
    for i in range(135):
        x=(i*163)%2398
        y=918+(i*37)%404
        if 805<x<1460 and 980<y<1170:
            continue
        oval(c,x,y,3+i%4,2,"dbc19c" if sunset else ("eacb98","f5edb2","a0ba85")[i%3])
    poly(c,((821,1020),(1384,1009),(1502,1136),(748,1167)),
         "ce8799" if sunset else "c17eaa")
    for i,(x,y) in enumerate(((781,912),(1792,943),(1952,975),(686,1029))):
        for j in range(4):
            dx=j*13
            line(c,((x+dx,y),(x+dx+4,y-17)), "8d9e76",2)
            oval(c,x+dx+4,y-18,4,4,("e7c799","efbbaf","f3dcaa")[i%3])
    for j in range(7):
        x=827+j*89
        line(c,((x,1022),(x-58+j*22,1154-j*3)),"eab5bd",4)
    for j in range(4):
        line(c,((815-19*j,1047+31*j),(1414+27*j,1031+33*j)),"eab5bd",4)


def park_life(c,u,sunset,wide):
    leaf_colors=("b2c88d","c6d6a2","96b57b") if not sunset else ("e6b19d","efc7a9","d79f97")
    for x,ground in PARK_TREES:
        for j in range(24):
            xx=x-138+(j*47)%282
            yy=ground-310-(j*31)%132
            wind=6*math.sin(u*2+xx*.018)
            oval(c,xx+wind,yy+.36*wind,7+j%3,3,leaf_colors[j%3])
    for i in range(4):
        x=1442+i*74+u*25
        y=548-(i%3)*27+7*math.sin(u*2+i)
        wings=5+5*math.sin(u*12+i)
        line(c,((x-12,y-wings),(x-6,y-2),(x,y),
                (x+6,y-3),(x+12,y-wings)),"74677c",2)
    if not wide:
        return
    x=1460+u*31
    for i,(dx,h) in enumerate(((0,49),(46,56))):
        walk_time=(14/30)*u*31/(h*.45*math.sin(.65))
        pose=A.merge(I.walk(walk_time,facing=1),emo="smile",
                     reach={"l":(-.20,-.45),"r":(.24,-.40)})
        rig=I.draw_char(c,RACERS[i],x+dx,630,h,pose)
        mark_stance(("park walker",i),rig,pose)
    dx=x+89
    line(c,(rig["hands"]["r"],(dx-11,624)),"8b777a",1.7)
    oval(c,dx,623,13,5,"9d775e")
    oval(c,dx+11,619,6,6,"9d775e")
    oval(c,dx+12,615,3,4,"735843")
    line(c,((dx-12,624),(dx-19,618+math.sin(u*9)*3)),"9d775e",3)
    for j in range(4):
        off=math.sin(u*11+j*math.pi)*3
        line(c,((dx-9+j*6,625),(dx-9+j*6+off,630)),"9d775e",2)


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
    park_life(c,u,shot.stage=="sunset",a in {"pond","family","farewell"})
    ducks(c,t)
    if a=="pond":
        K.halo(c,1470,827,280,115,"fdf1c8",.26)
    if a not in {"ring","answer","smile"}:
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
                k=ease(p,.13,.48)
                fade=1-ease(p,.51,.96)
                c.push_group()
                for j in range(10):
                    dx=(j-4)*17*k
                    dy=(j%4)*21*k
                    oval(c,1123+dx,1021-dy-29*k,12+(j%4)*7*k,
                         10+(j%3)*9*k,("fff5e4","f6dfd5","ffedd7")[j%3])
                c.pop_group_to_source()
                c.paint_with_alpha(.82*k*fade)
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
        mia=B.seated(c,"MIA",1158,1076,1098,
                    face(u,t,.52,"smile","laugh",
                         mouth=speaking(shot,t) if a=="ask" else .24,
                         reach={"l":(-.25,-.15),"r":(.30,-.23)}))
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
    "run_maze":S.hook_arena,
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
