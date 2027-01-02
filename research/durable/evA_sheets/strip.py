import sys,os
sys.path[:0]=['longform25/pipeline']
from PIL import Image,ImageDraw
FILM=os.path.abspath('longform25/enemyking')
from filmkit import film,core
film.load(FILM)
FR=FILM+'/out/frames/%05d.jpg'
pend=set()
def get(f):
    p=FR%f
    if os.path.exists(p):
        try: return Image.open(p).convert('RGB'),0
        except Exception: pass
    return core.render_frame(f).convert('RGB'),1
def shots(pref): return [s for s in core.registry().shots if s.action.startswith(pref)]
def rng(s): a=int(s.start); return a,a+round(s.duration*30)-1
if __name__=='__main__':
    mode,pref,out=sys.argv[1:4]
    if mode=='list':
        for s in shots(pref):
            a,b=rng(s); print(s.action,a,b,'%.1f'%s.duration,sum(os.path.exists(FR%f) for f in range(a,b+1)))
        sys.exit()
    sh=shots(pref)
    if mode=='strip':
        i,j=map(int,sys.argv[4].split('-')); sh=sh[i:j]; W,H=400,225
        im=Image.new('RGB',(4*W,len(sh)*(H+18))); d=ImageDraw.Draw(im)
        for r,s in enumerate(sh):
            a,b=rng(s)
            for c,k in enumerate((.06,.36,.66,.95)):
                f=int(a+k*(b-a)); p,drawn=get(f); im.paste(p.resize((W,H),Image.LANCZOS),(c*W,r*(H+18)+18))
                d.text((c*W+4,r*(H+18)+4),f'{s.action} f{f}{" DRAWN" if drawn else ""}' if c==0 else f'f{f}',fill='white')
            d.text((230,r*(H+18)+4),f'{s.duration:.1f}s',fill='yellow')
    else: # near: start-step list
        W,H=400,225; fs=[]
        for a in sys.argv[4:]:
            x,st=map(int,a.split(':')); fs+=[x+st*i for i in range(8)]
        im=Image.new('RGB',(4*W,(len(fs)+3)//4*(H+16))); d=ImageDraw.Draw(im)
        for n,f in enumerate(fs):
            p,_=get(f); im.paste(p.resize((W,H),Image.LANCZOS),(n%4*W,n//4*(H+16)+16)); d.text((n%4*W+4,n//4*(H+16)+3),f'f{f}',fill='white')
    im.save(out,quality=84); print(im.size)
