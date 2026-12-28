# Lead's sheet from the already rendered frames (seconds, no drawing): python3 longform25/pipeline/framesheet.py FILM_FOLDER OUT.jpg PREFIX [part] [parts]
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))]
from PIL import Image,ImageDraw
from filmkit import film,core
F=os.path.abspath(sys.argv.pop(1)); film.load(F)
out,pre=sys.argv[1:3]; p,P=(int(sys.argv[3]),int(sys.argv[4])) if len(sys.argv)>4 else (0,1)
sh=[s for s in core.registry().shots if s.id.startswith(pre)]; k=-(-len(sh)//P); sh=sh[p*k:(p+1)*k]
D=F+'/out/frames'; num={int(x[:5]):x for x in os.listdir(D) if x[:5].isdigit()}; W,H,C=390,219,4
js=[(s,int(s.start+f*(s.duration*30-1))) for s in sh for f in (.12,.88)]
o=Image.new('RGB',(C*W,-(-len(js)//C)*(H+15)),'white'); d=ImageDraw.Draw(o)
for i,(s,f) in enumerate(js):
    x,y=i%C*W,i//C*(H+15); o.paste((Image.open(f'{D}/{num[f]}').convert('RGB').resize((W,H)) if f in num else Image.new('RGB',(W,H),'red')),(x,y+15)); d.text((x+3,y+2),f'{s.id} {s.duration:.1f}s',fill='black')
o.save(out,quality=85); print(out,len(sh),o.size)
