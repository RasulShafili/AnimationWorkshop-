from math import sin,pi,cos
import dr_kit as q
from dr_kit import Frame,rect,oval,line,poly,ramp
from dr_town import label,box
CUTS=[]
def seq(lid,cues,*views):
    beats=[]
    for key,v in views:
        n=1+sum(len(b) for _,b,_ in CUTS)+len(beats)
        name=f'{chapter}_{n}'
        globals()[name]=lambda s,i=n:scene(s,i)
        beats.append(q.reprise(key,name) if not v else q.cut(key,name,v,dlg=lid[0]!='n' and lid!='o1'))
    CUTS.append((chapter+'_'+lid,beats,[(w,(j+1)/len(views)) for j,w in enumerate(cues.split('|') if cues else [])]))


chapter='c05'
M,S,R,G,L,C,T='dr_mayor:day dr_street:day dr_room:night dr_garden:day dr_school:day dr_cinema:night dr_studio:day'.split()
seq('o1','out',(M,(1380,800,2)),(S,(1780,880,1.8)))
seq('b1','',(M,(1230,784,2.01)))
seq('n1',"Omar's|he goes",(M,(1100,750,1.56)),(S,(1515,885,2.59)),(S,(1650,880,1.55)))
seq('n2','and you',(R,(1310,814,1.8)),(R,None))
seq('n3','never busy|you draw',(R,(1460,799,1.45)),(R,(1482,775,2.1)),(R,(1668,677,4.05)))
seq('t1','',(R,(1490,748,1.94)))
seq('n4','his hands',(G,(980,820,1.81)),(G,(980,793,2.2)))
seq('n5','',(L,(860,851,1.38)))
seq('n6','then',(L,(1125,864,1.67)),(L,(1385,756,3.55)))
seq('o2','',(L,(1390,754,3.43)))
seq('n7',"it's|the seat",(L,(1220,890,1.37)),(L,None),(C,None))
seq('b2','',(R,(1340,777,1.42)))
seq('t2','',(R,(1628,657,4.62)))
seq('n8','you want',(R,None),(R,(1310,800,3.73)))
seq('n9','',(T,None))

def ticket(c,t):
    q.T.PAGE(c,t,None,hand=False)
    c.save()
    c.translate(950,524)
    c.rotate(-.08)
    box(c,-530,-205,1060,410,'ffe6ae',24)
    rect(c,-510,-181,94,360,'c64738')
    for j in range(12):rect(c,214,-179+j*30,6,14,'886854')
    label(c,'SALTBY',-95,-18,122,'a83932')
    label(c,'CINEMA',-95,108,119,'392439')
    label(c,'SEAT',369,-66,71,'392439')
    label(c,'12',369,118,179,'a83932')
    c.restore()

def tally(c,t,p):
    q.grad(c,-200,-200,2320,1480,'28182c','614359')
    for x in (448,1472):rect(c,x,-110,49,480,'17141d')
    box(c,259,182,1402,724,'191620',50)
    hot=p>.12
    rect(c,310,232,1300,264,'f5333c' if hot else '732433')
    if hot:q.halo(c,960,370,1070,504,'ff4430',.32)
    label(c,'ON AIR',960,446,229,'fff3de')
    label(c,'LIVE VIEWERS',960,610,90,'fbb86a')
    label(c,f'{3990000+int(10000*ramp(p,.19,.69)):,}',960,818,192,'ffefd1')

def mop(c,r):
    x,y=r['hands']['r']
    h=r['floor']
    line(c,[(x,y-145),(x,h-32)],'994725',13)
    for j in range(-6,7):
        line(c,[(x,y+(h-y)-50),(x+j*6,h-8),(x+j*9,h)],'645c65',10)
        line(c,[(x,h-50),(x+j*6,h-8),(x+j*9,h)],'ffedcc',6)
    oval(c,x,y,18,14,q.K.CAST['OMAR']['skin'])

def spring(c,r,p):
    x,y=r['hands']['r']
    u=ramp(p,.03,.37)
    h=y+39-236*u-22*sin(pi*u)
    line(c,[(x+28,y+36),(x+66,h)],'965439',12)
    for i in range(-4,5):
        line(c,[(x+66,h),(x+66+9*i,h+39+6*sin(i))],'594341',11)
        line(c,[(x+66,h),(x+66+9*i,h+39+6*sin(i))],'ffedc2',7)
    v=ramp(p,.1,.84)
    box(c,x+30+111*v,y+38-172*sin(pi*v)+26*v,35,20,'ff8985',4)

def pen(c,r):
    x,y=r['hands']['r']
    line(c,[(x-14,y+43),(x+26,y-67)],'20192b',11)
    line(c,[(x+20,y-52),(x+22,y-58)],'ffbe43',12)
    oval(c,x,y,12,10,'302434')

# A split line cannot flag both halves as dialogue in lock_picture.
# Keep the reveal and mouth on the original aligned words across the cut.
def dialogue(f,who):
    from filmkit import core
    import ifnlib as I
    s=f.s
    def paint(c):
        visible,_=core._aligned_visible(s.shot.line,s.t)
        if not visible:return
        x,y,r=s.rigs[who]['head']
        z=s.shot.camera[2]*(1+.025*f.t)
        c.save()
        c.translate(x,y)
        c.scale(1/z,1/z)
        by=(s.shot.camera[1]-y)*z-370
        I.bubble(c,s.shot.line['text'],visible,-286,by,(-r*z*.53,-r*z*.91),
                 (s.t-s.shot.line['t0'])*core._fps(),50,685)
        c.restore()
    f.put(3500,paint)
    return core.speaking(s.shot,s.t)

