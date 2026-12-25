"""Afterwards. Three places at the table."""
import math
import hv_kit as q
from hv_kit import Frame,cut,ramp,A,M,K
Y='hv_yard:day'
H='hv_hall:day'
F='hv_field:day'
D='hv_kitchen:day'
E='hv_kitchen:dusk'
L='gorge:snow+line'
CUTS=[]
def row(i,views,*words):
    lid='c08_'+('m1' if i=='m' else 'n'+str(i))
    CUTS.append((lid,[cut(k,'eight_'+a,v,'wide' if v[2]<1.2 else 'medium',i=='m',sweep=sw[0] if sw else None) for k,a,v,*sw in views],
                 [(w,(j+1)/len(views)) for j,w in enumerate(words)]))
def eight_new(s):
    with Frame(s,weight='new'):pass
def eight_scale(s):
    with Frame(s) as f:
        a=ramp(s.u,f.said('weighed'),f.said('himself'))
        b=ramp(s.u,f.said('twice')-.1,f.said('twice')+.3)
        f.options['tap']=math.sin(math.pi*b)
        def block(c):
            q.G.weight_art(c,970,608,'new',s.u,0)
            q.box(c,1590,724,161,63,'303640',9,3)
            for i,t in enumerate((a,b)):
                if t:q.line(c,[(1605+72*i,750),(1622+72*i,769),(1622+72*i+38*t,769-43*t)],'87edb3',10)
        f.put(1090,block)
        def inspect(p):
            return A.touch(p,'OMAR',1390,1120,s.scale(1120),l=(1250,838),r=(1460,931))
        f.on('OMAR',at=(1390,1120),d=-1,emo='focused',over=inspect)
eight_names=eight_print=eight_scale
row(1,[('gorge:day+station','new',(1310,704,1.32),'forward'),(Y,'scale',(1390,714,1.22),'back')],'omar')
row(2,[(Y,'names',(1271,865,12.2)),(Y,'print',(1252,843,19))],'and one')
def eight_stairs(s):
    with Frame(s) as f:
        if s.shot.action=='eight_stairs':
            f.walk('ROSIE',(1760,1200),(960,1200),0,emo='happy')
            f.walk('BEN',(2160,1210),(1350,1210),.2,emo='smile')
def eight_cello(s):
    with Frame(s) as f:
        f.on('ROSIE',at=(960,1200),d=-1,emo='happy')
        f.on('BEN',at=(1350,1210),d=-1,emo='smile')
row(3,[(H,'stairs',(1290,752,.97),'forward'),(H,'cello',(1190,770,1.68))],'the cello')

def eight_tug(s):
    with Frame(s) as f:
        tug=ramp(s.u,f.said('pick'),f.said('rope'))
        fly=ramp(s.u,f.said('again')+.16,f.said('land')+.54)
        x=1940-1580*fly
        y=1100-274*4*fly*(1-fly)
        for i,w in enumerate(q.cast.TEAM):
            u=604+i*106
            v=986+7*i+15*(i%2)
            h=K.height(w,s.scale(v))
            def strain(p,u=u,v=v,h=h,w=w):
                z=769-19*tug+.024*u
                return A.touch(p,w,u,v,s.scale(v),l=(u+.055*h,z),r=(u+.157*h,z+1))
            f.on(w,'pull',(u,v),1,t=s.u+i*.14,over=strain)
        def react(p):
            return A.touch(dict(p,motion_yaw=-.07,face_yaw=-.18,emo=('surprise' if s.u<f.said('sandwich') else 'shame') if fly else 'smile',no_shadow=fly>0),'BEN',x,y,s.scale(1100),
                           l=(x-136,y-259-28*tug),r=(x+32+60*fly,y-277-70*fly-53*math.sin(fly*math.pi)))
        def hero(c):
            s.rigs['BEN']=M.draw(c,'idle','BEN',x,y,s.u,-1,s.scale(1100),over=f.face('BEN',over=react))
        f.put(1136,hero)
        def rope(c):
            hands=[(w,lab) for w in q.cast.TEAM for lab in 'lr']
            if fly<.16:hands.append(('BEN','l'))
            pts=sorted(s.rigs[w]['hands'][lab] for w,lab in hands)
            q.rope(c,[(-30,765-tug*20),*pts],16)
            for w,lab in hands:q.fist(c,w,s.rigs[w],lab)
            r=s.rigs.get('BEN')
            if fly==0:
                a,b=r['hands']['r']
                q.sandwich(c,a-16,b-23,.9)
                q.grasp(c,'BEN',r,'r',-1)
        f.put(1120 if fly>=.16 else 1145,rope)
        def leaves(c):
            q.P.hedge(c,-45,532,1150,335,'447e4b')
            if fly:
                j=min(1,fly*1.47)
                q.flying(c,(1955,801),(202,799),j,.98,438,0)
        f.put(1170,leaves)
