"""The last lights. Keep the call on the same axis until dawn."""
from math import sin
import lc_kit as q
from filmkit import core
from lc_kit import Frame,T,ramp,label
S,B,P,R,H='lc_stadium','lc_bus','lc_station','lc_train','lc_omar:night'
CUTS=[]
def seq(lid,j,views,*words):
    beats=[]
    for i,(stage,cam) in enumerate(views):
        n=j+i
        name='c12_'+str(n)
        globals()[name]=lambda s,n=n:draw(s,n)
        beats.append(q.cut(stage,name,cam,'close' if isinstance(cam,tuple) and cam[2]>=2 else 'medium',n in (12,13,21,24),push=True))
    CUTS.append(('c12_'+lid,beats,[(w,(i+1)/len(views)) for i,w in enumerate(words)]))
ben=(777,598,2.78)
omar=(939,662,2.87)
seq('n1',1,[(S,'wide'),(S,(1030,744,1.55)),(B,'medium'),(B,'wide')],'gus','the bus','driven')
seq('n2',5,[(P,(1080,631,.89)),(P,(1815,673,1.71))],'the platform')
seq('n3',7,[(P,(1590,607,1.91))])
seq('n4',8,[(P,'wide'),(P,(740,458,1.18)),(H,'bell')],'it\'s','as long')
seq('n5',11,[(P,(780,774,1.63))])
seq('o1',12,[(R,(939,738,2.38))])
seq('b1',13,[(P,ben)])
seq('o2',14,[(R,(1110,695,1.42)),(R,(1080,695,1.42))],"he's had")
seq('n6',16,[(P,ben),(P,'hill'),(P,(795,703,2.14)),(R,(1150,758,1.72))],'you can','you could','he already')
seq('n7',20,[(P,(765,598,2.68))])
seq('b2',21,[(P,ben)])
seq('n8',22,[(R,omar),(R,(1200,724,1.66))],'you can hear walter')
seq('o3',24,[(R,omar)])
seq('n9',25,[(P,(944,823,1.02)),(R,(1160,726,1.91)),(P,q.INSERT),(P,(1070,707,1.01))],'you talk','the sun','and neither')

def held(kind,side,scale=1.45,angle=0):
    return lambda c,r:T.prop(c,kind,*r['hands'][side],scale,angle=angle)
