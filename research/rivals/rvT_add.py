import sys,os
H="id,words,text_role,contrast,number,impossible,power_visible,faces,hero_size,hero_emotion,other_reaction,girl_romance,setting,bright,main_colour,head,style,question,instant,want".split(',')
A={'text_role':'none number label quote exclaim twist','hero_size':'small mid huge','hero_emotion':'smug calm shock fear sad angry happy none','setting':'plain room school street nature space other','bright':'bright mid dark','head':'black_ball white_ball coloured_ball human','style':'flat cel painted3d photo'}
B='contrast number impossible power_visible other_reaction girl_romance question'.split()
n=int(sys.argv[1]);rows=[l.strip() for l in sys.stdin if l.strip()]
assert len(rows)==20,len(rows)
for i,l in enumerate(rows):
    r=dict(zip(H,l.split(',')));assert len(l.split(','))==20,l
    assert r['id']=='T%03d'%(n*20+i+1),l
    for k,v in A.items(): assert r[k] in v.split(),(l,k)
    for k in B: assert r[k] in '01',(l,k)
    assert r['instant'] in '12345' and r['want'] in '12345' and r['words'].isdigit() and r['faces'].isdigit(),l
f='thumbs_coded.csv'
have=sum(1 for _ in open(f))-1 if os.path.exists(f) else 0
assert have==n*20,have
with open(f,'a') as o:
    if have==0 and os.path.getsize(f)==0:o.write(','.join(H)+'\n')
    o.write('\n'.join(rows)+'\n')
open('rvT.md','a').write('sheet b%02d coded, %d/420 done\n'%(n,have+20));print('ok',have+20)