eight_launch=eight_hedge=eight_tug
AIR={'eight_launch','eight_hedge'}
row(4,[(F,'tug',(1200,740,.9),'forward'),(F,'launch',(1680,720,1.11)),(F,'hedge',(424,708,1.87))],'rope','you land')

def move(camera,shot,u):
    if shot.action=='eight_memory':
        a=ramp(u,.6,shot.duration-.04)
        z=6.5*(.94/6.5)**a
        return dict(camera,cx=1820-611*(1/z-1/6.5),cy=829-67*a,z=z)
    if shot.action=='eight_grip':
        a=ramp(u,0,shot.duration)
        return dict(camera,cx=1690+75*a,cy=703-40*a,z=1.25+.17*a)
    if shot.action.startswith('eight_') and 'kitchen' in shot.stage:
        return dict(camera,cx=shot.camera[0])
    if shot.action=='eight_launch':
        from filmkit import core
        t=shot.start/core._fps()+u
        def w(word):
            return next(a for a,b,v in shot.line['words'] if v.lower().strip('.,')==word)
        a=ramp(t,w('again')+.16,w('land')+.54)
        return dict(camera,cx=1740-1410*a,cy=703-111*4*a*(1-a))
    return camera

def speaker(c):
    q.oval(c,1682,950,46,15,'4a2d2a',None,a=.35)
    with q.local(c,1678,944,1.25,0):                        # it lies on the table, screen up
        c.scale(1,.42);c.rotate(-.12)
        q.box(c,-33,-53,66,106,'24232e',9,2)
        q.box(c,-29,-47,58,89,'325457',5,1)
        q.text(c,0,-14,'Dad',21,'ffffff')
        q.oval(c,0,21,10,10,'bd4142')
        q.line(c,[(-6,22),(0,19),(6,22)],'ffffff',3)
        for x in (36,43):
            q.line(c,[(x,-11),(x+4,0),(x,11)],q.PEN,2)
def eight_call(s):
    with Frame(s) as f:
        f.put(1230,speaker)
        t=s.t-s.shot.line['t0']
        talk=f.said('but')<=s.u<f.said('and')
        loud=s.u>f.said('rosie')
        f.seat('BEN','table_l',d=1,emo='smile' if s.u<f.said('sorry') else 'sad',
               over=lambda p:dict(reach={**p['reach'],'r':(.132,-.25-.092*abs(math.sin(t*1.04)))},face_yaw=.28,mouth=.57*abs(math.sin(t*12)) if talk else 0))
        f.seat('ROSIE','table_r',d=-1,emo='shout' if loud else 'focused',
               over=lambda p:dict(reach={**p['reach'],'l':(-.122,-.24-.085*abs(math.sin(t*1.45)))},face_yaw=-.36,mouth=.48+.5*abs(math.sin(t*12)) if loud else 0))
