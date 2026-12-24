import sys
sys.path[:0]=['/home/rasul/Desktop/Animations/longform25/pipeline','/home/rasul/Desktop/Animations/longform25/giants']
import gi_kit as q
from gi_kit import K,M,P
def d(c,i):
    c.scale(.5,.5)
    [lambda:q.flat_palm(c,520,420,1),lambda:q.hand_down(c,400,520,1),lambda:q.fist(c,300,560,1),lambda:q.fist(c,300,430,1,opened=1),lambda:q.leg(c,320,600,1),lambda:q.leg(c,320,600,1,'dad'),
     lambda:q.leg(c,320,600,1,'dadsock'),lambda:q.leg(c,320,600,1,'mom',toe=1),lambda:q.sole(c,400,340,.62),lambda:q.lunchbox(c,400,620,.7),lambda:q.lunchbox(c,300,640,.5,1),lambda:(q.cannon(c,380,560,1.1),q.oval(c,380+1.1*q.cannon_end()[0],560+1.1*q.cannon_end()[1],8,8,'ff0000')),
     lambda:(q.mug(c,150,300,2),q.lantern(c,420,260,2),q.splinter(c,560,300,.5)),lambda:q.boss(c,'MEATBALL',.8,400,200,700),
     lambda:K.draw(c,'DAD',400,640,M.pose('idle',.4,1,'DAD'),scale=1.4),lambda:K.draw(c,'ROSIE',400,640,M.pose('idle',.4,1,'ROSIE'),scale=1.9),lambda:K.draw(c,'ROSIE',400,640,M.pose('idle',.4,1,'ROSIE'),scale=1.9,outfit='pyjama'),lambda:q.one_finger(c,400,100,2.4,'DAD')][i]()
q.sheet('parts',18,6,400,330,d)
