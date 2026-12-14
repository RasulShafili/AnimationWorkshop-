"""Compact panel van. The cargo door tracks rearward outside the wheel arch."""
from ._bigveh import (B,O,L,P,G,ink,trim,metal,window,handle,lamp,label,mirror,
                      chassis,windscreen,fascia,render,Projection,glass,_save,_rect)

meta=dict(name='Delivery van',size_m=(5,2.17),width_m=1.94,views=('side','3/4'),
          anchor='middle of near ground line',
          contacts=dict(tyres=((-1.58,0),(1.6,0)),driver_seat=(.97,1.04),
                        door=(-.38,.5),door_handle=(.08,1.24),cab_handle=(.54,1.24)),
          animatable=dict(door_open=(0,1),wheel_angle='radians',lights_on=(False,True)))
edge='99432d'
orange='ec7135'
profile=[(19,-217),(327,-217),(353,-207),(419,-133),(479,-115),(495,-94),(495,-27)]
axles=(92,410)


def panel(c,x,w,bottom=-81):
    B(c,x,-202,w,202+bottom,6,G(-202,-57,'fffdf1','f3eee6','d6d2cd'),'908786',1.2)
    B(c,x+6,-194,w-12,57,5,'ddd7d0','b8aaa0',1)
    B(c,x+7,-192,w-14,55,5,G(-193,-137,'eee8e1','faf7ed'))
    B(c,x+1,-112,w-2,113+bottom,3,G(-112,-58,'ff984e','dc5428'),edge,1)
    B(c,x+2,-109,w-4,3,1,'ffbf72')


def side(c,d,s):
    P(c,[(4,-33),(4,-188),(4,-208,9,-217,19,-217),*profile[1:-1],
         (495,-35),(486,-27),(14,-27)],G(-217,-27,'fffef6','f5eee5','b2afb4'),'877d7b',1.6)
    L(c,[(19,-212),(323,-212),(348,-205)],'ffffff',3)
    B(c,7,-113,488,83,6,G(-113,-30,'ff9943','e85c25','bc452a'),edge,1.5)
    B(c,11,-39,467,11,3,trim,ink)
    panel(c,16,119)
    B(c,17,-133,140,5,2,trim,'a39998')
    B(c,20,-132,135,1,0,'dacfc6')
    P(c,[(290,-202),(335,-202),(350,-198),(403,-134),(377,-103),(358,-43),
         (290,-43)],'ffffff0d','89746f',1.3)
    P(c,[(297,-137),(297,-191),(297,-197,301,-198,306,-198),(333,-198),
         (344,-195),(393,-137)],ink,ink,2)
    P(c,[(301,-141),(301,-193),(335,-193),(342,-190),(383,-141)],
      glass(-194,55),'95a9b0')
    P(c,[(308,-141),(330,-193),(341,-191),(320,-141)],'e3fbff42')
    B(c,302,-166,11,25,3,trim,ink)
    L(c,[(364,-143),(374,-154)],ink,3)
    L(c,[(370,-147),(377,-141)],ink,3)
    handle(c,295,-127)
    for y in (-116,-54):
        B(c,360,y,6,4,1,metal(y,4),edge)
    L(c,[(354,-198),(409,-135),(417,-134)],ink,4)
    B(c,459,-103,35,15,4,metal(-103,15),edge,1.6)
    B(c,470,-101,22,6,2,'fff9ce')
    lamp(c,460,-101,8,11)
    lamp(c,4,-142,10,47,True)
    B(c,5,-119,8,6,1,'fff4d6')
    for u in (0,454):
        B(c,u,-53,46,26,5,G(-53,-27,'73707c',ink),ink,1.5)
        B(c,u+4,-50,38,3,1,'99949b')
    chassis(c,axles,34,-28,edge,'ffac64')
    mirror(c,388,-145)
    B(c,146,-201,133,150,5,ink,edge,1.2)
    B(c,150,-197,125,144,2,G(-197,-68,'34323f','666578'))
    P(c,[(150,-197),(176,-186),(176,-76),(150,-54)],'424251')
    B(c,176,-186,99,110,1,G(-186,-76,'464552','767382'),ink)
    B(c,176,-146,99,7,1,metal(-146,7),ink)
    P(c,[(176,-76),(275,-76),(275,-53),(150,-53)],G(-76,-53,'89838a','b4a9a2'),ink)
    # Taped carton, on the load deck.
    P(c,[(185,-65),(185,-110),(201,-118),(201,-73)],'a86339','75452e')
    P(c,[(185,-110),(201,-118),(255,-118),(239,-110)],'f6cd89','975f3b')
    B(c,185,-110,54,45,1,G(-110,-65,'edb96f','c3874e'),'76492e')
    P(c,[(239,-110),(255,-118),(255,-73),(239,-65)],'a56439','79462d')
    P(c,[(207,-98),(207,-110),(223,-118),(233,-118),(217,-110),(217,-98)],'ffe3a2')
    B(c,218,-85,16,12,1,'fff6dc')
    for j in range(221,233,2):
        B(c,j,-83,1,6,0,trim)
    B(c,148,-55,129,5,1,metal(-55,5),ink)


def slider(c,x):
    panel(c,x,137,-50)
    B(c,x+5,-61,127,5,2,'bf4b26')
    handle(c,x+105,-127)
    for y in (-188,-91):
        B(c,x-3,y,8,5,1,metal(y,5),trim)
        O(c,x+1,y+2,1,1,ink)


def front(c,v,d,s):
    windscreen(c,v,355,-205,.89,194,71)
    with v.plane(c,front=495):
        B(c,0,-96,194,69,3,G(-96,-27,orange,edge))
    fascia(c,v,495,194,-96,69,s.get('lights_on'))


def draw(c,x,ground_y,px_per_m,facing=1,state=None):
    render(c,x,ground_y,px_per_m,facing,state,500,194,axles,34,profile,side,front,
           ['fffdf0','ede6df','aba7ac','fff7eb','c8c1be',orange],'908686')

    s=state or {}
    t=max(0,min(1,s.get('door_open',0)))
    v=Projection(s.get('view')=='3/4',500)
    u=144-128*t
    z=-11*min(1,6*t)
    with _save(c):
        c.translate(x,ground_y)
        c.scale(facing*px_per_m/100,px_per_m/100)
        if v.three and t:
            v.strip(c,(u+136,-199),(u+136,-52),z,0,'995640',edge)
            v.strip(c,(u+3,-201),(u+135,-201),z,0,'fff9ee','908686')
        with v.plane(c,z):
            slider(c,u)
            if t:
                L(c,[(u+135,-196),(u+135,-55)],'915948',1.5)
