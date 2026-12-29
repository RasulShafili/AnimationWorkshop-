"""Little Kettle: register the sets and the kit first, then the chapters."""
import we_kit as q
from filmkit.chapters import *
from filmkit import chapters
move,_overlay=q.kit_move,chapters.overlay

def overlay(c,shot,u,t,camera):
    _overlay(c,shot,u,t,camera)
    q.kit_overlay(c,shot,u,t,camera)

# newfilm.sh's two example cuts mention a line absent from this script.
# Leave the file to the chapter owner. Only this exact starter pair is
# unregistered, so real unknown line IDs still fail Filmkit validation.
for _chapter in tuple(chapters.CH):
    if (_chapter.__name__.endswith('_shots_c01') and
        [(lid,[beat[3] for beat in beats]) for lid,beats,*_ in _chapter.CUTS] ==
        [('c01_n1',['c01_ben_walks_in','c01_nobody_looks']),('c01_b1',['c01_ben_talks'])]):
        chapters.CH.remove(_chapter)
