"""One family house. The front wall is open for the camera."""
import math
import random

import bpy
import lib3d as L
import sets3d as S
from set_tools import area, beam, box, label

CREAM = 'f0e7d6'
WOOD = 'ae7856'
INK = '3e414e'
UP = 2.85


def shell(x, z, walls, floor, hole=False):
    # 5.6 × 7 m, open toward -Y. The cut floor is directly above the table.
    if hole:
        for w, d, xx, yy in ((2.03, 7, -1.785, -.9), (2.03, 7, 1.785, -.9),
                              (1.54, 4.4, 0, -2.2), (1.54, 1.15, 0, 2.025)):
            box('floor slab', (w, d, .17), (x+xx, yy, z-.085), floor, 0)
    else:
        box('floor slab', (5.6, 7, .17), (x, -.9, z-.085), floor, 0)
    box('back wall', (5.6, .12, 2.68), (x, 2.66, z+1.34), walls, 0)
    for side in (-2.83, 2.83):
        box('side wall', (.10, 7, 2.68), (x+side, -.9, z+1.34), walls, 0)
        box('skirting', (.025, 7, .10), (x+side*.98, -.9, z+.05), CREAM, 0)
    box('back skirting', (5.6, .035, .10), (x, 2.58, z+.05), CREAM, 0)
    # A damaged kitchen shares the bedroom slab and its opening.
    if z != 0 or x != 0:
        box('ceiling', (5.7, 7.15, .12), (x, -.9, z+2.74), CREAM, 0)


def window(x, z, night):
    box('window sky', (1.47, .025, .93), (x, 2.559, z),
        '263653' if night else 'a0cbe0', .012)
    for dx, dz, r in ((-.47, -.29, .23), (.48, -.33, .19), (.27, -.40, .19)):
        L.sph(r, (x+dx, 2.536, z+dz), L.mat('374b5a' if night else '94b783'),
              scale=(1, .055, .58), seg=16, name='view outside')
    for dx in (-.75, 0, .75):
        box('window mullion', (.046, .075, 1.0), (x+dx, 2.52, z), CREAM)
    for dz in (-.49, .49):
        box('window frame', (1.55, .10, .053), (x, 2.51, z+dz), CREAM)
    box('window sill', (1.64, .20, .06), (x, 2.48, z-.53), CREAM)


def door(x, z):
    box('door casing', (.99, .055, 2.17), (x, 2.56, z+1.085), CREAM)
    box('door', (.88, .055, 2.08), (x, 2.515, z+1.04), WOOD)
    for h in (.50, 1.55):
        box('door panel', (.68, .018, .74), (x, 2.48, z+h), 'bf916b')
    L.sph(.035, (x-.33, 2.43, z+1.01), L.mat('d1b276', metal=.5), seg=16)


def lights(x, z, night, pool, *, warm_height=2.38):
    if night:
        area('navy fill', (x, -.9, z+2.53), (x, .7, z), 68, (.29, .46, 1), 4.2)
        area('warm pool', (x+pool[0], pool[1], z+warm_height), (x+pool[0], pool[1]-.3, z),
             85, (1, .64, .34), .85)
    else:
        area('warm window wash', (x+.6, 1.98, z+2.5), (x-1.2, -.6, z+.1),
             165, (1, .86, .70), 2.7)
        area('soft interior fill', (x-.4, -2, z+2.52), (x, 1.1, z+.9),
             175, (1, .96, .89), 4.2)


def broken_debris(z, seed, dust=True):
    rng = random.Random(seed)
    for i in range(11):
        obj = box('wood splinter', (rng.uniform(.07,.29), .055, .024),
                  (rng.uniform(-.72,.72), rng.uniform(.1,1.4), z+.015), WOOD, .004)
        obj.rotation_euler.z = rng.uniform(-math.pi, math.pi)
    if dust:
        for i in range(23):
            radius = rng.uniform(.008, .026)
            L.sph(radius, (rng.uniform(-.64,.64), rng.uniform(.23,1.22),
                           z+rng.uniform(-.35,.54)), L.mat('c2a48a', .98),
                  scale=(1, .8, .67), seg=8, name='airborne sawdust')


