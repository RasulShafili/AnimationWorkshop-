"""Room at the wall. January to thaw."""
from math import sin,cos,pi
import lc_kit as q
from lc_kit import Frame,T,ramp,box,oval,line,rect,grad,poly
from filmkit.lib import A,M,SL,K

CUTS=[]
H,B,P,C,G,KIT='lc_home','lc_bus','lc_station','lc_cafeteria','lc_gate','lc_kitchen+c13'
I=q.INSERT
X=q.C.CROWD
L=q.LENSES
def sequence(j,start,views,*cues):
    beats=[]
    for i,(key,view) in enumerate(views):
        n=start+i
        action='c13_'+str(n)
        globals()[action]=lambda s,n=n:draw(s,n)
        beats.append(q.cut(key,action,view,'close' if view[2]>2 else 'medium',push=n!=35))
    CUTS.append(('c13_n'+str(j),beats,[(word,(i+1)/len(views)) for i,word in enumerate(cues)]))

sequence(1,1,[(P,(1200,675,1.79)),(H,(1030,747,1.69))],"you can't")
sequence(2,3,[(B,L['WINDOW']),(B,(1360,756,1.34))],"walter's")
sequence(3,5,[('lc_hill',L['HEDGE']),(C,(1875,754,2.06)),(C,(1880,768,1.35)),(C,(1200,730,1.79)),(G,(1200,737,1.06))],'dex',"she's even","nia's",'you can')
sequence(4,10,[('office',(1190,783,1.77)),('office',I),(KIT,(653,740,1.81)),(KIT,(300,398,3.55))],'nobody','so mrs',"there's")
sequence(5,14,[(KIT,(654,743,1.73)),(C,L['HATCH']),(C,(1200,210,2.7)),(C,(1200,352,1.68))],"there's","today's cook is nervous","today's cook is a")
sequence(6,18,[(P,(1210,685,1.35)),(P,I)],'and every')
sequence(7,20,[(H,I),(H,(1540,757,2.87)),(H,(1560,803,1.97)),(H,I)],'the sandwich','you don\'t','then you')
sequence(8,24,[(H,(1540,768,2.79))])
sequence(9,25,[(KIT,I),(C,(1200,715,.91)),(KIT,L['MOP']),(C,(1200,315,1.81)),(C,(1200,207,2.73))],'six hundred','and you','and you change','and also')
sequence(10,30,[(C,(1880,823,1.61)),(C,(1830,948,1.70)),(C,(1655,870,3.35)),(C,(1810,903,1.57))],'and at','a new','moves')
sequence(11,34,[(C,(1785,852,1.92)),(C,(1375,790,1.05))],'what would')
# Keep the last question over the whole room for 3.3 seconds.
CUTS[-1][2][0]=('what would',.34,-1.7)
PAN={'c13_4':(94,0,1.03,'ease'),'c13_27':(400,0),'c13_35':(-64,-63,.88,'ease')}
ink='372634'
cream='fff3d6'
red='ba3933'
green='185751'
def panel(c,x,y,w,h,words,bg=green,fg=cream):
    box(c,x-w/2,y-h/2,w,h,bg,9,4)
    T.text(c,x,y,words,w-20,h*.65,fg)

