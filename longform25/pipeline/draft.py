"""python3 longform25/pipeline/draft.py longform25/<film> OUT.jpg c01_1-15 c03_42-42 : draws 3 frames (12, 50, 92 %) of every shot whose action is c01_7, or range c01_1-15; or every action that starts with a word (c07, c07_n1, c07_n1_a2); no keys touched. 4 workers."""
import sys,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path[:0]=[HERE]
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
FILM=os.path.abspath(sys.argv[1]) if len(sys.argv)>1 else ''
def boot():
    from filmkit import film,core
    film.load(FILM);return core
def job(f):
    import traceback
    try:return core.render_frame(f).convert('RGB').resize((400,225)),None
    except Exception:return Image.new('RGB',(400,225),'red'),traceback.format_exc()[-700:]
if __name__=='__main__':
    core=boot();out,*want=sys.argv[2:];names=set()
    import re
    for w in want:
        if not re.fullmatch(r'c\d\d_\d+(-\d+)?',w):        # prefix of an action or line id: c07, c07_n1, c07_n1_a2
            names|={s.action for s in core.registry().shots if s.action.startswith(w)};continue
        ch,n=w.split('_');a,_,b=n.partition('-')
        names|={f'{ch}_{i}' for i in range(int(a),int(b or a)+1)}
    sh=[s for s in core.registry().shots if s.action in names]
    js=[(i,int(s.start+k*(s.duration*30-1))) for i,s in enumerate(sh) for k in (.12,.5,.92)]
    from filmkit.lib import SL
    for st in {s.stage for s in sh}:SL.bake(st)                 # one process fills the plate cache
    from multiprocessing import get_context
    with ProcessPoolExecutor(4,mp_context=get_context('fork')) as ex:res=list(ex.map(job,[f for _,f in js]))
    cols=2;rows=(len(sh)+1)//2;im=Image.new('RGB',(2400,rows*249));d=ImageDraw.Draw(im);seen=set()
    for n,((i,f),(p,e)) in enumerate(zip(js,res)):
        x,y=i%2*1200+n%3*400,i//2*249;im.paste(p,(x,y));
        if n%3==0:d.text((x+4,y+229),f"{sh[i].action} {sh[i].line['id']} {sh[i].duration:.1f}s  {sh[i].line['text'][:120]}",fill='white')
        if e and i not in seen:seen.add(i);print(sh[i].action,e)
    im.save(out,quality=86);print(im.size,len(sh),'shots')
else:core=boot() if 'filmkit.core' not in sys.modules else sys.modules['filmkit.core']
