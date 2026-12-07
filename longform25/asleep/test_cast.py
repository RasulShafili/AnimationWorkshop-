"""quick cast/props test sheet (not part of the film)"""
import sys; sys.argv = ['x']
from kit import *
import core
from core import F
from rlib import to_pil
from PIL import Image
out = []
def shot1(f):
    c = f.set("street_night", (1200, 700, 1.0))
    r = leo(f, 300, YF, dict(face=0, expr="shock")); leo(f, 560, YF, dict(face=1, expr="determined"))
    f.ch(NORA, 800, YF, dict(face=0, expr="happy")); crane_man(f, CRANE, 1050, YF, dict(face=0, expr="smug")); crane_man(f, MAN1, 1300, YF, dict(face=-1))
    f.ch(DAD, 1550, YF, dict(face=0)); f.ch(MOM, 1800, YF, dict(face=0)); f.ch(IVY, 2000, YF, dict(face=0)); f.ch(POLICE, 2200, YF, dict(face=0))
def shot2(f):
    c = f.set("street_night", (1200, 700, 1.0))
    sleeper(f, MOM, 300, YF, "stand", 1); sleeper(f, MAIL, 650, YF, "lean", -1); sleeper(f, CHEF, 1000, YF, "slump", 1)
    sleeper(f, TAXI, 1500, YF + 60, "lie"); sleep_sit(f, OWNER, 1900, YF, -1)
    pickle(c, 2200, YF, .75, -1, f.t, bark=1)
def shot3(f):
    c = f.set("zoo_street", (1200, 700, 1.0))
    lion(c, 600, YF, 1., 1, f.t); giraffe(c, 1250, YF, .8, -1, f.t, 1); penguin(c, 1700, YF, 1.2, 1, f.t); penguin(c, 1850, YF, 1.2, 1, f.t + .3)
    icecream_truck(c, 2150, YF, .5, -1, f.t)
def shot4(f):
    c = f.set("main_street", (1200, 700, 1.0))
    armored_truck(c, 1700, YF, .9, 1, f.t, doors=1); gold_bars(c, 1300, YF - 10, 6); police_car(c, 500, YF, 1., 1, f.t)
    c = f.screen(); battery(c, 60, 60, 84); fuel(c, 500, 60, "2h 00m"); clock_tag(c, 1050, 60, "7:02 PM")
    typed(c, 1250, 260, "Shh. Don't talk, I can't hear you anyway. I type fast.", s=.8)
def shot5(f):
    c = f.set("sky_night", (1200, 700, 1.0)); plane(c, 1200, 600, 1.2, 1, f.t)
    c = f.screen(); world_map(c, 100, 800, 900, 450, f.t)
for k, fn in enumerate((shot1, shot2, shot3, shot4, shot5)):
    f = F(1.0, 0, 5); fn(f); f.c.restore(); out.append(to_pil(f.sf).convert("RGB").resize((800, 450)))
sh = Image.new("RGB", (1600, 1350)); [sh.paste(im, ((k % 2) * 800, (k // 2) * 450)) for k, im in enumerate(out)]
sh.save(sys.argv[0] if False else "/tmp/claude-1000/-home-rasul/7801d66c-529b-4bbe-a76d-e8cbe346dfac/scratchpad/cast.jpg")
