"""Script-order defaults. Specific inserts can select a day or a stage."""
from filmkit.lib import K
from lines import L

LEADS=("BEN","OMAR","ROSIE","MOM")
ORDER={lid:i for i,(_,lid,_,_) in enumerate(L)}
ELDERS=tuple(K.add(name,K.extra(341+i,"elder","m"),"coat",hat=None,glasses=i==2,
                   skin=skin,top=top,hair_col=hair) for i,(name,skin,top,hair) in enumerate([
    ("WEST","a8714c","985239","fff0cd"),("MIDDLE","f5c199","63446d","827476"),("LEE","e2aa74","537449","cfcdca")]))
BOYS=tuple(K.add("BOY"+str(i+1),K.extra(57+i,"teen","m"),"puffer",top=color)
           for i,color in enumerate(("bc363c","d98f25","805399","4b925b")))
K.add("CASHIER",K.extra(74,"adult","f"),"apron",top="b64352")
K.add("OMUM",K.extra(39,"adult","f"),dict(costume="cardigan"),skin="a8714c",top="985259")
HEIGHT={w:K.height(w) for w in K.CAST}

WEATHER=("sun","fog","sleet","gale","snow")
LAYERS=("mustard","plum","scarf","rust","olive","red","checks")
HAIR=("sprout","flat","split","spikes","curl","wet")
DAYS={d:tuple(a[(d-1)%len(a)] for a in (WEATHER,LAYERS,HAIR)) for d in range(1,32)}
DAYS.update({9:("sleet","rust","split"),14:("frost","red","spikes"),
             20:("snow","checks","curl"),31:("glare","green","wet")})
CUES={"c01_n1":"08:12","c02_n1":"08:20","c03_n1":"09:00","c03_n3":"10:00",
      "c03_n4":"11:00","c03_n8":"14:00","c04_n1":"15:00","c04_n5":"15:02",
      "c05_n1":"22:00","c05_n7":"22:15","c06_n1":"23:10","c07_n1":"23:57:00",
      "c07_n4":"23:58:00","c07_n5":"23:59:50","c07_n7":"23:59:57","c07_n8":"00:00:00",
      "c07_o3":"00:01:00","c08_n1":"08:12","c08_n4":"00:01","c08_n5":"08:12",
      "c08_n6":"00:00","c08_n7":"00:01"}
TABLE={}
for lid,i in ORDER.items():
    if lid in CUES: clock=CUES[lid]
    TABLE[lid]=dict(time=clock,coin=lid in ("c02_n6","c07_n6"),jam=True,weather="snow",ben_crossed=i>=ORDER["c05_n7"],
                    mic_on=not ORDER["c07_n4"]<=i<ORDER["c08_n1"])
def state(line,stage="",day=None):
    q=TABLE[line].copy()
    ch=line[:3]
    hall="hall" in stage
    night=ch=="c08" and ("bedroom" in stage or "phone" in stage or "watch" in stage or
                          not stage and line not in ("c08_n1","c08_b1","c08_n2","c08_n3","c08_n5"))
    towel=not hall and (ch=="c01" or ch=="c02" and ORDER[line]<ORDER["c02_n3"] or "+towel" in stage)
    ben="sleep" if night else "towel" if towel else "blue"
    omar="sleep" if night else "suit" if hall and ch!="c03" or ch in ("c05","c07") and not "porch" in stage else "pine" if ch=="c03" and not hall else "green"
    if hall and ch in ("c01","c03","c08"):
        q.update(time=("23:59:59" if line=="c01_n3" else "00:00:00") if ch=="c01" else
                 "23:59" if ch=="c03" else "00:01:00",ben_crossed=ch!="c03",mic_on=ch=="c03")
    if line=="c08_n6" and "park" in stage:q["time"]="11:00"
    if day:
        q["day"]=day
        q["weather"],omar,q["hair"]=DAYS[day]
        ben="towel" if day==31 else "blue"
    q.update(BEN=ben,OMAR=omar,MOM="cream",ROSIE="pinkcoat" if ch=="c06" else "pink")
    if omar=="sleep":q.update(coin=False,jam=False)
    return q

LOOKS=dict(blue=("hoodie","3985e4"),green=("hoodie","3f9a55"),cream=(dict(costume="cardigan"),"ffedc5"),
           pink=("hoodie","ee7fb0"),pinkcoat=("coat","eb76a4"),pine=("coat","225746"),
           towel=("tee","fff5dc"),suit=("suit","393743"),mustard=("coat","dba33d"),
           plum=("puffer","793e68"),scarf=("coat","f5deb6"),rust=("coat","b95737"),
           olive=("puffer","768141"),red=("coat","b43948"),checks=("coat","56505b"))
def clothes(who,line,stage="",day=None,look=None):
    name=look or state(line,stage,day).get(who)
    if not name:return {}
    outfit,top=("tee" if who=="BEN" else "pyjama","347ad3" if who=="BEN" else "ffecc5") if name=="sleep" else LOOKS[name]
    wear=dict(top=top)
    if name=="scarf": wear["scarf"]="fff4ce"
    if name=="towel":outfit=dict(costume="tee",sleeve="skin",pants="fff5dc")
    if name=="sleep" and who=="OMAR":wear["pants"]="fff0cd"
    if name=="suit":
        outfit=dict(costume="jacket",pants="393743",shoes="342d32")
    return dict(outfit=outfit,wear=wear)
