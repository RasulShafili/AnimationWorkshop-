import sys,os
sys.path.insert(0,'/home/rasul/Desktop/Animations/longform25/hidden'); os.chdir('/home/rasul/Desktop/Animations/longform25/hidden')
from hdcore import render_frame
from PIL import Image
D='/tmp/claude-1000/-home-rasul/b1b47234-53e2-46ea-885a-93f1ea874fb8/scratchpad/qa2/'
out=sys.argv[1]; fr=[int(x) for x in sys.argv[2:]]
cols=2 if len(fr)<=4 else 3
w=1920//cols; h=w*9//16
rows=(len(fr)+cols-1)//cols
im=Image.new('RGB',(1920,h*rows))
for i,f in enumerate(fr):
    p=D+'v3/f%05d.jpg'%f
    a=Image.open(p) if os.path.exists(p) else render_frame(f)
    im.paste(a.resize((w,h)),((i%cols)*w,(i//cols)*h))
im.save(D+out,quality=85)
