"""Side interactions. Pass asset modules and Luck cast keys or ifnlib.Ch objects.
All public anchors are in pixels. Internal contacts use metres, positive up.
"""
import math
from ..luck import lcast as cast
from .core import _save, _line, _path, _box, _oval, _grad

I = cast.I


def _actor(ch, height):
    if isinstance(ch, str):
        ch = cast.CAST[ch]
    return ch, height or (1.45 if ch.name in ('BEN','JAY','LILY') else 1.75)


def _name(asset):
    return asset.__name__.split('.')[-1]


def _person(c, ch, h, scale, d, x, *, seat=None, hands=(), yaw=1.12,
            pose=None, ankles=None, floor=0, lean=0, crown=None, garment=None, lap=False):
    """x and hands are in facing-local metres. Solve both limbs from the floor."""
    H = h*scale
    p = dict(expr='happy')
    p.update(pose or {})
    p.update(motion_yaw=d*yaw, lean=d*lean)
    if seat is not None:
        # Fold the lower hoodie behind the lap. Keep head, sleeves and
        # shoulders at full Hs. The standard seated crown is .873 H above
        # the rig origin, before applying root_y.
        crown=crown or .739*h
        p.update(sit=True, root_y=.873-crown/h, seat_contact=1)
    labels = ('l','r') if d>0 else ('r','l')
    def targets(points):
        return {side:(d*u/h,(floor-v)/h) for side,pt in zip(labels,points)
                if pt is not None for u,v in [pt]}
    if ankles:
        p['ankles']=targets(ankles)
    p['reach']=targets(hands)
    if lap:
        # Keep the stock arms tucked completely inside the jacket.
        # The overlay draws the foreshortened sleeves in front of it.
        p.update(arms_back=True,la=(0,0),ra=(0,0),reach={})
    camera=c.get_matrix()
    def overlay(ctx):
        if ch.name in ('MOM','DAD','HOST','VANCE'):
            cast.tailored_top(ctx,ch.name,ch,p)
        if garment:
            garment(ctx)
        cast.head_details(ctx,ch.name,p.get('face_yaw',d*yaw))
        if lap:
            # Return to floor space from the head overlay, preserving the
            # parent camera. Shoulders follow lean, elbows clear the lap.
            with _save(ctx):
                ctx.set_matrix(camera)
                ctx.translate(d*x*scale,0)
                hip_y=-(floor+crown-.64*h)*scale
                for i in (1,0):
                    side=1 if i else -1
                    shoulder=I._rotate_at((d*side*.038*H,hip_y-.305*H),(0,hip_y),d*lean)
                    tx,ty=hands[i]
                    hand=(d*tx*scale,-ty*scale)
                    elbow=(hand[0]-d*.124*H,-(seat+.067*h)*scale)
                    wrist=I._between(hand,elbow,.11)
                    I._sleeve(ctx,ch,shoulder,elbow,wrist,H,max(.65,.0042*H),not i)
                    I._mitten(ctx,ch,*hand,H,0)
    p['head_overlay']=overlay
    with _save(c):
        if seat is not None:
            c.new_path()
            c.rectangle((d*x-2*h)*scale,-(seat+2*h)*scale,4*H,1.98*H)
            c.clip()
        result=I.draw_char(c,ch,d*x*scale,-floor*scale,H,p,.24)
        if lap:
            result['hands']={side:(d*(x+tx)*scale,-ty*scale)
                             for side,(tx,ty) in zip(labels,hands)}
        return result


def _lap(c,ch,h,s,d,u,seat,floor,board):
    """Use the standing rig's two .162 H links. Reach a tread by
    bending at the knee, never by extending either segment."""
    link=.162*h
    hip_y=seat+.032*h
    drop=hip_y-floor-.0385*h
    with _save(c):
        c.scale(d*s,s)
        for sign in (1,-1):
            hx=u+sign*.057*h*math.cos(1.12)
            hip=(hx,-hip_y)
            if board:
                dx=min(.12*h,math.sqrt(max(0,4*link**2-drop**2)))
                ankle=(hx+dx,-hip_y+min(drop,2*link))
                knee=I._joint(hip,ankle,link,1)
            else:
                knee=(hx+link,-hip_y)
                ankle=(knee[0],-hip_y+min(link,drop))
            I._leg_shape(c,ch,hip,knee,ankle,h,.0042*h,.94,
                         shade=.19 if sign>0 else 0)



