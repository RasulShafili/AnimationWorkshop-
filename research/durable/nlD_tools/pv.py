"""pv.py OUT.jpg n shot[:u,u..] ...  sheet of n frames per shot (or given seconds)"""
import sys,time
from pathlib import Path
sys.path[:0]=["/home/rasul/Desktop/Animations/longform25/pipeline"]
from filmkit import film
film.load(Path("/tmp/nld/nolook"))
from filmkit import core
from PIL import Image,ImageDraw
out,n,*pick=sys.argv[1:]; n=int(n)
R=core.registry(); rows=[]
for p in pick:
    p,_,us=p.partition(":")
    for s in R.shots:
        if s.id==p or s.id.rsplit("_",1)[0]==p:
            fr=[min(s.stop-1,s.start+round(float(u)*30)) for u in us.split(",")] if us else [s.start+round((s.stop-1-s.start)*(k+.08)/(n-.84)) for k in range(n)]
            rows.append((s,fr))
w=800 if n<=2 else 1600//n; h=w*9//16
page=Image.new("RGB",(w*n,len(rows)*(h+18)*(1)),"#111"); d=ImageDraw.Draw(page)
for r,(s,fr) in enumerate(rows):
    t0=time.time()
    for k,f in enumerate(fr[:n]):
        page.paste(core.render_frame(f,s,qa_preview=w<=480).resize((w-2,h-2)),(k*w,r*(h+18)))
    ws=" ".join(x[2] for x in s.line["words"] if s.start/30<=(x[0]+x[1])/2<s.stop/30)
    d.text((4,r*(h+18)+h),f"{s.id} {s.duration:.1f}s {s.action} | {ws}",fill="white")
    page.save(out,quality=88)
    print(s.id,f"{s.duration:.2f}s",f"{(time.time()-t0)/len(fr):.2f}s/f",flush=True)

