"""From drawn, PYTHONPATH=../pipeline python3 dr_harbour_test.py harbour|pier"""
import sys
from types import SimpleNamespace
from filmkit.lib import Scene
import cairo
from PIL import Image,ImageDraw
import dr_harbour as H

def review(name):
    key='dr_'+name
    labels=list(H.CHANGES)
    labels.insert(1,'c01_n7')
    sheet=Image.new('RGB',(1280,382*((len(labels)+1)//2)),'#15243a')
    draw=ImageDraw.Draw(sheet)
    for i,lid in enumerate(labels):
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,2400,1350)
        c=cairo.Context(s)
        scene=Scene(c,SimpleNamespace(stage=key,duration=6),i*.24,i*.24,{})
        put=scene.put
        H.live(scene,lid,ladder=lid in ('c07_n9','c07_n12'))
        for k,who,d in [('left','BEN',1),('right','ROSIE',-1)]:
            x,y=H.marks(key)['stand'][k]
            put(y,lambda c,x=x,y=y,who=who,d=d:H.M.draw(c,'idle',who,x,y,.5,d,H.SL.ppm(key,y)/H.K.PPM))
        scene.flush()
        im=Image.frombytes('RGB',(2400,1350),bytes(s.get_data()),'raw','BGRX')
        x,y=i%2*640,i//2*382
        sheet.paste(im.resize((640,360),Image.Resampling.LANCZOS),(x,y))
        draw.text((x+8,y+362),lid,fill='white')
        if lid=='c07_n9':im.resize((1440,810)).save('assets/placesA_'+name+'_detail.jpg',quality=91)
    sheet.crop((0,0,1280,((len(labels)+1)//2)*382)).save('assets/placesA_'+name+'.jpg',quality=89)
    for view in ['wide','medium','close','high']:print(view,H.camera(key,view))
    print(H.bake(key).size,H.marks(key)['seats'],H.walk(key).__class__)
if __name__=='__main__':review(sys.argv[1])

def beats():
    cases=[('bridge','c03_n8',dict(bridge=.73)),('seller','c04_n1',{}),
           ('chase','c04_n2',dict(boat=-44)),('wide','c04_n5',dict(surge=.46)),
           ('lamp','c07_n1',{}),('brows','c07_n12',{})]
    sheet=Image.new('RGB',(1600,1350))
    for i,(view,lid,opts) in enumerate(cases):
        key='dr_pier' if view=='brows' else 'dr_harbour'
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,800,450)
        c=cairo.Context(s)
        x,y,z=H.camera(key,view)
        c.translate(400,225);c.scale(z*800/1920,z*800/1920);c.translate(-x,-y)
        scene=Scene(c,SimpleNamespace(stage=key,duration=6),.23,.23,{})
        H.live(scene,lid,**opts)
        scene.flush()
        sheet.paste(Image.frombytes('RGB',(800,450),bytes(s.get_data()),'raw','BGRX'),(800*(i%2),450*(i//2)))
    sheet.save('assets/placesA_beats.jpg',quality=92)

def strip(name,box,frames):
    x,y,w,h=box
    size=(800,int(800*h/w))
    sheet=Image.new('RGB',(1600,2*size[1]))
    for i,fn in enumerate(frames):
        s=cairo.ImageSurface(cairo.FORMAT_RGB24,*size)
        c=cairo.Context(s)
        c.scale(800/w,800/w)
        c.translate(-x,-y)
        c.set_source_rgb(.63,.69,.73)
        c.paint()
        fn(c,i*.38)
        sheet.paste(Image.frombytes('RGB',size,bytes(s.get_data()),'raw','BGRX'),(800*(i%2),size[1]*(i//2)))
    sheet.save('assets/drfix_'+name+'.jpg',quality=92)

def monsters():
    import dr_people
    I=H.drawings
    strip('rise',(1150,0,1100,780),[lambda c,t,u=u:H.dr_harbour(c,t,**H.state('c07_n1',rise=u)) for u in (.17,.46,.76,1)])
    def rescue(c,t):
        I.descend(c,790,530,148,t,1,brow=1,wet=1,open_=0)
        I.cradle(c,790,885,174,t,dr_people.rosie,lift=t*.56)
        I.draw(c,'small',255,794,142,t)
    strip('rescue',(0,0,1350,920),[rescue]*4)

def cat():
    strip('cat',(-410,-570,870,630),[lambda c,t,v=v:H.drawings.draw(c,'cat',0,0,1000,t,v) for v in ('wave','wave','walk','sit')])

def twin():
    strip('twin',(-460,-720,920,760),[lambda c,t,b=b:H.drawings.omar_two(c,0,0,320,t,bow=b) for b in (0,0,0,1)])

def crowd():
    strip('crowd',(1810,715,590,380),[lambda c,t:H.dr_harbour(c,t,**H.state('c04_n2'))]*4)

def integration():
    def scene(c,t,key,lid,**opts):
        s=Scene(c,SimpleNamespace(stage=key,duration=6),t,t,{})
        H.live(s,lid,**opts)
        if key=='dr_pier':
            import dr_people as P
            s.put(1210,lambda c:P.draw(c,'ROSIE',1920,1210,H.SL.ppm(key,1210),t,d=-1,ch=7,outside=True))
        s.flush()
    strip('pier',(610,0,1790,1280),[lambda c,t,u=u:scene(c,t,'dr_pier','c07_n9' if u<2 else 'c07_n12',down=min(1,u)) for u in (.5,.8,1,2)])
    strip('tower',(1050,0,1250,820),[lambda c,t,l=l:scene(c,t,'dr_harbour',l) for l in ('c01_n7','c07_n5','c07_n12','c08_n2')])

def fixes():
    monsters()
    integration()
    cat()
    twin()
    crowd()
    strip('sea',(595,540,920,440),[lambda c,t:H.bay(c,t,**H.state('c04_n2'))]*4)
    strip('face',(450,0,1800,1080),[lambda c,t,u=u:H.lower_head(c,t,H.state('c07_n12' if u==2 else 'c07_n9',down=min(u,1))) for u in (.55,.8,1,2)])
    strip('bow',(-460,-720,920,760),[lambda c,t,b=b:H.drawings.omar_two(c,0,0,320,t,bow=b,d=-1) for b in (0,.25,.5,1)])