eight_sorry=eight_loud=eight_call
row(5,[(D,'call',(1677,957,8.6),'forward'),(D,'sorry',(1485,774,5.0)),(D,'loud',(1652,812,2.97))],'he said','but you')
# A closer reverse on the near side of the breakfast table. The whole chair
# travels with its occupant, legs and shoes on the same tile line.
def eight_morning(s):
    with Frame(s,set_live=False) as f:
        glance=f.id=='c08_n9'
        shift=ramp(s.u,f.said('move')-.18,f.said('hers')+.16) if glance else 0
        look=ramp(s.u,f.said('rosie',1),f.said('looks')+.28) if glance else 0
        a=f.beat['dip'] if f.beat else int(f.id in ('c08_n8','c08_n9'))
        v=ramp(s.u,f.said('crack')-.18,f.said('crack')+.32) if f.id=='c08_n8' else int(glance)
        def tile(c):
            if a:q.line(c,[(686,1142),(770,1142+6*a),(890,1142+6*a),(979,1142)],'925942',5*a)
            if v:q.crack(c,764,1148,1.35,v)
        f.put(1100,tile)
        def sit(c,w,x,d,emo,yaw):
            floor=1140+(7*a if w=='MOM' else 0)
            sc=s.scale(1140)
            top=floor-M.SOFA_SEAT(w)*K.height(w,sc)
            q.box(c,x-79,top-189,158,195,'306967',9,4)
            for dx in (-78,68):q.box(c,x+dx,top,14,floor-top,'855b42',2,2)
            q.box(c,x-88,top-4,176,15,'48837c',4,2)
            mouth=f.voice(w) if w=='MOM' else 0
            if w=='ROSIE' and f.id=='c08_n7' and s.u>f.said('asks'):mouth=.52*abs(math.sin(11*s.u))
            lift=math.sin(math.pi*shift) if w!='MOM' else 0
            def pose(p):
                return dict(emo=emo,face_yaw=yaw,mouth=mouth,root_y=p['root_y']-.022*lift,
                            reach={**p['reach'],'r':(.13,-.24-.08*abs(math.sin(s.u*1.6+x)))},
                            look=(yaw,.1),blink=.72*q.bell(s.u,f.said('looks'),f.said('you',1)) if glance and w=='ROSIE' else 0)
            s.rigs[w]=M.draw(c,'sofa',w,t=s.u,d=d,seat=A._seat(x,top,floor),scale=sc,
                               over=f.face(w,over=pose),**q.cast.clothes(w,f.id,s.stage))
        def family(c):
            sit(c,'BEN',449+173*shift,1,'surprise' if glance and shift<.7 else 'smile',.48)
            sit(c,'MOM',830,-1,'sad' if shift<.75 else 'smile',.29-.58*shift)
            sit(c,'ROSIE',1211-173*shift,-1,'focused' if glance and shift<.67 else 'smile',-.3-.32*look)
        f.put(1140,family)
        def table(c):
            for x in (346,1295):q.box(c,x,1020,26,251,'946745',3,3)
            q.box(c,285,965,1080,79,'ae7855',8,4)
            q.box(c,285,944,1080,78,'e4b281',8,4)
            for x in (470,830,1190):q.plate(c,x,975,.83)
            hop=f.beat['hop'] if f.beat else 0
            q.spoon(c,971,985-61*hop,1,.42*hop)
        f.put(1320,table)
eight_fine=eight_crack=eight_glance=eight_together=eight_morning
row(7,[(D,'morning',(830,872,1.4),'forward')])
row('m',[(D,'fine',(832,854,1.73))])
row(8,[(D,'crack',(738,1132,3.33))])
row(9,[(D,'glance',(830,815,1.53)),(D,'together',(830,875,1.42))],'and you')

def bag(c,x,y,h,t):
    with q.local(c,x,y,h/448,.035*math.sin(7*t)):
        for dx in (-56,56):q.line(c,[(0,0),(dx,63)],'79503a',9)
        q.box(c,-74,61,148,118,'ac6337',8,3)
        for j in range(4):
            u=-49+33*j
            v=58-16*(j%2)
            q.oval(c,u,v,22,23,'ff9026',q.PEN,2)
            q.oval(c,u+7,v-20,10,5,'549644')
        q.box(c,-78,69,156,112,'e8b664',6,3)
        q.line(c,[(-65,79),(-65,167),(62,167)],'ffe29e',6)