def sit_on(asset,c,x,ground_y,px_per_m,ch='BEN',facing=1,*,height=None,
           table=None,row=0,state=None,pose=None):
    """Anchor on the chair. Optional table is a separate desk or dining_table."""
    ch,h=_actor(ch,height)
    s,d=px_per_m,facing
    name=_name(asset)
    a=asset.meta['contacts']
    st=dict(state or {},view='end' if name=='bench' else 'side')
    floor=0
    top=None
    if name=='bleachers':
        u,seat=a['seats'][row]
        u+=1.05-.70*row
        floor=a['footrests'][row][1]
    elif name=='picnic_table':
        u,seat=a['seat_left']
        u-=.04
        seat-=.0164
        top=a['table_top'][1]-.0164
    else:
        u,seat=a['seat']
        seat=asset.meta.get('seat_line',seat)
        if name=='desk_chair':
            seat+=.09*min(1,max(0,st.get('height',0)))
        if name=='class_desk':
            top=a['table_top'][1]
    if table:
        top=table.meta['contacts']['top'][1]
    # Slide forward on deep cushions until both shins clear the lip.
    lip={'sofa':.44,'armchair':.44,'chair':.247,'bench':.29,'desk_chair':.235}
    if name in lip:
        u=lip[name]-.105*h
    if name=='bleachers':
        u+=.116
    if top:
        hands=((.222*h,top+.029*h),(.289*h,top+.041*h))
    else:
        hands=((.176*h,seat+.096*h),(.251*h,seat+.105*h))
    with _save(c):
        c.translate(x,ground_y)
        asset.draw(c,0,0,s,d,st)
        _lap(c,ch,h,s,d,u,seat,floor,name=="bleachers")
        _person(c,ch,h,s,d,u,seat=seat,hands=hands,floor=floor,pose=pose,
                lean=.035 if top else 0,lap=True)
        if top:
            # Repaint the foreground only below the working surface.
            with _save(c):
                c.scale(d,1)
                edge=u+.158*h if table else (0 if name=='class_desk' else -.415)
                c.rectangle(edge*s,-top*s,3*s,(top+.02)*s)
                c.clip()
                c.scale(d,1)
                if table:
                    table.draw(c,d*(edge+table.meta['size_m'][0]/2)*s,0,s,d)
                else:
                    asset.draw(c,0,0,s,d,st)


def lie_in_bed(bed,c,x,ground_y,px_per_m,ch='BEN',facing=1,*,height=None,
               sitting=False,arms_out=False,state=None,pose=None):
    ch,h=_actor(ch,height)
    s,d=px_per_m,facing
    a=bed.meta['contacts']
    px,py=a['pillow']
    edge,level=a['quilt_edge']
    st={'lift':.55 if sitting else 1,**(state or {})}
    st['lift']=max(.9 if not sitting else 0,min(1,st['lift']))
    lift=level+.21*st['lift']+(.08 if st.get('size')=='double' else 0)
    with _save(c):
        c.translate(x,ground_y)
        bed.draw_base(c,0,0,s,d,st)
        with _save(c):
            if sitting:
                u=edge-.103
                c.rectangle(-2*s,-3*s,4*s,(3-a['mattress'][1])*s)
                c.clip()
                _person(c,ch,h,s,d,u,seat=a['mattress'][1]-.055,crown=.75*h,
                        hands=((-.084*h,.53+.031*h),None),
                        lean=-.12,pose=pose)
            else:
                # Sink the torso into the mattress, raising only the head
                # onto the pillow. Mask the hidden limbs inside the quilt.
                px+=.075
                body=.575
                with _save(c):
                    c.scale(d*s,s)
                    c.rectangle(-1.1,-1.4,.76,1)
                c.clip()
                c.translate(d*(px+.85*h)*s,-body*s)
                c.rotate(-d*math.pi/2)
                sleep={'blink':1,'head_x':d*(py+.14*h-body)/h,**(pose or {})}
                _person(c,ch,h,s,d,0,yaw=0,pose=sleep,
                        hands=((.015*h,.51*h),(.045*h,.47*h)))
        with _save(c):
            if not sitting:
                # Gather the quilt toward the footboard so the face stays clear.
                c.translate(d*.97*s,0)
                c.scale(.963 if h<1.55 else .944,1)
                c.translate(-d*.97*s,0)
            bed.draw_quilt(c,0,0,s,d,st)
        if sitting:
            # The far sleeve emerges from behind the torso and lies
            # across the folded quilt, with the cuff behind the mitten.
            shoulder=(d*(u+.031*h)*s,-.406*h*s)
            elbow=(d*(u+.093*h)*s,-.585*s)
            hand=(d*(u+.214*h)*s,-(lift+.02*h)*s)
            I._sleeve(c,ch,shoulder,elbow,I._between(hand,elbow,.12),h*s,.0042*h*s,False)
            I._mitten(c,ch,*hand,h*s,0)
        if arms_out and not sitting:
            shoulder=(d*(edge+.095)*s,-(lift-.035)*s)
            elbow=(shoulder[0]+d*.14*h*s,-(lift-.13)*s)
            hand=(elbow[0]+d*.136*h*s,-(lift-.08)*s)
            I._sleeve(c,ch,shoulder,elbow,hand,h*s,.0042*h*s,True)
            I._mitten(c,ch,*hand,h*s,0)


