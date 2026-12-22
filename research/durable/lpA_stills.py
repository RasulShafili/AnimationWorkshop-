"""python3 lpA_stills.py OUT.jpg shot[:sec,sec..] ...  -> grid of stills of lastplace shots without rendering (COLS=3 env). One process, clears caches between shots."""
import sys,os
sys.path.insert(0,'/home/rasul/Desktop/Animations/longform25/pipeline')
from filmkit import film as F
f=F.load('/home/rasul/Desktop/Animations/longform25/lastplace',None)
from filmkit import core
from PIL import Image,ImageDraw
out=sys.argv[1];cols=int(os.environ.get('COLS','2'));w=1600//cols;h=w*9//16
ims=[];R=core.registry()
import gc,resource
def clean():
    import lp_kit,lp_crowd
    lp_kit._scene.cache_clear();core.background.cache_clear();lp_crowd._cache.clear();lp_crowd._bytes[0]=0;gc.collect()
for a in sys.argv[2:]:
    sid,_,us=a.partition(':')
    for s in R.shots:
        if s.id==sid or (s.id.startswith(sid) and not us):
            clean()
            for u in ([float(q) for q in us.split(',')] if us else [s.duration*k for k in(.03,.5,.95)]):
                fr=min(s.stop-1,s.start+int(u*30)); im=core.render_frame(fr,s).resize((w,h),Image.LANCZOS)
                d=ImageDraw.Draw(im);d.rectangle((0,0,230,16),fill='black');d.text((4,2),f'{s.id} u={u:.2f}/{s.duration:.2f} f{fr}',fill='white');ims.append(im)
o=Image.new('RGB',(w*cols,h*-(-len(ims)//cols)))
for i,im in enumerate(ims):o.paste(im,(i%cols*w,i//cols*h))
o.save(out,quality=88);print(out,len(ims))
