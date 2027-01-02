"""daisy: register the sets and the kit first, then the chapters."""
import dy_kit as q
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

# Ignore only the untouched scaffold cuts while the first chapter is being authored.
# Leave the file to the chapter owner. Only this exact starter pair is
# unregistered, so real unknown line IDs still fail Filmkit validation.
for _chapter in tuple(chapters.CH):
    if (_chapter.__name__.endswith('_shots_c01') and
        [(lid,[beat[3] for beat in beats]) for lid,beats,*_ in _chapter.CUTS] ==
        [('c01_n1',['c01_ben_walks_in','c01_nobody_looks']),('c01_b1',['c01_ben_talks'])]):
        chapters.CH.remove(_chapter)

def play(c,shot,u,t,rigs):
    shot,u=q.whole(shot,u)
    q.spin_world(c,shot,u,t,rigs,chapters.play)
    ln=shot.line
    who=ln['who']
    if shot.dialogue and who in rigs:
        speaker=rigs.pop(who)
        rigs[who+'_speech']=speaker
        PENDING[:]=[(c.get_matrix(),(shot,t,speaker,rigs))]
