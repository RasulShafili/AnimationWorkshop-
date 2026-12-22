"""The last passenger."""
from is_kit_c2 import *
BAY='beach:dusk'
CITY='bencity+empty'
N='bencity:night+empty'
rows=[
('n1',BAY,[('wait',1200,680,.87,'beach'),('dusk',1250,770,1.1),('last',1220,870,1.85,'beach:night')],['beach','rosie']),
('n2',CITY,[('found',1200,810,1.25),('book',1170,835,2.15),('sixty',1140,844,2.47)],['two','sixty']),
('t1',CITY,[('knew',1300,800,2)],[]),
('n3',CITY,[('depart',1200,700,.92),('roll',1230,870,1.4),('wheel',580,905,3.4)],['they take','they leave']),
('n4',CITY,[('arrive',1200,830,1.48),('paper',1200,877,2.32),('forgot',1260,826,2)],['she puts','today']),
('r1',CITY,[('anything',1190,868,2.1)],[]),
('n4b',CITY,[('mia',1200,820,1.4),('give',1200,885,2),('dot',1200,953,2.11),('ocean',1200,898,1.82)],['leave','on it','the sea']),
('n5',N,[('city',1200,675,.84),('movie',1720,650,1.5),('alone',1490,800,2.2)],['the cinema','you sit']),
('n6',N,[('open',1200,840,2.3),('slow',1250,876,3.1),('crease',1210,820,1.9),('finish',1240,876,3.15)],['it takes','fold','rosie']),
('n7',CITY,[('time',1250,810,1.5),('shake',1200,690,.93)],['ground'])]
def draw(k,n):
    c,t,p=k.c,k.t,k.p
    if n in ('wait','dusk','last'):
        c.save(); c.rectangle(426,0,1550,1350); c.clip(); F.waves(c,t,750); c.restore()
        if n!='last':
            K.crowd(k,[470,720,940,1530,1730,1880] if n=='wait' else [790,1730],1140,sc_at(k.shot.stage,1140),view='back')
        act(k,'ROSIE',1210,1140,M.idle(t,1,'ROSIE',emo='sad'),sc_at(k.shot.stage,1140),view='back')
    elif n in ('found','book','sixty','knew'):
        person(k,'TANK',1290,-1,'notebook_show','angry')
        person(k,'BEN',960,1,'idle','sad')
    elif n in ('depart','roll','wheel'):
        F.crown(c,583,919)
        if n!='wheel':
            for w,x in [('TANK',1150),('BEN',760)]:
                if w=='BEN':
                    person(k,w,650,e='sad')
                    continue
                s=sc_at(CITY,1150)
                xx,go=K.walk_from(k,w,s,x,1,speed=.8)
                r=mv(k,'carry',w,xx,1150,1,s,props=False,over={'emo':'angry'})
                a,b=r['hands'].values()
                x,y=lerp(a,b,.5)
                box(c,x-115,y-40,230,81,'e89856',35)
                for dx in (-66,55):box(c,x+dx,y-40,15,81,'744b35')
                rehand(k,w,r)
    elif n in ('arrive','paper','forgot','anything','minute'):
        drop=ease(p) if n=='paper' else 0 if n=='arrive' else 1
        h=(1100-895-31*drop)/H('ROSIE',sc_at(CITY,1100))
        r,(x,y)=grasp(k,'ROSIE',1020,1,1100,height=h)
        person(k,'BEN',1400,-1,'idle','sad')
        table(c);cake(c,1270,940,15)
        F.paper_boat(c,x,min(940,y+15) if n in ('arrive','paper') else 940,number=15,width=93)
        if n in ('arrive','paper'):rehand(k,'ROSIE',r)
    elif n in ('mia','give','dot','ocean'):
        drop=ease(p) if n=='give' else 0 if n=='mia' else 1
        h=(1150-888-38*drop)/H('MIA',sc_at(CITY,1150))
        r,(x,y)=grasp(k,'MIA',1010,1,height=h)
        person(k,'BEN',1420,-1,e='sad')
        table(c)
        c.save(); c.translate(x+108,y+12); c.scale(1,.84-.43*drop)
        F.mia_map(c,0,-190,276); c.restore()
        rehand(k,'MIA',r)
    elif n in ('city','movie','alone'):
        l,a,r,b=K.S.marks(N)['screen_rect']
        K.set_picture(c,'beach',l,a,r-l,b-a)
        F.dolphins(c,1740,500,t,84)
        F.cinema(c,t,(1330,850)); F.ice(c,t,rpm=0)
        K.sit_plate(k,'BEN',N,'bench2l',emo='sad',over={'reach':{'r':(.19,-.32-.08*sin(2*t)),'l':(-.07,-.21)},'look':(.45,.5*sin(2*t))})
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
