"""End states, ordered by speech (not by the numeric suffix)."""
from lines import L
import dr_people, dr_harbour as H
from filmkit.lib import K

LEADS=('BEN','OMAR','ROSIE','OMAR2','MAYOR','BELL','HOST','TEACHER')
HEIGHT={w:K.height(w) for w in K.CAST}
ORDER={lid:i for i,(_,lid,*_) in enumerate(L)}
FIRST={ch:lid for ch,lid,*_ in reversed(L)}
OUTSIDE={'dr_harbour','dr_pier','dr_street','dr_roof','dr_garden','dr_beach'}

def state(line,stage=''):
    lid=line if isinstance(line,str) else line['id']
    ch=int(lid[1:3])
    def at(id): return ORDER[lid]>=ORDER[id]
    key=stage.split(':')[0].split('+')[0]
    preview=lid=='c01_n7' and key!='dr_art'
    if preview:
        return dict(state('c07_n1',stage),line=lid,ch=1,costume_ch=7)
    a=H.state('c01_n1' if lid=='c01_n7' else lid)
    light={1:'lamp',2:'dusk',3:a['sky'],4:'night',5:'grey',6:'studio' if not at('c06_n7') else 'grey',
           7:'storm',8:'sun'}[ch]
    if a['sky']=='storm': light='storm'
    elif key=='dr_room' or ch==5 and a['sky']=='night': light='lamp'
    elif stage.endswith(':night'): light='night'
    elif stage.endswith(':dusk'): light='dusk'
    elif stage.endswith((':dawn',':sunrise')): light='gold'
    cafe='good' if ch==8 else 'wet' if ch>=5 else 'floating' if at('c04_n6') else 'dry'
    return dict(a,line=lid,ch=ch,costume_ch=ch,light=light,
        outside=key in OUTSIDE or not stage and (ch==7 or lid=='c03_n4'),
        cafe=cafe,street='flooded' if ch==4 and at('c04_n6') else 'dry',
        family='new' if at('c08_n5') else 'black' if at('c06_n4') else 'old',
        seat='both' if ch==8 else 'omar',brake=at('c03_n2'),pony=at('c03_n4'),
        kit='ladder' if at('c07_n8') else 'mop' if ch>=5 else 'eraser' if at('c03_n5') else None,
        pen='bank' if at('c07_o1') and ch==7 else 'empty' if at('c07_n5') else 'birthday',
        copy='taped' if at('c08_n3') else 'torn' if at('c06_n3') else 'alive' if at('c05_n2') else None)

def clothes(who,line,stage=''):
    a=state(line,stage)
    return dict(ch=a['costume_ch'],outside=a['outside'],version=dict(BEN='blue',OMAR='green',
        ROSIE='yellow' if a['outside'] else 'pink',OMAR2='white',HOST='coral',
        MAYOR='purple',BELL='apron',TEACHER='scarf').get(who,'default'),
        ink=('elbows' if a['costume_ch']>=3 else 'fingers') if who=='BEN' else None,
        wet=who=='OMAR' and 4<=a['costume_ch']<=7,tape=who=='OMAR2' and a['copy']=='taped')