def bedroom(night, broken):
    z = UP
    window(-.44, z+1.78, night)
    door(2.14, z)
    box('bed frame', (1.14, 2.04, .24), (-2.09,.97,z+.16), WOOD, .055)
    box('headboard', (1.14,.12,.9), (-2.09,1.98,z+.45), WOOD, .05)
    box('mattress', (1.08,1.91,.19), (-2.09,.96,z+.34), CREAM, .078)
    box('quilt', (1.10,1.24,.11), (-2.09,.64,z+.46), 'c27766', .047)
    for yy in (.18,.44,.70,.96):
        box('quilt seam', (1.02,.024,.009), (-2.09,yy,z+.514), 'd8967b', .004)
    box('pillow', (.74,.44,.14), (-2.09,1.61,z+.49), 'fbf0d4', .062)
    S.poster(-2.09,2.566,z+1.65,.63,.79,7)
    S.poster(-1.50,2.565,z+2.13,.35,.42,12)
    box('desk top', (1.24,.57,.065), (.73,2.20,z+.75), WOOD)
    for xx in (.18,1.28):
        for yy in (1.98,2.42):
            box('desk leg', (.06,.06,.72), (xx,yy,z+.36), WOOD)
    L.chair((1.17,1.46,z), 90)
    S.shelf(1.15,2.4,z+1.25,w=.86,h=1.06,d=.30,rows=3)
    box('notebook', (.23,.29,.02), (.52,2.0,z+.795), 'e5ad63', .007)
    S.plant(.99,2.23,z+.784,.28)
    S.lamp(-2.45,-.52,z,1.40)
    box('woven rug', (2.07,1.27,.018), (-.36,-1.04,z+.009), '719d91', .013)
    for yy in (-1.56,-.52):
        box('rug border', (1.97,.04,.006), (-.36,yy,z+.02), 'dbc49a', .003)
    S.plant(2.34,-1.6,z,.66)
    for x in (-1.24,.39):
        for i in range(6):
            box('curtain fold', (.056,.079,1.17), (x+(i-2.5)*.049,2.41-(i%2)*.022,z+1.77),
                ('d7ab80','e1b78e')[i%2],.023)
    beam('curtain rod',(-1.46,2.42,z+2.38),(.59,2.42,z+2.38),.028,.028,WOOD)
    for x, h, w, d in ((-2.09,1.65,.63,.79),(-1.50,2.13,.35,.42)):
        box('poster backing frame',(w+.065,.034,d+.065),(x,2.591,z+h),WOOD,.008)
    S.wall_clock(1.49,2.55,z+2.47,.109)
    S.lamp(.32,2.19,z+.784,.31,'f4c78f')
    L.cyl(.24,.069,(-.33,.23,z+2.65),L.mat(CREAM),name='ceiling light base')
    L.sph(.205,(-.33,.23,z+2.60),L.mat('f8dfac',emit=.27 if night else .04),
          scale=(1,1,.26),name='ceiling light diffuser')
    for x in (-1.31,.59):
        box('rug side binding',(.037,1.04,.006),(x,-1.04,z+.020),'dbc49a',.003)
        for y in (-1.37,-.71):
            patch = box('woven rug diamond',(.11,.11,.006),(x+(.16 if x<0 else -.16),y,z+.020),
                        'b8c0a0',.003)
            patch.rotation_euler.z = math.pi/4
    for i in range(16):
        for y in (-1.69,-.39):
            box('rug fringe',(.019,.064,.009),(-1.30+i*.125,y,z+.006),'cdb797',.003)
    box('toy wagon',(.36,.23,.12),(-1.67,-.61,z+.105),'bc7159')
    for x in (-1.80,-1.54):
        for y in (-.731,-.489):
            L.cyl(.046,.034,(x,y,z+.046),L.mat(INK),rot=(math.pi/2,0,0),name='wagon wheel')
    for x,y,color in ((-1.57,-.85,'dfb269'),(-1.72,-.93,'9d9c7c'),(-1.55,-1.02,'be8b76')):
        box('wooden toy block',(.089,.087,.087),(x,y,z+.044),color,.009)
    box('laundry hamper',(.41,.39,.4),(2.42,.63,z+.20),'b99e7a',.046)
    for i,color in enumerate(('cec0a7','a78c91','a4ae94')):
        box('laundry',(.26,.27,.052),(2.41+i*.025,.62,z+.396+i*.032),color,.023)
    box('backpack hook plate',(.025,.35,.10),(2.763,1.19,z+1.72),WOOD)
    beam('backpack hook',(2.75,1.19,z+1.70),(2.67,1.19,z+1.75),.026,.026,INK)
    for x,color in ((.88,'c59578'),(1.14,'dfc48e')):
        L.cyl(.049,.11,(x,2.39,z+2.353),L.mat(color),name='shelf trinket jar')
    if broken:
        for a,b in (((-.79,.14,z-.05),(-.18,.49,z-.24)),
                    ((.78,1.16,z-.06),(.15,.84,z-.32)),
                    ((-.82,.83,z-.05),(-.47,1.34,z-.16))):
            beam('snapped joist', a,b,.15,.10,WOOD)
        broken_debris(z, 15)
    return {'hero':(-.36,-.94,z+.019), 'adult':(1.68,.26,z), 'rug_back':(-.23,-.49,z+.019),
            'desk_seat':(1.17,1.46,z+.47)}