def _handle(asset,k):
    name=_name(asset)
    a=asset.meta['contacts']
    f,b=math.cos(k*math.pi/2),math.sin(k*math.pi/2)
    if name=='door':
        u,v=a['handle']
        hinge=a['hinge'][0]
        return hinge+(u-hinge)*f-.03*b,v,'open'
    if name=='wardrobe':
        u,v=a['handles'][0]
        hinge=a['hinges'][0][0]
        return hinge+(u-hinge)*f-.04*b,v-.06*f*b*56/62,'open'
    if name=='fridge':
        u,v=a['handle']
        hinge=a['hinge'][0]
        f=math.cos(math.radians(165)*k)
        return hinge+(u-hinge)*f,v,'door_open'
    # _cars.door uses a .84 horizontal fit and a vertical shear.
    u,v=a['driver_door']
    hinge=a['door_hinge'][0]+.0028
    return (hinge-.84*.94*math.cos(1.39*k),
            v-.03-(.07 if name=='suv' else 0)-.141*math.sin(1.39*k),'doors')


def open_door(asset,c,x,ground_y,px_per_m,ch='BEN',facing=1,*,k=0,
              height=None,state=None,pose=None):
    """Follow the near pull. Facing refers to the asset, not hinge handedness."""
    ch,h=_actor(ch,height)
    s,d=px_per_m,facing
    k=min(1,max(0,k))
    u,v,key=_handle(asset,k)
    turn=-1 if key=='open' else 1
    def stance(t):
        pull,high,_=_handle(asset,t)
        length=min(.245*h,math.sqrt(max((.18*h)**2,(.30*h)**2-(.665*h-high)**2)))
        return turn*pull-length
    start=stance(0)
    root=stance(k)
    # Alternate the moving foot. During each half-stride the other
    # ankle remains at its previous world contact.
    steps=2*max(1,math.ceil(abs(stance(1)-start)/(.262*h)))
    progress=min(steps,max(0,(root-start)/(stance(1)-start)*steps))
    index=min(steps-1,int(progress))
    t=progress-index
    stride=(stance(1)-start)/steps
    def foot(i):
        moving=(index%2==i)
        at=index+.5
        lift=0
        if moving:
            a,b=index-.5,index+1.5
            at=a+(b-a)*t*t*(3-2*t)
            lift=.029*h*math.sin(math.pi*t)**2
        return start+at*stride-root+(.013 if i else -.013)*h,.0385*h+lift
    reach=u*turn-root
    with _save(c):
        c.translate(x,ground_y)
        asset.draw(c,0,0,s,d,{**(state or {}),key:k,'view':'front' if key=='open' else 'side'})
        _person(c,ch,h,s,d*turn,root,ankles=(foot(0),foot(1)),hands=((reach,v),None),
                pose=pose,yaw=1.20,lean=min(.24,max(0,(.56-v/h)*2.5)))


