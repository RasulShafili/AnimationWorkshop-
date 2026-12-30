"""Bodyguard: register the sets and the kit first, then the chapters."""
import bg_kit as q
from filmkit.chapters import *
from filmkit import chapters
move,_overlay=q.kit_move,chapters.overlay

PENDING=[]
def overlay(c,shot,u,t,camera):
    _overlay(c,shot,u,t,camera)
    q.kit_overlay(c,shot,u,t,camera)
    while q.TOP:
        c.save();c.identity_matrix();q.TOP.pop(0)(c);c.restore()
    if PENDING:                              # Greta's own bubble goes on top of the night grade
        m,args=PENDING.pop();PENDING.clear()
        c.save();c.set_matrix(m);q.speech(c,*args);c.restore()

# Ignore only the untouched scaffold cuts while the first chapter is being authored.
# Leave the file to the chapter owner. Only this exact starter pair is
# unregistered, so real unknown line IDs still fail Filmkit validation.
for _chapter in tuple(chapters.CH):
    if (_chapter.__name__.endswith('_shots_c01') and
        [(lid,[beat[3] for beat in beats]) for lid,beats,*_ in _chapter.CUTS] ==
        [('c01_n1',['c01_ben_walks_in','c01_nobody_looks']),('c01_b1',['c01_ben_talks'])]):
        chapters.CH.remove(_chapter)

def play(c,shot,u,t,rigs):
    chapters.play(c,shot,u,t,rigs)
    ln=shot.line
    who=ln['who']
    night=ln['id'].startswith('c07') and ':night' in shot.stage
    if (shot.dialogue and who in rigs and (night or (who=='GRETA'
            and (ln['id'] in ('c01_g2','c07_g3') or (ln['id']<'c07_g3' and len(ln['text'].split())>3))))):
        # Consume the speaker here so core does not add a second, full-paragraph bubble.
        speaker=rigs.pop(who)
        rigs[who+'_speech']=speaker
        PENDING[:]=[(c.get_matrix(),(shot,t,speaker,rigs))]