def table(broken):
    if broken:
        for x, y, z, angle in ((-.46,.65,.30,-.47),(.48,.84,.42,.56)):
            top = box('broken tabletop', (.84,.94,.067), (x,y,z), WOOD)
            top.rotation_euler.y = angle
        for a,b in (((-.9,.29,.045),(-1.43,.43,.08)), ((.91,.35,.04),(1.32,.03,.045)),
                    ((.68,1.13,.02),(.72,1.10,.62)), ((-.52,1.11,.02),(-.41,1.10,.44))):
            beam('table leg',a,b,.083,.083,WOOD)
        broken_debris(0, 19)
    else:
        for i in range(5):
            box('Grandpa oak plank', (1.81,.183,.065), (0,.72+(i-2)*.185,.745),
                ('aa7450','b68156','ba855b')[i%3], .009)
        for xx in (-.79,.79):
            for yy in (.34,1.10):
                box('table leg', (.083,.083,.72), (xx,yy,.36), WOOD)
        box('table apron', (1.67,.055,.115), (0,.30,.67), WOOD)
        label('Grandpa built it', (0,.270,.674), .058, 'f4dfb3')
        for x in (-.48,.51):
            L.cyl(.115,.017,(x,.73,.788), L.mat(CREAM), name='plate')
        L.sph(.13,(0,.82,.82),L.mat('ab675b'),scale=(1,1,.37),seg=16,name='fruit bowl')
        for xx,col in ((-.05,'bf5751'),(.06,'c7ab5e')):
            L.sph(.059,(xx,.82,.885),L.mat(col),seg=16,name='apple')
    L.chair((-1.53,.68,0), 90)
    L.chair((1.48,.72,0), -90)


def kitchen(night, broken):
    window(.48,1.77,night)
    S.fridge(2.16,2.19)
    for x,z,w,h in ((2.03,1.50,.23,.20),(2.28,1.16,.19,.24)):
        box('fridge drawing paper', (w,.012,h), (x,1.812,z), 'faf0d7', .005)
        box('crayon house', (.071,.008,.061), (x,1.80,z-.022), '79a29a', .002)
        roof = box('crayon roof', (.059,.008,.059), (x,1.799,z+.025), 'c17563', .002)
        roof.rotation_euler.y = math.pi/4
        L.sph(.021,(x+.06,1.797,z+.054),L.mat('e6af61'),scale=(1,.3,1),seg=12)
    box('green base cabinetry', (2.35,.61,.86), (.19,2.24,.43), '819a83')
    box('stone worktop', (2.42,.64,.055), (.19,2.24,.89), CREAM)
    for xx in (-.57,.20,.97):
        box('cabinet door', (.71,.04,.69), (xx,1.912,.46), '9bb09a')
        box('cabinet pull', (.16,.039,.027), (xx,1.878,.68), 'd7b994')
    box('range body', (.74,.65,.9), (-1.43,2.20,.45), CREAM)
    box('oven glass', (.59,.036,.48), (-1.43,1.859,.43), INK)
    box('oven handle', (.52,.08,.037), (-1.43,1.813,.68), 'a9a8a2')
    for x in (-1.61,-1.25):
        for y in (2.05,2.35):
            L.cyl(.107,.023,(x,y,.91),L.mat(INK),name='burner')
    S.wall_clock(-1.35,2.55,1.90)
    S.plant(1.12,2.19,.923,.34)
    door(-2.25,0)
    table(broken)
    box('striped runner', (1.42,.64,.014), (.03,-1.13,.007), 'b38167', .01)
    return {'hero':(-.43,-.95,.014),'adult':(1.70,-.35,0),
            'table_seat':(1.48,.72,.47)}