def hold(prop,c,x,ground_y,px_per_m,ch='BEN',facing=1,*,hand='near',
         height=None,state=None,pose=None,worn=False):
    """Anchor on standing feet. hand is near, far, l or r."""
    ch,h=_actor(ch,height)
    s,d=px_per_m,facing
    st=dict(state or {})
    name=_name(prop)
    near='l' if d>0 else 'r'
    side={'near':near,'far':'r' if near=='l' else 'l'}.get(hand,hand)
    with _save(c):
        c.translate(x,ground_y)
        if name=='backpack' and (worn or st.get('worn')):
            _,sy=prop.meta['contacts']['shoulder']
            bx,by=-.088*h-.085,.657*h-sy
            prop.draw(c,d*bx*s,-by*s,s,d,{'worn':False})
            def strap(ctx):
                with _save(ctx):
                    # Head overlay coordinates, before the near sleeve.
                    ctx.scale(d/.15,1/.15)
                    ctx.translate(0,.85)
                    path=[(-.098,-.638),(-.054,-.67,.036,-.683,.066,-.646),
                          (.054,-.536),(.031,-.485,-.052,-.49,-.099,-.461)]
                    for col,w in [('393957',.027),('766e89',.022),('978fa4',.009)]:
                        _line(ctx,path,col,w)
                    _box(ctx,.039,-.551,.031,.025,.004,'aeaabe','474462',.003)
            _person(c,ch,h,s,d,0,hands=((.07*h,.586*h),None),pose=pose,garment=strap)
            return
        grip=prop.meta['grip']
        target=(.232*h,(.46 if name=='backpack' else .628)*h)
        hands=(target,None) if side==near else (None,target)
        if name=='soccer_ball':
            hands=((.202*h,.56*h),(.202*h+.092,.56*h+.046))
        rig=_person(c,ch,h,s,d,0,hands=hands,pose=pose)
        if name=='soccer_ball':
            side=near
        gx,gy=rig['hands'][side]
        fd=-d if name=='cup' else d
        zoom=1
        dx=dy=0
        if name=='phone':
            zoom=1.5
        elif name=='soccer_ball':
            dx=.087
        elif name=='coin':
            zoom=2
            dx,dy=.043*h,.006*h
        elif name.startswith('key'):
            zoom=1.6
            dx=.033*h
        elif name=='banknote':
            dx=.018*h
        prop.draw(c,gx+d*dx*s-fd*grip[0]*s*zoom,gy-dy*s+grip[1]*s*zoom,s*zoom,fd,st)
        if name=='soccer_ball':
            # Restore the near sleeve only where the ball covered it.
            H=h*s
            width=.62+.38*math.cos(1.12)
            shoulder=(-d*.112*width*math.cos(1.12)*H,-.665*H)
            elbow=I._natural_elbow(shoulder,(gx,gy),H,d*math.sin(1.12),-d)
            wrist=tuple(a+.11*(b-a) for a,b in zip((gx,gy),elbow))
            with _save(c):
                c.new_path()
                c.arc(gx+d*dx*s,gy,.112*s,0,math.tau)
                c.clip()
                I._sleeve(c,ch,shoulder,elbow,wrist,H,max(.65,.0042*H),True)
        if name.startswith('key') or name in ('banknote','coin','soccer_ball','book','notebook','backpack','cup','phone'):
            I._mitten(c,ch,gx,gy,h*s,0,True)


