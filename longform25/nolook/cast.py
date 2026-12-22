"""No Look continuity. Import before drawing, including standalone previews."""
from filmkit.lib import K
from lines import L

LEADS = ("BEN", "ROSIE", "OMAR", "MAX", "ALDER", "MOM")
for name in ("BEN", "LBEN"):
    K.CAST[name].update(shoes="2365c9", costume="hoodie")
K._spec.cache_clear()
K.add("MAX", "BEN", dict(costume="shirt", hair="slick", hair_col="392824",
                         top="fffdf8", shoes="483934", iris="72512d"))
K.add("ALDER", "X81:elder:m", dict(costume="stripe", top="cb8893", pants="99576a",
                                  shoes="cd293a", hair_col="dedad2", hat=None, glasses=False))
K.add("DINNER", "NURSE", dict(costume="apron", top="d98840", hat=None))
K.add("CARETAKER", "X43:adult:m", "overalls", skin="bc825c", top="86704d")
K.add("HEAD", "PARK")
K.add("CAMERAMAN", "X68:adult:m", dict(costume="jacket"), top="504354")
TOWN = tuple(K.add("TOWN%d"%i, K.extra(370+i, age=a, gender="fm"[i%2]),
                   top=("c57048","89599a","588554","cd515f","c68b38","734756")[i%6])
             for i,a in enumerate(("adult","teen","kid","elder","teen","adult")*3))
HEIGHT = {who: K.height(who) for who in K.CAST}
ORDER = {line:i for i,(_,line,_,_) in enumerate(L)}
CHAPTERS = {f"c{i:02}":dict(crutch=i>=7, umbrella=(1,1,1,2,2,3,4,4)[i-1],
                           memory=("LBEN","LROSIE") if i==2 else ())
            for i in range(1,9)}

def state(line, seconds=0., switch=.45):
    data = CHAPTERS[line[:3]].copy()
    data.update(plaster=ORDER[line]>=ORDER["c04_n6"],
                recording=ORDER[line]<ORDER["c07_m2"] or line=="c07_m2" and seconds<switch)
    if line[:3]=="c03" and ORDER[line]>=ORDER["c03_n8"]:
        data["umbrella"]=2
    return data