def vessel_sink(x, y):
    # The counter closes the base. Concentric profiles shape the glazed rim
    # and the shallow interior so it reads as a basin from the overhead camera.
    profile = ((.17,.895),(.25,.918),(.28,.973),(.28,.992),(.25,.992),
               (.229,.964),(.166,.924),(.067,.913),(.019,.910))
    segments = 32
    vertices = [(x+radius*math.cos(angle),y+.68*radius*math.sin(angle),height)
                for radius,height in profile
                for angle in (math.tau*i/segments for i in range(segments))]
    faces = []
    for row in range(len(profile)-1):
        for i in range(segments):
            j = (i+1)%segments
            faces.append((row*segments+i,row*segments+j,(row+1)*segments+j,(row+1)*segments+i))
    mesh = bpy.data.meshes.new('ceramic sink profile')
    mesh.from_pydata(vertices,[],faces)
    mesh.materials.append(L.mat('f7efe4',.52))
    for face in mesh.polygons:
        face.use_smooth = True
    sink = bpy.data.objects.new('vessel sink',mesh)
    bpy.context.scene.collection.objects.link(sink)
    L.cyl(.020,.007,(x,y,.910),L.mat('7d8887',.4),name='sink drain')


def bathroom_details(x):
    box('toilet foot', (.31,.39,.31), (x-2.01,2.02,.17), CREAM,.10)
    L.sph(.22,(x-2.01,1.96,.35),L.mat(CREAM),scale=(.95,1.28,.60),name='toilet bowl')
    box('toilet lid', (.43,.54,.054), (x-2.01,1.94,.457), CREAM,.026)
    box('toilet tank', (.47,.23,.37), (x-2.01,2.28,.54), CREAM,.051)
    box('laundry basket', (.43,.40,.49), (x+2.24,.71,.245), 'ae9274',.070)
    for i in range(5):
        box('basket weave', (.37,.013,.019), (x+2.24,.506,.08+i*.079), 'ccb092',.005)
    L.cyl(.052,.117,(x+1.30,2.17,.955),L.mat('ba785e'),name='toothbrush cup')
    for dx,color in ((-.021,'d1ac70'),(.022,'8daa98')):
        beam('toothbrush',(x+1.30+dx,2.17,.972),(x+1.31+dx,2.16,1.098),.015,.016,color)
    box('bathroom shelf', (.59,.20,.055), (x+.05,2.51,1.30), CREAM)
    for dx,height,color in ((-.14,.21,'ae7763'),(.02,.15,'7eaba1'),(.18,.18,'dcac75')):
        L.cyl(.043,height,(x+.05+dx,2.48,1.327+height/2),L.mat(color),name='bath bottle')
        L.cyl(.027,.025,(x+.05+dx,2.48,1.34+height),L.mat(CREAM),name='bottle cap')


