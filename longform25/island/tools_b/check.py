"""Deterministic motion, endpoint, scale and strip checks. Run from island."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from PIL import Image
import cairo
import is_fx as F

paths=sorted(Path('out/fx').glob('*.png'))
assert len(paths)==30
for p in paths:
    with Image.open(p) as im:
        assert max(im.size)<=1600,p
        im.verify()

def paint(fn):
    im=cairo.ImageSurface(cairo.FORMAT_ARGB32,480,270)
    c=cairo.Context(im)
    c.scale(.2,.2)
    fn(c)
    return bytes(im.get_data())

for fn in (F.rain,F.ash,F.windmill,F.still,F.doorbell,F.ice,F.burst):
    a=paint(lambda c:fn(c,.31))
    b=paint(lambda c:fn(c,.42))
    assert a!=b and a==paint(lambda c:fn(c,.31)),fn

c=cairo.Context(cairo.ImageSurface(cairo.FORMAT_ARGB32,16,16))
last=(0,0)
for i in range(101):
    u=i/100
    x,y,s=F.trolley(c,u)
    assert x>last[0] and y>last[1] and s>0
    last=x,y
    assert F.paper_boat(c,0,0,u*30)==F.paper_boat(c,0,0,u*240,True)
    assert F.countdown(c,u*90)==F.ceil(90*(1-u)-1e-9)
for end in [(210,920),(780,890),(2260,1040)]:
    assert F.bomb(c,(1500,80),end,330,2)==end
for d in (-1,1):
    for layer in ('front','back'):
        F.bike(c,894,985,320,.3,d,layer=layer,drive=True)
F.crown(c,0,0,rig={'head':(30,40,20)})
print(len(paths),'strips verified. Time variation, repeatability, trolley, folds, clock and impact checks passed.')