def detail(c,n,t):
    if n==1:
        box(c,-466,-208,932,416,'c49863',23,8)
        panel(c,0,-115,886,133,'JANUARY    /    NIGHT EXPRESS')
        panel(c,0,55,886,201,'20:00    →    04:00',ink,'ffce62')
        q.finger(c,-273+520*ramp(t,.6,2.1),122,1)
    elif n==11:
        grad(c,-650,-360,1300,720,'935533','e2a960')
        box(c,-438,-376,876,800,cream,1)
        T.text(c,0,-186,'SCHOOL KITCHENS',640,65,green)
        line(c,[(-360,-129),(360,-129)],green,6)
        for i,msg in enumerate(('NOBODY HAS TO','TASTE THE SOUP ALONE')):
            T.text(c,0,-54+i*91,msg,714,74)
        T.text(c,-176,193,'M. Crumb',260,52)
        if t>1.45:
            c.rotate(-.13)
            panel(c,201,213,292,85,'APPROVED',cream,red)
    else:
        grad(c,-640,-370,1280,740,'92522d','efb86e')
        for h in range(-300,350,148):line(c,[(-630,h),(630,h)],'995232',6)
        if n==19:
            T.prop(c,'box',0,16,8,label=q.cast.EMPTY)
            x=267-770*ramp(t,.24,1.84)
            box(c,-381,-111,max(6,x+381),66,green,4)
            T.text(c,(x-381)/2,-78,'MONDAY   •   RETURN',max(1,x+341),49,cream)
            q.finger(c,x,-66,-.25)
        elif n==20:
            p=ramp(t,.23,1.12)
            c.save()
            c.rectangle(-300,4-247*p,600,670)
            c.clip()
            T.prop(c,'box',0,112,5.6,label=q.cast.EMPTY,opened=True,contents='bad')
            c.restore()
            if p<1:box(c,-258,3-247*p,516,37*(1-p)+5,'bccfd4',8,4)
            q.finger(c,211+450*ramp(t,1,1.63),28-258*p,-.32)
        else:
            p=ramp(t,.26,1.42)
            c.save();c.scale(1,.09+.91*abs(cos(pi*p)))
            T.prop(c,'box',0,0,8.3,label=q.cast.REPLY if p>.5 else q.cast.EMPTY)
            c.restore()
            q.finger(c,339+403*ramp(t,1.35,2),117*cos(pi*p),.25)

def hatch(f,n,t):
    cook={15:'NERVOUS',16:'NERVOUS',17:'A BIT IN LOVE',28:'SAD',29:'SAD'}[n]
    if n==15:q.HATCH(f,cook)
    f.opts.update(cook=cook,crowd=False)
    def server(c,u):
        if n>=28:return
        p=q.C.pose('BEN',u,1,'blush' if n==17 else 'hurt' if n>=28 else 'neutral','kitchen')
        p.update(look=(1,.2),reach={'r':(.26,-.52+.018*sin(25*u))})
        r=K.draw(c,'BEN',1070,713,p,u,1.15)
        x,y=r['hands']['r']
        if n in (15,16):
            line(c,[(x,y),(x+46,y-158)],ink,14)
            oval(c,x+49,y-165,34,22,'b0c3cc',4)
        if n==17:
            T.steam(c,1270,547,'love',1,u,scale=2)
            M.draw(c,'idle','ROSIE',1420,713,u,-1,1.15,over={'look':(-1,-1),'emo':'blush'})
    f.opts['server']=server
    def cards(c):
        if n==28:
            x=1200+620*(1-ramp(t,.13,1.38))
            panel(c,1200,185,496,62,'',green)
            panel(c,x,185,496,62,'SAD',green,'ffcc61')
            q.finger(c,x+204+700*ramp(t,1.5,2.29),193,.48,s=.84)
        if n==29:
            x=1200+750*(1-ramp(t,0,.64))
            panel(c,x,259,556,75,'AND ALSO FINE. REALLY.',cream,ink)
            q.finger(c,x+176+460*ramp(t,.66,1.2),282,.73,s=.72)
    f.put(1500,cards)

