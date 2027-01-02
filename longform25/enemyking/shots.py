"""enemyking: register the sets and the kit first, then the chapters."""
import ek_kit as q
from filmkit.chapters import *
from filmkit import chapters
move,_overlay=q.kit_move,chapters.overlay

PENDING=[]
def overlay(c,shot,u,t,camera):
    _overlay(c,shot,u,t,camera)
    q.kit_overlay(c,shot,u,t,camera)
    while q.TOP:
        c.save();c.identity_matrix();q.TOP.pop(0)(c);c.restore()
    if PENDING:                              # The speaker’s bubble goes on top of the night grade
        m,args=PENDING.pop();PENDING.clear()
        c.save();c.set_matrix(m);q.TALKBOX(c,*args);c.restore()

def play(c,shot,u,t,rigs):
    shot,u=q.whole(shot,u)
    q.spin_world(c,shot,u,t,rigs,chapters.play)
    ln=shot.line
    who=ln['who']
    if shot.dialogue and who in rigs:
        speaker=rigs.pop(who)
        rigs[who+'_speech']=speaker
        PENDING[:]=[(c.get_matrix(),(shot,t,speaker,rigs))]
    q.lace_overlay(c,shot,u)
