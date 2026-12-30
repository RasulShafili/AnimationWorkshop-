import sys
from PIL import Image,ImageDraw
D='/home/rasul/Desktop/Animations/research/openings/dec30/lcfix/'
out,cols,*it=sys.argv[1:];cols=int(cols);w=1599//cols;h=w*9//16
im=Image.new('RGB',(w*cols,h*((len(it)+cols-1)//cols)));d=ImageDraw.Draw(im)
for i,n in enumerate(it):
    p=(i%cols*w,i//cols*h);im.paste(Image.open(D+n+'.png').resize((w,h),1),p);d.text((p[0]+5,p[1]+4),n,fill='red')
im.save(D+out,quality=90)
