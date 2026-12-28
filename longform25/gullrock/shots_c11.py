"""From the first breach to the last push. Plate coordinates, word-driven cuts."""
import gr_kit as q
from gr_kit import K,M,C,T,S,box,oval,line,rect,poly,ramp,sin,cos,pi
C.person('NEIGHBOUR11',1.48,'eec3a7','granny','fffaf1','b889aa','coat','X34:elder:f',pants='996e83')
W='gr_seawall+storm'
L='gr_seawall+long'
E='gr_seawall+end'
F='gr_flood+square'
R='gr_flood+street'
H='gr_hill+road'
B='gr_elsie+flood'
CUTS=[]
def seq(lid,start,keys,cams,*words):
    beats=[]
    for j,(key,cam) in enumerate(zip(keys,cams),start):
        name='c11_'+str(j)
        globals()[name]=lambda s,i=j:scene(s,i)
        beats.append(q.cut(key,name,cam,dlg=j==27))
    CUTS.append(('c11_'+lid,beats,[(w,k/len(beats)) for k,w in enumerate(words,1)]))
seq('n1',1,[L,W,W,W],[(1200,675,.81),(1100,789,1.42),(1200,600,2.6),(1800,670,2.06)],'you put','it closes','ten')
seq('n2',5,[W,W],[(1420,781,1.28),(1350,747,1.25)],'boris')
seq('n3',7,[F,F,F,H],[(1200,675,.84),(1200,638,1.54),(1090,954,2.65),(1180,790,1.4)],'at two','he wipes','then')
seq('n4',11,[F,F],[(680,475,2.03),(1200,641,.85)],'so')
seq('r1',13,[F,F],[(705,470,1.7),(941,625,1.18)],'kevin')
seq('n5',15,[F]*3,[(765,541,1.28),(435,445,2.3),(455,452,2.1)],'the boy','boris says')
seq('n6',18,[E,E,B],[(1200,675,.89),(1650,670,1.92),(1200,675,.85)],"he's looking","there's")
seq('n7',21,[W,E,E],[(1100,749,1.62),(1680,632,2.6),(1590,742,1.76)],'arthur','he starts')
seq('n8',24,[E,B,E],[(1350,866,2.67),(1200,675,.83),(1310,710,1.31)],'but','somebody small')
seq('f1',27,[E],[(1390,576,1.37)])
seq('n9',28,[R,R,B,E],[(802,535,1.23),(1010,609,1.14),(1870,554,1.77),(1240,742,1.1)],'and a chimney','he ties it to',"arthur's")
seq('n10',32,[B]*3,[(1010,741,1.6),(1300,687,1.57),(1360,579,2.95)],'finch',"there's")
seq('n11',35,[E,'gr_sea:storm',B],[(1620,670,2.34),(1200,675,.81),(1590,602,4.65)],'there are',"it's")
seq('n13',38,[L,W,H,W,W],[(1200,675,.81),(1110,763,1.47),(1200,675,.92),(1550,772,1.38),(1335,770,1.15)],"tina's",'and people','the judge','they put')
seq('n14',43,[L,W,W,W,W],[(1200,675,.81),(1200,675,1.65),(1120,803,1.46),(1200,692,3.39),(1200,704,3.46)],'your feet',"it's","all your","now")
seq('n15',48,[W,L],[(1200,675,1.65),(1200,675,.81)],'and it')
PAN={'c11_4':(25,0),'c11_10':(500,-90),'c11_25':(260,-48),'c11_29':(426,0),'c11_45':(0,-230)}
def scene(s,i):
    with q.Frame(s) as f:
        t,u=f.t,f.p
        def cue(word,length=.65):
            return ramp(s.t-next(a for a,b,w in s.shot.line['words'] if w.lower().strip('.,!?')==word),0,length)
        def actor(w,x,y,d=1,k=1,emo='worried',move='idle',after=None,z=None,**kw):
            def draw(c):
                p=f.pose(w,d,emo,move)
                p.update(kw)
                spec=K.spec(w,p['_outfit'])
                spec['_ch'].hair=spec['hair']
                r=K.draw(c,w,x,y,p,t,k)
                if w=='FINCH':r['d']=d
                q.drops(c,r,t)
                if after:after(c,r)
                return r
            f.actor(w,z or y,draw)
        def grip(c,x,y,who,k=1,angle=0):
            c.save();c.translate(x,y);c.rotate(angle);c.scale(k,k)
            skin=K.CAST[who]['skin']
            for j in range(4):
                v=7*j-10
                pts=[(-11,v+1),(0,v-1),(10-(3 if j==3 else 0),v)]
                line(c,pts,'593930',9)
                line(c,pts,skin,6.7)
            line(c,[(-12,-7),(-6,-12),(3,-11)],skin,7)
            c.restore()
        def stance(a):
            return dict(motion_yaw=0,face_yaw=.08,lean=0,root_y=.066+.022*a,
                ankles={'l':(-.135,-.039),'r':(.127,-.039)},
                knees={'l':(-.107,-.216),'r':(.098,-.202)},
                reach={'l':(-.207,-.415),'r':(.205,-.435)},look=(.25,-.14))
        def palms(c,r,w):
            skin=K.CAST[w]['skin']
            for side,(x,y) in r['hands'].items():
                d=1 if side=='r' else -1
                k=r['h']/440
                c.save();c.translate(x,y);c.scale(d*k,k)
                for col,width in [('342936',9),(skin,5)]:
                    for j,h in enumerate((17,26,29,26,21)):
                        line(c,[(j*5-10,-2),(j*7-14-(5 if not j else 0),-h)],col,width)
                oval(c,0,0,14,14,skin,0)
                line(c,[(-8,0),(-3,4)],'985e49',1.8)
                c.restore()
        def brace(w,x,y=1035,k=1.16,a=1,turn=None):
            pose=stance(a+.16*sin(5*t+x))
            if turn is not None:
                d=1 if w=='BEN' else -1
                pose.update(face_yaw=d*(.07+.51*turn),look=(d*.9,d*.34*turn))
            actor(w,x,y,1,k,'soft smile' if turn and turn>.55 else 'focused',
                  after=lambda c,r:palms(c,r,w),**pose)
        def leak(c,x,top,base,a):
            if a<=0:return
            S.crack(c,a,x,top,base,t,False)
            y=top+.52*(base-top)
            def edge(d,j):
                v=j/28
                return (x+22-94*v+d*a*(22+66*v+6*sin(j*2+13*t)),y+(base+66-y)*v)
            for d in (-1,1):
                pts=[edge(d,j) for j in range(29)]
                poly(c,pts+[edge(0,j) for j in reversed(range(29))],'164455' if d<0 else '215967',0)
                line(c,pts,'9cbfbd',6*a)
                for j in range(25):
                    v=(j*.317+t*1.7)%1
                    X,Y=edge(d,28*v)
                    oval(c,X+d*(j%7)*4*a,Y,3*a,6*a,'b9d6d2',0,.8)
            oval(c,x-70,base+66,117*a,12*a,'8baead',0,.8)
        def wood(c,a,b):
            for col,width in [('231f28',70),('996343',60),('c88654',32)]:line(c,[a,b],col,width)
        if i in (10,40):
            f.put(1,lambda c:rect(c,0,0,2400,1350,'001729',.66))
            for lampx in (494,1225,2040):
                def light(c,x=lampx):
                    line(c,[(x,855),(x,560)],'192333',15)
                    q.halo(c,x,589,169,167,'ffb447',.44)
                    S.lantern(c,x,540,.71)
                f.put(699,light)
        if i in (1,38,43,49):
            f.opts.update(last={1:0,38:u,43:1,49:1-u}[i])
            if i==43:
                def crash(c):
                    for j in range(15):
                        S.spray(c,100+j*158,400+j*10,t,j,2.8*sin(pi*u))
                f.put(865,crash)
            if i==49:f.put(1440,lambda c:q.halo(c,1740,140,1290,730,'ffdcac',.38*u))
            if i==1:
                f.opts.update(pusher=lambda *a:None)
                f.put(770,lambda c:leak(c,550,437,967,1))
            else:
                def row(c,j,k,clock):
                    near=['OMAR','BEN','MOM','TINA','BAKER','JUDGE'] if i!=38 else ['OMAR','BEN','TINA']
                    c.translate(max(0,78-8*j),0)
                    if j>=12:
                        c.scale(k,k)
                        for d in (-1,1):
                            line(c,[(0,-136),(d*51,-83),(d*60,0)],'393540',38)
                            line(c,[(d*36,-222),(d*85,-151)],'655953',32)
                            oval(c,d*85,-159,16,22,'d69e73',3)
                        for h in range(6):line(c,[(0,-121-h*24),(2,-145-h*24)],['ead7ac','493b3c'][h%2],103)
                        oval(c,0,-321,62,70,['ebb080','c98158','f6d2b2'][j%3],6)
                        oval(c,0,-365,68,40,['422934','8b563c','352e32','c9ab94'][j%4],5)
                        return
                    w=(near+C.CROWD)[j]
                    p=f.pose(w,1,'focused')
                    p.update(stance(.7+.3*sin(4*t+j)))
                    r=K.draw(c,w,0,0,p,clock,k*.85)
                    palms(c,r,w)
                f.opts.update(pusher=row)
            return
        if i in (2,3,4,5,6,21):
            f.opts.update(braces=(),gap=1200 if i in (2,3,21) else 1670,
                crack={2:1-.46*u,3:.54*(1-ramp(u,0,.61)),4:ramp(u,.1,.9),5:1-.84*u,6:.16,21:.83*sin(pi*u)**4}[i])
            amount=f.opts.pop('crack')
            f.opts['crack']=0
            f.put(751,lambda c:leak(c,f.opts['gap'],389,961,amount))
            if i!=3:brace('BEN',1050,a=1-2*sin(pi*u) if i==21 else u if i==2 else 1)
            if i in (4,5,6):
                a=0 if i==4 else ramp(u,0,.55) if i==5 else 1
                x=1850-95*a
                def brace_beam(c,r):
                    for X,Y in r['hands'].values():grip(c,X,Y,'TINA',1.19,.28)
                actor('TINA',x,1057,-1,1.1,'focused',lean=-.12*a,after=brace_beam,
                      reach={'l':(-.221,-.55),'r':(-.276,-.425)})
                f.put(1048,lambda c:wood(c,(1670+82*(1-a),579),(1510+92*(1-a),1050)))
            if i in (5,6):
                def nextbeam(c,r):
                    x,y=r['hands']['r']
                    wood(c,(x-30,y+52),(x+205,y-507))
                    for X,Y in r['hands'].values():grip(c,X,Y,'BORIS',1.4,.39)
                actor('BORIS',1295,1120,after=nextbeam,motion_yaw=.62,
                      reach={'l':(.142,-.545),'r':(.183,-.635)})
        elif i in (7,40,41):
            if i==41:
                f.opts.update(crack=0,braces=(455,2190))
                brace('BEN',1100)
                brace('TINA',1525)
                brace('MOM',1308,1035)
                brace('BAKER',1960)
                f.walk('JUDGE',(2130,1050),(1740,1050),emo='focused')
            else:
                for j,w in enumerate(C.CROWD[8:14] if i==7 else ['BAKER','JUDGE','MOM',*C.CROWD[8:11]]):
                    x=130+j*300 if i==7 else 1030+j*254
                    y=1080-57*(j%3)
                    f.walk(w,(x,y),(x+(475 if i==7 else -890),y),t0=.14*j,emo='worried',after=lambda c,r:S.lantern(c,*r['hands']['r'],.43))
        elif i in (8,9,10):
            if i!=10:
                def porch(c):
                    box(c,660,975,1020,109,'a08c77',9,7)
                    box(c,929,967,305,35,'9c543a',8,4)
                    box(c,1180,310,405,662,'332b30',6,9)
                    box(c,1190,324,384,641,'856353',8,6)
                    for j in range(6):line(c,[(1200+j*65,331),(1200+j*65,963)],'69493f',4)
                    q.halo(c,1440,494,234,226,'ffb54b',.46)
                    oval(c,1430,439,66,66,'fff0bf',6)
                    line(c,[(1430,389),(1430,439),(1464,419)],'272737',8)
                    if i==9:box(c,1190,324,44,641,'674738',8,6)
                f.put(770,porch)
                actor('NEIGHBOUR11',1400,968,-1,.94)
                if i==8:
                    def door(c):
                        w=384-340*cue('knocks',1)
                        box(c,1190,324,w,641,'674738',8,6)
                        oval(c,1180+w,735,16,16,'ecb267',4)
                    f.put(974,door)
                actor('GR004',1070,987,k=1.19,reach={'r':(.25+.035*sin(16*t),-.59)},ankles={a:(dx+.058*sin(12*t+j*pi)*int(i==9),-.039) for j,(a,dx) in enumerate([('l',-.1),('r',.1)])})
            else:
                def passenger(c,r):
                    x,y=r['hands']['r']
                    M.draw(c,'sit','NEIGHBOUR11',seat=(x-50,y),scale=.82,t=t,over=dict(no_shadow=True))
                f.walk('GR004',(735,1010),(1610,1010),emo='focused',over=dict(reach={'l':(.04,-.48),'r':(.24,-.49)}),after=passenger)
        elif 11<=i<=14:
            from filmkit import core
            def command(c):
                p=f.pose('ROSIE',1,'angry')
                beat=(t*2.13)%1
                lift=sin(pi*beat)**2
                p.update(mouth=core.speaking(s.shot,s.t) if i>=13 else 0,
                         motion_yaw=.14,reach={'l':(-.17,-.52-.087*lift),'r':(.26,-.427)})
                r=K.draw(c,'ROSIE',654,705,p,t)
                x,y=r['hands']['r']
                X,Y=r['hands']['l']
                line(c,[(x,y),(x+24,y-50)],'191f29',17)
                oval(c,x+24,y-76,64,64,'20252f',5)
                oval(c,x+24,y-76,54,54,'434953',4)
                a,b=x-31-36*lift,y-63-22*lift
                line(c,[(X-8,Y+5),(a,b)],'58351d',13)
                line(c,[(X-8,Y+5),(a,b)],'e7b574',8)
                oval(c,a,b,18,12,'f1bf7e',3)
                for U,V in [(X,Y),(x,y)]:
                    for j in range(3):line(c,[(U-8,V-6+j*6),(U+7,V-6+j*6)],'ffcea3',5)
                if beat<.34:
                    for j in range(3):
                        line(c,[(x+85,y-110+34*j),(x+99+beat*79,y-110+34*j+(j-1)*17)],'ffeda3',5,1-beat/.34)
                return r
            f.actor('ROSIE',800,command)
            if i in (13,14):
                def speech(c):
                    import ifnlib as I
                    x,y,h=s.rigs['ROSIE']['head']
                    words=s.shot.line['words'][:5] if i==13 else s.shot.line['words'][5:]
                    I.bubble(c,' '.join(w for a,b,w in words),sum(a<=s.t+.06 for a,b,w in words),x+315,y-137,(x+.91*h,y+.32*h),30*t,32,415)
                f.put(1600,speech)
            for j,w in enumerate([] if i in (11,13,14) else ['TRAM2','TRAM4','BAKER']):
                f.walk(w,(1860+j*254+135,1080-j*28),(1395+j*254+135,1080-j*28),emo='worried')
            if i in (12,14):
                def cat(c):
                    x=1300-530*u if i==14 else 1300
                    y=1006-10*abs(sin(10*t))
                    T.kevin(c,x,y,'walk',2.1,t,-1,True)
                    for d in (-1,1):
                        oval(c,x+d*61+16*sin(t*10)*d,y-7,29,13,'ffcf86',3)
                f.put(1400,cat)
        elif i<=17:
            step=3.25+1.75*u if i==15 else 5
            y=540+79*step
            x=251+21*step
            def boy(c,r):
                X,Y,h=r['head']
                b=M.draw(c,'sit','BOY',seat=(X,Y-.62*h),t=t,scale=.97,yaw=0,
                    over=dict(no_shadow=True,face_yaw=.3,reach={'r':(.265,-.39)},
                              knees={'l':(-.32,-.22),'r':(.32,-.22)},
                              ankles={'l':(-.34,.117),'r':(.34,.117)}))
                for hand,(ax,ay) in b['ankles'].items():
                    hx,hy=r['hands'][hand]
                    grip(c,(hx+ax)/2,(hy+ay)/2,'BORIS',1.24)
                if i==17:T.page(c,b['hands']['r'][0]+43,b['hands']['r'][1]+35,max(.01,1.5*cue('yes')),True)
            actor('BORIS',x,y,1,1.04,'soft smile' if i==17 else 'worried',after=boy,no_shadow=True,
                  motion_yaw=0,face_yaw=-.17,look=(.14,-.75),reach={'l':(-.173,-.785),'r':(.173,-.785)})
        elif i in (18,19,22,23,24,26,27,31,35):
            f.opts.update(braces=(540,))
            if i==18:brace('BEN',707,1110,1.44)
            if i in (26,27):
                for j,w in enumerate(['GR011','GR013','GR012']):actor(w,795+j*205,978,k=1.15,look=(.7,.6))
                actor('FINCH',1660,1050,-1,1,'focused',reach={'l':(-.23,-.76)} if i==27 else {},look=(-.8,-.4))
                return
            if i in (31,35):
                for j in range(5):actor(q._WALL[20+j],1480-j*171,1010-j*3,emo='focused',reach={'r':(.32,-.45)},lean=-.1)
            def scarf(c,r):
                if i in (18,19,22,23) and (i!=23 or u<.67):
                    T.scarf_wear(c,r,2 if i!=23 else max(0,2-int(3*u)))
                if i==23:
                    x,y=r['hands']['l']
                    T.scarf_line(c,1350,980-230*u,x,y,49,0,.62)
                if i in (31,35):
                    x,y=r['hands']['r']
                    T.scarf_line(c,x-100,y+8,2430,y-45,12,1,.8)
            if i!=24:actor('ARTHUR',1640,1020,emo='focused' if i!=35 else 'worried',after=scarf,reach={'l':(-.28,-.49+.07*u)} if i==23 else {'r':(.23,-.55)},face_yaw=.45 if i!=22 else -.45+.12*sin(8*t),look=(.7,-.2) if i!=22 else (-.7,0))
            if i in (23,24):f.put(1090,lambda c:T.scarf_pile(c,1350,1010,u if i==23 else 1,.86))
        elif i in (20,25,30):
            f.opts.update(boat=False,scarf=False)
            if i==30:
                actor('FINCH',1990,725,reach={'r':(.25,-.34)},root_y=.065,lean=.29)
                def knot(c):
                    T.scarf_line(c,0,795,2100,643,90*(1-u),u,.69)
                    T.scarf_line(c,2060,642,2140,635,4,1,.83)
                    T.scarf_line(c,2090,630,2080,683,3,1,.61)
                f.put(1060,knot)
        elif i in (28,29):
            if i==28 and not cue('gone',.1):
                f.opts.update(piano=True,x=1170)
                actor('FINCH',105,915,reach={'r':(.14,-.42)})
                f.put(995,lambda c:T.scarf_line(c,-25,775,155,775,7,0,.55))
            else:
                a=next(a for a,b,w in s.shot.line['words'] if w.startswith('gone'))
                q.finch_run(f,.41*ramp(s.t,a,s.shot.stop/30) if i==28 else .41+.59*u)
        elif 32<=i<=37:
            x={32:766+260*u,33:1026+325*u,34:1351+158*u,36:1509+148*u,37:1657+155*u}[i]
            def elsie(c,X,Y,time,k):
                p=C.wardrobe('ELSIE','coat','wet')
                p.update(C.face('soft smile' if i==37 and u>.31 else 'focused' if i==36 else 'angry' if i==34 and cue('annoyed',.22) else 'worried',t),reach={'l':(-.292,-.50)},look=(-.83,.76 if i==34 else 0))
                r=M.draw(c,'sit','ELSIE',t=time,d=-1,scale=k,seat=(X,Y),over=p)
                a,b=r['hands']['l']
                line(c,[(a-14,b+25),(a,b),(a+14,b+25)],'68482d',4)
                if i in (34,37):grip(c,a,b,'ELSIE',.87)
                T.lamp(c,a,b+56,1.14,False,time)
                if i==34:
                    drop=cue('wet',.55)
                    oval(c,a+8,b+99+drop*45,4,8,'aad1d3',0,1-drop)
            f.opts.update(height=6 if i==37 else 18,x=x,start=(0,935),ride=dict(scale=.85,crew=[elsie,'FINCH']))
            if i==34:
                # Capture the world-space grip from the actual moving rowboat.
                hands=[]
                def pull(c,X,Y,time,k):
                    slide=.044*sin(time*3)
                    reach={'l':(.085+slide,-.48),'r':(.24+slide,-.49)}
                    r=M.draw(c,'sit','FINCH',seat=(X,Y),scale=k,t=time,
                             over=dict(C.wardrobe('FINCH',state='wet'),reach=reach))
                    hands[:]=[c.user_to_device(*pt) for pt in r['hands'].values()]
                def yarn(c):
                    points=sorted(c.device_to_user(*pt) for pt in hands)
                    for a,b in zip([(0,935)]+points,points+[(2100,643)]):
                        T.scarf_line(c,*a,*b,0,1,.69)
                    for a,b in points:grip(c,a,b,'FINCH',.97,1.43)
                f.opts.update(scarf=False,ride=dict(scale=.85,crew=[elsie,pull]))
                f.put(1001,yarn)
            if i==37 and not cue("they've",.08):
                def reverse(c,t):
                    c.translate(298+155*u,-73)
                    for j in range(4):
                        for n in range(3):
                            box(c,-540+n*380-165*(j%2),-317+j*161,380,161,'526472',9,7)
                    p=f.pose('ARTHUR',1,'worried')
                    p.update(face_yaw=.49,look=(.83,0),reach={'r':(.23,-.49)})
                    r=K.draw(c,'ARTHUR',0,480,p,t,1.51)
                    q.drops(c,r,t)
                q.insert(f,reverse)
            if i==36:
                f.opts.update(boat='row',x=2050+88*u,y=820,ride=dict(scale=.34,stroke=0,crew=['ELSIE','FINCH']))
                def endwall(c):
                    for j in range(4):
                        box(c,-40,708+j*86,325,86,'53636b',6,5)
                    line(c,[(0,710),(286,710)],'99a9a6',11)
                f.put(790,endwall)
                def span(c,r):
                    X,Y=r['hands']['r']
                    T.scarf_line(c,X,Y,2400,776,76,.7,.38)
                actor('ARTHUR',204,708,k=.39,z=982,reach={'r':(.23,-.49)},after=span)
        elif i in (44,48):
            skid=cue('slide',1.24) if i==44 else 1
            land=cue("somebody's",.42) if i==44 else 1
            shift=0 if i==44 else 35*cue('moves',.7)+78*cue('by',1.03)
            def feet(c,t):
                q.grad(c,-800,-460,1600,920,'3c454e','866954')
                for j in range(34):
                    oval(c,(j*311)%1400-700,(j*73)%420-96,13+j*2,6,'a4b5bc',0,.28)
                for y in (-396,-230,-64,102):
                    box(c,-915-shift,y,598,166,'475867',8,7)
                    line(c,[(-780-shift,y+7),(-332-shift,y+7)],'91a2a6',7)
                rect(c,-320-shift,-450,shift,709,'121f29')
                line(c,[(-316,-424),(-316,260)],'ad9e81',8)
                def shoe(x,y,mom=False):
                    c.save();c.translate(x,y);c.scale(-1,1)
                    box(c,-80,-590,157,570,'b6928d' if mom else '46434a',15,9)
                    if not mom:
                        for j in range(6):rect(c,-74,-547+j*84,145,38,'d6c7a5')
                        box(c,-95,-131,186,83,'685643',9,7)
                    box(c,-96,-74,209,102,'aa7455' if mom else 'ece4d7',38,8)
                    box(c,-108,-36,321,111,'f0d6bb' if mom else 'b7b6b3',39,9)
                    box(c,-111,44,329,42,'7d5247' if mom else '746151',12,7)
                    if mom:
                        for j in range(6):oval(c,64+j*21,-34-13*sin(j*.6),24,23,'fff0d0',3)
                        line(c,[(89,6),(123,26),(160,4)],'bf8280',8)
                    else:
                        for j in range(3):line(c,[(37+24*j,-36),(57+24*j,-7)],'fffcec',10)
                        for j in range(8):oval(c,-71+j*36,35+11*sin(j*4),13,12,'79634a',0)
                    c.restore()
                c.save();c.translate(-173,0);c.scale(.76,1)
                for x,y in [(-16,15),(110,138)]:
                    for j in range(4):
                        line(c,[(x-162,y+69+10*j),(x+340*skid,y+69+10*j)],'523c32' if j%2 else '644738',13)
                    shoe(x+340*skid,y)
                shoe(777+210*(1-land),140-330*(1-land),True)
                c.restore()
            q.insert(f,feet)
        else:
            f.opts.update(crack=0,braces=(455,2190))
            brace('OMAR',724 if i>=46 else 827)
            brace('TINA',1710 if i>=46 else 1555)
            if i==42:
                brace('JUDGE',1750)
                brace('BAKER',1960)
            if i>=45:
                turn=0 if i==45 else ramp(u,.13,.69) if i==46 else 1
                brace('BEN',1100,turn=turn)
                brace('MOM',1308,turn=turn)
            else:
                brace('BEN',1100)
                if i==42:brace('MOM',1308,1035)

def move(camera,shot,u):
    if not shot.action.startswith('c11_'):return camera
    x,y,z=shot.camera
    v=u/shot.duration
    dx,dy=PAN.get(shot.action,(0,0))
    if shot.action=='c11_37':dx=155;x=1498
    if shot.action=='c11_34':dx=158;x=1305
    return dict(camera,cx=x+dx*v,cy=y+dy*v,z=z*(1+.045*v))

# The flooded street is waded, the porch and end of the wall are added here.
# The rescue tree and the upper stretch of the hill road are beyond SL's dry zones.
WAIVE={'FEET_OFF_FLOOR':{'c11_'+str(j) for j in (7,8,9,10,12,14,30,36,40)}}
# The reverse angle changes to Elsie's face at “they've” within this storyboard row.
WAIVE['POP']={'c11_37'}
