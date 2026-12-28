"""Monday and the night count."""
from filmkit import core
import gr_kit as q
from gr_kit import Frame,T,P,S,box,oval,line,ramp,sin,pi
CUTS=[]
B,A,W='BEN','ARTHUR','WARDEN'
H,C,D='gr_hall+breakfast','gr_cell:night','gr_corridor:night'
V=C+'+window'
R='gr_sea+moon'
def seq(lid,keys,views,*words):
    beats=[]
    for i,(key,v) in enumerate(zip(keys,views)):
        name='c08_'+lid+'_%02d'%(i+1)
        globals()[name]=play
        dlg=lid[0]!='n'
        if isinstance(v,str):b=q.reprise(key,name,v)
        else:b=q.cut(key,name,v,'close' if dlg else 'medium',dlg and len(keys)==1,push=True)
        beats.append(b)
    CUTS.append(('c08_'+lid,beats,[(w,(i+1)/len(beats)) for i,w in enumerate(words)]))

def hatch(c):
    for y in (165,859):
        box(c,300,y,1830,274,'283442',12,9)
        for x in range(430,2150,138):oval(c,x,y+(246 if y<400 else 26),10,10,'647581',4)

def sleepers(f):
    def bed(c):
        # Separate iron headboards either side of the bedside table.
        for j,w in enumerate((B,A)):
            x=746+908*j
            box(c,x-330,550,660,469,'344150',24,9)
            for a in (x-321,x+321):
                box(c,a-13,515,26,550,'586873',8,5)
                oval(c,a,516,19,19,'98acaf',4)
            box(c,x-300,590,600,243,'f1e8d6',76,6)
            c.save();c.rectangle(x-230,410,460,410);c.clip()
            p=f.pose(w,1 if not j else -1,'worried' if not j else 'neutral')
            p.update(no_shadow=True,blink=j,look=(1,-.3),mouth=.69 if j else 0,face_roll=-.13 if j else 0)
            q.K.draw(c,w,x,1093,p,f.t,1.23)
            c.restore()
            y=773+4*sin(f.t*2)*j
            box(c,x-327,y,654,345,'507d74',36,9)
            box(c,x-326,y-9,652,64,'b5d0bd',24,6)
            for a in (-260,-240,240,260):box(c,x+a,y+55,9,280,'e7debd')
        box(c,1076,683,274,82,'414e5a',7,4)
        box(c,1087,760,226,326,'704333',8,6)
        box(c,1100,804,200,106,'a96944',6,5)
        oval(c,1200,854,12,10,'ebba68',3)
        box(c,1076,749,248,41,'ad724e',6,5)
        for d in (-1,1):
            line(c,[(1200+d*31,719),(1200+d*44,746)],'31313a',12)
            oval(c,1200+d*46,626,27,16,'cf724d',5)
        P.clock(c,1200,681,55,3,0)
    f.put(1400,bed)

