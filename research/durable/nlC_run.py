"""Helper nlC: draw / check only some chapters of a film, whatever state the other chapter files are in.
   python3 run.py look OUT.jpg [-n 4] [-w 400] SHOT...     sheet, n frames per shot with id, seconds and spoken words
   python3 run.py strip OUT.jpg SHOT u0 du n [-w 530]      neighbouring frames
   python3 run.py big OUT.jpg SHOT u                       one full frame
   python3 run.py list                                     shots with length
   python3 run.py qa SHOT...                               motion QA at stride 1, single process
Run in the film folder with PYTHONPATH=../pipeline:. ; ONLY=c05,c06 chooses the chapters."""
import os, sys, textwrap
from pathlib import Path
from PIL import Image, ImageDraw
only=[x for x in os.environ.get('ONLY','c05,c06').split(',')]
_g=Path.glob
def glob(self,pat,**k):
    r=_g(self,pat,**k)
    return (p for p in r if any(o in p.name for o in only)) if pat.startswith('shots_c') else r
Path.glob=glob
from filmkit import film
out=os.environ.get('NLC_OUT','/tmp/nlc/out'); os.makedirs(out,exist_ok=True)
for n in ('global.json','words.json','env.json'):
    d=Path(out)/n
    if not d.exists(): d.symlink_to(Path('out').resolve()/n)
F=film.load('.',out)
from filmkit import core, sheet
from filmkit.lib import SL
SL.R.CACHE=Path('/tmp/nlc/cache'); SL.R.CACHE.mkdir(exist_ok=True)
def pick(ids): return [s for s in core.registry().shots if any(s.id.startswith(i) for i in ids)]
def opt(a,f,d):
    if f in a: i=a.index(f); v=type(d)(a[i+1]); del a[i:i+2]; return v
    return d
import inspect
_ns=dict(vars(core)); exec(inspect.getsource(core.render_frame).replace('.25 if qa_preview','SMALL if qa_preview'),_ns)
def frame(s,u,w=1920):                       # small sheets are drawn small: about twice as fast
    _ns['SMALL']=1 if w>960 else .5 if w>420 else .3
    return _ns['render_frame'](min(s.stop-1,max(s.start,s.start+round(u*30))),s,qa_preview=True)
def main(a):
    cmd=a.pop(0)
    if cmd=='list':
        for s in core.registry().shots:
            if any(s.id.startswith(o) for o in only): print(s.id,s.action,s.stage,round(s.duration,2),s.stop-s.start,'|',sheet.spoken(s,30))
        return
    if cmd=='qa':
        from filmkit import qa
        import nl_places_hall as HL          # the painted pupils are never recorded by motion QA: do not draw them here (8 x faster, same hits)
        HL.Rows.draw=lambda *a,**k:None
        os.environ['FK_WORKERS']='1'
        qa.main(['--shots',*a,'--stride',os.environ.get('STRIDE','1'),'--workers','1'] if 0 else ['--shots',*a,'--stride',os.environ.get('STRIDE','1')]); return
    dest=a.pop(0); w=opt(a,'-w',400); n=opt(a,'-n',4)
    if cmd=='big':
        frame(pick([a[0]])[0],float(a[1])).resize((w,w*9//16) if w!=400 else (1280,720)).save(dest,quality=88); return
    if cmd=='strip':
        s=pick([a[0]])[0]; u,du,k=float(a[1]),float(a[2]),int(a[3]); cols=1600//w; h=w*9//16
        page=Image.new('RGB',(cols*w,-(-k//cols)*h)); d=ImageDraw.Draw(page)
        for i in range(k):
            at=(i%cols*w,i//cols*h); page.paste(frame(s,u+i*du,w).resize((w,h)),at); d.text((at[0]+6,at[1]+4),f'{u+i*du:.2f}',fill='yellow')
        page.save(dest,quality=86); return
    shots=pick(a); h=w*9//16; page=Image.new('RGB',(w*n,(h+20)*len(shots)),'#17181d'); d=ImageDraw.Draw(page)
    for r,s in enumerate(shots):
        for k in range(n):
            u=(s.duration-.034)*(.04+.92*k/max(1,n-1)); page.paste(frame(s,u,w).resize((w-3,h)),(k*w,r*(h+20))); d.text((k*w+5,r*(h+20)+4),f'{u:.1f}',fill='yellow')
        d.text((5,r*(h+20)+h+4),f'{s.id} {s.duration:.1f}s {s.line["who"] or "N"}: {sheet.spoken(s,30)}',fill='white',font=sheet._font(12))
        core.background.cache_clear()
    page.save(dest,quality=86); print(dest,page.size)
main(sys.argv[1:])
