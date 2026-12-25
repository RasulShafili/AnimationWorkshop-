"""Saturday. Outside the glass, then a race to the station."""
import math
import hv_kit as q
from hv_kit import Frame,cut,ramp,M,A
B='hv_buses:day'
K='hv_kitchen:day'
H='hv_hill:day'
W,C,S=['gorge:snow+'+v for v in ('wide','cabin','station')]
CUTS=[]
def row(i,views,*words):
    CUTS.append(('c06_n'+str(i),[cut(k,a,v,'wide' if v[2]<1.2 else 'medium') for k,a,v in views],
                 [(w,(j+1)/len(views)) for j,w in enumerate(words)]))

def practise(s):
    with Frame(s) as f:
        a=ramp(s.u,f.said('tell'),f.said('morning')+.5)
        if s.shot.action=='bus_reply':
            f.put(900,lambda c:q.P.halo(c,681,854,100,81,'ffdb73',q.bell(s.u,f.said('quite')-.27,f.said('well')+.4)))
        def paper(c,r):
            x,y=r['hands']['l']
            q.envelope(c,x+49-16*a,y-22+13*a,.74,'desk' if a<.76 else 'pocket')
            q.grasp(c,'BEN',r,'l',1)
        def gesture(p):
            p=dict(p,mouth=.46*abs(math.sin(12*s.u))*ramp(s.u,f.said('practise')-.3,f.said('practise')+.2))
            return A.touch(p,'BEN',838,1030,s.scale(1030),l=(690+130*a,784+94*a))
        f.on('BEN',at=(838,1030),d=-1,emo='sad',over=gesture,after=paper)
bus_reply=practise
row(1,[(B,'practise',(822,751,2.48)),(B,'bus_reply',(540,694,1.73))],'it takes')

def glass(s):
    with Frame(s) as f:
        def pane(c):
            q.line(c,[(390,177),(811,1210)],'ffffff',51,.14)
            q.line(c,[(456,177),(877,1210)],'ffffff',14,.15)
            q.line(c,[(1550,20),(2010,1080)],'ffffff',24,.19)
            if s.shot.action in ('outside','promise'):
                c.push_group()
                with q.local(c,1195 if f.id=='c06_n4' else 1080,1110 if f.id=='c06_n4' else 1210,1.76):
                    M.draw(c,'idle','BEN',0,0,s.u,1,1,over=f.face('BEN',over=dict(emo='smile' if f.id=='c06_n4' and s.u<f.said('dad') else 'sad',face_yaw=-.46)),**q.cast.clothes('BEN',f.id,s.stage))
                c.pop_group_to_source()
                c.paint_with_alpha(.71 if f.id=='c06_n4' else .32)
        def frame(c):                                        # we look in from the garden: the window frame is between us
            if s.shot.action=='outside':
                for a in ((0,0,2400,64),(0,1262,2400,88),(0,0,70,1350),(2330,0,70,1350),(1770,0,44,1350)):q.box(c,*a,'f3ead8',0,4)
                q.box(c,-20,1240,2440,34,'ffffff',16,3)
            elif s.shot.action=='promise':
                q.box(c,560,0,136,1350,'f3ead8',0,4);q.box(c,1386,0,60,1350,'f3ead8',0,4)
                q.box(c,500,783,1000,200,'f3ead8',0,4);q.box(c,500,768,1000,24,'ffffff',11,3)
        f.put(1450,pane);f.put(1460,frame)
outside=clean_plate=read_note=promise=glass
row(2,[(K,'outside',(1240,692,.86)),(K,'clean_plate',(1370,784,1.46))],'only')
row(3,[(K,'read_note',(856,611,4.6))])
def fair(s):
    with Frame(s,t=.32+.045*s.u,wave=False): pass
row(4,[(K,'promise',(1040,602,2.62)),(W,'fair',(1200,675,.82))],"so that's")

def path(t):
    return 315+273*t
