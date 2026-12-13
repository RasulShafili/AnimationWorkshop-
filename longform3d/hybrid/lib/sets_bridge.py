"""River crossing with deck joints aligned above the stone piers."""
import math
import random

import bpy
import lib3d as L
from mathutils import Matrix, Vector
from set_tools import area, beam, box, label

TOP = 4.35
EDGE = 3.65
PIERS = (-9, -3, 3, 9)
STONE = ('a2a197', '95988f', 'b2ada0', 'a5a89e')


def railing(x0, x1, y):
    length = x1-x0
    for z in (.48, .98):
        box('railing', (length,.095,.092), ((x0+x1)/2,y,TOP+z), '82908a')
    for i in range(math.ceil(length/1.5)+1):
        x = x0+length*i/math.ceil(length/1.5)
        box('rail stanchion', (.14,.14,1.10), (x,y,TOP+.55), '6e7c78')


def tree(x, y, z, h, k):
    trunk = L.mat('766457')
    L.cyl(h*.052,h*.78,(x,y,z+h*.39),trunk,verts=12,name='riverbank trunk')
    for dx,dy,dz,r,color in ((0,0,.91,.32,'859e75'),(-.18,.04,.72,.23,'75946f'),
                            (.17,.08,.77,.26,'91a980'),(.01,-.15,.73,.22,'7e9c71')):
        L.sph(r*h,(x+dx*h,y+dy*h,z+dz*h),L.mat(color,.9),
              scale=(1,1,.87),seg=16,name=f'canopy {k}')


REAR_AXLE = -2.82
FRONT_AXLE = 4.28
TIRE = .51
FLOOR = 1.36
BLACK = '303039'


def wheel(x, y, dual=False):
    L.cyl(TIRE,.265,(x,y,TIRE),L.mat('363641'),rot=(math.pi/2,0,0),name='tire')
    outer = y + math.copysign(.137,y)
    for radius, width, distance, color in ((.29,.022,0,'676870'),(.225,.024,.016,'b2b1ab'),
                                           (.095,.032,.034,'777a81')):
        L.cyl(radius,width,(x,outer+math.copysign(distance,y),TIRE),L.mat(color),
              rot=(math.pi/2,0,0),name='wheel hub')
    if dual:
        L.cyl(TIRE,.26,(x,y-math.copysign(.29,y),TIRE),L.mat('363641'),
              rot=(math.pi/2,0,0),name='inner rear tire')


