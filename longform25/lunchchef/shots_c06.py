"""The last label and six days of practice."""
import lc_kit as q
from lc_kit import Frame,T,C,K,ramp,box,oval,line,rect
from math import sin,pi
CUTS=[]
B,O='BEN','OMAR'
D,H,M,S,L,G='lc_door:night','lc_home','lc_bath','lc_kitchen+stove','lc_cafeteria','lc_gate'
I=q.INSERT
X=C.CROWD[32:]
def seq(lid,j,keys,views,*words):
    beats=[]
    for i,v in enumerate(views):
        n=j+i
        name='c06_'+str(n)
        globals()[name]=lambda s,n=n:draw(s,n,s.u,s.u/s.length)
        key=keys[i] if isinstance(keys,list) else keys
        beats.append(q.cut(key,name,v,'close' if v[2]>2 else 'medium',lid[0]!='n',push=True))
    CUTS.append(('c06_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))
seq('n1',1,D,[(1210,776,1.57),(1500,735,2.24)],'he had')
seq('o1',3,D,[(1430,625,3.1)])
seq('b1',4,D,[(904,616,3.18)])
seq('n2',5,D,[(1200,695,1.75),(1190,648,3.25),(1200,634,4.12)],'then','you read')
seq('n3',8,H,[I,(1490,713,3.03),(1710,790,1.48)],'so','if')
seq('n4',11,M,[(1120,449,1.65),(1000,397,2.49)],'when something sad')
seq('n5',13,M,[(1175,397,2.05)])
seq('n6',14,[S,L,L+'+gallery',L],[(1430,721,1.82),q.LENSES['HATCH'],(1200,670,.81),(1070,784,1.85)],'two','nobody dances','they put')
seq('n7',18,[S,S],[(1560,638,3.37),(1560,645,4.06)],'you look')
seq('n8',20,[G,G+'+line',L],[(816,760,1.61),(1200,720,.85),(1690,859,2.06)],'you wait','it turns')
seq('n9',23,['hospital_room',G+'+snow',L+'+withsnow',L+'+withsnow'],[(1010,824,1.26),(880,790,1.32),(1780,789,1.8),(1200,661,.82)],'gus','he eats','the sign')
def invite(c,x,y,z=1):
    c.save();c.translate(x,y);c.scale(z,z)
    box(c,-205,-148,410,296,'fff4d8',9,5)
    box(c,-188,-131,376,262,'c88765',6,0)
    box(c,-182,-125,364,250,'fff4d8',6,0)
    for dx in [-21,21]:
        c.arc(dx,-65,32,0,2*pi);c.set_source_rgb(.8,.54,.22);c.set_line_width(9);c.stroke()
    T.text(c,0,8,'Our Wedding',308,42)
    T.text(c,0,74,'NOVEMBER 24',257,22)
    c.restore()
def draw(s,n,t,u):
    with Frame(s,set_live=n!=19) as f:
        if n<=5:
            f.on(B,at='center',emo='numb',over=C.floor_look() if n>=4 else {'look':(1,.27)})
            f.carry(O,'box','omar',-1,'holding',opened=n>=2,contents='mash' if n>=2 else None)
        elif n==6:
            f.opts['tape']=ramp(t,.45,1.31)
            
            def press(c):
                x=1064+283*ramp(t,.45,1.31)+1250*(1-ramp(t,0,.45)+ramp(t,1.31,1.9))
                q.finger(c,x,624,.52,skin='b5734e',sleeve='407855',s=.68)
            f.put(1190,press)
        elif n==7:f.opts['tape']=1
        elif n==8:
            def paper(c,t):
                rect(c,-660,-370,1320,740,'826253')
                for y in range(-300,380,110):line(c,[(-660,y),(660,y)],'5e4841',4)
                box(c,-353,-246,79,232,'88412f',18,5)
                line(c,[(-313,-14),(-313,32),(-427,32),(-427,146),(-196,146),(-196,32),(-313,32)],'c7d1d2',16)
                for j in range(5):line(c,[(-399+43*j,146),(-399+43*j,188)],'d7d5c9',12)
                a=1-2*ramp(u,.38,.88)
                c.save();c.translate(112,0);c.scale(max(.01,abs(a)),1)
                if a>0:invite(c,0,0)
                else:box(c,-205,-148,410,296,'efe5cd',9,5)
                c.restore()
                q.finger(c,112+183*abs(a),83,.26)
            q.insert(f,paper)
        elif n in (9,10):
            f.opts['table']=True
            f.seat(B,'left',emo='hurt' if n==9 and u<.37 else 'numb',over={**C.floor_look(),'lean':.07*sin(t*2)})
            f.put(1240,lambda c:T.prop(c,'spoon',1510,963,1.35,angle=1.45))
        elif n<=13:
            down=ramp(t,3.38,3.93) if n==11 else ramp(t,1.32,1.89) if n==12 else 1
            emo='numb' if down>.65 or n==11 and t<2.2 else 'proud' if n==11 else 'holding'
            p=C.pose(B,t,1,emo);p.update(C.floor_look(down))
            f.opts.update(reflect=B,pose=p)
            
            def notes(c):
                if n==13:
                    box(c,1260,224,185,354,'fff2cc',4,3)
                    T.text(c,1350,265,'NOV',110,32)
                    for i in range(6):
                        y=309+45*i
                        T.text(c,1320,y,str(25+i),50,27)
                        if t>.23*i:line(c,[(1366,y),(1376,y+10),(1404,y-16)],'804037',7)
                elif n==12:invite(c,757,461,.54)
                else:
                    box(c,669,408,190,142,'fff3d3',4,3)
                    rect(c,680,419,168,104,'6fbaca')
                    for j in range(4):line(c,[(682,427+j*23),(843,462+j*19)],'ffefbc',5)
                    oval(c,761,461,19,18,'483033')
            f.put(1280,notes)
        elif n in (14,18,19):
            f.opts['steam']=False
            down=ramp(u,.72,.97) if n==18 else 1
            f.on(B,at='right',d=-1,emo='proud' if n==18 and .33<u<.72 else 'numb',over=C.floor_look(down))
            if n==14:
                def soup(c):
                    box(c,1050,489,221,117,'fff1cd',6,4)
                    T.text(c,1160,548,'DEC 1',178,48)
                    box(c,943,913,972,392,'a7b0b2',16,6)
                    T.food(c,'cold_soup',1300,964,2.2)
                f.put(1300,soup)
        elif n==15:q.HATCH(f)
        elif n==16:f.crowd('still')
        elif n==17:
            f.carry(X[0],'tray',(873,1170),emo='numb',contents='cold_soup')
            f.on(X[1],at=(1320,1170),d=-1,emo='numb')
        elif n in (20,21):
            f.opts.update(queue=8 if n==20 else 21,advance=ramp(u),boat=False)
            f.on(B,at='left',emo='numb')
            f.walk(X[0],(1012,1135),(1490,1135),t0=.36,emo='numb') if n==21 else f.on(X[0],at='right',d=-1,emo='numb')
        elif n in (22,25,26):
            if n in (25,26):
                def window(c):
                    from lc_final import schoolbus
                    rect(c,1610,0,790,1010,'b8aaa1')
                    for row in range(14):
                        y=74*row
                        line(c,[(1610,y),(2400,y)],'d2c7bb',4)
                        for x in range(1610+84*(row%2),2400,168):line(c,[(x,y),(x,y+74)],'d2c7bb',4)
                    box(c,1602,0,35,1010,'756454',4,3)
                    box(c,1610,977,790,45,'675456',3,3)
                    box(c,1740,488,608,389,'926a51',12,7)
                    rect(c,1756,504,576,357,'c6d2d3')
                    rect(c,1756,770,576,91,'ebeae4')
                    schoolbus(c,2044,791,45)
                    for j in range(34):oval(c,1770+j*97%540,522+(j*53+42*t)%310,4,4,'ffffff',0)
                f.put(978,window)
            if n==26:
                f.seat('GUS','left','table',eat=False,emo='numb',over={'look':(0,1),'lean':.06*sin(t*2)})
            else:f.taste('GUS' if n==25 else X[3],'nothing',seat='left',kind='cold_soup',before='numb',after='numb')
            for x in ([1810,2010] if n in (25,26) else [1810]):
                f.put(1320,lambda c,x=x:T.food(c,'cold_soup',x,997,1.25))
        elif n in (23,24):
            if n==23:
                def snowfall(c):
                    # Inner panes of the hospital window below the lowered blind.
                    c.save();c.rectangle(1257,501,331,186);c.clip()
                    rect(c,1257,501,331,186,'9bb5cc')
                    for j in range(7):
                        x=1257+49*j
                        y=581+24*sin(j*3.7)
                        rect(c,x,y,46,136,'72869a')
                        rect(c,x,y,46,7,'fffefa')
                        for k in range(6):
                            rect(c,x+9+20*(k%2),y+16+19*(k//2),9,11,'ffe7ae')
                    rect(c,1257,651,331,36,'e9f3fa')
                    for i in range(46):
                        oval(c,1257+(i*77+13*t)%331,501+(i*49+57*t)%186,3,3,'ffffff',0)
                    rect(c,1418,501,8,186,'ffffff')
                    rect(c,1257,561,331,8,'ffffff')
                    c.restore()
                    c.move_to(1563,522);c.curve_to(1515,480,1490,547,1563,587)
                    c.curve_to(1636,547,1611,480,1563,522)
                    c.set_source_rgb(.72,.24,.32);c.fill()
                f.put(750,snowfall)
            if n==24:
                f.opts.update(queue=17,boat=False)
                f.carry('GUS','bag','right',-1,'numb')
            for j in range(3):
                x=(392+j*386 if n==23 else 211+j*261)
                f.on(X[5+j],at=(x,1100+59*(j%2)),emo='numb',over={'_outfit':dict(top=['77ac9a','e2e0c9','669988'][j],costume='shirt')})
WAIVE={
    # School queue starts on the drawn steps above the foreground paving polygon.
    'FEET_OFF_FLOOR':{'c06_20','c06_21','c06_24'},
    # Gus has a cap and moustache. The background teenagers have neither.
    'LOOKALIKE':{'c06_24','c06_25','c06_26'},
}