def memory(f,z):
    def draw(c):
        # Cold street, a single gas lamp and the back of Holt's nightdress.
        box(c,0,0,2400,1350,'172437')
        box(c,360,55,1680,1100,'705144',20,10)
        box(c,433,116,1534,961,'415877',4,9)
        for j in range(7):
            x=434+j*218;y=355+45*(j%3)
            box(c,x,y,218,880-y,'233550' if j%2 else '293b55')
            q.poly(c,[(x,y),(x+110,y-84),(x+218,y)],'172638',4)
            for a in (40,130):
                for b in (y+47,y+177):box(c,x+a,b,46,81,'152841',4,3)
        box(c,434,795,1530,269,'445776')
        line(c,[(434,837),(1960,837)],'8891a1',9)
        for k in range(8):line(c,[(465+200*k,802),(437+200*k,834)],'667893',4)
        box(c,1701,500,18,320,'142135')
        for k in range(10):oval(c,1710,486,186-k*15,188-k*15,'ffcd78',0,.043)
        q.poly(c,[(1660,431),(1760,431),(1744,536),(1676,536)],'ffe2a3',9)
        q.poly(c,[(1645,433),(1710,382),(1775,433)],'182638',6)
        oval(c,1710,865,151,17,'ffd599',0,.24)
        box(c,434,256,1532,30,'553c38',4,6)
        box(c,712,109,42,966,'664c43',4,6)
        box(c,332,958,1736,135,'926956',4,9)
        line(c,[(341,991),(2055,991)],'513e40',9)
        # The last stroke follows the chalk tip.
        v=8*z
        def mark(j,k):
            x=1198+23*j
            return (x-10*k,557+65*k)
        for j in range(8):
            k=ramp(v-j)
            if k:line(c,[mark(j,0),mark(j,k)],'fff8db',8)
        j=min(7,int(v));x,y=mark(j,ramp(v-j))
        a=x-20;b=y+27
        skin='b97e5d'
        q.poly(c,[(887,748),(1066,736),(1142,820),(1212,1310),(728,1310),(813,815)],'ddd4c3',8)
        for i in range(4):line(c,[(889+i*50,818),(833+i*89,1250)],'b7afab',7)
        line(c,[(842,819),(792,988),(778,1176)],'1e2030',88)
        line(c,[(842,819),(792,988),(778,1176)],'d9cebd',73)
        for col,w in [('201f2a',90),('e4dac9',77)]:
            line(c,[(1080,805),((1080+a)/2+30,763-35*z),(a-16,b+37)],col,w)
        line(c,[(a-45,b+27),(a+13,b+56)],'946e69',12)
        oval(c,a,b,31,32,skin,5)
        line(c,[(a-2,b+10),(x,y)],'fff3d9',11)
        T.finger(c,[(a-19,b-8),(a+4,b-15),(a+14,b-5)],17,skin)
        oval(c,968,755,106,51,'fff3d9',6)
        for d in (-1,1):oval(c,969+158*d,626,30,39,skin,6)
        oval(c,970,581,183,185,'372733',9)
        for d in (-1,1):
            for k in range(3):
                line(c,[(970+d*15,424+k*30),(970+d*95,472+k*34),(970+d*147,565+k*40)],'583b40',9)
            for k in range(5):
                h=970+d*(132+13*k+6*(-1)**k)
                oval(c,h,699+k*35,45-4*k,39,'49303a',6)
            oval(c,h,877,23,37,'352333',5)
            box(c,h-31,845,62,22,'d79563',8,4)
    f.put(1550,draw)

