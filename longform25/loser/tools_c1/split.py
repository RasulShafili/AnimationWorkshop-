import sys
from PIL import Image
im=Image.open(sys.argv[1]); n=int(sys.argv[2]) if len(sys.argv)>2 else 7
W=int(sys.argv[3]) if len(sys.argv)>3 else 520; rh=round(W*9/16)+22; rows=im.height//rh
for i in range(0,rows,n):
    im.crop((0,i*rh,im.width,min(im.height,(i+n)*rh))).save(sys.argv[1].replace('.png',f'_{i//n}.png'))
print(rows)
