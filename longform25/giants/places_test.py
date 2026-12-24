import sys
sys.path[:0]=['/home/rasul/Desktop/Animations/longform25/pipeline','/home/rasul/Desktop/Animations/longform25/giants']
import filmkit.lib
import cairo,cast,gi_places as P
from PIL import Image
from filmkit.lib import K,M,SL
import inspect
def shot(key,ppl=(),**kw):
    im=SL.bake(key).convert('RGBA');sf=cairo.ImageSurface.create_for_data(bytearray(im.tobytes('raw','BGRa')),cairo.FORMAT_ARGB32,*im.size);c=cairo.Context(sf)
    q=[]
    n,tod,v,*_,e=SL.parse(key)
    if n in P.moves:P.moves[n](lambda y,f,l=0:q.append((y,f)),1.,tod,v,e,**kw)
    for who,x,y in ppl:q.append((y,lambda c,who=who,x=x,y=y:K.draw(c,who,x,y,M.pose('idle',.5,1,who),scale=SL.ppm(key,y)/K.PPM)))
    for _,f in sorted(q,key=lambda a:a[0]):f(c)
    return Image.frombuffer('RGBA',im.size,bytes(sf.get_data()),'raw','BGRA',0,1).convert('RGB').resize((800,450))
def sheet(out,items,cols=2):
    im=Image.new('RGB',(800*cols,450*((len(items)+cols-1)//cols)))
    for i,(k,ppl,kw) in enumerate(items):im.paste(shot(k,ppl,**kw),(i%cols*800,i//cols*450))
    im.save(out,quality=86)
if __name__=='__main__':
    B,O='BEN','OMAR'
    sheet('assets/places_b.jpg',[('gi_home:night',[('MOM',1200,1190)],{}),('gi_town:day',[(B,560,1200),(O,1420,1200)],dict(painted=5)),('gi_town:night+edge',[(B,1200,1200)],{}),('gi_town:day+river',[(B,1180,1250)],{}),
     ('gi_town:day+high',[],{}),('gi_town:day',[(O,700,1200)],dict(water=1120)),('gi_omar:day',[(B,560,1130),(O,1900,1160)],dict(ben=True)),('gi_omar:night+bed',[],{}),('gi_field:day',[(B,700,1190)],{}),('gi_box:night',[(B,1000,1180),(O,1420,1180)],{})])
