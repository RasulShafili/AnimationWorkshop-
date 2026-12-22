"""Run from island. Optional arguments select strip names."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import cairo
import is_fx as F
from is_fx import S, B, J, P
out=Path('out/fx')
out.mkdir(parents=True,exist_ok=True)


def strip(name,key,crop,fn,times=(0,.43,.95),between=False):
    if sys.argv[1:] and name not in sys.argv[1:]:return
    x,y,w,h=crop
    scale=min(1500/len(times)/w,360/h)
    width,height=int(w*scale),int(h*scale)
    target=cairo.ImageSurface(cairo.FORMAT_RGB24,width*len(times),height)
    if between:
        L=S.bake_layers(key)
        def img(im):
            from io import BytesIO
            buf=BytesIO()
            im.save(buf,'PNG')
            buf.seek(0)
            return cairo.ImageSurface.create_from_png(buf)
        bg=img(L.pop('far'))
        layers=[img(im) for k,im in L.items() if k in ('mid','near','jackets')]
        S._layers.cache_clear()
    else:
        bg=cairo.ImageSurface.create_from_png('assets/sets_'+key+'.png')
    for i,t in enumerate(times):
        c=cairo.Context(target)
        c.translate(i*width,0)
        c.rectangle(0,0,width,height)
        c.clip()
        c.scale(scale,scale)
        c.translate(-x,-y)
        def paint(im):
            c.set_source_surface(im,0,0)
            c.paint()
        paint(bg)
        def mid():
            for im in layers:paint(im)
        if between:fn(c,t,mid)
        else:fn(c,t)
    target.write_to_png(str(out/(name+'.png')))


def storm(c,t,mid):
    with F.ferry_tilt(c,t):
        mid()
        F.explosion(c,1680,827,t)
    F.rain(c,t)
    F.lightning(c,t)
    F.spray(c,1930,835,t,130)


def sea(c,t):
    F.volcano(c,1500,80,t,.72)
    F.bomb(c,(1500,80),(2260,1040),330,t,2)
    F.ash(c,t)
    F.raft(c,510,1100,t,86)
    F.boat(c,1440,1010,t,91,1,t/2)


strip('storm','ferry:storm',(820,155,1380,1040),storm,(.04,.49,1.49),True)
strip('dolphins','ferry_rail',(850,445,1100,410),lambda c,t,m:(F.dolphins(c,1410,675,t),m()),(.45,.98,1.41),True)
strip('shore','beach',(750,555,1050,375),lambda c,t:F.waves(c,t,S.marks('beach')['water']['line']))
strip('fire','camp',(862,650,430,484),lambda c,t:F.focus(c,1080,1060,t),(.2,1.4,3.2))
strip('still','camp',(1630,1085,380,135),F.still,(.12,.87,1.5,2.22))
strip('bell','treehouse',(J.TH_BELL[0]-85,J.TH_PLAT,190,470),F.doorbell,(0,.38,.54))
strip('mill','windmill',(980,98,1250,690),F.windmill,(0,.47,1.04))
strip('bird','windmill',(1740,411,307,217),F.windmill,(.52,1,1.58))
strip('zip','zipline',(150,0,2240,1120),lambda c,t:F.trolley(c,t,t,.45),(.07,.5,.94))
strip('ice','bencity',(640,532,930,515),lambda c,t:(F.ice(c,t),F.bike(c,894,985,320,t,drive=True),F.bike(c,894,985,320,t,layer='front')),(.11,.52,.71))
strip('movie','bencity_night_empty',(1170,144,1110,860),lambda c,t:F.cinema(c,t,(1330,850)))
strip('radio','radio+nocone',(1510,653,615,315),lambda c,t,m:(m(),F.cone(c,1782,893,t)),between=True)
strip('antenna','radio',(525,0,415,210),lambda c,t:F.aerial(c,731,15,t))
strip('lake','dam',(560,390,1290,610),lambda c,t,m:(F.lake(c,t,t),m()),between=True)
strip('burst','dam_red_broken',(605,460,1270,890),F.burst,(.07,.48,1.1))
strip('valley','kai_dry',(1500,779,895,568),lambda c,t:(F.river(c,t,1-t),F.fish(c,2040,1205,t)),(0,.57,1))
strip('garden','kai_dry',(965,992,337,292),lambda c,t:F.wilt(c,1120,1240,t))
strip('flood','kai_flood',(1440,620,958,729),lambda c,t:(F.river(c,t,1,True,min(1,t+.19)),F.flood_boat(c,t,t)),(.15,.55,.98))
strip('eruption','volcano_red',(410,0,1660,1030),lambda c,t:(F.volcano(c,*B.VO_CRATER,t),F.lava(c,[B.VO_CRATER,(1250,323),(1050,470),(984,712),(835,873)],t,t),F.ash(c,t)),(.13,.6,1))
strip('escape','sea_escape_red',(0,0,2400,1350),sea,(0,1,2))
strip('ship','beach',(821,316,720,465),lambda c,t:F.rescue_ship(c,1145+80*t,678,t,18))
strip('fold','camp',(349,913,142,132),lambda c,t:F.paper_boat(c,420,1150-.5*P(1150,B.CP_HZ),t,number=14,width=105),(0,7.5,15,22.5,30))
strip('slow','camp',(349,913,142,132),lambda c,t:F.paper_boat(c,420,1150-.5*P(1150,B.CP_HZ),t,True,15,105,crooked=.8),(0,60,120,180,240))
strip('props','bencity',(328,730,406,253),lambda c,t:(F.crown(c,583,919),F.notebook(c,442,858,99),F.tomato(c,683,907,state=t)))
strip('clock','climax_red_noraft',(283,643,463,477),F.countdown,(0,45,90))
strip('crab','treehouse',(J.TH_BELL[0]-22,840,100,81),F.doorbell,(0,.27,.52))
strip('bow','sea_escape_red',(1120,560,1060,570),lambda c,t:F.boat(c,1350,1010,t,148,1,t),(0,.5,1))
strip('impact','sea_escape_red',(1790,675,610,565),lambda c,t:F.bomb(c,(1500,80),(2150,1030),330,t,2), (1.85,2,2.23))
strip('tv','tv_studio',(375,235,1650,444),lambda c,t:F.tv_banner(c),(0,))
strip('map','school_hall',(890,348,620,475),lambda c,t:F.mia_map(c,route=t,framed=t==1),(0,.52,1))
assert F.arc_point((3,4),(18,91),54,1)==(18,91)
