"""Saltby finds out. Ink experiments and the first promise."""
import dr_kit as q
from dr_kit import I,T,ramp as R,sin,pi
from la_core import box,oval,line,rect,label,poly
K='dr_kitchen:night'
G='dr_garden:dusk'
H='dr_harbour:dusk'
D='dr_room:night'
CUTS=[]
def seq(lid,words,*rows):
    beats=[]
    for i,(stage,view,fn) in enumerate(rows):
        name='c02_'+str(sum(len(row[1]) for row in CUTS)+i+1)
        def action(s,fn=fn):
            with q.Frame(s) as f:fn(f)
        globals()[name]=action
        beats.append(q.cut(stage,name,view or (1200,675,1),dlg=lid[0]!='n'))
    CUTS.append(('c02_'+lid,beats,[(w,i/len(rows)) for i,w in enumerate(words.split('|'),1)]))

def lunch(f):
    f.seat('BEN','ben',emo='shame')
    f.seat('OMAR','omar',emo='laugh')
    def phones(c):
        for j,x in enumerate((542,625,1050,1150)):
            c.save();c.translate(x,945+18*sin(f.p*6+j));c.rotate(.32 if j<2 else -.32)
            line(c,[(0,24),(0,300)],('ac5446','764762','cd7252','398562')[j],53)
            oval(c,0,19,31,43,('ffc991','a35b40')[j%2])
            box(c,-28,-75,56,102,'372f40',9)
            oval(c,0,-57,10,10,'a2babe')
            if abs(f.p-.17-j*.22)<.04:q.halo(c,0,-56,113,113,'ffffff',1)
            c.restore()
    f.put(1300,phones)
    f.put(1250,lambda c:I.draw(c,'cat',726+186*f.p,985,327,2.28*f.p,'walk'))
def press(f,k=0):
    f.opts['arrival']=.76+.24*R(f.p) if k==0 else 1
    def drip(c,r):
        x,y=r['hands']['r']
        q.OB.mic(c,x,y,300,rot=.54,cube='TV')
        for j in range(3):oval(c,x+8*j,y+20+(f.p*310+j*48)%135,4,9,'9ee2ec')
    f.on('HOST',at=(965,1260),emo='smile' if k<2 else 'sad',after=drip if k==2 else None,over={'ra':(.8,1.1)} if k==2 else {})
    def paint(c):
        for x in (1242,1388):box(c,x,1020,21,177,'975736')
        box(c,1210,996,234,30,'ed9947')
        I.draw(c,'cat',1326,996,395,f.t,'interview' if k<2 else 'wave',-1)
        for x in (695,784,882):line(c,[(790,810),(x,1240)],'382f41',17)
        box(c,680,713,175,122,'413846')
        poly(c,[(850,754),(901,726),(901,822),(850,796)],'312e39')
        oval(c,705,733,10,10,'ff5949')
        if k==2:
            for j in range(38):
                x=640+j*137%1000;y=500+(j*119+f.p*1680)%775
                line(c,[(x,y),(x-12,y+36)],'d9f6ff',3,.66)
    f.put(1250,paint)
seq('n8','by dinner|and the cat',('dr_school:day',(843,861,2.1),lunch),(G,(1380,721,1.03),press),(G,(1281,892,4),lambda f:press(f,1)))
seq('n1','four hundred',(H,'wide',lambda f:f.on('ROSIE',at=(900,1200),emo='sad')),(G,(1134,887,1.98),lambda f:press(f,2)))

