import sys
from PIL import Image,ImageDraw
out,W,cols=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); fs=sys.argv[4:]; H=W*9//16
s=Image.new('RGB',(W*cols,(H+18)*-(-len(fs)//cols)),'white')
for i,f in enumerate(fs):
    x,y=i%cols*W,i//cols*(H+18); s.paste(Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS),(x,y+18)); ImageDraw.Draw(s).text((x+4,y+3),f.split('/')[-1],fill='black')
s.save(out,quality=90)