def play(s):
    with Frame(s,suitcase=False) as f:
        i=int(s.shot.action[-2:]);l=f.id[4:];u=f.p
        if l=='n1':
            if i==4:
                f.on(B,at=(1040,1040),emo='worried',over=dict(look=(1,-1)))
                return
            def waiting(c,r):
                x,y=r['hands']['r']
                oval(c,x+7,y,17,13,T.BEN,2)
                for k in range(4):
                    T.finger(c,[(x+12,y-8+k*5),(x+25,y-10+k*5),(x+34-abs(1-k)*4,y-15+k*6)],6)
                T.finger(c,[(x,y-6),(x+6,y-16),(x+14,y-19)],9)
            f.seat(B,'bench_l',after=waiting,emo='worried',over=dict(look=(1,-.35 if i==3 else .35),reach=dict(r=(.33,-.41))))
            def meal(c):
                oval(c,850,892,107,31,'e5d9b9',5)
                oval(c,850,886,89,19,'b3773e',3)
                if i==1:
                    x=1450-940*u
                    box(c,x,874,174,66,'fff1dd',4,6)
                    line(c,[(x,874),(x+87,926),(x+174,874)],'865943',5)
            f.put(1182,meal)
            if i==2:f.walk('TINA',(1920,1040),(1420,1040),t0=0,emo='worried')
            if i==3:f.on('TINA',at=(1420,1040),d=-1,emo='worried',over=dict(look=(-1,.4),lean=-.13*ramp(u),reach=dict(l=(-.24,-.66),r=(-.15,-.64))))
        elif l=='n3':q.BARS(f,ramp(u,.12,.9),False)
        elif l=='n4' and i==1:
            q.LAMP(f);f.opts.update(open=1)
        elif l in ('b1','n4','a1','b2','a2'):
            f.opts.update(open=1)
            f.on(B,at=(1010,1040),emo='worried' if l!='b2' else 'focused',
                 over=dict(look=(1,-.3),lean=.16*(1-u) if l=='b1' else 0))
            h=q.K.height(A,s.scale(1020))
            def rail(c,r):
                x,y=r['hands']['r']
                for col,w in [('333946',26),('879398',16)]:
                    line(c,[(x,894),(x,y),(1720,y),(1720,823)],col,w)
                for hand in ('l','r'):
                    x,y=r['hands'][hand]
                    oval(c,x,y,17,17,'efbe9a',3)
                    for k in range(4):
                        a=x-13+8*k
                        T.finger(c,[(a,y+2),(a-2,y-(27 if hand=='l' else 14)+abs(1-k)*3)],8,'efbe9a')
                    T.finger(c,[(x+9,y+7),(x+20,y-4)],10,'efbe9a')
            f.on(A,at=(1485,1020),d=-1,emo='worried' if l!='a2' or u<.55 else 'soft smile',
                 after=rail,over=dict(look=(-1,-.72 if l=='n4' else .05),
                                      reach=dict(l=(-194/h,-442/h),r=(122/h,-246/h))))
        elif l=='n6':
            if i==1:
                # the last bit of the bend goes on through the word "squeak"
                w=next((a for a,b,z in s.shot.line['words'] if z.lower().startswith('squeak')),s.shot.line['t1'])
                q.BARS(f,1-.72*ramp(u,.04,.5)-.28*ramp((s.t-w+.12)/.62),False)
            else:
                def omar(c,x,y,t,k):
                    v=u*2%1
                    bite=ramp(v,.02,.45)-ramp(v,.59,.96) if i==3 else 0
                    r=q.M.draw(c,'sit','OMAR',x,y+110*k,t,1,k,seat=(x,y),
                               over=dict(emo='worried',face_yaw=.48,reach=dict(r=(.24-.11*bite,-.43-.23*bite)),look=(-.8,.2)))
                    if i==3:
                        a,b=r['hands']['r']
                        if v<.69:T.toast(c,a,b-24,.94-.65*ramp(v,.44,.68))
                        if u<.5:T.toast(c,x-95,y-90,.92)
                f.opts.update(x=1200+680*ramp(u) if i==4 else 1200)
                q.SWAN(f,(None,omar),rate=6 if i==4 else 0,wake=.55 if i==4 else 0)
                f.put(803,lambda c:P.crag(c,182,1012,508,484))
        elif l=='n7':
            if i==2:
                n,p=q.count_at(f.id,s.t)
                def counter(c,t):
                    T.place(c,0,0,8)
                    T.palm(c,T.HOLT,'8e8888')
                    T.clicker(c,0,0,n,p)
                    T.grip(c,T.HOLT,-16,10)
                    T.finger(c,[(26,3),(21,-15),(9,-25+4*p),(-7,-23+4*p)],11,T.HOLT)
                    c.restore()
                q.insert(f,counter)
            elif i==3:f.walk(W,(1790,1090),(1200,1090),emo='worried',t0=0)
            else:
                sleepers(f)
                if i==4:f.put(1500,hatch)
        elif l in ('b3','b4','n9'):
            f.on(B,at=(1000,1060),emo='worried' if l=='b3' else 'focused',over=dict(look=(1,-.45)))
            if l!='n9':f.put(1500,hatch)
        elif l=='w1' and i==2:
            memory(f,ramp(u,.23,.96))
        else:
            f.lantern(880,560)
            wall=l=='w2'
            shine=wall and s.t>=s.shot.line['words'][-4][0]
            f.on(W,at=(1200,1090),d=1 if wall else -1,emo='holding' if shine else 'focused',
                 over=dict(look=(1,-.19) if wall else (-1,-.57 if l=='w3' and i==1 else .23),
                           face_yaw=.62 if wall else -.35,mouth=core.speaking(s.shot,s.t)))

seq('n1',[H,H,H,'gr_cell'],[(915,862,3.84),(1200,694,.97),(1100,590,1.54),(1200,488,1.24)],'nobody sits','they think','but then')
seq('n3',[V],['BARS'])
seq('b1',[C],[(1180,638,2.05)])
seq('n4',[V,C],['LAMP',(1270,646,1.93)],"he's got")
seq('a1',[C],[(1430,567,3.38)])
seq('b2',[C],[(965,587,3.36)])
seq('a2',[C],[(1430,573,3.44)])
seq('n6',[V,R,R,R],['BARS',(1200,669,.87),(1320,682,2.43),(1370,722,.95)],'behind the','he eats','then he')
seq('n7',[C,D,D,C],[(972,678,2.22),'CLICK',(1470,963,1.87),(1200,675,1.16)],'click','warden',"she's counting")
seq('b3',[C+'+reverse'],[(965,621,2.84)])
seq('w1',[D,D],[(1200,640,2.03),(1190,652,1.19)],'he said')
seq('b4',[C+'+reverse'],[(970,615,3.25)])
seq('w2',[D],[(1290,575,2.77)])
seq('n9',[C],[(1180,458,1.25)])
seq('w3',[D,D],[(1170,610,2.17),(1190,584,3.43)],"it isn't")

WAIVE={
    # A deliberate overhead crop on Ben's open hand, letter and bowl.
    'HEAD_EDGE':{'c08_n1_01'},
    # Arthur looks left to Ben but refuses to let go of the bed on his right.
    'ARM_DIR':{'c08_b1_01','c08_n4_02','c08_a1_01','c08_a2_01'},
}
