"""python3 kit_test.py qa N [N ...] : motion QA (36 frames from the middle) of the examples
python3 kit_test.py N [N ...] : example N of KIT.md -> assets/kit_NN.jpg (run from longform25/daisy). all = contact sheet too"""
import sys,re,os
sys.path.insert(0,'../pipeline')
from filmkit import film
film.load('.')
from filmkit import core
import shots
import dy_kit as q
def shot_of(lid,s,i=0,sec=2.0,mode=None):
    n=q.line(ns:={},lid,s) if not isinstance(s,(list,tuple)) else q.line(ns:={},lid,*s,cues=['x']*(len(s)-1))
    for name,fn in ns.items():
        if callable(fn) or name in ('WAIVE','AIR'):setattr(NSMOD,name,fn)
    row=next(r for r in q.L if r[1]==lid)
    words=row[3].split();a=100.
    sec=max(sec,.28*len(words)) if row[2]!='N' else sec
    w=[[a+j*sec/len(words)*.9,a+(j+.9)*sec/len(words)*.9,x] for j,x in enumerate(words)]
    line=dict(id=lid,who=row[2],text=row[3],words=w,t0=a,t1=a+sec,start=a,end=a+sec)
    b=ns['CUTS'][0][1][i]
    return core.Shot(lid+'_01',line,round(a*30),round((a+sec)*30),b[0],b[1],b[2],b[3],0,b[4])
class NS:pass
NSMOD=NS();NSMOD.__name__='kit_shots_c01';NSMOD.CUTS=[]
from filmkit import chapters
chapters.CH.append(NSMOD)
def render(sm):
    lid,s,frac=sm[:3];i=sm[3] if len(sm)>3 else 0;sec=sm[4] if len(sm)>4 else 2.
    sh=shot_of(lid,s,i,sec);f=sh.start+int((sh.stop-sh.start-1)*frac)
    return core.render_frame(f,sh)
if __name__=='__main__':
    code=re.search(r'```python\n(.*?)```',open('KIT.md').read(),re.S).group(1) if not os.environ.get('SRC') else open(os.environ['SRC']).read()
    g={};exec(code,g);S=g['samples']
    want=range(len(S)) if sys.argv[1:] in ([],['all']) else [int(x)-1 for x in sys.argv[1:] if x.isdigit()]
    if sys.argv[1:2]==['qa']:
        import motionqa as Q,motionqa_cfg as cfg
        want=[int(x)-1 for x in sys.argv[2:]];bad=0
        render(S[want[0]]);Q.install(cfg)
        for n in want:
            sm=S[n];sh=shot_of(sm[0],sm[1],sm[3] if len(sm)>3 else 0,sm[4] if len(sm)>4 else 2.)
            recs=[]
            a=int((sh.stop-sh.start)*.25)
            for f in range(sh.start+a,min(sh.stop,sh.start+a+36)):
                Q.begin(f,sh);core.render_frame(f,sh,qa_preview=True);recs.append(Q.end())
            cfg.WAIVE=dict(NSMOD.WAIVE) if hasattr(NSMOD,'WAIVE') else {};cfg.AIR_ACTIONS=getattr(NSMOD,'AIR',set())
            hits=Q.analyse(recs,[sh],cfg,stride=1);bad+=len(hits)
            print(n+1,sm[0],'clean' if not hits else [(h.get('code') or h.get('check') or list(h.items())[:2],str(h.get('who') or h.get('name') or ''),str(h.get('detail') or h.get('msg') or h)[:110]) for h in hits[:4]],flush=True)
        sys.exit(bool(bad))
    from PIL import Image
    ims=[]
    for n in want:
        try:im=render(S[n])
        except Exception as e:
            import traceback;print(n+1,'FAIL');traceback.print_exc(limit=-3);continue
        im=im.resize((960,540),Image.LANCZOS);im.save(f'assets/kit_{n+1:02d}.jpg',quality=88);ims.append(im);print(n+1,S[n][0],'ok',flush=True)
    if len(ims)>1:
        cols=3 if len(ims)>4 else 2;w=1560//cols;h=w*9//16
        sh=Image.new('RGB',(cols*w,-(-len(ims)//cols)*h))
        for j,im in enumerate(ims):sh.paste(im.resize((w,h)),(j%cols*w,j//cols*h))
        sh.save('assets/kit_sheet.jpg',quality=86)
