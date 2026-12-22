"""The last passenger."""
from is_kit_c2 import *
import is_kit_c1 as K1
NO_NEAR={'c06_dot','c06_ocean'}
BAY='beach:dusk'
CITY='bencity+empty+withlow+withoffset'
N='bencity:night+empty+withlow+withoffset'
rows=[
('n1',BAY,[('wait',1200,680,.87,'beach'),('dusk',1250,770,1.1),('last',1220,870,1.85,'beach:night')],['beach','rosie']),
('n2','bencity',[('found',1200,810,1.25),('book',1170,835,2.15),('sixty',1140,844,2.47)],['two','sixty']),
('t1','bencity',[('knew',1300,800,2)],[]),
('n3','bencity+empty+withoffset',[('depart',1200,700,.92),('roll',1670,870,1.4),('wheel',580,905,3.4)],['they take','they leave']),
('n4',CITY,[('arrive',1200,830,1.48),('paper',1200,877,2.32),('forgot',1260,826,2)],['she puts','today']),
('r1',CITY,[('anything',1190,868,2.1)],[]),
('n4b',CITY,[('mia',1230,820,1.4),('give',1260,853,1.8),('dot',967,740,1.29),('ocean',1200,675,.84)],['leave','on it','the sea']),
('n5',N,[('city',1200,675,.84),('movie',1720,650,1.5),('alone',1490,800,2.2)],['the cinema','you sit']),
('n6',N,[('open',1200,840,2.3),('slow',1250,876,3.1),('crease',1210,820,1.9),('finish',1240,876,3.15)],['it takes','fold','rosie']),
('n7',CITY,[('time',1250,810,1.5),('shake',1200,690,.93)],['ground'])]
def chart(c):
    # Overhead insert of the same page, with the original map's red dot at (.38,.64).
    for j in range(9):
        y=156*j
        box(c,-12,y,2430,158,'cf9053' if j%2 else 'dca365')
        for i in range(4):
            line(c,[(x,y+24+31*i+7*sin(x/102+i+j)) for x in range(0,2430,48)],'b67a43',3)
    box(c,168,24,2100,1340,'905934')
    F.Home.island_map(c,150,6,2100,1338,False)
    x,y=948,862
    oval(c,x,y,13,13,'bf4533',2)
    line(c,[(x+16,y-10),(1040,758),(1090,758)],'763e32',4)
    K.text(c,'BEN CITY',1110,753,48,'673c32','l')
    for j in range(24):
        x=300+340*(j%6)+52*(j//6%2);y=180+295*(j//6)
        if 420<y<1020 and x<1430:continue
        line(c,[(x+i*5,y+5*sin(i*pi/8)) for i in range(33)],'8abfce',4)

def draw(k,n):
    c,t,p=k.c,k.t,k.p
    if n in ('dot','ocean'):
        chart(c)
        return
    if k.shot.stage.startswith('bencity') and 'empty' in k.shot.stage:
        from is_sets_city import p as ppm
        top=1120-.8*ppm(1120)
        half=.8*ppm(1120)
        poly(c,[(520-half,top),(540-half,top-75),(500+half,top-75),(520+half,top)],'d5a576')
        for dy in (18,37,56):
            line(c,[(520-half+.26*dy,top-dy),(520+half-.26*dy,top-dy)],'ab7550',2)
        oval(c,564,top-31,74,29,'966238',0)
        F.crown(c,564,top-9,194)
    if n in ('wait','dusk','last'):
        if n=='last':beach_surf(k)
        else:
            c.save();c.push_group()
            K1.shore(k,k.shot.stage)
            c.pop_group_to_source()
            fade=F.cairo.LinearGradient(0,0,2400,0)
            for x,a in [(875,0),(1035,1),(2010,1),(2170,0)]:
                fade.add_color_stop_rgba(x/2400,1,1,1,a)
            c.mask(fade);c.restore()
            K.paint_layer(c,k.shot.stage,'mid')
        if n!='last':
            K.crowd(k,[470,720,940,1530,1730,1880] if n=='wait' else [790,1730],1140,sc_at(k.shot.stage,1140),view='back')
        act(k,'ROSIE',1210,1140,M.idle(t,1,'ROSIE',emo='sad'),sc_at(k.shot.stage,1140),view='back')
    elif n in ('found','book','sixty','knew'):
        person(k,'TANK',1290,-1,'notebook_show','angry',reach={'l':(-.24,-.62),'r':(.153,-.37)})
        person(k,'BEN',960,1,'idle','sad')
    elif n in ('depart','roll','wheel'):
        if n!='wheel':
            person(k,'BEN',650,e='sad')
            for i,w in enumerate(['X4','X1','X7','X5','X8','TANK']):
                y=1010+(i%2)*65 if i<5 else 1160
                s=sc_at(CITY,y)
                x=815+205*i if i<5 else 975
                xx=x+H(w,s)*M.walk(k.lu,1,w,.8)["travel"]
                r=mv(k,'carry',w,xx,y,1,s,props=False,over={'emo':'sad'})
                x,cy=lerp(*r['hands'].values(),.5)
                with F._at(c,x,cy,s):
                    col=['65bdad','e9b968','cb94bd','79bb88','f1cd87','ef8a6b'][i]
                    # A folded sling supported from below. The loose ends trail with the gait.
                    c.translate(0,-17)
                    for d in (-1,1):
                        pts=[(d*87,0),(d*100,16),(d*103,43),(d*98+9*sin(6*t+i),68)]
                        line(c,pts,'774c2a',7);line(c,pts,'ebca8e',3)
                    for j in range(3):
                        seam=[(v,12*j-17-19*(v/88)**2) for v in range(-88,89,8)]
                        line(c,seam,'643e29',25);line(c,seam,col,21)
                    for dx in (-65,65):
                        tie=[(dx,-38),(dx-5,-13),(dx,10)]
                        line(c,tie,'73462e',10);line(c,tie,'f8dc9d',6)
                rehand(k,w,r)
    elif n in ('arrive','paper','forgot','anything','minute'):
        drop=ease(p) if n=='paper' else 0 if n=='arrive' else 1
        h=(1100-895-31*drop)/H('ROSIE',sc_at(CITY,1100))
        r,(x,y)=grasp(k,'ROSIE',1020,1,1100,height=h)
        person(k,'BEN',1400,-1,'idle','sad')
        table(c);cake(c,1270,940,15)
        F.paper_boat(c,x,min(940,y+15) if n in ('arrive','paper') else 940,number=15,width=93)
        if n in ('arrive','paper'):rehand(k,'ROSIE',r)
    elif n in ('mia','give'):
        drop=ease(p) if n=='give' else 0 if n=='mia' else 1
        s=.91*sc_at(CITY,1150)
        h=H('MIA',s)
        y=920+12*drop
        r=person(k,'MIA',1050,1,y=1150,s=s,book=False,reach={'l':(.16,(y-1150)/h),'r':(.44,(y-1150)/h)})
        person(k,'BEN',1550,-1,e='sad')
        table(c)
        (l,_),(right,_)=sorted(r['hands'].values())
        with F._at(c,(l+right)/2,y):
            c.scale(1,.62-.39*drop)
            F.mia_map(c,0,-.34*(right-l),right-l)
        rehand(k,'MIA',r)
    elif n in ('city','movie','alone'):
        l,a,r,b=K.S.marks(N)['screen_rect']
        K.set_picture(c,'beach',l,a,r-l,b-a,src=(785,260,1380,550))
        F.dolphins(c,1750,544,t,49)
        F.cinema(c,t,(1330,850)); F.ice(c,t,rpm=0)
        low_seat(k,'BEN',N,'bench2l',1,1.15,'sad',{'reach':{'r':(.19,-.32-.08*sin(2*t)),'l':(-.07,-.21)},'look':(.45,.5*sin(2*t))})
    elif n in ('open','slow','crease','finish'):
        q={'open':1-p,'slow':.35*p,'crease':.35+.4*p,'finish':.75+.25*p}[n]
        r=mv(k,'fold_boat','BEN',1200,1150,1,sc_at(N,1150),props=False,genius=.6*max(0,sin(15*t)) if n!='finish' else 0,over={'emo':'sad','_paper':q})
        x,y=lerp(*r['hands'].values(),.5)
        F.paper_boat(c,x,y+22,width=114,progress=q,crooked=.6)
        rehand(k,'BEN',r)
    else:
        person(k,'BEN',1170,1,'surprised' if n=='shake' else 'think','focused')
        if n=='shake':K.speed(k,1170,800,.45)
def move(cam,shot,u):
    if shot.action=='c06_shake':
        return dict(cam,cx=cam['cx']+13*sin(59*u),cy=cam['cy']+10*sin(47*u))
    return cam
CUTS,ACT=register('c06',rows,draw)


def low_seat(k,w,stage,key,d,scale,emo,over):
    marks=K.S.marks(stage)
    sx=marks['seats'][key][0]
    floor=marks['seat_floors'][key]+(12 if key=='bench2l' else 6)
    h=H(w,sc_at(stage,floor)*scale)
    K._mq_seat(k.c,sx-.19*h,sx+.19*h,floor-M.seat_top(w)*h)
    return act(k,w,sx+d*.07*h,floor,dict(M.sit(k.t,d,w,emo=emo),**over),h/H(w,1))