def bathroom(night, value, maximum, readout=True):
    x = 5.72
    window(x-1.7,1.97,night)
    door(x+2.17,0)
    for y in range(-4,3):
        for col in range(-2,3):
            box('ceramic floor tile', (1.092,.986,.012), (x+col*1.11,y+.09,.006),
                ('b9c6bd','c8d1c6')[(y+col)%2], .004)
    box('vanity', (1.15,.55,.82), (x+.83,2.28,.422), '72948b')
    box('vanity top', (1.23,.61,.07), (x+.83,2.26,.86), CREAM)
    vessel_sink(x+.83,2.23)
    beam('faucet riser',(x+.83,2.44,.90),(x+.83,2.44,1.05),.036,.036,'909b9d')
    beam('faucet neck',(x+.83,2.44,1.05),(x+.83,2.30,1.05),.036,.036,'909b9d')
    box('mirror frame', (.91,.055,.79), (x+.83,2.55,1.52), CREAM)
    box('mirror glass', (.82,.025,.70), (x+.83,2.506,1.52), 'a6c3c9')
    box('tub base', (1.83,.84,.39), (x-1.50,1.25,.207), 'e9e2d6', .105)
    box('tub basin', (1.59,.61,.028), (x-1.50,1.25,.405), 'a4c1c5', .013)
    for y in (.87,1.63):
        box('tub rim long', (1.82,.11,.14), (x-1.50,y,.447), CREAM, .044)
    for xx in (-2.35,-.65):
        box('tub rim end', (.13,.70,.14), (x+xx,1.25,.447), CREAM, .044)
    beam('towel rail',(x-2.43,2.46,1.32),(x-1.44,2.46,1.32),.036,.036,'a6a19b')
    box('folded towel', (.57,.08,.51), (x-2.0,2.43,1.09), 'ba7769', .037)
    box('bath mat', (.84,.61,.024), (x-1.31,.33,.024), '79a69d', .016)
    S.plant(x+1.83,1.7,.012,.52)
    bathroom_details(x)
    L.cyl(.26,.071,(x,-.47,.048),L.mat('708d87'),name='scale housing')
    L.cyl(.217,.012,(x,-.47,.089),L.mat(CREAM),name='analog dial')
    for i in range(31):
        a = math.radians(-135+270*i/30)
        tick = box('dial tick', (.006,.025 if i%5==0 else .010,.002),
                   (x+.188*math.sin(a),-.47+.188*math.cos(a),.097), INK, 0)
        tick.rotation_euler.z = -a
        if i%10==0:
            label(f'{maximum*i/30:g}',(x+.15*math.sin(a),-.47+.15*math.cos(a),.098),
                  .036,rot=(0,0,0))
    a = math.radians(-135+270*min(max(value/maximum,0),1))
    needle = box('dial needle', (.011,.147,.005),
                 (x+.069*math.sin(a),-.47+.069*math.cos(a),.103),'ae514b', .003)
    needle.rotation_euler.z = -a
    L.cyl(.015,.008,(x,-.47,.105),L.mat(INK),name='needle hub')
    label(f'{value:g} lb' if readout else 'lb',(x,-.568,.10),.045,rot=(0,0,0))
    return {'hero':(x+.53,-.32,.012),'adult':(x+1.46,.13,.012),
            'scale':(x,-.47,.093)}


def garage_details(x):
    # Bicycle lies along the back wall on two storage hooks.
    y = 2.28
    rear,front = x-1.18,x+.02
    z = 1.57
    for xx in (rear,front):
        bpy.ops.mesh.primitive_torus_add(major_radius=.31,minor_radius=.026,
            major_segments=36,minor_segments=8,location=(xx,y,z),rotation=(math.pi/2,0,0))
        wheel = bpy.context.object
        wheel.name = 'wall bicycle tire'
        wheel.data.materials.append(L.mat(INK))
        for k in range(8):
            a = k*math.tau/8
            beam('bike spoke',(xx,y,z),(xx+.30*math.cos(a),y,z+.30*math.sin(a)),.008,.008,'a1a6a4')
    crank,seat,stem = (x-.64,y,z-.03),(x-.80,y,z+.39),(x-.19,y,z+.36)
    for a,b in ((crank,seat),(seat,stem),(stem,crank),((rear,y,z),seat),((rear,y,z),crank),((front,y,z),stem)):
        beam('bike frame',a,b,.035,.038,'ac6151')
    for xx in (x-.84,x-.32):
        box('bike storage upright',(.046,.095,.49),(xx,2.51,2.14),'777e7e')
        beam('bike storage hook',(xx,2.51,1.98),(xx,2.27,1.94),.027,.029,'929995')
    box('bike saddle', (.22,.11,.047), (seat[0],y,seat[2]+.07), INK)
    beam('handlebar',stem,(x-.18,y-.16,z+.48),.029,.029,INK)
    for dx,r,h,color in ((1.41,.10,.18,'c89066'),(1.65,.087,.15,'78928c')):
        L.cyl(r,h,(x+dx,1.91,.955+h/2),L.mat(color),name='paint can')
        L.cyl(r+.006,.018,(x+dx,1.91,.955+h),L.mat('b8bab4'),name='paint lid')
    for dx,dy,h in ((1.90,1.83,.32),(2.22,1.78,.24)):
        box('storage carton', (.30,.35,h), (x+dx,dy,h/2), 'ae9075')
        box('carton tape', (.051,.35,.009), (x+dx,dy,h), 'dcc099',.003)
    for k in range(3):
        bpy.ops.mesh.primitive_torus_add(major_radius=.10+k*.017,minor_radius=.008,
            major_segments=24,minor_segments=6,location=(x-1.07,-.37,.015+k*.008))
        bpy.context.object.name = 'coiled extension cord'
        bpy.context.object.data.materials.append(L.mat('c17b55'))
    S.lamp(x-.73,.99,.073,.27,'e9be83')


