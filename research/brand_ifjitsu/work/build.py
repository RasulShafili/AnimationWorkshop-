from PIL import Image as I,ImageDraw as D,ImageFont as F
L=I.Resampling.LANCZOS
b=I.open('hall.png').convert('RGBA').resize((2560,1440),L)
d=D.Draw(b)
for x,w in [(260,90),(2300,183)]:
 d.ellipse((x-w,893,x+w,924),'#572013')
def place(n,x,h,end,side=None):
 a=I.open(n+'.png').convert('RGBA')
 if side!=None:a=a.crop((side*a.width//2,0,(side+1)*a.width//2,a.height))
 a=a.crop(a.getchannel('A').point(lambda t:255 if t>75 else 0).getbbox())
 w=round(h*a.width/a.height)
 print(n,x-w//2,end-h,w)
 b.alpha_composite(a.resize((w,h),L),(x-w//2,end-h))
place('rosie',260,388,910)
place('sides',2300,383,910,1)
place('boys',698,403,934,0)
place('boys',1881,403,934,1)
for y,c in [(914,'black'),(920,'#ffbf48'),(925,'#a0451d'),(939,'#552013'),(945,'black')]:
 d.rectangle((462,y,2050+48,951),c)
d.rectangle((486,951,2074,1440),'#360611')
d.rectangle((504,969,2056,1440),'#bd671e')
d.rectangle((510,975,2050,1440),'#650817')
d.rectangle((526,991,2034,1440),'#430511')
for x in (468,2056):
 d.rounded_rectangle((x,909,x+36,1460),6,'#6d2715','black',6)
 d.rectangle((x+6,919,x+30,936),'#ffb535')
def label(t,w,h,y,size,sw):
 f=F.truetype('/home/rasul/.local/share/fonts/Fredoka.ttf',size)
 f.set_variation_by_axes([700,110])
 a=I.new('RGBA',(5000,600));g=D.Draw(a)
 for s in (sw,0):
  x=60
  for i,ch in enumerate(t):
   g.text((x,40),ch,font=f,fill='#ffca18' if i<2 and size>200 else 'white',stroke_width=s,stroke_fill='black')
   x+=f.getlength(ch)+size*.024
 a=a.crop(a.getbbox()).resize((w,h),L)
 x=1301-w//2
 b.paste('black',(x,y+int(h*.04),x+w,y+int(h*.04)+h),a)
 b.alpha_composite(a,(x,y))
label('IFJITSU',823,201,576,400,24)
label('WHAT IF YOU WERE THE STRONGEST?',820,56,804,155,13)
b=b.convert('RGB')
b.save('../banner.png');b.save('../banner.jpg',quality=92,subsampling=0)
c=I.new('RGB',(2560,2336),'#111111')
c.paste(b);c.paste(b.crop((0,508,2560,932)),(0,1464));c.paste(b.crop((507,508,2053,932)),(507,1912))
c.save('../banner_check.jpg',quality=94)
c.resize((1000,913),L).save('preview.png')
