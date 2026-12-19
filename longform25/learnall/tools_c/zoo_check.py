from strips import HERE, FM
import json,hashlib
FM.load(str(HERE))
from filmkit import core,render
import la_sets_city as city
from PIL import Image
d=HERE.parents[1]/'research/cx_cp4'
out=HERE/'out'
keys=out/'shotkeys.json'
data=json.loads(keys.read_text())
orig=city.elephant
calls=[]
def trace(*args,**kwargs):
    calls.append('curl' if kwargs.get('waist') is not None else 'default')
    return orig(*args,**kwargs)
city.elephant=trace
with (out/'changed.txt').open('w') as changes,(d/'zoo_frames.tsv').open('w') as audit:
 for i,s in enumerate(core.registry().shots):
    if not s.stage.startswith('zoo'): continue
    sid=s.id
    _,key=render.preview_key(i)
    import shots
    shots._free_caches(('reset',sid))
    shots._free_caches((s.stage,sid))
    calls.clear()
    changed=0
    for n in range(s.start,s.stop):
        p=out/'frames'/f'{n:05}.jpg'
        before=hashlib.sha256(p.read_bytes()).digest()
        render.write_frame(n,p,s)
        changed+=before!=hashlib.sha256(p.read_bytes()).digest()
        if s.stage=='zoo+lift':
            assert calls==['curl'],(n,calls)
            calls.clear()
            mode='curl'
        elif 'ditch' in s.stage:
            assert not calls,(n,calls)
            mode='none'
        else:
            assert calls==['default'],(n,calls)
            mode='one cached default'
        print(sid,n,mode,sep='\t',file=audit)
    print(sid,s.start,s.stop,changed,flush=True)
    print(sid,f'{s.start}-{s.stop-1}',file=changes)
    data['shots'][sid]=dict(fields=render.shot_fields(s),key=key,src=render.source_hash())
    render._save(keys,data)