def garage(night):
    x = -5.72
    for k in range(-2,3):
        box('roll-up door track', (.055,.095,2.27), (x+k*1.11,2.51,1.145), '858e93')
    for i in range(13):
        box('roll-up door slat', (4.51,.085,.162), (x,2.47,.20+i*.166), 'aab0af', .009)
    box('garage door bottom rail', (4.56,.12,.10), (x,2.41,.105), INK)
    S.shelf(x-1.93,1.93,w=1.10,h=1.50,d=.39,rows=3,seed=8)
    box('workbench top', (1.35,.55,.07), (x+1.81,1.88,.92), WOOD)
    for xx in (1.24,2.36):
        box('workbench leg', (.11,.42,.88), (x+xx,1.88,.44), '75675b')
    box('toolbox', (.39,.24,.20), (x+1.72,1.92,1.058), 'a74f45')
    box('tool pegboard', (1.13,.046,.54), (x+1.83,2.20,1.38), 'a38569')
    for i in range(5):
        xx = x+1.43+i*.18
        beam('tool handle',(xx,2.161,1.20),(xx,2.161,1.53),.035,.035,INK)
        box('tool head', (.13 if i%2 else .084,.057,.051), (xx,2.15,1.52), 'bbc0b9')
    box('camping mat', (.75,1.85,.072), (x-.43,.27,.036), '738b72', .034)
    box('sleeping pillow', (.59,.34,.13), (x-.43,.92,.134), 'd2b58b', .062)
    box('folded camping blanket', (.60,.58,.08), (x-.43,-.14,.108), 'a98771', .03)
    L.cyl(.066,.31,(x-.37,.1,2.52),L.mat(INK),name='pendant cord')
    L.sph(.082,(x-.37,.1,2.33),L.mat('ffe0a6',emit=.8 if night else .05),seg=20,name='bare bulb')
    L.cyl(.076,.019,(x+.22,-.39,.01),L.mat(CREAM),name='cupcake saucer')
    L.cyl(.042,.047,(x+.22,-.39,.041),L.mat('ae775b'),name='cupcake wrapper')
    L.sph(.045,(x+.22,-.39,.074),L.mat('e5a28c'),scale=(1,1,.6),seg=16,name='icing')
    L.cyl(.008,.061,(x+.22,-.39,.117),L.mat('d2a95d'),name='candle')
    L.sph(.011,(x+.22,-.39,.155),L.mat('ffb453',emit=2),scale=(.7,.7,1.65),seg=12,name='candle flame')
    garage_details(x)
    return {'hero':(x+.54,-.3,0),'adult':(x+1.67,.42,0),'mat_seat':(x-.43,.32,.073)}


def build(room, variant='normal', tod='day', scale_value=10, scale_max=300, scale_readout=True, **options):
    if options or room not in ('bedroom','kitchen','bathroom','garage'):
        raise ValueError(f'Unknown home set or options: {room}, {options}')
    if variant not in ('normal','broken') or (variant=='broken' and room not in ('bedroom','kitchen')):
        raise ValueError(f'Invalid variant {variant} for {room}')
    if scale_max <= 0:
        raise ValueError('Scale maximum must be positive')
    night = tod == 'night'
    broken = variant == 'broken'
    L.world(L.hexc('1d294c' if night else 'dde6ec'), .38)
    if room in ('bedroom','kitchen'):
        shell(0,0,'c9b695','aa7b58')
        shell(0,UP,'9eb8ca','a17a5d',broken)
        marks = {'kitchen_'+k:v for k,v in kitchen(night,broken).items()}
        marks.update({'bedroom_'+k:v for k,v in bedroom(night,broken).items()})
        lights(0,0,night,(.12,.56))
        lights(0,UP,night,(-1.65,.18))
    elif room == 'bathroom':
        shell(5.72,0,'a6bdb5','80948e')
        marks = {'bathroom_'+k:v for k,v in bathroom(night,scale_value,scale_max,scale_readout).items()}
        lights(5.72,0,night,(.73,1.24))
    else:
        shell(-5.72,0,'aea89d','898986')
        marks = {'garage_'+k:v for k,v in garage(night).items()}
        lights(-5.72,0,night,(-.37,.1),warm_height=2.20)
    marks.update({k.removeprefix(room+'_'):v for k,v in tuple(marks.items()) if k.startswith(room+'_')})
    return marks