def drive(vehicle,c,x,ground_y,px_per_m,ch='DAD',facing=1,*,height=None,
          passenger=False,state=None,pose=None):
    """Closed side view. passenger=True uses a front passenger seat or a bus row."""
    ch,h=_actor(ch,height)
    s,d=px_per_m,facing
    name=_name(vehicle)
    u,v=vehicle.meta['contacts']['driver_seat']
    st={**(state or {}),'view':'side','driver':False,'doors':0,'door_open':0,'brake_dip':0}
    with _save(c):
        c.translate(x,ground_y)
        vehicle.draw(c,0,0,s,d,st)
        # Mask to the inside edge of the glazing. Use the actual steering
        # rim coordinates from the three independent coachwork designs.
        c.new_path()
        with _save(c):
            c.scale(d*s,s)
            if passenger and name=='school_bus':
                # Use row 7, which the optional built-in crowd leaves empty.
                u=.705
                roof=2.49
                c.rectangle(.18+.87*7-6+.04,-roof,.75,.68)
            elif passenger and name=='city_bus':
                u=1.42
                roof=2.41
                c.rectangle(.94,-roof,1.37,1.03)
            elif name=='box_truck':
                _path(c,[(1.56,-1.73),(1.56,-2.36),(1.56,-2.43,1.58,-2.44,1.65,-2.44),
                         (2.17,-2.44),(2.26,-2.44,2.26,-2.42,2.29,-2.38),
                         (2.49,-1.89),(2.39,-1.73)])
                wheel=(2.27,1.81)
                roof=2.44
            elif name=='school_bus':
                c.rectangle(2.96,-2.80,.72,.99)
                wheel=(3.49,2)
                u-=.205
                roof=2.8
            elif name=='city_bus':
                for left in (4.47,5.10):
                    c.rectangle(left,-2.60,.53,1.245)
                u-=.24
                wheel=(5.17,1.61)
                roof=2.60
            else:
                sill=vehicle.meta['contacts']['driver_door'][1]+(.03 if name=='suv' else .10)
                roof=sill+.43
                c.translate(u-.37,-sill)
                c.scale(.0084,.01)
                _path(c,[(6,-1),(6,-42),(43,-42),(61,-42,80,-22,105,-1)])
                # _cars.motorist places its rim at (72, y-4) cm
                # in an 84% wide door, shifted (-6,-1) on the far side.
                far=d<0
                wheel=(u-.37+.0084*(66 if far else 72),sill+(.05 if far else .04))
                u-=.061 if far else .046
        c.clip()
        bus=name in ('city_bus','school_bus')
        if passenger and not bus:
            # Empty passenger-side cabin. Replace the baked-in wheel
            # and dashboard within the glazing only.
            with _save(c):
                c.scale(d*s,s)
                _box(c,u-1,-roof,2,1,0,_grad(-roof,1-roof,'355568','96bfcb'))
                _line(c,[(u+.24,-roof),(u-.17,1-roof)],'d7f3fa30',.083)
                _box(c,u-.27,-roof+.22,.19,.65,.06,'54576b','323849',.012)
                _box(c,u-.31,-roof+.43,.35,.5,.07,'626378','343848',.012)
        if name=='school_bus':
            with _save(c):
                c.scale(d*s,s)
                _box(c,u-.284,-2.14,.205,.48,.055,'494859','303245',.013)
                _line(c,[(u-.25,-2.1),(u-.248,-1.83)],'77758a',.014)
        if bus and not passenger:
            wx,wy=wheel
            with _save(c):
                c.scale(d*s,s)
                if name=='city_bus':
                    _line(c,[(wx+.18,.18-wy),(wx,-wy)],'373745',.045)
        # The window crops a full-size head. Set the eye line from the
        # sill rather than resizing the character to clear the roof.
        crown=roof-.045
        if not bus and name!='box_truck':
            crown=sill+.29+.15*h
        elif bus:
            crown=min(crown,v+.69*h)
            if passenger and name=='school_bus':
                crown=roof-.02
        if passenger:
            hands=((.15*h,v+.11*h),(.23*h,v+.12*h))
        else:
            wx,wy=wheel
            if bus:
                points=tuple((a*math.cos(.81)+b*math.sin(.81),
                              a*math.sin(.81)-b*math.cos(.81))
                             for a,b in ((-.11,.0535),(.174,0)))
            elif name=='box_truck':
                points=((-.062,-.009),(.090,.093))
            else:
                # Sample the actual rotated ellipse in motorist(), then
                # project its horizontal component through the door fit.
                def rim(t):
                    a,b=.05*math.cos(t),.17*math.sin(t)
                    return (.84*(a*math.cos(.49)-b*math.sin(.49)),
                            -a*math.sin(.49)-b*math.cos(.49))
                points=(rim(math.pi+.09),rim(-1.83))
            hands=tuple((wx-u+dx,wy+dy) for dx,dy in points)
        _person(c,ch,h,s,d,u,seat=v,hands=hands,pose=pose,yaw=.94,crown=crown)
        if not passenger and name!='box_truck':
            # Composite the rim in front of the sleeves and behind both
            # grips. Its transform matches the contact calculation above.
            with _save(c):
                c.scale(d*s,s)
                c.translate(wx,-wy)
                if bus:
                    c.rotate(-.81)
                    rx,ry=.174,.069
                    _line(c,[(-.155,0),(.155,0)],'434557',.019)
                else:
                    c.scale(.84,1)
                    c.rotate(.49)
                    rx,ry=.05,.17
                    _line(c,[(0,-.15),(0,.15)],'434557',.019)
                _oval(c,0,0,rx,ry,'ffffff00','272939',.036)
                _oval(c,0,0,rx,ry,'ffffff00','515364',.012)
                _oval(c,0,0,.037,.04,'55596c','272939',.012)
            for tx,ty in hands:
                I._mitten(c,ch,d*(u+tx)*s,-ty*s,h*s,0)
        if passenger and not bus and name!='box_truck':
            from .vehicles import _cars
            with _save(c):
                c.scale(d*s,s)
                c.translate(vehicle.meta['contacts']['driver_seat'][0]-.37,-sill)
                c.scale(.0084,.01)
                colour=st.get('colour',st.get('color','blue')) if name=='sedan' else name
                _cars.mirror(c,105,0,_cars.PAINT[colour])
        c.set_source_rgba(.46,.78,.9,.14 if passenger else .07)
        c.paint()
