"""Run from gullrock with PYTHONPATH=../pipeline python3 gr_prison_review.py cell"""
import sys
from PIL import Image
import gr_prison as P
from gr_prison import M,A,SL
def review(name,cases):
    sheet=Image.new('RGB',(1600,450*((len(cases)+1)//2)))
    for i,(suffix,opts) in enumerate(cases):
        key='gr_'+name+':'+suffix
        layers=[]
        def put(y,fn): layers.append((y,A.layer(fn)))
        P.actions['gr_'+name](put,1.3,*SL.parse(key)[1:3],**opts)
        for x,d,who in [(901,1,'BEN'),(1499,-1,'OMAR')]:
            f=1280 if '+window' in key else 1100
            put(f,lambda c,x=x,d=d,who=who:M.draw(c,'idle',who,d=d,**A.on_floor(SL,key,x,f), **{}) if f==1100 else M.draw(c,'idle',who,x=x,floor=1640,d=d,scale=3))
        im=SL.paint(key,cast=layers)
        sheet.paste(im.resize((800,450),Image.Resampling.LANCZOS),(800*(i%2),450*(i//2)))
    sheet.save('assets/placesA_'+name+'.jpg',quality=92)
cases={'cell':[('sunrise',{}),('day+reverse',{}),('night+bed',{}),('storm+side',dict(lamp_on=False)),('sunrise+outside',dict(open=1)),('night+window',dict(open=.7))]}
if __name__=="__main__": review(sys.argv[1],cases[sys.argv[1]])
