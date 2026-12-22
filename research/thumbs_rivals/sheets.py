import json,urllib.request,concurrent.futures as cf,os
from PIL import Image,ImageDraw,ImageFont
R=json.load(open('rivals.json')); N=['DOOMPERK','Miko','IFNation','Hypo Room','Questionverse','Reality Glitch','TV Head Kid','What If Hero','Kokishin','What If Limbo','All Answers','IfYou Films','Descend Studio','GLITCHLUCK','Stick Knows','Not an Extra']
C={r['ch']:r for r in R}
def rows(names,key,n): return [(c,sorted(C[c]['vids'],key=key)[:n]) for c in names if c in C]
def get(v):
    p=f"img/{v['id']}.jpg"
    if not os.path.exists(p):
        try: open(p,'wb').write(urllib.request.urlopen(f"https://i.ytimg.com/vi/{v['id']}/hqdefault.jpg",timeout=20).read())
        except Exception: pass
f=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',13)
def sheet(rs,out):
    with cf.ThreadPoolExecutor(12) as e: list(e.map(get,[v for _,r in rs for v in r]))
    n=max(len(r) for _,r in rs); o=Image.new('RGB',(n*322,len(rs)*212),'white'); d=ImageDraw.Draw(o)
    for y,(c,r) in enumerate(rs):
        for x,v in enumerate(r):
            try: a=Image.open(f"img/{v['id']}.jpg").convert('RGB'); w,h=a.size; b=(h-w*9/16)/2; o.paste(a.crop((0,int(b),w,int(h-b))).resize((320,180)),(x*322,y*212))
            except Exception: pass
            d.text((x*322+2,y*212+181),f"{c[:12]} {v['v']/1e3:.0f}k ({v['x']:.1f}x)",fill='black',font=f); d.text((x*322+2,y*212+196),v['t'][12:56],fill='gray',font=f)
    o.save(out,quality=85); print(out,o.size)
sheet(rows(N[:8],lambda v:-v['v'],5),'win1.jpg'); sheet(rows(N[8:],lambda v:-v['v'],5),'win2.jpg')
sheet(rows(['DOOMPERK','Miko','IFNation','Hypo Room','What If Hero','Kokishin'],lambda v:v['v'] if v['k']>4 else 1e12,5),'lose.jpg')