def downhill(s):
    t=s.t-s.shot.line['t0']
    x=path(t)
    y=q.P.slope(x)+188
    with Frame(s,alarm=0) as f:
        f.options['shake']=ramp(s.u,f.said('windows')-.3,f.said('shake')+.15)
        speed=A.Walk('BEN',0,1,s.scale(y),gait='run').v
        # Integrate stride through the change in perspective along the street.
        phase=sum(273*t/20/speed*s.scale(y)/s.scale(q.P.slope(path(t*(j+.5)/20))+188) for j in range(20))
        f.on('BEN','run',(x,y),t=phase,travel=False,emo='scared')
        def flash(c):
            for i,u in enumerate((290,932,1510)):
                a=ramp(x,u,u+130)*ramp(s.u,f.said('car')-.15,f.said('car')+.15)*(.5+.5*math.sin(16*t-i))
                for d in (-1,1):
                    v=u+d*242+12
                    z=q.P.slope(u)-81+d*54
                    q.P.halo(c,v,z,144,122,q.P.gold,a)
                    q.P.oval(c,v,z,20,12,'fff799',0,a)
        f.put(760,flash)
six_boards=six_alarms=six_blocks=downhill
def move(camera,shot,u):
    from filmkit import core
    if shot.action=='practise':
        a=ramp(u,.44,1.78)
        return dict(camera,cx=728+94*a,cy=783-32*a+39*q.bell(u,.48,1.43),z=10.6*(camera['z']/10.6)**a)
    if shot.action=='rusted':
        a=ramp(u,0,shot.duration)
        return dict(camera,cx=1374-39*a,cy=722-54*a,z=1.91+2.35*a)
    if shot.action=='slack':
        a=ramp(u,.38,2.46)
        return dict(camera,cx=837+363*a,cy=685-10*a,z=1.54-.73*a)
    if shot.line['id']!='c06_n5':return camera
    x=path(shot.start/core._fps()-shot.line['t0']+u)
    return dict(camera,cx=x-(270 if shot.action=='six_blocks' else 0),cy=q.P.slope(x)+(55 if shot.action=='six_boards' else -36))
row(5,[(H,'six_boards',(490,790,1.95)),(H,'six_alarms',(1260,800,1.45)),(H,'six_blocks',(1500,690,1.02))],'windows','one street')

def halfway(s):
    with Frame(s) as f:
        f.options.update(rear_rail=True,t=.46+.009*(s.t-s.shot.line['t0']),wave=s.u>=f.said('waves')-.26,swing=.014*math.sin(s.u*3))
twelve=pink_wave=halfway
row(6,[(W,'halfway',(1200,675,.84)),(C,'twelve',(1200,682,1.07)),(C,'pink_wave',(1090,750,1.94))],'twelve','pink')
def old_iron(s):
    with Frame(s) as f:
        f.options['weight']='groaning' if s.u>=f.said('groans') else 'hanging'
rusted=old_iron
row(7,[(S,'old_iron',(1210,670,.94)),(S,'rusted',(1374,722,1.91))],'that iron')
def snaps(s):
    with Frame(s) as f:
        t=s.u-f.said('breaks')
        f.options.update(weight='groaning' if t<0 else 'falling',drop=max(0,min(1,t/1.65)))
def slack(s):
    with Frame(s) as f:
        a=ramp(s.u,f.said('cable')-.22,f.said('loose')+.45)
        dt=s.u-f.said('starts')
        b=.36*ramp(dt,-.09,.12)+.64*ramp(dt,.23,.95)
        whip=119*math.sin(3*math.pi*a)*math.sin(math.pi*a)
        f.options.update(cable='loose' if a>.2 else 'tight',sag=a,fall=b,whip=whip,
                         rear_rail=True,stop_wave=True,emo='scared',swing=.105*b+.068*q.bell(dt,-.12,.38))
        if s.shot.action=='slack':
            j=ramp(s.u,f.said('seven'),f.said('gorge')+.3)
            def iron(c):
                with q.local(c,639,706+284*j+790*j*j,.33,.7*j):
                    q.box(c,-176,-129,352,258,'414455',29,12)
                    for y in (-90,80):q.line(c,[(-178,y),(178,y)],'635760',44)
                    q.box(c,-139,-52,278,104,'eab860',9,6)
                    q.text(c,0,20,'7 TONS',59)
            f.put(1400,iron)
falling_car=slack
row(9,[(S,'snaps',(1374,726,1.66)),(W,'slack',(1200,675,.81)),(C,'falling_car',(1200,729,.94))],'seven','and the cabin')

# G.passenger draws each rider once at (206,134) into an LRU surface.
# QA sees the cache fill only. All twelve surfaces stay in the cabin on every frame.
# The camera starts on the marked fist and travels up past Ben's chin
# to the full face (10309–10327), as in the closing hand insert.
WAIVE={'HEAD_EDGE':{'practise'},'POP':{'fair','halfway','twelve','pink_wave','slack','falling_car'}}
