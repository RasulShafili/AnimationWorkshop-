from PIL import Image as I, ImageDraw as D,ImageFont as F,ImageFilter as P
import numpy as np
from scipy.ndimage import distance_transform_edt
S=2560,1440
def blank():return I.new('RGBA',S)
def source(n):return I.open('banner_'+n+'.png').convert('RGB')
b=source('town').resize(S,I.Resampling.LANCZOS).filter(P.UnsharpMask(1.4,85,3)).convert('RGBA')
def add(n,l):
 l.save('banner_'+n+'.png')
 b.alpha_composite(l)
def key(n):
 a=np.array(source(n),dtype=float)
 r,g,u=a.transpose(2,0,1)
 m=np.minimum(r,u)-g
 mask=m>44
 ix=distance_transform_edt(mask,return_distances=False,return_indices=True)
 a[mask]=a[tuple(ix[:,mask])]
 alpha=np.clip((208-m)/170,0,1)
 alpha[m>175]=0
 return I.fromarray(np.dstack([a,255*alpha]).astype('uint8'))
c=key('cast')
e=key('extras')
def place(n,img,box,x,y,w=None,h=None):
 a=img.crop(box)
 a=a.crop(a.getbbox())
 if not w:w=round(a.width*h/a.height)
 if not h:h=round(a.height*w/a.width)
 print(n,x,y,w,h)
 l=blank()
 l.alpha_composite(a.resize((w,h),I.Resampling.LANCZOS),(x,y))
 if n in ('ben','omar'):l.paste((0,0,0,0),(0,905,2560,1440))
 add(n,l)
place('fly',e,(0,0,820,490),43,534,325)
place('giant',e,(835,0,1672,490),2059,532,449)
l=blank()
d=D.Draw(l)
def bar(y,t,f):d.rectangle((0,y,2560,y+t-1),fill=f)
for x in (320,2240):
 d.polygon([(x-160,960),(x-70,1060),(x-70,1450),(x+70,1450),(x+70,1060),(x+160,960)],'#172034')
 d.polygon([(x-146,970),(x-63,1058),(x-63,1450),(x+63,1450),(x+63,1058),(x+146,970)],'#abc1d6')
 d.rectangle((x-62,1060,x-46,1440),'#fff1c9')
 d.rectangle((x+27,1060,x+62,1440),'#6884a5')
 d.polygon([(x-145,970),(x-63,1058),(x+63,1100),(x+63,1058),(x+146,970)],'#52688f')
for y,t,f in [(787,192,'#101629'),(792,13,'#fff4cc'),(805,8,'#8090ae'),(813,98,'#444a66'),(850,5,'#fdf7d8'),(921,46,'#2570a6'),(924,9,'#10335a'),(964,6,'#65b8e2')]:bar(y,t,f)
for x in range(0,2560,160):
 d.ellipse((x+12,941,x+26,955),'#12223e')
 d.ellipse((x+13,942,x+24,950),'#92dcff')
d.ellipse((77,845,472,895),'#18192b')
add('bridge',l)
place('cruiser',e,(0,500,820,941),45,691,432)
place('finish',e,(835,500,1672,941),2130,721,380)
place('ben',c,(0,0,780,1024),536,535,342,417)
place('omar',c,(790,0,1536,1024),1695,548,327,408)
l=blank()
d=D.Draw(l)
for y,t,f in [(905,24,'#101124'),(910,12,'#ffb000'),(910,5,'#fff692')]:bar(y,t,f)
add('rail',l)
l=blank()
font=F.truetype('/home/rasul/.local/share/fonts/Fredoka.ttf',370)
font.set_variation_by_axes([700,110])
for txt,w,h,y,color in [('WHAT IF',752,143,555,'white'),('VILLE',650,154,721,'#fff000')]:
 a=I.new('L',(2300,600))
 x=40
 for char in txt:
  D.Draw(a).text((x,0),char,font=font,fill=255,stroke_width=4,stroke_fill=255)
  x+=font.getlength(char)+10
 a=a.crop(a.getbbox()).resize((w*2,h*2),I.Resampling.LANCZOS)
 m=I.new('L',(w*2+200,h*2+150))
 m.paste(a,(60,40))
 m=m.transform(m.size,I.Transform.AFFINE,(1,.17,-.17*(40+h),0,1,0),I.Resampling.BICUBIC)
 from scipy.ndimage import distance_transform_edt as dt
 o=I.fromarray((np.clip(31-dt(np.asarray(m)<128),0,1)*255).astype('uint8'))
 p=I.new('RGBA',m.size)
 p.paste('#080925',(10,23,10+p.width,23+p.height),o)
 p.paste('black',(0,0,*p.size),o)
 p.paste(color,(0,0,*p.size),m)
 l.alpha_composite(p.resize((p.width//2,p.height//2),I.Resampling.LANCZOS),(1280-w//2-30,y-20))
add('wordmark',l)
b=b.convert('RGB')
b.save('banner.png')
b.save('banner.jpg',quality=95,subsampling=0)
check=I.new('RGB',(2560,2328),'#252533')
check.paste(b)
check.paste(b.crop((0,508,2560,932)),(0,1460))
phone=b.crop((507,508,2053,932))
check.paste(phone,(507,1904))
check.save('banner_check.jpg',quality=96,subsampling=0)
check.resize((960,873),I.Resampling.LANCZOS).save('banner_small.png')
phone.resize((390,107),I.Resampling.LANCZOS).save('banner_phone.png')