def scene(s,n):
    with Frame(s) as f:
        p=f.p
        if n in (1,3,4):
            f.on('MAYOR','shrug','host',emo='smile')
            f.on('BEN','idle' if n==1 else 'shrug','front',emo='confident')
            f.on('OMAR','point' if n==1 else 'idle',(1460,1210),-1,emo='angry' if n==1 else 'sad',over={'mouth':dialogue(f,'OMAR')} if n==1 else {})
        elif n in (2,5,6):
            f.opts.update(water=0)
            def wash(c):
                for i in range(12):
                    x=1380+68*i+16*sin(i+6*p)
                    y=1090+29*sin(i*41)
                    oval(c,x,y,124,14,'56b6c9',0,.69)
                    line(c,[(x-59,y),(x-29,y-3),(x+22,y+1)],'d9fffb',4)
                q.B.chair(c,2070+13*sin(p*pi),1099,tilt=.1*sin(2*pi*p))
            f.put(1089,wash)
            f.on('BELL',at='right',d=-1,prop='broom',lab='l',over=dict(reach={'l':(-.235+.074*sin(p*4*pi),-.52)}))
            if n==5:
                f.on('OMAR',at=(1390,1092),prop='kit',after=lambda c,r:spring(c,r,p))
                q.cat_life(f,'wave',1622,1092,238,z=1111)
            if n==6:q.cat_life(f,'sit',1622,1092,238,z=1111)
            if n==6:f.on('OMAR',at=(1390,1092),after=mop,over=dict(reach={'r':(.237+.082*sin(p*4*pi),-.54)}))
        elif n==8:q.PAGE(f,'omar2',vector=True,draw=ramp(p,0,.94))
        elif n in (7,9,10,11,12,22,23,25):
            if n>=22:
                def moons(c):
                    oval(c,992,601,32,32,'fff5ce',0)
                    q.I.draw(c,'moon',1073,594,12,f.t)
                f.put(900,moons)
            f.put(910,lambda c:box(c,1394,870,106,32,'fff6e3'))
            f.seat('BEN','desk','write' if n==7 else 'sofa',d=1,after=pen if n in (7,22,25) else None,over={'reach':{'r':(.24+.035*sin(p*pi),-.49+.075*ramp(p))}} if n in (7,22,25) else {},emo='focused' if n==7 else 'scared' if n==25 else 'sad' if n<=12 else 'smile')
            if n==9:q.peel_world(f,'omar2',(1440,931,.16),(1643,1091),277,p,vector=True)
            elif n!=7:
                over=dict(look=(-.8,.35),reach={'l':(-.19,-.4),'r':(.18,-.38)})
                if n==12:over['reach']={'l':(-.352,-.455)}
                f.on('OMAR2',vector=True,at='right',d=-1,emo='smile',over=over,bow=.39*sin(pi*p) if n==10 else 0)
        elif n in (13,14):
            f.put(1070,lambda c:q.I.draw(c,'pony',314,1070,212,f.t))
            u=ramp(p,0,.42)-ramp(p,.58,1)
            for w,x,d in [('BEN',817,1),('OMAR2',1143,-1)]:
                kw={} if n==13 else dict(reach={('r' if d==1 else 'l'):(d*(.22+(.152 if d>0 else .124)*u),-.4-(.312 if d>0 else .19)*u)})
                kw_vector={'vector':True} if d<0 else {}
                f.on(w,'laugh' if n==13 and d<0 else 'idle',(x,1080),d,emo='laugh' if d<0 else 'surprise' if p>.45 else 'smile',over=kw,**kw_vector)
        elif 15<=n<=19:
            f.seat('BEN','ben',d=1,over=dict(lean=.104*ramp(p,.12,.75) if n==15 else .104))
            f.seat('OMAR2','omar',d=-1,emo='smile',vector=True)
            q.cat_life(f,'vote',1165,963,240,z=1250)
            if n==19:
                f.opts['ticket']=.01+.99*ramp(p,0,.36)
                walk=q.A.Walk('OMAR',1375,2170,s.scale(1220))
                x,pose,moving=walk.at(walk.t1*ramp(p,.23,1))
                f.on('OMAR','walk' if moving else 'idle',(x,1220),d=-1 if p<.23 else 1,p=pose,travel=False,emo='sad',
                     hold='tray',over=dict(reach={'l':(-.126,-.45),'r':(.126,-.45)}))
            elif n>15:
                f.on('OMAR',at='approach',d=-1,emo='sad',over=dict(look=(-.85,.55*sin(pi*p) if n==17 else .1),reach={'l':(-.126,-.45),'r':(.126,-.45)}),hold='tray')
        elif n in (20,24):
            def stub(c,t):
                ticket(c,t)
                if n==24:
                    poly(c,[(-60,0),(1280,0),(592,1080),(-60,1080)],'162548',0,.45)
                    q.halo(c,1200,422,790,561,'edf7ff',.39+.09*p)
            q.insert(f,stub)
        elif n==21:q.SEAT(f,'omar')
        elif n==26:q.insert(f,lambda c,t:tally(c,t,p))

# PAGE measures the outline offscreen and builds a stroke mask. Only one
# flat picture appears. Peel measures it again and keeps a pale page ghost.
WAIVE={'DOUBLE_DRAW':{'c05_8','c05_9'},'POP':{'c05_8'},
       'FEET_OFF_FLOOR':{'c05_8'},'ON_PROP':{'c05_9'}}