def draw(s,n):
    t=s.u;u=t/s.length
    with Frame(s,set_live=n!=27) as f:
        o=f.opts
        if n==1:
            o.update(view='door')
            f.walk('BEN',(80,1170),(2040,1170),t0=0,gait='run',over={'reach':{'l':(-.21,-.39),'r':(.29,-.51)}},after=held('mop','l',1.53,.87-.72*ramp(u,.35,.52)))
        elif n==2:
            o.update(view='row30',cry=1,phones=1,free=(2,3),screen='19:51')
            f.seat('GUS','s2',emo='holding',over={'look':(1,.8)})
            f.seat('BELL','s3',emo='holding',over={'reach':{'r':(.36,-.54)}},after=held('ring','r'))
        elif n==3:
            o.update(state='racing',door=1-ramp(u),distance=0)
            f.seat('GUS','driver',over={'reach':{'l':(-.195,-.42),'r':(.195,-.42)},'look':(1-u,-.4)})
            f.seat('BEN','passenger',emo='holding',after=held('mop','r'))
        elif n==4:o.update(view='outside',state='racing',riders=('GUS','BEN'))
        elif n==5:
            o.update(parked=True,view='stairs')
            # The root advances continuously. Each planted foot stays on
            # its own tread until the other shoe touches the next one.
            step=9*u
            x,y=258+78*step,1062-30*step
            h=q.K.height('BEN',s.scale(y))
            ankles={}
            for side,offset in [('l',0),('r',1)]:
                i=int(step-offset+2)//2*2+offset-2
                phase=max(0,step-i-1)
                target=max(0,min(9,i+2*ramp(phase)))
                ankles[side]=((target-step)*78/h,-q.M.SOLE-((target-step)*30+49*sin(3.14159*phase))/h)
            f.on('BEN','walk',(x,y),t=step*.46,travel=False,emo='holding',
                 over={'ankles':ankles,'travel':sum(78*step/16/q.K.height('BEN',s.scale(1062-30*step*(j+.5)/16)) for j in range(16)),
                       'stance':('lr'[int(step)%2],),'reach':{'l':(-.22,-.5)}},after=held('mop','l',1.33,.83))
        elif n in (6,7,17):
            o.update(depart={6:.035+.29*u,7:.325+.3*u,17:.731+.269*ramp(u,0,.93)}[n],clock='20:00' if n==17 else '19:59',parked=True)
        elif n==10:f.put(1210,lambda c:q.finger(c,961+15*ramp(u),645,-1.35,s=.63))
        elif n in (12,14,15,19,22,23,24,26):
            o.update(t=s.t if n!=26 else s.t-t+s.length*(u-.5*u*u),stop=n==26 and u>.83,sunrise=n==26)
            lean=ramp(u) if n==14 else 1-ramp(u) if n==15 else 0
            def lunch(c,r):
                held('phone','r',1.48)(c,r)
                x,y=r['hands']['l']
                T.prop(c,'box',x+53,y-22,1.66,opened=True,contents='cheese')
                if n in (14,15):
                    a=s.shot.line
                    text=a['text'].split('. ',1)[n-14]+('.' if n==14 else '')
                    shown=core._aligned_visible(a,s.t)[0]-(7 if n==15 else 0)
                    if shown>0:T.I.bubble(c,text,shown,809,455,(r['head'][0]-.87*r['head'][2],r['head'][1]+38),t*30,54,610)
            f.seat('OMAR','omar',d=-1,emo='laugh' if n==26 else 'cry',over={'lean':.47*lean+.014*sin(t*2.2),'reach':{'r':(.161+.15*lean,-.654+.106*lean),'l':(-.125,-.338)},'look':(-1,.35),'mouth':core.speaking(s.shot,s.t),'face_roll':.11*sin(t) if n==26 else .045+.21*lean},after=lunch)
            def cheese(c,r):
                if n in (12,14,15,19,22,23,24,26):
                    q.box(c,1304,937,218,139,'745242',19,6)
                    q.box(c,1312,946,202,51,'ad7e53',13,4)
                    label(c,'WALTER',1413,1027,32,'fff2c7')
                x,y=r['hands']['r']
                T.food(c,'cheese',x,y-12,1.02,bitten=True,plate=False)
            f.seat('WALTER','walter',emo='laugh' if n==26 else 'cry',d=-1,over={'lean':-.28 if n in (14,15) else .1 if n==23 else 0,'reach':{'r':(.176,-.43-.1*abs(sin(t*1.7)))}},after=cheese)
        elif n==27:
            def battery(c,t):
                T.prop(c,'phone',0,0,7,label='OMAR')
                label(c,'1%',50,-158,37,'ff8173')
                q.finger(c,115,92,.33)
            q.insert(f,battery)
        else:
            o.update(parked=True,depart=.639 if n<17 else 1,clock='06:48' if n==28 else '19:59' if n==8 or n==9 and t<2.1 else '20:00',sunrise=n==28,sleeping=n==28)
            if n in (8,9):
                f.carry('BEN','mop',(790,1210),emo='holding')
                return
            f.put(1120,lambda c:T.prop(c,'mop',302,761,1.38,angle=.13))
            gaze=1-ramp(u,.2,.89)*1.4 if n==20 else .95 if n==18 else -.4
            mood='laughcry' if n==13 else 'smile' if n==28 else 'laugh' if n==16 and t<1 else 'hurt' if n==16 else 'holding'
            pose={'look':(.49,gaze),'reach':{'r':(.196,-.78 if n!=11 else -.32-.46*ramp(u,.48,1))}}
            call=held('phone','r',1.61)
            if n==28:pose.update(emo='laugh',face_roll=-.06)
            if n in (25,28):pose['reach']['r']=(.176,-.62)
            if n==25:
                a=q.A.Rise('BEN',(815,970),844,1210,s.scale(1210),0)
                def lower(c):
                    def answer(p):
                        head=q.A.probe('BEN',0,0,p,t,1)['head']
                        h=q.K.height('BEN',1)
                        reach={'r':((head[0]+head[2]*1.12)/h,(head[1]+head[2]*.42)/h)}
                        return {**q.C.wardrobe('BEN','kitchen'),**pose,'reach':reach,'emo':mood}
                    r=a.draw(c,t=max(0,.82-t),over=answer)
                    call(c,r)
                    return r
                f.actor('BEN',1210,lower)
            elif n==28:f.seat('BEN','end',emo=mood,over=pose,after=call)
            else:
                f.on('BEN',at=(790,1210),emo=mood,over=pose,after=call)
                if n==13:
                    def tear(c):
                        x,y,h=s.rigs['BEN']['head']
                        q.oval(c,x-.18*h,y+h*(.16+.36*ramp(u)),8,12,'9ae3fc',1)
                    f.put(1250,tear)

# Separate stage landing and truck exit use the same lc_stadium stage.
NEW_TIME={'c12_n1_01'}
WAIVE={'CUT_GONE':{'c12_1'}} # Grubb stays by the pot as Ben reaches the exit.

# Gus is on the distant bus road at (1170,721), outside the close platform
# walk polygon. Shot 25 also interpolates across the bench edge for four
# frames in the library's reversed Rise, feet supported by the pavement.
WAIVE['FEET_OFF_FLOOR']={'c12_'+str(i) for i in (5,6,7,8,9,11,13,16,18,20,21,25,28)}
# Cut from facing the windshield inside to the bus's right-facing exterior.
# Riders are seated and fixed to the body while scenery and wheels move.
WAIVE['CUT_SIDE']={'c12_4'}
WAIVE['FROZEN']={'c12_4'}
# Same row 30 background passengers as c11. Cap, moustache and coral
# scarf distinguish the two leads from the kit's similar hair colours.
WAIVE['LOOKALIKE']={'c12_2'}
