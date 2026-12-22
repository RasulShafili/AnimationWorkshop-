"""Exterior reverse view across City Final plaza. arena_gate:night[+withcrack or +withhole]."""
from lp_kit import *

CAM = Cam(625, 2.6, 1050)
register("lp_gate", CAM, dict(center=(-1, 6), doors=(0, 19), right=(3, 6), front=(0, 4.2)),
         [[(-17, 20), (17, 20), (3, 4), (-3, 4)]], [("bench", 2.6, 5, 7.1, 7.65)],
         seats=dict(bench=(3.8, 7, -1)), z_main=6,
         framings=dict(entry=(1200, 555, 1150), roof=(1200, 320, 1050), plaza=(1350, 830, 1780)))
reg_layers("lp_gate", crack="cracked panel", hole="broken panel")


S.NATIVE.add("lp_gate")
@stage("lp_gate", tod="night")
def gate(L, o):
    t = o["tod"]
    night = t == "night"
    with CAM.on():
        R.sky_layer(L, t, 625, seed=21, sun=lambda t: (2040, 124, 62),
                    clouds=((500, 140, 600, 125), (1700, 340, 540, 130)))
        f, c = L.ctx["far"], L.ctx["mid"]
        skyline(f, 680, hh=(200, 430), lit=.65 if night else 0)
        def arch(u, v):
            return (1200 + 1190*u, 420 - (315 - 255*v)*(1-u*u))
        pts = [arch(i/60, 0) for i in range(-60, 61)]
        clipped(f, pts)
        grad(f, 0, 100, W, 330, "283668" if night else "4597bc", "ffb575" if t=="dusk" else "bdedef")
        for x in range(40, W, 480):
            poly(f, [(x,420),(x+170,100),(x+270,100),(x+100,420)], WHITE, 0, .24, out=False)
        for j in range(7):
            line(f,[arch(i/60, j/6) for i in range(-60,61)], "dbf6fb", 4)
        for i in range(-15,16):
            line(f,[arch(i/16,0),arch(i/19,1.3)], "eaf9ff", 5)
        f.restore()
        line(f,pts,NAVY,16); line(f,pts,CREAM,9)
        for name in ("crack","hole"):
            g = L.layer(name, under=True, off=True)
            for i in range(7):
                a = i * math.tau / 7
                line(g,[(1420+r*math.cos(a+.08*(j%2)),230+.58*r*math.sin(a)) for j,r in enumerate((0,60,97,136))], WHITE,4)
            if name=="hole":
                poly(g,[(1420+(102 if i%2 else 48)*math.cos(i*math.pi/11),230+(65 if i%2 else 32)*math.sin(i*math.pi/11)) for i in range(22)],"192444",5)
        K.ground_band(c, 1, 40, "d9d0b9","ebdfc9")
        for i in range(-22,23):
            line(c,[K.pt(i*1.6,0,z) for z in (2,24)],"b5ac9c",2)
        for z in range(4,22,2):
            line(c,[K.pt(x,0,z) for x in (-30,30)],"b5ac9c",2)
        for i in range(24):
            x=48+i*96
            rect(c,x,409,96,342,TEAL2)
            grad(c,x+6,435,84,286,"203954", "ffdc94" if night else "90c5cb")
            rect(c,x,540,96,12,CREAM)
            rect(c,x+44,550,6,201,CREAM)
            if i%3==0:
                poly(c,[(x,414),(x+34,414),(x+70,752),(x+17,752)],CREAM,3)
        rect(c,22,392,2356,38,CREAM); rect(c,22,425,2356,12,TEAL)
        S.box(c,791,365,818,130,TEAL2,22,6)
        R.fit(c,"CITY FINAL",1200,462,590,90,CREAM)
        for x in (869,1531):
            R.star(c,x,430,43,GOLD,3)
        for x in (950,1075,1200,1325,1450):
            S.box(c,x-62,518,124,232,NAVY,5,3)
            for s in (-1,1):
                rect(c,x+31*s-27,533,54,200,"ffdda3" if night else "a6e2e5")
                rect(c,x+10*s-3,626,6,50,NAVY)
        tree_line(c,14,-20,-8,hm=(4,6)); tree_line(c,14,8,20,hm=(4,6))
        K.bench(L.front(CAM.zy(7.35)),3.8,7.35,2.4)
        for x in (-4.5,4.5):
            K.bin_(L.front(CAM.zy(4.6)), x,4.6,TEAL,.85,.52)
        if night:
            R.warm_night(L,(.74,.76,.95),(4,6,16))
            L.light("mid",1200,680,440,"ffdc95",.46)
        else:
            R.home_grade(L,t)


@LP.live("lp_gate", CAM.zy(11))
def flags(c,wt,o):
    for s in (-1,1):
        x,y=CAM.pt(7*s,5,11)
        wave_flag(c,x,y,166,93,wt,TEAL,GOLD,d=-s,pole=CAM.zy(11))
        oval(c,x,CAM.zy(11),23,6,NAVY,2)