def bus(position, heading, pitch, roll=0, *, skirt=True):
    before = set(bpy.data.objects)
    yellow = 'eba81d'
    box('passenger lower body',(9.86,2.50,1.91-FLOOR),(-1.04,0,(FLOOR+1.91)/2),yellow,.045)
    box('passenger cabin',(9.86,2.50,1.17),(-1.04,0,2.495),yellow,.056)
    box('rounded roof',(9.95,2.54,.24),(-1.04,0,3.18),'f5c64e',.113)
    # The skirts are split around the wheel openings. The hanging chassis
    # carries the body on the deck lip while the rear tire pair bears on the road.
    for y in (-1.23,1.23):
        panels = [(-5.94,-3.39,.83),(-2.25,-.60,.90)]
        if skirt:
            panels.append((-.60,3.85,.90))
        for left,right,bottom in panels:
            box('rear skirt',(right-left,.095,FLOOR-bottom+.04),
                ((left+right)/2,y,(bottom+FLOOR+.04)/2),yellow,.021)
        side = math.copysign(1,y)
        for x in (-5.38,-4.41,-3.44,-2.47,-1.50,-.53,.44,1.41,2.38,3.34):
            if y<0 and x in (1.41,2.38):
                continue
            box('window gasket',(.88,.055,.85),(x,side*1.254,2.47),BLACK,.034)
            box('bus side glass',(.782,.026,.755),(x,side*1.285,2.47),'95bfcd',.027)
            box('window sash',(.79,.019,.031),(x,side*1.302,2.48),'57575a',.006)
            box('glass glint',(.63,.008,.032),(x,side*1.303,2.77),'c4dce0',.004)
        for z in (1.40,1.56,1.93):
            box('black rub rail',(9.75,.063,.053),(-1.05,side*1.273,z),BLACK,.012)
        label('PINEWOOD SCHOOL DISTRICT',(-1.95,side*1.31,1.73),.128,
              rot=(math.pi/2,0,0 if y<0 else math.pi))
        wheel(REAR_AXLE,side*1.06,dual=True)
        wheel(FRONT_AXLE,side*.99)
        beam('mirror arm',(4.01,side*1.05,1.86),(4.54,side*1.48,2.19),.038,.038,BLACK)
        box('mirror casing',(.15,.095,.27),(4.54,side*1.48,2.19),BLACK,.037)
        box('mirror glass',(.022,.072,.212),(4.466,side*1.48,2.19),'a5b4bc',.009)
    for x in (1.73,2.18):
        box('folding entry door',(.42,.085,1.49),(x,-1.327,2.02),BLACK,.023)
        for z in (1.60,2.36):
            box('entry door glass',(.32,.033,.61),(x,-1.379,z),'8bb1bf',.017)
    box('stop arm bracket',(.27,.11,.12),(.39,1.34,1.87),BLACK)
    L.cyl(.251,.052,(.08,1.365,1.87),L.mat('efe3cd'),rot=(math.pi/2,0,math.pi/8),
          verts=8,name='stop sign border')
    L.cyl(.227,.054,(.08,1.38,1.87),L.mat('c74d42'),rot=(math.pi/2,0,math.pi/8),
          verts=8,name='folded stop arm')
    label('STOP',(.08,1.411,1.87),.107,'ffffff',rot=(math.pi/2,0,math.pi))
    box('windshield gasket',(.099,2.19,.81),(3.917,0,2.44),BLACK,.045)
    for y in (-.538,.538):
        box('split windshield',(.06,1.017,.717),(3.96,y,2.44),'95bfcd',.040)
    box('engine hood',(2.045,1.70,.57),(4.96,0,1.54),yellow,.135)
    for y in (-.99,.99):
        box('front fender',(1.00,.48,.24),(4.31,y,1.12),yellow,.05)
        box('front wing',(1.03,.49,.53),(5.46,y,1.31),yellow,.106)
        box('headlight bezel',(.061,.30,.24),(5.99,y,1.40),BLACK,.036)
        box('headlight',(.063,.239,.177),(6.009,y,1.40),'f9e4b6',.031)
        for z in (1.16,1.53):
            box('rear lamp',(.075,.23,.19),(-6.005,y,z),'ba4e42',.051)
    box('grille',(.078,1.27,.43),(5.989,0,1.51),BLACK,.034)
    for z in (1.36,1.43,1.50,1.57,1.64):
        box('grille louver',(.025,1.12,.017),(6.039,0,z),'84838b',.005)
    for x in (-6.02,5.99):
        box('black bumper',(.25,2.53,.23),(x,0,.79),BLACK,.042)
    box('emergency door',(.066,1.05,1.90),(-5.995,0,1.98),'cf8e22',.045)
    box('emergency window seal',(.071,.84,.76),(-6.036,0,2.34),BLACK,.038)
    box('emergency window',(.045,.75,.67),(-6.078,0,2.34),'92bccb',.032)
    box('emergency latch',(.052,.16,.055),(-6.065,.47,1.67),BLACK)
    label('EMERGENCY DOOR',(-6.038,0,1.84),.082,BLACK,rot=(math.pi/2,0,-math.pi/2))
    for x,sign in ((3.97,1),(-6.033,-1)):
        box('school bus header',(.045,1.44,.243),(x,0,2.978),BLACK,.020)
        label('SCHOOL BUS',(x+sign*.028,0,2.978),.172,'ffdc61',rot=(math.pi/2,0,sign*math.pi/2))
        for y in (-1.024,-.794,.794,1.024):
            L.cyl(.086,.040,(x,y,2.98),L.mat('af473a' if abs(y)>.9 else 'f2a53b'),
                  rot=(0,math.pi/2,0),name='warning light')
    box('underside crossmember',(.25,2.46,.16),(.68,0,FLOOR-.049),BLACK,.012)
    root = bpy.data.objects.new('School bus pivot',None)
    bpy.context.scene.collection.objects.link(root)
    for obj in set(bpy.data.objects)-before-{root}:
        obj.parent = root
    root.matrix_world = (Matrix.Translation(Vector(position)) @ Matrix.Rotation(heading,4,'Z')
                         @ Matrix.Rotation(pitch,4,'Y') @ Matrix.Rotation(roll,4,'X'))
    return root


