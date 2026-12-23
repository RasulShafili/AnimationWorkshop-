"""Heavier. End-of-line continuity in script order, including Tuesday's n13/n14."""
import math
import cairo
from filmkit.lib import K
from lines import L

LEADS = ("BEN","ROSIE","OMAR","MOM","BROCK")
ORDER = {lid:i for i,(_,lid,_,_) in enumerate(L)}
RED = "bb383c"
COAT = dict(costume="coat", top="f57cb2", pants="594054", shoes="79464c")
K.add("BROCK","TANK",dict(costume="jacket"), hair="crew", top=RED, skin="a8714c")
K.add("DRIVER","X22:adult:m",dict(costume="vest"),top="aa8852",hat="cap",hat_col="775741")
TEAM = tuple(K.add(f"TEAM{i-1}",K.extra(211+i,"teen","m"),dict(costume="jersey"),
                   number=i,top=RED,hat=None,glasses=False) for i in range(1,12))
PALETTE = ("a67745","398566","cf9537","926091","6a904b","ba7746","784c56")
GRANDMOTHERS = tuple(K.add(f"GRAN{i-12}",K.extra(110+i,"elder","f"),dict(costume="coat"),
                         hair_col=("cebfae","f2ece0","8c807c")[i-12], glasses=i==13,
                         top=("bb753e","784c56","66884a")[i-12],hat=None) for i in range(12,15))
GRANS = GRANDMOTHERS
TOWN = tuple(K.add(f"TOWN{i-15}",K.extra(410+i),top=PALETTE[i%7]) for i in range(15,99))
PUPILS = CLASS = tuple(K.add(f"PUPIL{i}",K.extra(560+i,"teen"),top=PALETTE[i%7]) for i in range(18))
LINE = ("BROCK",)+TEAM+GRANS+TOWN+("OMAR",)
HEIGHT = {w:K.height(w) for w in K.CAST}
CHAPTERS = {
 "c01":("Friday",100,100,4,"pocket"), "c02":("Monday",1,None,3,"post"),
 "c03":("Tuesday",2,None,4,"pocket"), "c04":("Friday",100,100,4,"pocket"),
 "c05":("midnight",100,100,4,"pocket"), "c06":("Saturday",100,100,1,"pocket"),
 "c07":("Saturday",100,100,1,"pocket"), "c08":("later",1,None,3,None)}
INDOOR = ("hv_kitchen","hv_hall","hv_cellar","hv_bedroom","hallway","hv_scale")

def state(line,stage=""):
    i=ORDER[line]
    ch=line[:3]
    day,weight,number,plates,letter=CHAPTERS[ch]
    plaster=i>=ORDER["c04_n7"]
    snow=ch in ("c05","c06","c07")
    doors=ch=="c01" or ORDER["c03_n8"]<=i<ORDER["c08_n1"]
    if ch=="c01":
        if "kitchen" in stage or line=="c01_n5":
            day,weight,number,doors,letter="Monday",1,None,False,None
        elif "snow" in stage or line in ("c01_n3","c01_n4"):
            snow=plaster=True
            day,plates="Saturday",1
    if ch=="c02":
        plates=4 if i>=ORDER["c02_n7"] else 3
        if i>=ORDER["c02_n9"]: letter="pocket"
        if i>=ORDER["c02_b2"]: weight=2
    if ch=="c03":
        if i>=ORDER["c03_n2"]: number=2
        if i>=ORDER["c03_b1"]: weight=5
        if i>=ORDER["c03_n3"]: number=5
        if line in ("c03_n13","c03_n14"): letter="desk"
        if i>=ORDER["c03_n6"]: day,weight,number="Wednesday",20,20
        if i>=ORDER["c03_n10"]: day="Thursday"
        if i>=ORDER["c03_b2"]: weight=number=50
    if ch=="c05" and i>=ORDER["c05_n7"]: letter="open"
    if ch=="c07" and i>=ORDER["c07_n13"]: weight,number=1,None
    if line=="c07_n18":
        return dict(state("c03_n14"),line=line,chapter=ch)
    if line=="c08_n10":
        return dict(state("c07_n10" if "gorge" in stage else "c04_n1"),line=line,chapter=ch)
    indoors=stage.startswith(INDOOR) or (not stage and (line=="c04_n2" or ORDER["c04_n8"]<=i<=ORDER["c04_n11"]))
    return dict(line=line,chapter=ch,day=day,weight=weight,number=number,
                doors=doors and (not indoors or ch=="c06"),plaster=plaster,
                signed=ch=="c08",plates=plates,snow=snow,letter=letter)

def clothes(who,line,stage=""):
    if who=="ROSIE" and not stage.startswith(INDOOR):
        return dict(outfit=COAT)
    if who=="BEN" and line=="c03_n13":
        return dict(outfit=dict(costume="tee",top="fff9ed"))
    if who=="MOM":
        return dict(outfit=dict(costume="scrubs" if line=="c02_n1" else "cardigan",top="855595"))
    return {}

def detail(who,p,hood=False):
    """In head space, following yaw and nod."""
    if who!="OMAR" and not hood: return {}
    old=p.get("head_overlay")
    th=K._theta(p)
    def paint(c):
        if old: old(c)
        if hood:
            _hood(c,th)
        else:
            c.save()
            c.translate(-.89 if th>=0 else .89,.07)
            c.rotate(-.36 if th>=0 else .36)
            for a,b,w,col in [(-.72,.15,.11,"573932"),(-.68,.12,.075,"ffc444"),(-.72,-.62,.08,"ed887c"),(.12,.2,.046,"f4d59d")]:
                K._line(c,[(0,a),(0,b)],col,w)
            c.restore()
    return dict(head_overlay=paint)
def _hood(c, th, col="f57cb2"):
    """hood of the pink winter coat"""
    k = math.sin(th)
    for grow, colr in ((.035, "8c355a"), (0., col)):
        c.save(); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.new_path()
        c.move_to(-1.12 - grow, 1.02 + grow); c.curve_to(-1.56 - grow, .2, -1.30 - grow, -1.18 - grow, -.10 * k, -1.38 - grow); c.curve_to(1.30 + grow, -1.18 - grow, 1.56 + grow, .2, 1.12 + grow, 1.02 + grow)
        c.curve_to(.5, 1.18 + grow, -.5, 1.18 + grow, -1.12 - grow, 1.02 + grow); c.close_path()
        c.new_sub_path(); c.save(); c.translate(.20 * k, .06); c.scale(.90 - grow, .92 - grow); c.arc(0, 0, 1, 0, math.tau); c.restore()
        K._rgb(c, colr); c.fill(); c.restore()
    c.save(); c.translate(.20 * k, .06); c.scale(.93, .95); c.new_path(); c.arc(0, 0, 1, 0, math.tau); c.restore(); K._rgb(c, "c64883"); c.set_line_width(.05); c.stroke()



class CrossingCast:
    """Film-local adapter for the gorge's hardcoded varsity uniforms and seeds."""
    def __getattr__(self,name): return getattr(K,name)

    def extra(self,n,*args,**kw):
        if 212<=n<=222: return LINE[n-211]
        if 122<=n<=124: return LINE[n-110]
        if 425<=n<=508: return LINE[n-410]
        return K.extra(n,*args,**kw)

    def draw(self,c,who,x,y,p,*args,**kw):
        if who in LINE or who=="ROSIE":
            kw.pop("top",None)
            kw.pop("outfit",None)
            if who=="ROSIE": kw.update(outfit=COAT)
            p={**p,**detail(who,p,who=="ROSIE")}
        return K.draw(c,who,x,y,p,*args,**kw)
