"""python3 research/durable/exA_look.py OUT.jpg COLS WIDTH shot:frac,frac ... : single process, shot = action name; frac like .5 or .2+3 (3 frames later); xN = N neighbouring frames (.2x8)"""
import sys,os,traceback
R='/home/rasul/Desktop/Animations/longform25/'
sys.path[:0]=[R+'pipeline']
from PIL import Image,ImageDraw
from filmkit import film,core
film.load(R+'enemyking');reg=core.registry()
out,cols,w,*want=sys.argv[1:];cols=int(cols);w=int(w);h=w*9//16;js=[]
for q in want:
    a,_,fr=q.partition(':')
    for s in reg.shots:
        if s.action==a or (a.endswith('*') and s.action.startswith(a[:-1])):
            n=s.duration*30-1
            for x in (fr or '.1,.5,.92').split(','):
                x,_,rep=x.partition('x');st=2
                if '/' in rep:rep,st=map(int,rep.split('/'))
                for i in range(int(rep or 1)):js.append((s,min(int(s.start+n),int(s.start+float(x)*n)+i*st)))
im=Image.new('RGB',(cols*w,(len(js)+cols-1)//cols*(h+16)));d=ImageDraw.Draw(im)
for i,(s,f) in enumerate(js):
    x,y=i%cols*w,i//cols*(h+16)
    try:im.paste(core.render_frame(f).convert('RGB').resize((w,h)),(x,y+16))
    except Exception:print(s.action,traceback.format_exc()[-600:])
    d.text((x+3,y+3),f'{s.action} f{f} {s.duration:.1f}s',fill='white')
im.save(out,quality=88);print(im.size)
