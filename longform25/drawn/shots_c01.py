"""The first hand. The desk axis runs Ben, cat, Omar, exit."""
import dr_kit as q
from dr_kit import I,T,ramp as R,sin,pi
from la_core import box,oval,line,rect,label,poly
A='dr_art:day'
CUTS=[]
def seq(lid,words,*rows):
    for i,(view,fn,*opts) in enumerate(rows):
        name='c01_'+str(sum(len(row[1]) for row in CUTS)+i+1)
        def action(s,fn=fn):
            with q.Frame(s) as f:fn(f)
        globals()[name]=action
        if i==0:beats=[]
        beats.append(q.cut(opts[0] if opts else A,name,view or (1200,675,1),dlg=lid=='o1' and i==0))
    CUTS.append(('c01_'+lid,beats,[(w,i/len(rows)) for i,w in enumerate(words.split('|'),1)]))

def thumb(f):
    def art(c,t):
        c.translate(960,540);c.scale(1.59,1.59);c.translate(-1090,-422)
        T.PAGE(c,t,tip=(665+95*R(f.p),254-60*R(f.p)))
    q.insert(f,art)
seq('n1',"it's|it has",(None,lambda f:q.PAGE(f,draw=.925+.075*R(f.p,0,.96))),
    (None,lambda f:q.PAGE(f,zoom=1.25,center=(451,228+70*f.p))),(None,thumb))

def desk(f,k):
    p=f.p
    f.seat('BEN','ben',emo='shock' if k<4 else 'shame')
    f.seat('OMAR','omar',over={'lean':-.125*sin(pi*p),'look':(-.68,.48)} if k==4 else {},emo='confident' if k>=4 else 'surprise')
    def paint(c):
        box(c,694,918,209,30,'623a36')
        box(c,698,913,201,26,'ffefce')
        oval(c,779,924,44,9,'ffffff')
        line(c,[(711,932),(789,932)],'2d2837',5)
        if k in (4,5):
            c.save();c.translate(110,5)
            oval(c,938,862,60,69,'b06b33')
            oval(c,938,862,54,63,'edb559')
            for x,y in [(913,853),(949,822),(952,883),(918,901)]:oval(c,x,y,6,4,'ac7236')
            c.restore()
        if k==5:
            u=R(p,.24,.66)-R(p,.78,1)
            y=832+48*u
            box(c,871,y-12,18,39,'b14138')
            box(c,851,y+23,58,13,'672934')
            if p>.6:label(c,'A+',881,933,27,'ae2929')
            I.draw(c,'cat',777,921,310,f.t,'door',target=(.33,(921-y)/310))
        elif k==3:
            I.draw(c,'cat',772+76*p,922,310,p*.98,'walk')
        else:
            if k==6:
                x=720+10*sin(pi*p)
                line(c,[(669,910),(x,861)],'226abd',30)
                oval(c,x,853,18,18,'ffce99')
                for j in range(4):
                    a=x-13+9*j
                    line(c,[(a,850),(a-6+j*4,826+abs(2-j)*4)],'ffce99',8)
                    oval(c,a-6+j*4,826+abs(2-j)*4,4,4,'312736')
            I.draw(c,'cat',830 if k==6 else 797,921,310,p*1.25,'stretch' if k==2 else 'wave',-1,look=1-2*p)
    f.put(1201,paint)
seq('n2','peels|and waves',(None,lambda f:q.PAGE(f,peel=.48*f.p,zoom=1.09)),
    (None,lambda f:q.PAGE(f,peel=.48+.52*f.p)),((793,806,2.89),lambda f:desk(f,1)))

def fall(f,hit=False):
    p=f.p
    u=1 if hit else R(p,.08,1)
    f.opts['clay']=R(u,.8,1)
    def paint(c):
        c.save();c.translate(1380+179*u,647+226*u*u-(74*R(p) if hit else 0));c.rotate(1.38*u)
        q.P.draw(c,'TEACHER',0,349,254,f.t,over=dict(blink=R(u,.48,.92),emo='shock' if u<.75 else 'sad',no_shadow=True))
        c.restore()
    f.put(1150,paint)
    if hit:
        def imprint(c):
            for x in (1529,1589):line(c,[(x-12,907),(x,914),(x+12,907)],'653329',6)
            oval(c,1559,924,10,7,'63312a')
        f.put(1200,imprint)
seq('n3','into',((1500,743,1.97),fall),((1515,841,4),lambda f:fall(f,True)))
seq('n4',"there's",((804,813,2.91),lambda f:desk(f,2)),((823,809,2.55),lambda f:desk(f,3)))
seq('o1','with',((855,801,2.79),lambda f:desk(f,4)),((850,820,3.33),lambda f:desk(f,5)))

def portraits(f):
    def paint(c,t):
        T.PAGE(c,t,None,hand=False)
        c.scale(2,2)
        for x,h in [(314,116),(586,81)]:
            oval(c,x,235,86,h,'fff9e7',5)
            for d in (-1,1):
                oval(c,x+38*d,217+12*d,9,13,'605252')
                line(c,[(x,235+h),(x,412),(x+74*d,366)],'605252',5)
            line(c,[(x-45,275),(x,263),(x+30,284)],'605252',6)
        I.draw(c,'cat',761,495,480,t,'sit',-1,look=-.7)
    q.insert(f,paint)
seq('n5','',(None,portraits))
def jump(f):
    p=R(f.p,.15,.93)
    def paint(c):
        c.save();c.translate(2114,809)
        for d in (-1,1):line(c,[(40*d,-5),(55*d,110)],'7e482d',14)
        box(c,-72,0,144,19,'d89c54');c.restore()
        I.draw(c,'cat',1850+264*p,920-111*p-174*sin(pi*p),300,f.t,'sit')
    f.put(1160,paint)
def door(f,last=False):
    u=.09+.91*R(f.p,0,.77) if last else .09*R(f.p)
    f.opts['opening']=u
    f.put(1160,lambda c:I.door_cat(c,f.t,u))
seq('n6','you have|the cat|with its',((795,821,2.84),lambda f:desk(f,6)),((1996,726,2.28),jump),
    ((2145,702,4.8),door),((2060,699,3.25),lambda f:door(f,True)))
def dates(f):
    door_fixed=lambda c:I.door_cat(c,f.t,1)
    f.opts['opening']=1;f.put(1160,door_fixed)
    def sheet(c):
        box(c,1570,475,283,261,'fff5de')
        box(c,1570,475,283,57,'b33935');label(c,'JULY',1712,519,41,'ffffff')
        for i in range(31):
            x,y=1595+i%7*39,563+i//7*38
            if i==30:oval(c,x,y-10,21,19,'ffb93c')
            label(c,str(i+1),x,y,24,'493c41')
        oval(c,1596,551,13,16,'24212c')
    f.put(915,sheet)
seq('n7','twenty|a dragon|and they',((1867,639,2.56),dates),('wide',lambda f:None,'dr_harbour:storm'),
    ('lamp',lambda f:None,'dr_harbour:storm'),((1230,701,1.1),lambda f:f.on('BEN',at=(925,1210),emo='shock',m=340,over={'look':(.8,-.8),'ra':(.94,1.21)},after=lambda c,r:q.P.details(c,r,340,f.t,7)),'dr_pier:storm'))

# The teacher pitches from upright to horizontal. His soles leave the
# walkway, his limp arms trail behind him and the cheek insert crops his legs.
AIR={'c01_7','c01_8'}
WAIVE={'SLIDE_NO_STEPS':{'c01_7'}, 'ARM_DIR':{'c01_7','c01_8'},
       'EDGE_CUT':{'c01_8'}}
