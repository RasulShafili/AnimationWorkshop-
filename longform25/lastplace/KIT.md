# Last Place chapter kit

Import this module from a chapter and use `cut` in CUTS. `frame` takes the same marks as the action. Use a shot-local `Frame` to compose the live plate, furniture, people and props in depth order. Keep the outer filmkit Scene queue empty in that action. Filmkit adds camera drift, voices and bubbles. Ten examples below use approved line IDs. They are isolated beats for testing, not a replacement edit.

```python
import lp_kit as q
from lp_kit import Frame, cut, frame
pair = ("BEN",(850,1056)), ("ROSIE",(1220,1056))
stage = "track:day"
two = frame(stage,*pair,size="full")
CUTS = []

# 1. Omar raises the signal.
def signal(s):
    with Frame(s) as f:
        f.on("OMAR","wave","center",hold=("banana","r"))
        f.on("RELAY1","idle",(1530,1056),-1)
CUTS.append(("c02_n7",[cut(stage,"signal",(950,884,2.34),"full")]))

# 2. Rosie asks.
def ask(s):
    with Frame(s) as f:
        f.dialogue(*pair,side=-1)
CUTS.append(("c02_r1",[cut(stage,"ask",two,dlg=True)]))

# 3. Keep the eyeline and push in on Ben's reply.
def reply(s):
    with Frame(s) as f:
        f.dialogue(*pair,side=1)
CUTS.append(("c02_b1",[cut(stage,"reply",frame(stage,pair[0],face=1),dlg=True)]))

# 4. Lunch. The water and the bird hang.
def lunch(s):
    with Frame(s) as f:
        f.on("BEN","jog_eat","hero",hold=("sandwich","r"))
square = "square:stop"
CUTS.append(("c03_n7",[cut(square,"lunch",frame(square,("BEN","hero"),size="full"),"full")]))

# 5. Jog legs beneath any standing upper body.
def secret(s):
    with Frame(s) as f:
        f.on("BEN","jog","hero",upper="talk")
        f.on("ROSIE","idle","other",-1)
hall = "hall:stop"
CUTS.append(("c03_b1",[cut(hall,"secret",frame(hall,("BEN","hero"),("ROSIE","other"),size="full"),dlg=True)]))

# 6. The ring starts at the runner. Use shot seconds.
def gun(s):
    with Frame(s,q.LP.Clock([(.24,None)]),snap_at=(880,880)) as f:
        f.on("BEN","run",(720,1056),path=True,trail=True)
        f.on("LANE7","run",(1230,950),path=True)
CUTS.append(("c02_n3",[cut(stage,"gun","wide","wide")]))

# 7. A walk travels at the gait's own speed.
def last(s):
    with Frame(s) as f:
        f.on("BEN","walk",(1140,1056),path=True)
        f.on("COACH","point","coach",-1)
CUTS.append(("c02_n1",[cut(stage,"last","wide","wide")]))

# 8. Omar has left the kit.
def cart(s):
    with Frame(s) as f:
        f.thing("trolley","center")
        f.on("OMAR","walk",(1240,1056),path=True)
CUTS.append(("c05_n8",[cut("track:dusk","cart",(1090,890,1.55),"full")]))

# 9. Same seats and grass positions through both chapters.
def rescue(s):
    with Frame(s) as f:
        f.saved(130)
        f.on("BEN","jog_tired","lane8")
CUTS.append(("c01_n4",[cut("arena:stop+high","rescue","wide","wide")]))

# 10. Both movers in colour after the reveal.
def together(s):
    with Frame(s) as f:
        f.on("BEN","jog_talk","hero")
        f.on("ROSIE","jog_talk",(1460,1040),-1)
CUTS.append(("c08_n6",[cut(square,"together",frame(square,("BEN","hero"),("ROSIE",(1460,1040)),size="full"),"full")]))
```