def town():
    for x in (-18,18):
        box('approach road',(12,7.0,.22),(x,0,TOP-.11),'777b78')
        box('approach line',(9.0,.10,.012),(x,0,TOP+.008),'e2c784')
        for i in range(4):
            xx = x+(i-1.5)*3.3
            y = 10 + (i%2)*3.5
            color = ('dfc4a5','d0a395','b1bcb1','d5c9ad')[i]
            box('town house',(2.72,2.47,2.45),(xx,y,TOP+1.22),color,.055)
            roof = box('roof left',(1.71,2.77,.13),(xx-.69,y,TOP+2.77),'865f57')
            roof.rotation_euler.y = -.45
            roof = box('roof right',(1.71,2.77,.13),(xx+.69,y,TOP+2.77),'865f57')
            roof.rotation_euler.y = .45
            for dx in (-.73,.73):
                box('house window',(.49,.07,.62),(xx+dx,y-1.25,TOP+1.43),'829c9d')
            box('house door',(.53,.07,1.24),(xx,y-1.25,TOP+.62),'8c7062')
    box('distant road extension',(25,7.0,.22),(36.45,0,TOP-.11),'777b78')
    for offset in (0,7.3,14.6):
        fire_engine(offset)


def fire_engine(offset):
    box('fire engine red body',(6.2,2.20,1.72),(20.24+offset,-1.72,TOP+1.38),'a64d44',.12)
    box('fire engine cab',(2.22,2.22,1.17),(17.7+offset,-1.72,TOP+1.75),'b55d52',.09)
    for x in (18.64,21.9):
        for y in (-2.64,-.80):
            L.cyl(.45,.34,(x+offset,y,TOP+.45),L.mat('3f4244'),rot=(math.pi/2,0,0),name='fire engine wheel')
    box('fire engine windshield',(.10,1.93,.55),(16.58+offset,-1.72,TOP+1.97),'8ca6a9')
    for x in (19.57,20.76,21.95):
        box('fire engine compartment',(1.00,.055,.94),(x+offset,-2.85,TOP+1.43),'a9a49b')
    box('fire engine light bar',(.31,1.76,.10),(17.67+offset,-1.72,TOP+2.41),'d26d5d')


def splash(x,y):
    rng = random.Random(81)
    for dx,dy,h,lean in ((-.45,0,6.45,-.12),(.31,.32,5.4,.14),(.85,-.25,3.5,.27)):
        plume = L.sph(.31,(x+dx,y+dy,h*.41),L.mat('eff6ef',.45),
                      scale=(.95,.74,h*1.66),seg=18,name='splash crown')
        plume.rotation_euler.y = lean
        L.sph(.11,(x+dx+h*lean,y+dy,h+.12),L.mat('dceae6'),seg=12,name='crest spray')
    for i in range(30):
        a = rng.uniform(0,math.tau)
        r = rng.uniform(.6,3.5)
        h = rng.uniform(.7,4.6)*(1-r/6)
        obj = L.sph(.30,(x+math.cos(a)*r,y+math.sin(a)*r,.08+h*.47),
                    L.mat(rng.choice(('c1ddd9','a9d2d4','e0eae4')),.43),
                    scale=(.81,.9,max(1,h*1.7)),seg=12,name='splash plume')
        obj.rotation_euler.x = -.38*math.sin(a)
        obj.rotation_euler.y = .38*math.cos(a)
        L.sph(.11,(x+math.cos(a)*r*1.18,y+math.sin(a)*r*1.18,.12+h),
              L.mat('d1e5e1'),seg=10,name='spray droplet')
    for r in (1.0,1.55,2.11,2.9,3.65):
        bpy.ops.mesh.primitive_torus_add(major_radius=r,minor_radius=.031,
                                        major_segments=40,minor_segments=8,location=(x,y,.023))
        bpy.context.object.name = 'foam ring'
        bpy.context.object.scale.y = .74
        bpy.context.object.data.materials.append(L.mat('e3eeea',.4))


