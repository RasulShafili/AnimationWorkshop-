"""December 31, morning to the promise."""
import math
from copy import copy
import mn_kit as q
from mn_kit import Frame, ramp, oval, line, box, text, local
CUTS, WAIVE, AIR, NEW_TIME = [], {}, set(), set()
B,O='BEN','OMAR'
S,C,P='mn_street','mn_checkout','mn_park'

def sequence(lid,num,key,draw,views,*words):
    beats=[]
    for i,cam in enumerate(views):
        j=num+i
        name='mb'+str(j)
        globals()[name]=lambda s,j=j:draw(s,j,s.u,s.u/s.length)
        beats.append(q.cut(key[i] if isinstance(key,list) else key,name,cam,dlg=False,roll=j==57))
    CUTS.append(('c03_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))

def reach(s,who,at,**hands):
    x,y=s.xy(at)
    return lambda p:q.A.touch(p,who,x,y,s.scale(y),**hands)

def street(s,j,t,u):
    with Frame(s) as f:
        release=f.said('one')+.13
        v=0 if j<60 else ramp(t,release-.39,release)
        def cap(c,r):
            x,y,h=r['head']
            oval(c,x-26,y-h*.97,44,15,'ffffff')
            oval(c,x+12,y-h,21,11,'ffffff')
            if j<60 or j==60 and t<release:
                q.snowball(c,0,[r['hands']['r'],(0,0)],1.45)
                x,y=r['hands']['r']                          # fingers cup the ball from below and behind
                q.grasp(c,B,dict(r,hands=dict(r=(x-23,y+13))),'r',1)
                q.grasp(c,B,r,'l',1)
        if j==60:q.LOCK(f)
        pose=reach(s,B,'ben',r=(338+90*v,832-100*v-16*math.sin(t*6)*(j==59)),l=(322-175*v,819+76*v))
        f.on(B,at='ben',emo='happy' if j<60 else 'angry',after=cap,over=pose)
        pts=q.bank_path()
        times=[release]+[f.said(w) for w in ('sign','bin','bus','all','four','of','them')]
        for i,(who,mark) in enumerate(zip(q.cast.BOYS,('one','two','three','four'))):
            mark=(s.xy(mark)[0]+105,s.xy(mark)[1])
            pts[4+i]=(pts[4+i][0]+105,pts[4+i][1])
            age=-1 if j<60 else t-times[4+i]
            def splash(c,r,age=age):
                if age<0:return
                x,y,h=r['head']
                for k in range(11):
                    a=k*2.4
                    b=(.28+.26*math.sin(k*4))*h*ramp(age,-.06,.07)
                    oval(c,x+b*math.cos(a),y+b*math.sin(a)+age*9,36,29,'fffdfa')
            f.on(who,['wave','idle','idle','wave'][i],mark,-1,t=t+i*.45,
                 emo='shock' if age>=0 else 'smile',after=splash)
        def snow(c):
            for x in range(1020,2260,131):
                box(c,x,998,129,98,'e8f6ff',16,2)
                box(c,x,967,74,47,'ffffff',9,2)
            if j<60 or t<release:return
            pts[0]=s.rigs[B]['hands']['r']
            def flight(v,path,k):
                (ax,ay),(bx,by)=path
                for radius,delay in ((5,.15),(8,.1),(11,.05)):
                    w=v-delay
                    if w>0:
                        x=ax+(bx-ax)*w
                        y=ay+(by-ay)*w-abs(bx-ax)*.45*w*(1-w)
                        oval(c,x,y,radius*k,radius*k,'ecfaff','5482a6',2)
                q.snowball(c,v,path,k)
            if t<times[3]:
                i=int(t>=times[1])+int(t>=times[2])
                flight((t-times[i])/(times[i+1]-times[i]),pts[i:i+2],1.45)
            else:
                for i in range(4):
                    if t<times[4+i]:
                        flight((t-times[3])/(times[4+i]-times[3]),[pts[3],pts[4+i]],1)
        f.put(1300,snow)
sequence('n1',57,S,street,[(1150,735,.76),(270,729,2.33)],'and')
sequence('n2',59,S,street,[(335,846,9.45),(520,716,1.66),(778,637,1.26),(1575,603,1.21),(1690,703,1.46)],'fight','it','a bus','and')

def market(s,j,t,u):
    with Frame(s) as f:
        if j==64:wrist(f,1550,964,1.45,u)
        f.on('MOM',at=(1310,1090),emo='smile',over=reach(s,'MOM',(1310,1090),r=(1380,870)))
        def tissue(c,r):
            x,y=r['hands']['l']
            with local(c,x,y,1,-.32):
                box(c,-36,-49,72,63,'fffdf5',6,2)
                line(c,[(-22,-42),(5,-12),(26,-39)],'bdd1dc',4)
            q.grasp(c,'CASHIER',r,'l')
        sneeze=j==67 and u>.56
        rise=ramp(u,.14,.59) if j==67 else 0
        f.on('CASHIER',at=(2020,1090),d=-1,emo='shock' if j>64 else 'smile',
             over=lambda p:dict(reach(s,'CASHIER',(2020,1090),l=(1870+92*rise,852-113*rise))(p),
                blink=1 if sneeze else .19,mouth=.94 if sneeze else .08),after=tissue)
        # Keep the foreground customer at adult height beside the raised till.
        customer=(1620,1090)
        foreground=copy(f)
        foreground.s=copy(s)
        foreground.s.scale=lambda y:1.20*s.scale(y+20)
        foreground.on(B,at=customer,emo='smile',over=reach(foreground.s,B,customer,r=(1790,805)))
        def groceries(c):
            line(c,[(1370,866),(1405,876),(1427,1073),(1554,1073)],'657182',12)
            q.grasp(c,'MOM',s.rigs['MOM'],'r')
            for x in (1431,1546):oval(c,x,1094,20,20,q.INK)
            box(c,1400,874,176,98,'cc5249',9,4)
            for i in range(5):
                oval(c,1423+i*32,866-i%2*21,24,26,'efb742' if i%2 else 'b8cc58',q.INK)
                box(c,1411+i*32,902,11,43,'843a43',5)
            q.milk(c,1829,852+22*ramp(u,.1,.7) if j==64 else 874,.86)
            box(c,2164,862,22,44,'5d4a60',3,4);box(c,2128,898,94,14,'463447',6,4)   # the display stands on the counter
            box(c,2080,790,190,78,'463447',10,4)
            text(c,2175,830,'$32.17' if j>66 or j==66 and u>.32 else '$0.00',47,'8efbd0')
            if j==65 or j==67 and u<.42:
                box(c,1490,371,340,103,'fffdf9',45,5)
                line(c,[(1640,471),(1620,518),(1680,471)],q.INK,6)
                text(c,1660,423,'$32.17' if j==65 else 'A cold!',60)
        f.put(1300,groceries)
sequence('n3',64,C,market,[(1690,798,1.46),(1770,640,1.51),(2060,820,3.6),(1940,605,2.09)],'you tell','before','you also')

def chess(s,j,t,u):
    with Frame(s) as f:
        if j==68:wrist(f,1020,895,2.7,u)
        for i,who in enumerate(('WEST','MIDDLE','LEE')):
            f.seat(who,who.lower(),emo='angry',over=dict(blink=.34*ramp(u,i*.16,i*.16+.35),mouth=.2*i))
        def boards(c):
            for i,x in enumerate((400,1080,1760)):
                q.chess(c,x,818,1,ramp(u,i*.22,i*.22+.4) if j==69 else float(j>69))
            if j==72:
                box(c,895,864,368,46,'ffcd80',9,3)
                for i in range(30):
                    x=914+i//5*57+i%5*10
                    line(c,[(x,874),(x-43 if i%5==4 else x,900)],q.PEN,4)
                with local(c,1135,843,1,ramp(u,.26,.71)*1.56):
                    box(c,-12,-48,24,48,q.INK,5)
                    line(c,[(0,-72),(0,-35)],q.INK,8)
                    line(c,[(-12,-60),(12,-60)],q.INK,7)
        f.put(1091,boards)
        if j==71:f.on(B,'wave',(788,1190),emo='shock')
sequence('n4',68,P,chess,[(1100,799,.89),(1090,812,1.02),(1080,591,2.6)],'with','they')
sequence('n5',71,P,chess,[(919,725,1.96),(1080,832,4.1)],"you've beaten")

def stroll(s,j,t,u):
    with Frame(s) as f:
        def bag(c,r):
            x,y=r['hands']['l']
            q.snacks(c,x,y+60,1.1)
            q.grasp(c,O,r,'l')
            if j==74:
                x,y=r['hands']['r']
                with local(c,x+6,y-19,1,-.2):
                    for col,w in ((q.INK,13),('df8c39',8)):
                        c.move_to(-13,9)
                        c.curve_to(29,-32,39,17,0,15)
                        c.curve_to(-39,17,-29,-32,13,9)
                        q.K._rgb(c,col)
                        c.set_line_width(w)
                        c.stroke()
                q.grasp(c,O,r,'r')
        if j==73:
            f.walk(B,(850,1190),(1220,1190),0,emo='smile')
            f.walk(O,(550,1190),(928,1190),0,after=bag,emo='happy')
        elif j==74:
            f.on(B,at=(1220,1190),emo='shock' if u>.5 else 'smile')
            offer=ramp(t,f.said('before')-.48,f.said('before')+.12)
            f.on(O,at=(928,1190),after=bag,emo='happy',
                 over=reach(s,O,(928,1190),r=(1050+65*offer,941-80*offer)))
        else:
            f.on(O,at=(928,1180),after=bag,emo='happy',over=dict(mouth=f.voice(O)))
            f.on(B,'wave' if j==75 else 'idle',(1220,1190),emo='smile' if j==75 else 'shock')
            f.on('LEE','wave' if j==75 else 'idle',(1640,1180),-1,emo='happy')
            def pet(c):
                x,y=s.rigs['LEE']['hands']['l']
                dx=1366-86*ramp(u,.34,.62) if j==77 else 1366
                line(c,[(x,y),(1480,1080),(dx-22,1132)],'693344',7)
                q.dog(c,dx,1190,1.29,-1)
                for i in range(3):
                    a=dx-41+i*7
                    line(c,[(a,1123),(a+3,1129),(a+6,1123)],'fffdf5',4)
            f.put(1250,pet)
sequence('n6',73,P,stroll,[(930,901,1.13),(1080,848,1.85)],'he tells')
sequence('o1',75,P,stroll,[(1290,820,1.61),(1390,1075,2.6)],"you don't")
sequence('n7',77,P,stroll,[(1332,1141,5.2)])

def wrist(f,x,y,k,u):
    def paint(c):
        with local(c,x,y+990*ramp(u,.34,.93),k,-.24):
            box(c,-1500,-36,1490,72,'3382de',14,3)
            box(c,-24,-28,1530,56,'ffd7b0',8,3)
            q.watch(c,0,0,3.2,f.data['time'])
    f.put(1800,paint)

def party(s,j,t,u):
    if j==80:return q.promise_left(s)
    with Frame(s) as f:
        if j in (78,79,83):
            def paper(c):
                for y in (447,598,749,900):
                    box(c,405,y,1550,148,'aa6549',13,5)
                    line(c,[(430,y+16),(1910,y+16)],'df9561',4)
                with local(c,1195,742,1,-.04):
                    box(c,-320,-233,640,466,'ffedbd',8,5)
                    box(c,-304,-218,608,84,'702d56',6)
                    text(c,0,-177,'TOWN HALL  •  MAGIC',46,'fff9cd')
                    if j==83:
                        for a,b in ((-150,'DEC 31'),(150,'JAN 1')):
                            text(c,a,-12,b,58)
                        line(c,[(0,-133),(0,220)],'d4ac87',4)
                        line(c,[(-194,61),(-194+386*ramp(u,.18,.8),61)],'b53843',10)
                    else:
                        q.photo(c,-153,4,1.21)
                        text(c,126,-48,'OMAR',58)
                        text(c,126,34,'with BEN',40)
                        line(c,[(41,97),(210,60)],q.INK,15)
                        line(c,[(210,60),(242,53)],'ffffff',15)
                    text(c,0,164,'11:30 PM  –  12:15 AM',47,'962e44')
            f.put(1400,paper)
            if j==78:wrist(f,1005,886,1.8,u)
        elif j==84:
            f.arm_around(B,O,(1200,1190),amount=ramp(t,f.said('with')-.3,f.said('you')+.24),
                         over={B:dict(emo='smile'),O:dict(emo='happy',mouth=f.voice(O))})
        else:
            f.on(B,'point',(1010,1190),emo='shock')
            bite=ramp(t,f.said('bites')-.1,f.said('lip')) if j==82 else 0
            def hesitate(p):
                def lip(c):
                    if not bite:return
                    with local(c,0,0):
                        q._mouth_space(c,True,q.K._theta(p))
                        oval(c,0,.055,.114,.069*bite,'ab5653',q.INK,.018)
                        box(c,-.079,-.036,.15,.072*bite,'fff9e9',.022,.012)
                return dict(mouth=.17*(1-bite),face_roll=-.081*bite,
                            look=(-.45,.77*bite),head_overlay=lip)
            f.on(O,at=(1390,1190),d=-1,emo='smile' if j==81 else 'ashamed',over=hesitate)
sequence('n8',78,[P,P,'mn_hall:dusk+stage'],party,[(1190,755,1.47),(1210,735,2.05),q.PROMISE_CAM],'omar','it goes')
sequence('n9',81,P,party,[(1190,774,2.06),(1428,739,4.62)],'he bites')
sequence('o2',83,P,party,[(1190,776,2.03),(1200,753,2.39)],'with')
