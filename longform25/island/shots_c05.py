"""The lie and Omar's departure."""
from is_kit_c2 import *
R='radio:dusk+nocone'
D='bencity:dusk'
A='bencity+fun'
rows=[
('n1',R,[('radio',1200,665,.86),('engine',1250,850,2),('coil',1650,855,4)],['radio','coconut']),
('n2',R,[('answer',840,219,2.65),('storm',1200,680,.89,'ferry:storm'),('bad',1330,800,2.5)],['storm','no']),
('n3',D,[('look',1170,840,2,R),('dance',1200,680,.89),('joy',1500,850,1.55)],['kids','they']),
('n4',R,[('lie',1150,800,2.7),('lift',1250,830,1.6)],['into']),
('b1',R,[('announce',1230,810,2)],[]),
('n5',D,[('cheer',1210,745,1.1),('blink',1000,837,3.8)],["it's"]),
('o1',D,[('truth',1240,830,2.25)],[]),
('b2',D,[('deny',1040,820,2.65)],[]),
('o2',D,[('mean',1240,820,2.3)],[]),
('n6',D,[('idea',1330,870,2),('sand',1240,1120,2.65),('plan',1250,930,1.4)],['everyone','slow']),
('b3',D,[('dumb',1020,825,2.3)],[]),
('n7',D,[('public',1200,710,.96),('laugh',1700,840,1.65),('hurt',1240,835,2.4)],['thirty','omar']),
('n8','jungle_path:night',[('away',1200,780,1.17),('tools',1170,890,1.4,'kai:night+dry')],['he']),
('n9',A,[('fun',1200,670,.85),('ride',670,430,1.55),('shell',2040,925,2.05),('deck',1010,524,8,'volcano+deck')],['bamboo','hot','viewing']),
('n10',A,[('shout',1200,675,.84),('fast',665,475,1.42),('empty',1210,620,1.2,'beach:dusk')],['screaming','ten'])]
AIR={'c05_'+n for n in ['ride','fun','shout','fast','shell']}
def draw(k,n):
    c,p,t=k.c,k.p,k.t
    if n=='storm':
        F.rain(c,t); F.lightning(c,k.u-.5); F.spray(c,800,850,t,170)
    elif k.shot.stage==R:
        F.aerial(c,731,78,t,240)
        if n in ('lift','announce'):
            person(k,'BEN',1150,m='cone',e='focused')
        else:
            person(k,'BEN',1190,m='think',e='sad' if n in ('lie','bad','look') else 'focused')
            F.cone(c,1782,893,t,sound=False)
            F.ripple(c,1653,820,t,87,-1.4)
    elif n in ('dance','joy'):
        l,a,r,b=K.S.marks(D)['screen_rect']
        K.set_picture(c,'beach',l,a,r-l,b-a)
        F.dolphins(c,1730,514,t,95)
        school(k); F.cinema(c,t,(1330,850))
    elif n=='away':
        r=travel(k,'OMAR',790,1)
        x,y=r['x']-.19*r['h'],1150-.61*r['h']
        box(c,x-55,y,95,125,'864829',21);box(c,x-53,y+55,54,54,'d89848')
    elif n=='tools':
        for w,x,d in [('OMAR',940,1),('KAI',1430,-1)]:
            r=person(k,w,x,d,'sad_sit','focused',1210,reach={M.lead(d)[0]:(d*.24,-.435),M.lead(d)[1]:(-d*.09,-.22)})
            hx,hy=r['hands'][M.lead(d)[0]]
            line(c,[(hx-d*16,hy+11),(hx+d*97,hy-51)],'d28a44',14)
            line(c,[(hx+d*81,hy-80),(hx+d*113,hy-22)],'95a1aa',32)
            rehand(k,w,r)
    elif n=='empty':F.waves(c,t,735)
    elif n=='shell':
        person(k,'ROSIE',2120,1,'wave','happy',1150,1.06)
        
        oval(c,2120,1040,235,54,'80d7d5')
        for i in range(13):oval(c,1930+i*30,1030+18*sin(t*4+i),12,9,'dafbfb',0)
        poly(c,[(1885,1040),(2355,1040),(2270,1160),(1980,1160)],'f9b5a4')
        for i in range(7):line(c,[(1900+i*73,1050),(2090+i*10,1150)],'d9797e',6)
    elif n=='deck':
        F.smoke(c,1250,180,t,68)
        K.crowd(k,[989,1004,1020,1032],533,9/PPM,mood='cheer')
    elif k.shot.stage==A:
        pts=[(260,330),(380,290),(520,420),(660,600),(780,640),(930,420),(1050,380),(1160,520)]
        q=.55+5.65*p;i=int(q);x,y=lerp(pts[i],pts[i+1],q-i)
        person(k,'TANK',x,1,'wave','happy',y-6,.32)
        box(c,x-66,y-64,132,57,'e94236')
        for dx in (-42,42):oval(c,x+dx,y-6,11,11,'47334a')
        if n in ('fun','shout'):school(k)
        else:K.speed(k,x,y,.35)
    else:
        if n in ('public','cheer','laugh','hurt'):
            K.crowd(k,[470,700,1640,1870,2100],1140,sc_at(D,1140),mood='cheer')
        if n in ('sand','plan'):
            r=person(k,'OMAR',1360,-1,'idle','focused',reach={'l':(-.23,-.36)})
            path=[(1110,1190),(1280,1190),(1240,1240),(1120,1240),(1110,1190),(1170,1190),(1170,1115),(1240,1180),(1170,1180)]
            path=[(x+62,y+14) for x,y in path]
            q=7.99*p if n=='sand' else 7.99
            i=int(q);tip=lerp(path[i],path[i+1],q-i)
            line(c,path[:i+1]+[tip],'a35e34',8)
            line(c,[r['hands']['l'],tip],'764028',10)
        else:
            person(k,'OMAR',1350,-1,'talk' if n in ('truth','mean') else 'think' if n=='idea' else 'idle','sad' if n in ('hurt','laugh','public','dumb') else 'focused')
        person(k,'BEN',1030,1,'talk' if n in ('deny','dumb') else 'idle','smile' if n in ('blink','cheer') else 'focused',**({'blink':max(0,sin(14*k.u))**8} if n=='blink' else {}))
CUTS,ACT=register('c05',rows,draw)