def meal(f,k):
    rosie=k in (3,4,5,6)
    f.seat('BEN','table_l',over={'lean':.125*sin(pi*f.p),'look':(.58,.3)},emo='shame' if k in (6,7) else 'smile')
    f.seat('ROSIE' if rosie else 'OMAR','table_r',emo='sad' if k==5 else 'happy' if k!=7 else 'shock')
    def table(c):
        if k==1:
            x=1710-95*R(f.p)
            box(c,x-75,950,150,42,'8b4541')
            box(c,x-70,952,140,21,'f7db93')
            line(c,[(x-57,963),(x+57,963)],'262133',10)
            oval(c,1881,986,91,14,'fff7de')
            box(c,1812,927,138,61,'934c3b')
            box(c,1812,922,138,19,'ffe7cd')
            label(c,'17',1880,921,56,'fa6571')
        else:
            box(c,1530,958,284,37,'a65037')
            box(c,1535,952,273,30,'fff0d5')
            if k==3:label(c,'FROM ROSIE',1670,976,24,'8e4946')
            if k==7:
                I.draw(c,'study',1615,977,204,0)
                pts=[(1717+i*4,927+27*sin(pi*i/27)) for i in range(28)]
                line(c,pts,'633e29',29);line(c,pts,'ffd54b',23)
                line(c,[(1824,930),(1830,911)],'80642a',9)
            for j,col in enumerate(('cc3640','e59531','529e71')):line(c,[(1850,960+j*13),(1930,958+j*13)],col,9)
    f.put(1550,table)
def gift(f,snacks=False):
    def paint(c,t):
        T.PAGE(c,t,None,hand=False);c.scale(2,2)
        if snacks:
            box(c,131,93,635,332,'eab474')
            poly(c,[(132,94),(449,301),(766,94)],'ffe5a9')
            label(c,'SNACK FUND',451,177,51,'864435')
            for j in range(4):
                x=233+j*145
                label(c,'WK '+str(j+1),x,354,36,'6e422f')
                line(c,[(x-50,364),(x+51,303)],'c43b36',7)
            oval(c,561+72*f.p,427+65*R(f.p),10,7,'ac632b')
        else:
            box(c,141,199,620,150,'62354a')
            box(c,154,211,594,127,'efb268')
            y=259+34*R(f.p)
            line(c,[(223,y),(672,y)],'231f30',35)
            line(c,[(214,y-8),(623,y-8)],'605868',6)
            poly(c,[(673,y-16),(724,y),(673,y+16)],'ffe074')
            rect(c,316,y-18,14,36,'ffd456')
            box(c,302,91,312,88,'fff4cf');label(c,'FROM OMAR',458,151,41,'803c36')
    q.insert(f,paint)
seq('n2','your best|it cost',(K,(1719,833,2.38),lambda f:meal(f,1)),(K,None,gift),(K,None,lambda f:gift(f,True)))
def tall(f):
    f.on('BEN',at=(785,1230),emo='happy')
    f.on('OMAR','idle',at=(1165,1230),d=-1,emo='confident',over={'reach':{'l':(-.26,-.67-.18*R(f.p,.05,.63))}})
seq('o1','',(K,(1001,737,1.95),tall))
def rules(f,k):
    def paint(c,t):
        T.PAGE(c,t,None,hand=False);c.scale(2,2)
        if k==0:
            label(c,'RULES',435,147,76,'3e3036')
            label(c,'BIRTHDAY',365,308,54,'754f44')
            label(c,'17',633,317,85,'392d39')
            a=2*pi*R(f.p,.23,.92)
            line(c,[(633+81*q.cos(a*j/80),286+78*sin(a*j/80)) for j in range(81)],'bd4737',8)
            T.nib(c,q.OB.Pen(c,230,1,0),633+81*q.cos(a),286+78*sin(a))
            return
        u=R(f.p,.21,.58) if k==2 else 0
        if not u:box(c,115,90,644,359,'fffbeb')
        for d in [-1,1]:
            c.save();c.translate(65*u*d,0)
            if u:poly(c,[(437,90),(454,176),(425,244),(460,370),(437,449),(437+d*322,449),(437+d*322,90)],'fffbeb')
            if d<0:
                c.push_group();I.draw(c,'fish',307,339,672,0);c.pop_group_to_source();c.paint_with_alpha(.39)
            c.restore()
        if k==2:
            for d in (-1,1):
                x=437+d*(271+65*u);y=201+14*sin(f.p*pi)
                line(c,[(x+320*d,y+142),(x+88*d,y+38)],'428159',105)
                oval(c,x+71*d,y+19,58,54,'a76243')
                line(c,[(x+64*d,y+27),(x,y)],'b9754d',43)
        if u<1:
            h=(1-u)*(1 if k==2 else R(f.p,.17,.77))
            oval(c,604,342,106,13,'ccb799',0,.5)
            I.draw(c,'fish',610,342-110*h,718,1.3*f.p if h else 0)
        else:
            for d in (-1,1):poly(c,[(588,400),(589+d*124,387),(589+d*81,320)],'fffdf1')
    q.insert(f,paint)
