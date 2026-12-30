"""fr.py OUTDIR TAG frame[:shotaction] ... : single frames, full size JPG, no keys/out touched. 'list' lists shots."""
import sys,os
R='/home/rasul/Desktop/Animations/longform25'
sys.path[:0]=[R+'/pipeline'];os.chdir(R)
from filmkit import film,core
film.load(R+'/lunchchef')
if sys.argv[1]=='list':
    for s in core.registry().shots:
        if s.start<520 or any(s.action.startswith(w) for w in sys.argv[2:]):print(s.id,s.action,s.start,s.stop,s.stage,[round(v,2) for v in s.camera],s.size)
else:
    for f in sys.argv[3:]:
        im=core.render_frame(int(f));im.save(f'{sys.argv[1]}/{sys.argv[2]}_{int(f):05d}.png');print(f,flush=True)
