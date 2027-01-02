import sys; out=sys.argv[1]; fs=[int(x) for x in sys.argv[2:]]
from strip import get
from PIL import Image,ImageDraw
im=Image.new('RGB',(1600,466*((len(fs)+1)//2))); d=ImageDraw.Draw(im)
for n,f in enumerate(fs):
    p=(n%2*800,n//2*466); im.paste(get(f)[0].resize((800,450),Image.LANCZOS),(p[0],p[1]+16)); d.text((p[0]+4,p[1]+3),'f%d'%f,fill='white')
im.save(out,quality=84)