def eight_shopping(s):
    with Frame(s) as f:
        if s.shot.action=='eight_places':
            f.on('MOM',at=(509,1140),emo='neutral')
            f.on('ROSIE',at=(1110,1140),d=-1,emo='smile')
            return
        t=s.t-s.shot.line['t0']
        a=ramp(s.u,f.said('shopping')-.45,f.said('everybody'))
        b=ramp(s.u,f.said('everybody'),f.said('bag')+.33)
        y=1140
        def carry(w,x,d,**hands):
            f.on(w,at=(x,y),d=d,emo='smile' if w!='BEN' else ('surprise' if b<.66 else 'smile'),
                 over=lambda p:A.touch(dict(p,face_yaw=d*.45 if w!='BEN' else .1,motion_yaw=.04 if w=='BEN' else d*.4),w,x,y,s.scale(y),**hands))
        carry('MOM',509,1,r=(568+92*a-60*b,938-50*a+37*b))
        carry('ROSIE',1110,-1,l=(1050-83*a+53*b,984-75*a+30*b))
        carry('BEN',812,1,l=(660+74*b,888+38*b),r=(967-50*b,909-104*b))
        def goods(c):
            for w,h in [('MOM','r'),('ROSIE','l')]:
                who,side=(w,h) if s.u>=f.said('everybody') else ('BEN','l' if w=='MOM' else 'r')
                r=s.rigs[who]
                bag(c,*r['hands'][side],s.rigs['BEN']['h'],t)
                q.fist(c,who,r,side)
        f.put(1170,goods)
eight_places=eight_handoff=eight_share=eight_shopping
row(6,[(E,'places',(1540,846,1.55)),(E,'handoff',(817,841,1.61)),(E,'share',(820,843,1.76))],'and when','everybody')
def eight_memory(s):
    q.first_picture(s)
def eight_line(s):
    # The spans pass behind the next puller, emerging between their gloves.
    G=q.G
    def crowd(c):
        G.sky(c,0,0,2400,1350,'day',sun=(1820,135,77))
        G.grad(c,0,218,2400,1132,'afc9dc','fffefa')
        for i in range(32):G.pine(c,i*81,176+21*math.sin(i),90+i%4*42)
        with q.local(c,24,171,.71):
            prev=(0,195)
            for i,x,y,h,d in reversed(next(G.ranks())):
                surf,_,hands=G.puller(i,h,d,True)
                pts=sorted((x+a,y+b) for side,(a,b) in hands.items() if i!=99 or side=='r')
                G.wire(c,[prev,pts[0]],.043*h)
                G.oval(c,x,y+G.depth(i)*h,.25*h,.036*h,'516e96',a=.28,out=False)
                c.set_source_surface(surf,x-.6*h,y-.8*h)
                c.paint()
                if len(pts)>1:G.wire(c,pts,.043*h)
                for a,b in pts:G.oval(c,a,b,.044*h,.041*h,'43374a',lw=.007*h)
                prev=pts[-1]
        x,y=1970,1220
        k=855/K.height('BEN')
        p=M.pose('idle',s.u,1,'BEN')
        p.update(emo='smile',face_yaw=0,motion_yaw=0,look=(0,0),mouth=.34)
        p=A.touch(p,'BEN',x,y,k,l=(x-146,772),r=(x+146,792))
        q.own_mouth(p,1,.55,width=1.22)
        q.seal('BEN',{},p)
        r=K.draw(c,'BEN',x,y,p,s.u,k)
        G.wire(c,[(24+.71*prev[0],171+.71*prev[1]),*sorted(r['hands'].values()),(2460,825)],28)
        for side in 'lr':q.fist(c,'BEN',r,side,.07)
        q.FX.snow(c,0,0,s.u*.24,1350,width=2400,k=.23)
    s.put(100,crowd)
eight_grip=eight_line
row(10,[(F,'memory',(1400,802,1.08),'back'),(L,'line',(1200,675,.83),'forward'),(L,'grip',(1700,577,1.45))],'heavier','who would')

WAIVE={
    # Emi, Mai and Sid are inside the angled plaster (16312, 16402).
    # TEXT_OUT compares their boxes with the horizontal background panels.
    'TEXT_OUT':{'eight_names','eight_print'},
    # Handwriting insert on the rope fist widens to include Ben's face.
    'HEAD_EDGE':{'eight_memory'},
    # Foreground Ben is airborne, not on the more distant turf at his shoe y.
    'DEPTH_SCALE':{'eight_launch'},
    # The gorge paints all hundred pullers from cached surfaces. Only the
    # cache misses appear in the recorder, in sprite-local coordinates.
    'POP':{'eight_line','eight_grip'},
    # The team wear matching reds. Green cardigan and umbrella distinguish
    # the granny from Omar in glasses with white plaster.
    'LOOKALIKE':{'eight_line','eight_grip'},
}
