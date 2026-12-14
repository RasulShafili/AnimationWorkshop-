"""Single-deck transit bus. door_open operates both pairs of leaves."""
from ._bigveh import (B,O,L,P,G,ink,trim,metal,window,handle,lamp,label,mirror,
                      chassis,windscreen,fascia,render,doors,_save,_rect)

meta=dict(name='City bus',size_m=(12,3.22),width_m=2.55,views=('side','3/4'),
          anchor='middle of near ground line',
          contacts=dict(tyres=((-3.25,0),(3.3,0)),driver_seat=(4.97,1.04),
                        doors=((.21,.32),(5.05,.32))),
          animatable=dict(door_open=(0,1),wheel_angle='radians',lights_on=(False,True)))
teal='17686b'
axles=(275,930)
profile=[(16,-298),(1162,-298),(1185,-286),(1198,-123),(1198,-32)]


def side(c,d,s):
    B(c,3,-298,1182,266,16,G(-298,-32,'fffef3','e5e2dd','b6bdc4'),'737682',2)
    P(c,[(1171,-294),(1185,-286),(1198,-123),(1198,-32),(1169,-32)],'d5d7d5')
    B(c,12,-291,1164,5,2,'ffffff')
    P(c,[(4,-256),(4,-270,11,-279,26,-279),(1184,-279),(1197,-127),
         (4,-127)],ink,ink,1.5)
    for x,w in [(15,127),(143,130),(274,130),(405,145),(690,145),(836,198)]:
        window(c,x,-275,w,141,7)
        for u in range(x+12,x+w-16,57):
            B(c,u,-168,23,29,5,'314356aa')
            B(c,u+4,-166,15,4,2,'8ab1bd')
        B(c,x+2,-245,w-4,4,1,ink)
        B(c,x+3,-245,w-6,1,0,steel_color)
    B(c,853,-265,164,32,4,'262a36',trim)
    label(c,d,'24 MAIN ST',862,-258,146,18,'ffca62')
    P(c,[(1175,-265),(1184,-265),(1194,-135),(1175,-135)],'7595a5',ink,2)
    B(c,4,-122,1192,90,5,G(-122,-32,'4cbcb4','16888c','13616c'),teal,1.5)
    B(c,6,-121,1188,4,1,'99e0ce')
    B(c,6,-44,1187,11,2,teal)
    P(c,[(5,-110),(250,-108),(348,-108,362,-60,468,-60),(830,-60),
         (830,-51),(454,-51),(330,-51,339,-97,233,-97),(5,-97)],'ffcc62')
    for u in (16,368,697,780):
        w=143 if u<400 else 74
        B(c,u,-92,w,44,3,'17677730',teal,1.4)
        handle(c,u+w/2-10,-88)
        for j in (u+6,u+w-15):
            B(c,j,-50,10,4,1,steel_color,ink,.7)
    for i in range(6):
        B(c,28,-81+i*5,114,2,1,teal)
    for u in (0,1161):
        B(c,u,-51,39,20,3,trim,ink)
        B(c,u+2,-49,35,3,1,steel_color)
    B(c,3,-151,9,54,3,ink)
    lamp(c,4,-149,7,27,True)
    for u in (21,397,773,1132):
        lamp(c,u,-289,13,6,u==21)
        lamp(c,u,-40,13,6,u==21)
    chassis(c,axles,50,-32,teal,'6cc5ba')
    t=max(0,min(1,s.get('door_open',0)))
    for u in (556,1040):
        doors(c,u,130,-269,-32,t)
    mirror(c,1190,-208)


steel_color='9299a2'


def front(c,v,d,s):
    with v.plane(c,front=1186):
        B(c,3,-283,249,43,6,ink)
        label(c,d,'24 MAIN ST',27,-276,201,26,'ffca62')
        for x in (16,117,137,239):
            lamp(c,x,-293,11,6)
    windscreen(c,v,1189,-241,.08,255,125)
    with v.plane(c,front=1198):
        B(c,0,-114,255,82,3,G(-114,-32,'46b1aa',teal))
        B(c,0,-113,255,6,1,'ffce66')
    fascia(c,v,1198,255,-100,68,s.get('lights_on'))


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    render(c,x,ground_y,px_per_m,facing,state,1200,255,axles,50,profile,side,front,
           ['fdf9e9','cfd2d4','8799a4',teal],'717b84')
    from ._bigveh import Projection
    v=Projection((state or {}).get('view')=='3/4',1200)
    with _save(c):
        c.translate(x,ground_y)
        c.scale(px_per_m*facing/100,px_per_m/100)
        if v.three:
            v.strip(c,(260,-322),(739,-322),38,217,'f7f4e9',steel_color)
            v.strip(c,(739,-322),(759,-298),38,217,'adb7bd',steel_color)
        with v.plane(c,38):
            P(c,[(241,-298),(260,-322),(739,-322),(759,-298)],metal(-322,33),steel_color)
            for x in range(278,722,12):
                B(c,x,-315,6,12,1,trim)
