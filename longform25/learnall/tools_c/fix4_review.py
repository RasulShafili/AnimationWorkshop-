"""Build native resolution comparison crops and review grids from the fix4 frame set."""
from pathlib import Path
from PIL import Image, ImageDraw
HERE=Path(__file__).resolve().parents[1]
D=HERE.parents[1]/'research/cx_cp4'
index={i:(a,int(n)) for i,stage,a,n in (r.split() for r in (D/'newindex').read_text().splitlines())}
def frame(n):
    return Image.open(HERE/'out/frames'/f'{n:05}.jpg')
for sid,x,y,w,h in [
 ('c05_n7_02',530,240,800,540),('c06_n7_01',1030,180,800,620),
 ('c05_b1_01',455,400,800,680),('c07_d1_01',490,200,800,760),
 ('c04_n1_01',120,110,640,360),('c07_n1_01',450,180,640,360),
 ('c03_n9b_01',380,415,800,650),('c03_n9b_02',755,470,800,610)]:
    a,n=index[sid]
    g=Image.new('RGB',(2*w,h*(2 if w==640 else 1)))
    for j in range(g.height//h):
        for k,im in enumerate([Image.open(D/(sid+'.jpg')),frame(n+j)]):
            if j and k==0:
                continue
            g.paste(im.crop((x,y,x+w,y+h)),(k*w,j*h))
    if w==640:
        # Two consecutive original frames on the left, corrected ones on the right.
        import subprocess,io
        src=HERE/'out/fix4_original.mp4'
        old=subprocess.check_output(['ffmpeg','-v','error','-threads','2','-ss',str((n+1)/30),'-i',str(src),'-frames:v','1','-threads','1','-f','image2pipe','-vcodec','png','-'])
        g.paste(Image.open(io.BytesIO(old)).crop((x,y,x+w,y+h)),(0,h))
    g.save(D/(a+'_compare.jpg'),quality=96,subsampling=0)
def grid(name,items,cols=3,tw=512):
    th=tw*9//16
    g=Image.new('RGB',(cols*tw,(th+24)*((len(items)+cols-1)//cols)))
    for i,(label,n) in enumerate(items):
        x,y=i%cols*tw,i//cols*(th+24)
        g.paste(frame(n).resize((tw,th)),(x,y))
        ImageDraw.Draw(g).text((x+6,y+th+3),f'{label}   f{n}',fill='white')
    g.save(D/(name+'.jpg'),quality=92)
for j in range(0,len(index),12):
    grid(f'review{j//12}',[(sid,n) for sid,(a,n) in list(index.items())[j:j+12]])
for name,ns in [('landing',[8676,8692,8728,8780,8813,8878,8892,8900,8913]),('lift',[10505,10553,10595])]:
    grid(name,[(name,n) for n in ns])
