"""Preview frames with the CURRENT code, no render needed (0.3 s a frame). Frame numbers count from the start of the shot.
    ulimit -v 1500000; python3 research/durable/nlqA_tools/preview.py longform25/nolook /tmp/a.jpg 3 c02_n3_01:2,46,90 c02_n4_01
Prints a line when somebody can see a flying Ben (nolook)."""
import sys
from pathlib import Path
FILM=Path(sys.argv.pop(1)).resolve()
sys.path[:0]=[str(Path(__file__).resolve().parents[3]/"longform25/pipeline"),str(FILM)]
from filmkit import film,core
from PIL import Image,ImageDraw,ImageFont
import warnings
film.load(FILM)
F=ImageFont.truetype("DejaVuSans.ttf",17)
S={s.id:s for s in core.registry().shots}
out,cols=sys.argv[1],int(sys.argv[2]); w=1600//cols; ims=[]
for a in sys.argv[3:]:
    i,_,fs=a.partition(":"); s=S[i]; n=s.stop-s.start
    fs=[int(x) for x in fs.split(",")] if fs else [1,n//3,2*n//3,n-2]
    for f in fs:
        with warnings.catch_warnings(record=True) as W:
            warnings.simplefilter("always"); im=core.render_frame(s.start+f,s)
        for m in {str(x.message) for x in W}: print(i,f,m)
        ims.append((i+" +%d"%f,im.convert("RGB").resize((w-4,(w-4)*9//16),Image.LANCZOS)))
h=(w-4)*9//16+26
P=Image.new("RGB",(1600,-(-len(ims)//cols)*h),"#17181d"); d=ImageDraw.Draw(P)
for k,(t,im) in enumerate(ims):
    x,y=k%cols*w,k//cols*h; P.paste(im,(x+2,y)); d.text((x+6,y+h-25),t,fill="white",font=F)
P.save(out,quality=86)