seq('n9','only ink|tear',*((D,None,lambda f,k=k:rules(f,k)) for k in range(3)))
def mood(f,k):
    if k==0:
        f.on('BEN',at=(1115,1135),emo='neutral')
        f.on('OMAR',at=(1362,1135),d=-1,emo='focused')
    def paint(c):
        box(c,1010,934,609,290,'995f44')
        box(c,1010,929,609,42,'ffc885')
        if k==0:
            box(c,1214,852,162,94,'fff2ca')
            for x in (1261,1329):line(c,[(x-16,889),(x+15,889)],'433038',7)
            line(c,[(1271,920),(1317,920)],'433038',5)
        if k==1:
            box(c,1070,579,276,366,'292536',24)
            rect(c,1084,609,248,304,'eab889')
            c.save();c.rectangle(1084,609,248,304);c.clip()
            q.P.draw(c,'BEN',1201,1131,298,0,over=dict(emo='neutral',blink=.56,no_shadow=True));c.restore()
        I.draw(c,'cat',1519 if k==0 else 1472,937,310 if k==0 else 385,f.t,'sit',-1,blink=max(0,1-abs(f.p-.71)*7) if k==2 else 0)
        if k==2:
            x=1312+60*sin(f.p*4*pi)
            line(c,[(1300,420),(x,827)],'a33735',6);oval(c,x,834,20,22,'f8c739')
    f.put(1500,paint)
seq('n10','you were|that cat',*((D,v,lambda f,k=k:mood(f,k)) for k,v in enumerate([(1295,789,1.96),(1310,762,2.63),(1420,827,3.94)])))
seq('n3','inside|she was',(K,'pair',lambda f:meal(f,3)),(K,None,q.FAMILY),(K,(1655,822,3.02),lambda f:meal(f,4)))
seq('r1','',(K,(1659,804,3.05),lambda f:meal(f,5)))
seq('b1','',(K,(1654,815,2.78),lambda f:meal(f,6)))
seq('n4','but hands',(K,None,lambda f:q.PAGE(f,'study',draw=.08+.92*f.p)),(K,(1662,827,2.75),lambda f:meal(f,7)))
def wall(f,k):
    for j,who in enumerate(('BEN','OMAR')):
        f.on(who,at=(810+510*j,1200),m=303,d=1-2*j,emo='confident' if k==2 else 'smile', wear={'view':'back'} if k==3 else {},over={} if k==3 else {'lean':.06*sin(pi*f.p) if j else 0})
    def paint(c):
        if k==3:
            a=R(f.p,.1,.6);q.halo(c,1175,184,54,54,'fff3aa',a);oval(c,1175,184,7,7,'fff6d4',0,a)
        box(c,0,1003,2400,400,'87685d')
        box(c,0,984,2400,64,'c6a58d')
        for x in range(0,2400,231):line(c,[(x,1049),(x,1350)],'574944',8)
        box(c,885,918,104,76,'b93939')
        for i in range(5):
            if i!=4:line(c,[(894+i*17,921),(891+i*18,865+i%3*17)],'ffca42',14)
        u=R(f.p,.45,.86) if k==0 else 1
        x,y=1004,902
        if k<3:
            line(c,[(x-40,y+20-52*u),(x+6,y-15)],'ffca42',14)
        I.draw(c,'cat',1092,992,303,f.t,'door' if k!=3 else 'sit',-1,target=(.29,.30))
    f.put(1500,paint)
seq('o2','',(H,(1060,826,1.95),lambda f:wall(f,0)))
seq('b2','',(H,(817,805,3.11),lambda f:wall(f,1)))
seq('o3','',(H,(1315,805,3.09),lambda f:wall(f,2)))
seq('n11','',(H,'wide',lambda f:wall(f,3)))

# Hard cut from room to a tabletop insert and a photographed Ben.
NEW_TIME={'c02_n10_02'}