def wall(f,n,t):
    s=f.s
    f.set_live=False
    import lc_school as school
    def room(c):
        if n in (6,7):
            grad(c,650,0,1810,986,'ffc77e','e7905e')
            for i in range(5):
                x=830+331*i
                box(c,x,213,301,512,'8a4831',22)
                grad(c,x+13,231,275,470,'97c9ce','fff6be')
                box(c,x+139,225,20,491,cream)
                box(c,x+12,450,279,22,cream)
            box(c,702,752,1744,226,'984b37',37)
            for x in range(784,2400,97):line(c,[(x,770),(x,977)],'7d3b30',6)
            panel(c,1880,401,389,115,'ISLAND DINER')
        else:
            c.save()
            if n==35:
                c.rectangle(0,0,580,1350); c.clip()
                school.heads(c,t,'eat')
                for row,base in enumerate((767,1015)):
                    school.plank(c,-55,base-76,610,83)
                    for j,x in enumerate((153,407)):
                        who=school.pupil(row*6+j)
                        d=1-2*j
                        r=M.draw(c,'table',who,seat=(x,base-76),scale=(198+42*row)/K.PPM,
                                 t=t+.34*j+.57*row,d=d,eat=True)
                        hx,hy=r['hands'][M.lead(d)[0]]
                        poly(c,[(hx-14,hy),(hx+14,hy),(hx,hy-23)],'ffdd8d',2)
                    school.plank(c,-55,base-127,610,146)
                    for x in (175,386):
                        T.food(c,'beans',x,base-164,.98)
                c.restore(); c.save()
            c.translate(-1030,0)
            school.diners(c,t,'eat')
            c.restore()
            box(c,1320,240,1088,695,'925238',12)
            box(c,1338,257,1052,660,'367166',8)
            for i in range(3):
                box(c,1390+i*325,379,227,296,'ecd9a6',7,2)
                for k in range(3):line(c,[(1421+i*325,615+k*17),(1584+i*325,615+k*17)],'ac855e',5)
                oval(c,1502+i*325,394,9,9,red,2)
                panel(c,1510+i*320,487+i%2*53,145,208,('ART','PLAY','RANK 0')[i],cream,red)
    f.put(905,room)
    def furniture(depth,paint):
        if depth!=905 and n<31:f.put(depth,paint)
    school.hall_live(furniture,t,'day','',crowd=False)

    if n in (6,7,30):
        for i,seat in enumerate(('left','right')):
            if n==30:
                f.taste(X[12+i],'sad',seat=seat,start=-1.49 if not i else -.1,kind='beans',after='cry' if i else 'laugh')
            else:
                who=('DEX','GRANDMA')[i]
                place=A.on_seat(SL,C,seat,who)
                if i:place['scale']*=1.19
                def diner(c,who=who,place=place):
                    return M.draw(c,'table',who,t=t+(0 if n==6 else 2.7),**place,eat=True,over={'_chew':sin(8*t)**2,'emo':'smile','face_yaw':.64*place['d']})
                f.actor(who,1190,diner)
    else:
        p=0 if n<33 else ramp(t,.02,.76) if n==33 else 1
        place=A.on_seat(SL,C,'left','NEWBOY')
        x,y=place['seat']
        place['seat']=(x-95*p,y)
        f.put(1100,lambda c:chair(c,x-95*p,1088))
        a=ramp(t,1.08,1.68) if n==33 else float(n>33)
        f.put(1101,lambda c:chair(c,2050-130*a,1088))
        def child(c):
            glance=ramp(t,.05,.62) if n==34 else float(n==35)
            return M.draw(c,'table','NEWBOY',t=t,**place,eat=n==35,over={'look':(glance if n>=33 else .83*ramp(t,.56,1.5) if n==32 else 0,.65-1.15*glance),'face_yaw':.12+.51*glance,'face_roll':.13*sin(t*3) if n==32 else 0,'emo':'smile' if n>=33 else 'neutral'})
        f.actor('NEWBOY',1190,child)
        if n>=33:
            rise=A.Rise('BEN',(1920,1088),1840,1190,s.scale(1190),0)
            if n==33 and t<2.12:
                f.walk('BEN',(2320,1190),(rise.walk.x0,1190),t0=.12,emo='holding',
                       over=lambda p:{'reach':{'r':(.24+.036*sin(pi*a),-.31-.116*(ramp(t,.85,1.18)-ramp(t,1.64,1.99)))}} if .85<t<1.99 else {})
            else:
                def settle(c):
                    outfit=q.C.wardrobe('BEN','kitchen')
                    if n==33:
                        return rise.draw(c,t=max(0,3.21-t),over=lambda p:{**outfit,'emo':'smile','look':(-1,.24)})
                    glance=(ramp(t,1.22,1.71)-ramp(t,2.51,3.12)) if n==35 else 0
                    return M.draw(c,'table','BEN',t=t+.12,seat=(1920,1088),d=-1,scale=s.scale(1190),eat=n==35,
                                  over={**outfit,'emo':'smile','face_yaw':-.51*(1-glance),'look':(-1+glance,.24-.6*glance)})
                f.actor('BEN',1191,settle)
        if n>=31:
            def extension(c):
                box(c,2041,1000,30,227,"654234")
                box(c,1645,1000,30,227,'654234')
                box(c,1625,1001,455,35,'a45534')
                box(c,1625,969,455,48,'f3b762')
            f.put(1306,extension)
    def dinner(c):
        for x in ((1683,1915) if n>=31 else (1805,2000)):
            T.food(c,'beans' if n>=30 else 'pasta',x,978,1.25)
        if n>=31:
            T.food(c,'soup',1805,1005,1.25)
            chair(c,1805,1215,True)
            if n==35:
                for who,d in [('BEN',-1),('NEWBOY',1)]:
                    r=s.rigs[who]
                    x,y=r['hands'][M.lead(d)[0]]
                    line(c,[(x,y),(x-d*40,y-17)],ink,9)
                    line(c,[(x,y),(x-d*40,y-17)],'cedbde',5)
                    oval(c,x-d*42,y-18,14,6,'cad6dd',2)
                    T.grip(c,who,r,x,y,d)
    f.put(1320,dinner)