def build(variant='normal', tod='day', tilt=19, **options):
    if options or variant not in ('normal','hanging','fallen'):
        raise ValueError(f'Unknown bridge variant or options: {variant}, {options}')
    night = tod == 'night'
    L.world(L.hexc('283650' if night else 'b6cedb'), .87)
    box('river',(35,310,.24),(0,0,-.12),'739fa6',.02)
    rng = random.Random(5)
    for i in range(98):
        width = rng.uniform(.35,2.0)
        x,y = rng.uniform(-11.5,11.5),rng.uniform(-36,44)
        L.sph(1,(x,y,-.019),L.mat(rng.choice(('7aa6ad','7ca7ad','82abb0')),.64),
              scale=(width*.50,rng.uniform(.12,.21),.030),seg=12,name='river ripple')
    for side in (-1,1):
        box('river bank',(146,300,TOP+.4),(side*85,2,(TOP-.4)/2),'a5ab82',.19)
        # An inclined cut bank joins the floodplain to the water surface.
        profile = [(side*9.87,.02),(side*10.56,.51),(side*11.34,2.19),(side*12.04,TOP)]
        mesh = bpy.data.meshes.new('cut bank')
        vertices = [(x,y,z) for x,z in profile for y in (-148,152)]
        faces = [(2*i,2*i+1,2*i+3,2*i+2) for i in range(3)]
        mesh.from_pydata(vertices,[],faces if side<0 else [tuple(reversed(f)) for f in faces])
        for color in ('a7a183','a89b81','929e7e'):
            mesh.materials.append(L.mat(color,.88))
        for polygon in mesh.polygons:
            polygon.material_index = polygon.index
        bank = bpy.data.objects.new('cut bank',mesh)
        bpy.context.scene.collection.objects.link(bank)
        for k in range(15):
            xx = side*rng.uniform(13.3,27)
            yy = rng.choice((rng.uniform(-29,-4.8),rng.uniform(6.4,37)))
            if abs(xx)<20 and 7.5<yy<16.0:
                continue
            tree(xx,yy,TOP,rng.uniform(2.1,4.4),k)
    for x,y,sx,sy,h,color in (
            (-31,39,19,15,7,'98a883'),(32,48,19,20,9,'9fac88'),
            (-37,-40,22,19,8,'a1ad8a'),(40,-39,24,18,10,'a5ad87'),
            (-28,72,20,18,13,'9aab91'),(28,-69,20,19,11,'a0ac89')):
        L.sph(1,(x,y,TOP-.35),L.mat(color,.95),scale=(sx,sy,h),seg=24,name='distant low hill')
    for i, x in enumerate(PIERS):
        box('pier foundation',(1.64,7.78,.67),(x,0,.21),'85897f',.08)
        for row in range(6):
            for j in range(7):
                box('stone pier block',(1.26,.991,.58),(x,(j-3)*1.015,.53+row*.57),
                    STONE[(j+row*3+i)%len(STONE)],.055)
        box('pier capital',(1.62,7.73,.32),(x,0,3.85),'aea99c',.045)
        box('transverse pier band',(1.26,7.38,.027),(x,0,TOP+.012),'bbb8ad',.003)
        for dx in (-.65,.65):
            box('deck joint',( .033,7.27,.006),(x+dx,0,TOP+.013),'777d79',.002)
    box('concrete deck',(24,7.42,.39),(0,0,TOP-.195),'919690',.035)
    for x in range(-11,12,2):
        box('faded centreline',(.75,.076,.008),(x,0,TOP+.026),'dac186',.003)
    railing(-12,12,-EDGE)
    if variant=='normal':
        railing(-12,12,EDGE)
        bus((.7,.96,TOP),0,0)
    else:
        railing(-12,1.72,EDGE)
        railing(5.82,12,EDGE)
        for x, direction in ((1.72,1),(5.82,-1)):
            for height in (.48,.98):
                corner = (x+direction*.35,EDGE+.16,TOP+height-.10)
                beam('bent torn railing',(x,EDGE,TOP+height),corner,.094,.093,'7d8883')
                beam('torn rail tip',corner,(x+direction*.51,EDGE+.49,TOP+height-.36),
                     .090,.085,'7d8883')
        if variant=='hanging':
            if not 0 <= tilt <= 20:
                raise ValueError('Bridge tilt must be 0–20 degrees')
            pitch = math.radians(tilt)
            heading = math.radians(84)
            # Tire tangency and crossmember contact are solved independently.
            pivot_z = TOP + TIRE*(1-math.cos(pitch)) + REAR_AXLE*math.sin(pitch)
            # At shallow angles, move the contact forward to keep 55% on deck.
            lip_x = .83 + .012*max(0, 17-tilt)
            underside = (TOP-pivot_z+lip_x*math.sin(pitch))/math.cos(pitch)
            # The variable position of the contact pad models where the
            # broken deck edge bears on the underside at the chosen tilt.
            side = -1.23
            edge_y = 3.71
            y = edge_y - math.sin(heading)*(lip_x*math.cos(pitch)+underside*math.sin(pitch)) - math.cos(heading)*side
            root = bus((3.72,y,pivot_z),heading,pitch,skirt=False)
            pad = next(obj for obj in root.children if obj.name.startswith('underside crossmember'))
            pad.location.x = lip_x+.125
            pad.location.z = underside+.08
        else:
            bus((4.05,7.2,-1.92),math.radians(84),math.radians(67),.14)
            splash(4.05,7.45)
    town()
    box('crowd turnout',(6,3.0,.057),(-15,-5.2,TOP+.023),'b3ad99')
    for x in (-17.35,-12.95):
        box('bank bollard',(.21,.21,.79),(x,-6.37,TOP+.42),'7e847a')
    for y in (-7.05,-3.91):
        for x in (-17.95,-16.57,-15.19,-13.81,-12.43):
            box('crowd fence post',(.085,.085,.82),(x,y,TOP+.42),'776d60')
        for z in (.36,.73):
            box('crowd fence rail',(5.56,.061,.062),(-15.19,y,TOP+z),'887d68')
    for x,y in ((-18.4,-4.0),(-12.4,4.45),(12.4,4.45),(18.9,4.35)):
        L.cyl(.052,2.96,(x,y,TOP+1.48),L.mat('555b58'),verts=12,name='streetlamp post')
        beam('streetlamp arm',(x,y,TOP+2.89),(x,y-.53,TOP+2.89),.053,.053,'555b58')
        box('streetlamp head',(.23,.34,.14),(x,y-.48,TOP+2.82),'6a6b61')
        box('streetlamp lens',(.18,.28,.028),(x,y-.48,TOP+2.734),'f4d9a2')
    for x,y,title in ((-12.85,4.10,'RIVER BRIDGE'),(14.1,3.88,'SLOW')):
        L.cyl(.045,1.62,(x,y,TOP+.81),L.mat('777e76'),verts=12,name='road sign post')
        box('road sign',(.94,.082,.34),(x,y,TOP+1.55),'e8c47e')
        label(title,(x,y-.045,TOP+1.55),.106,'4e4d4b')
    if night:
        area('moon wash',(-10,-8,19),(1,1,0),3400,(.42,.55,1),16)
        area('warm rescue pool',(10,3,11),(3,0,TOP),2400,(1,.67,.38),6)
    else:
        sun = bpy.data.lights.new('warm afternoon','SUN')
        sun.energy,sun.angle,sun.color = 1.85,.08,(1,.88,.75)
        obj = bpy.data.objects.new('warm afternoon',sun)
        bpy.context.scene.collection.objects.link(obj)
        obj.rotation_euler = (.45,-.54,-.36)
        area('river sky bounce',(-5,-6,16),(0,0,TOP),1800,(.75,.84,1),18)
    marks = {'hero':(-3,-2.00,TOP+.026),'adult':(3,-1.7,TOP+.026),
             'crowd':(-15,-5.0,TOP+.052)}
    marks.update({f'pier_{i+1}':(x,-2.1,TOP+.026) for i,x in enumerate(PIERS)})
    if variant=='hanging':
        marks['bumper_seat'] = tuple(root.matrix_world @ Vector((-6.11,0,.905)))
    return marks
