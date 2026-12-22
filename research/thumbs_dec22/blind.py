import random,json,os,glob
from PIL import Image,ImageDraw
D='research/thumbs_dec22/'; P=os.path.expanduser('~/Desktop/YouTube_uzun_videolar/')
os.makedirs(D+'jury',exist_ok=True)
sets={'LAST':(['L1b','L1c','L2b','L3b'],'lastplace'),'ZERO':(['R1a','R1b','R2b','R3b'],'rankzero')}
key={}
for j in 'ABCD':
    for n,(new,old) in sets.items():
        fs=[D+'img/'+x+'.png' for x in new]+sorted(glob.glob(P+old+'/thumbnail_*.png')); random.shuffle(fs)
        for W,t in ((168,'phone'),(640,'big')):
            H=W*9//16; c=4 if W==168 else 3
            s=Image.new('RGB',((W+12)*c,(H+30)*-(-len(fs)//c)),(15,15,15))
            for i,f in enumerate(fs):
                x,y=i%c*(W+12),i//c*(H+30); s.paste(Image.open(f).convert('RGB').resize((W,H),Image.LANCZOS),(x,y+20)); ImageDraw.Draw(s).text((x+3,y+4),str(i+1),fill='white')
            s.save(D+f'jury/{j}_{n}_{t}.png')
        key[j+n]=[os.path.basename(f) for f in fs]
json.dump(key,open('/tmp/claude-1000/s/328959817349/scratchpad/key.json','w'),indent=0)