def chair(c,x,y,near=False):
    for d in (-1,1):box(c,x+d*68-9,y,18,108,'74422c',4)
    box(c,x-94,y-7,188,26,red,6)
    for d in (-1,1):box(c,x+d*74-8,y-184,16,190,'79452e',5)
    box(c,x-95,y-204,190,85,red,14)

def ring(c,r):
    x,y=r['hands']['l']
    oval(c,x-4,y-3,10,13,'ffc535',2)
    oval(c,x-6,y-14,6,6,'fffce9',1)

def draw(s,n):
    t=s.u
    with Frame(s,set_live=n not in (11,19,20,23,25)) as f:
        if n in (1,11,19,20,23):q.insert(f,lambda c,u:detail(c,n,u))
        elif n==2:
            f.on('BEN','wave',(800,1100),emo='smile')
            def tablet(c):
                box(c,1040,645,318,246,ink,18)
                c.save();c.rectangle(1052,656,294,214);c.clip()
                grad(c,1052,656,294,214,'c4a584','ffe0b3')
                for x in (1054,1288):box(c,x,786,69,85,'b88750')
                M.draw(c,'wave','OMAR',1208,1022,t+.31,-1,.86,over={'emo':'smile'})
                c.restore()
                box(c,986,890,456,254,'874127')
                box(c,969,890,490,37,'e5a467')
            f.put(1140,tablet)
        elif n==3:
            f.opts.update(view='outside',riders=('GUS','WALTER',X[22]),state='wedding',distance=0)
            def entry(c):
                w=135*ramp(t,.5,1.92)
                if w>1:
                    rect(c,1835,513,w,442,'47323b')
                    for i in range(3):rect(c,1835,831+43*i,w,14,'ffd77b')
                    box(c,1822+w,509,19,454,'754433',5)
            f.put(1030,entry)
            f.on('BELL',at=(1730,1080),d=-1,emo='smile',over={'reach':{'l':(-.24,-.49)}},after=ring)
        elif n==4:
            f.opts.update(state='wedding',wheel=False,distance=0)
            for who,x,d,arm in [('GUS',989,1,'r'),('BELL',1347,-1,'l')]:
                f.on(who,at=(x,1180),d=d,emo='smile',after=ring if d<0 else None,over={'reach':{arm:(d*179/K.height(who,s.scale(1180)),-.44)}})
            def invite(c,r):
                x,y=r['hands']['l']
                panel(c,x-39,y-51,168,100,'WALTER',cream,red)
                T.text(c,x-39,y-82,'INVITATION',143,17,ink)
                T.grip(c,'WALTER',r,x,y,-1)
            f.seat('WALTER','passenger',after=invite)
        elif n==5:
            f.opts['state']='bench'
            for j,seat in enumerate(('left','neighbour')):
                f.seat('NEIGHBOR'+str(1+j),seat,emo='smile',over={'look':(1-2*j,.2),'lean':.068*sin(t*2+j),'face_roll':.11*sin(t*2+j)})
        elif n in (6,7,30,31,32,33,34,35):wall(f,n,t)
        elif n==8:
            f.set_live=False
            def stage(c):
                grad(c,470,260,1460,906,'362340','e2a752')
                poly(c,[(1130,190),(1270,190),(1630,1160),(770,1160)],'ffdf94',0,.38)
                oval(c,1200,1081,382,60,'ffdb79',0)
                for x in (470,1600):
                    for i in range(7):box(c,x+i*50,170,64,984,('a4243e','851639')[i%2],24,3)
            f.put(1000,stage)
            def crown(c,r):
                x,y,h=r['head']
                c.save();c.translate(x,y-.71*h);c.scale(h/100,h/100)
                poly(c,[(-70,0),(-83,-80),(-38,-44),(0,-101),(38,-44),(83,-80),(70,0)],'f7bc42',6)
                box(c,-72,-19,144,28,'e79735',6,4)
                oval(c,0,-27,14,18,red,3)
                c.restore()
            f.walk('NIA',after=crown,start=(1040,1110),end=(1200,1110),t0=0,emo='proud' if t<1.65 else 'shouting',over={'mouth':.91*ramp(t,1.55,1.85)})
        elif n==9:
            f.set_live=False
            def asphalt(c):
                poly(c,[(1790,665),(2400,665),(2400,1350),(1320,1350)],'646173',0)
                line(c,[(1790,665),(1320,1350)],'f7dbac',23)
                for y in (818,1134):
                    line(c,[(1790-(y-665)*.65,y),(2400,y)],cream,10)
            f.put(870,asphalt)
            for j,x in enumerate((530,883,1250)):
                f.on(K.extra(548+j,'adult'),at=(x,1090+j%2*80),d=-1,over={'face_yaw':.57-1.39*ramp(t,.08*j,.62+.08*j),'look':(1-2*ramp(t,0,.32),-.82)},emo='focused')
            def parking(c):
                from lc_town import cam,P
                for x,y,k,col in [(2090,771,.48,'ba5742'),(1920,1070,.79,'ecac32')]:
                    c.save()
                    c.translate(x,y)
                    c.scale(k,k)
                    with cam.on():
                        c.translate(-1200,-cam.zy(6))
                        P.car_side(c,0,6,col=col)
                    c.restore()
            f.put(1080,parking)
            def bird(c):
                c.translate(1250+380*t,404-139*t)
                oval(c,0,0,35,17,'777583')
                oval(c,28,-19,15,17,'555264')
                poly(c,[(39,-19),(56,-14),(40,-10)],'ffb335')
                poly(c,[(-17,0),(-64,57*sin(19*t)),(9,-5)],'484455',3)
            f.put(1300,bird)
        elif n==10:
            def pen(c,r):
                x,y=r['hands']['r']
                box(c,584,909,1220,314,'77452b',7)
                box(c,576,900,1236,134,'ca7c44',8)
                box(c,1000,911,461,110,cream)
                T.text(c,1234,931,'SCHOOL KITCHENS',265,24,green)
                line(c,[(1200,978),(1220,966),(x+16,978)],ink,4)
                line(c,[(x+16,978),(x-21,y-70)],ink,11)
                oval(c,x,y,18,18,'edbb91',3)
            f.on('CRUMB',at=(1110,1120),over={'look':(.5,1),'reach':{'r':(.21+.04*sin(7*t),-.39)}},after=pen)
        elif n in (12,14):
            f.opts.update(shutter=1,crowd=False)
            f.carry('GRUBB','spoon',(444,1060),emo='smile')
            if n==12:f.taste('NIA','nothing',(865,1060),-1,start=1.56,after='smile')
            else:
                f.on('BEN',at=(865,1060),d=-1,emo='proud',over={'reach':{'l':(-.15-.12*ramp(t,.67,1.66),-.44)}})
                f.put(930,lambda c:panel(c,748,501,308,93,'TUE   •   BEN'))
            def pot(c):
                import lc_school as school
                school.pot(c,621,992,143)
                if n==12:T.steam(c,615,889,'ordinary',1,t,scale=1.35)
            f.put(1290,pot)
        elif n==13:pass
        elif n in (15,16,17,28,29):hatch(f,n,t)
        elif n==18:
            f.carry('BEN','box',(1020,1190),label=q.cast.EMPTY)
            f.on(K.extra(530,'adult'),at=(1372,1190),d=-1,over={'look':(-1,.46),'reach':{'l':(-.16-.15*ramp(t,.95,2.5),-.51)}})
            f.put(910,lambda c:panel(c,1260,371,613,95,'FRIDAY    20:00    EXPRESS'))
        elif n in (21,22,24):
            f.opts.update(table=True)
            if n==22:f.seat('BEN','left','sofa',over={'face_yaw':.38,'mouth':0,'look':(0,1)},emo='neutral')
            elif n==24:
                def corner(c,r):
                    x,y=r['hands'][M.lead(1)[0]]
                    hx,hy,h=r['head']
                    v=ramp(t,.19,.51)
                    if t<.62:
                        a=(1-v)*(x-32)+v*(hx+.37*h)
                        b=(1-v)*(y-25)+v*(hy+.47*h)
                        poly(c,[(a,b),(x+5,y-19),(x,y+10)],'cfa767',3)
                        line(c,[(a,b),(x,y)],'a39a57',6)
                        T.grip(c,'BEN',r,x,y,1)
                f.seat('BEN','left','table',t=min(1.88,t),eat=True,after=corner,over={'face_yaw':.36,'_bite':float(.37<t<.65),'_chew':sin(t*10)**2 if .65<t<1.22 else 0,'emo':'laugh' if t>1.2 else 'smile'})
            else:f.taste('BEN','nothing',seat='left',kind='bad',start=-.1)
            def plate(c):
                
                if n==22:T.food(c,'bad',1490,964,1.36,plate=False)
                T.prop(c,'box',1850,927,1.83,label=q.cast.REPLY if n==24 else q.cast.EMPTY)
            f.put(1240,plate)
        elif n==25:q.BEANS(f)
        elif n==26:
            f.crowd('eat')
            f.opts['cook']='NERVOUS'
            for i,seat in enumerate(('left','right')):
                def fork(c,r,i=i):
                    d=1-2*i
                    x,y=r['hands'][M.lead(d)[0]]
                    x1,y1=x+d*29,y-65
                    line(c,[(x,y),(x1,y1)],ink,12)
                    line(c,[(x,y),(x1,y1)],'dae5ec',7)
                    for j in (-1,0,1):line(c,[(x1,y1),(x1+d*9+8*j,y1-25)],'eef5ef',6)
                    T.grip(c,X[12+i],r,x,y,d)
                f.seat(X[12+i],seat,'table',t=.22+.32*ramp(t,.7+i*.14,1.53+i*.12),eat=True,after=fork)
            f.put(1320,lambda c:[T.food(c,'beans',x,978,1.25) for x in (1805,2000)])
        elif n==27:
            f.set_live=False
            q.MOP(f)

# Ben is in the kitchen behind the service aperture. Only his upper body
# is painted inside its clip. The hall's walk polygon is in front of it.
# Outside side elevation to interior reverse angle along the aisle. Walter
# is in the same passenger seat behind the driver in both views.
WAIVE={'CUT_SIDE':{'c13_4'},'FEET_OFF_FLOOR':{'c13_15'}}
