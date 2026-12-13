"""Render the four school bus review views without launching workers."""
import cairo
from PIL import Image, ImageDraw

from bcast import HERE, I
import bsets as S
from storyboard import ben_on_bumper, broken_end, wreck


def level(c):
    S.school_street(c)
    S.bus(c,365,1175,passengers=7,driver=True,scale=.54)


def bridge(c):
    S.bridge(c,True)
    broken_end(c)
    wreck(c,passengers=7,star_at_glass=True)


def front(c):
    S.school_street(c)
    S.bus(c,315,1165,view="front",driver=True,scale=.57)


def rear(c):
    S.school_street(c)
    S.bus(c,785,1220,view="rear",scale=1.22)
    x,y=320,-157
    ben_on_bumper(c,785+(x*.97+y*.04)*1.22,1220+y*1.22,1.22,rear=True)


def render():
    result=Image.new("RGB",(2780,1430),"#242032")
    labels=ImageDraw.Draw(result)
    views=(("Level side",level,(260,490,2160,1295)),
           ("Bridge pivot",bridge,(650,485,2400,1335)),
           ("Three-quarter front",front,(220,377,2210,1305)),
           ("Rear with Ben",rear,(621,155,1761,1250)))
    for n,(name,draw,bounds) in enumerate(views):
        left,top,right,bottom=bounds
        scale=min(1370/(right-left),663/(bottom-top))
        surface=I.surf(1370,663)
        context=cairo.Context(surface)
        context.scale(scale,scale)
        context.translate((1370/scale-right+left)/2-left,(663/scale-bottom+top)/2-top)
        draw(context)
        x,y=10+n%2*1390,10+n//2*710
        result.paste(I.to_pil(surface).convert("RGB"),(x,y))
        labels.text((x,y+671),name)
    result.save(HERE/"out/bus_test.jpg",quality=95)


if __name__ == "__main__":
    render()
