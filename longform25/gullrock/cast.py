"""Continuity defaults at a line. Stage selects flashbacks and weather variants."""
from lines import L
import gr_people as G
from filmkit.lib import K
LEADS=tuple(G.PEOPLE)
HEIGHT=K.HEIGHT
ORDER={lid:i for i,(_,lid,*_) in enumerate(L)}
FIRST={ch:lid for ch,lid,*_ in reversed(L)}

def state(line,stage=''):
    lid=line if isinstance(line,str) else line['id']
    i=ORDER[lid]
    def at(k):return i>=ORDER[k]
    ch=int(lid[1:3])
    key=stage.split(':')[0].split('+')[0]
    flash=lid=='c12_n14' and key=='gr_hall'
    if flash:return state('c07_n9',stage)
    if lid=='c01_n6' and (key=='gr_rock' or 'fog' in stage):return state('c12_n6',stage)
    if lid=='c01_n6' and key in ('gr_yard','gr_sea'):return state('c10_n6',stage)
    rain=at('c09_n3') and not at('c12_n1') or lid=='c09_n2' and '+rain' in stage
    storm=at('c09_n4') and ch<=11 or lid=='c09_n3' and 'storm' in stage
    light={
      1:'sunrise',2:'autumn' if key=='gr_tram' or at('c02_n2') and not at('c02_n6') else 'night' if lid in ('c02_n6','c02_a1','c02_n9') else 'day',
      3:'night' if not at('c03_n7') or key=='gr_night' else 'breakfast',
      4:'night' if not at('c04_n5') or at('c04_n9') else 'day',
      5:'night' if lid=='c05_n9' else 'dust',
      6:'lamp' if not at('c06_n5') else 'grey' if not at('c06_n7') else 'gold',
      7:'slate' if at('c07_w1') else 'gold',8:'night' if at('c08_n3') else 'grey',
      9:'storm' if storm else 'grey',10:'storm',11:'dawn' if at('c11_n15') else 'storm',
      12:'sun' if at('c12_n17') else 'fog' if at('c12_n5') else 'dawn',
      13:'gold' if lid=='c13_n2' or at('c13_n8') else 'sun'}[ch]
    clock={1:420 if at('c01_n4') else 410,2:420,3:420,4:420,5:420,
           6:300+round(101*(i-ORDER['c06_n1'])/(ORDER['c06_r5']-ORDER['c06_n1'])),
           7:420 if at('c07_n9') else 419 if at('c07_w1') else 416 if at('c07_n5') else 410 if at('c07_n3') else 401,
           8:180 if at('c08_n7') else 420,9:1410 if at('c09_n11') else 1380 if at('c09_n4') else 1320 if storm else 900 if rain else 720,
           10:1420,11:330 if at('c11_n15') else 30,
           12:420 if at('c12_n17') else 417 if at('c12_n13') else 405 if at('c12_n7') else 375,
           13:410 if at('c13_n8') else 1080 if lid=='c13_n2' else 425}[ch]
    board=9 if ch<=3 else (6 if at('c04_n8') else 7 if at('c04_n4') else 8) if ch==4 else (4 if at('c05_n7') else 5) if ch==5 else 3 if not at('c07_w3') else None
    if lid=='c02_n8' and key=='gr_hall':board=365
    click=212 if ch<=6 else 211 if ch==7 else 43 if ch==8 else None
    if lid=='c07_n9':click=210
    if ch>=12:
        click=213 if at('c12_a3') else 212 if at('c12_w3') else 180 if at('c12_n15') else 1 if at('c12_n13') else 211 if at('c12_w2') else 1 if at('c12_w1') else 0
    wear='blanket' if ch==13 and not at('c13_n2') else 'muddy' if ch in (11,12) else 'wet' if ch==10 or rain and key=='gr_pier' else 'dry'
    day={1:'Mon',2:'Mon',3:'Mon',4:'Thu' if at('c04_n8') else 'Wed' if at('c04_n4') else 'Tue',
         5:'Sat' if at('c05_n7') else 'Fri',6:'Sun',7:'Sun',8:'Tue' if at('c08_n7') else 'Mon',
         9:'Wed',10:'Wed',11:'Thu',12:'Thu',13:'later' if at('c13_n4') else 'Thu'}[ch]
    if lid=='c03_n1':clock=1320
    return dict(line=lid,ch=ch,day=day,light=light,clock=clock,board=board,clicker=click,rain=rain,
                scarf=at('c04_n12') and (not at('c11_n8') or ch==13),state=wear,
                beam=at('c10_n11') and ch<=11,lamp_on=not at('c09_n5') or ch==13,
                morning=ch in (1,6,7) or ch in (2,3,4,5,8) and light in ('day','dust','breakfast','grey') and not (ch==5 and at('c05_n3')) or ch==13 and at('c13_n8'))

def clothes(who,line,stage=''):
    a=state(line,stage)
    ch,lid=a['ch'],a['line']
    v=None
    if who=='WARDEN' and ch==8 or who in ('MOM','JUDGE') and ch==11:v='gown'
    if who=='ELSIE' and ORDER[lid]>=ORDER['c09_n2'] or who=='ROSIE' and ch==6:v='coat'
    if who=='OMAR' and 10<=ch<=12:v='rain'
    if who=='FINCH' and lid in ('c05_n6','c05_f1'):v='haul'
    if who=='BEN' and lid=='c07_n10':v='pillowcase'
    wear=a['state']
    if who=='BEN' and a['morning']:wear='morning'
    if wear=='blanket' and who not in G.LINE:wear='dry'
    return dict(version=v,state=wear,scarf=who=='ARTHUR' and a['scarf'])
