from strips import FM, HERE, sys
FM.load(str(HERE))
from filmkit import core
D=HERE.parents[1]/'research/cx_cp4'
for s in core.registry().shots:
 if ':storm' in s.stage or s.stage.startswith(('pet_shop','zoo')) or s.action in ('omar_bench','ben_sorry','omar_copy_that','train_race','train_wave','after_rain','ben_rosie_shout'):
    n=(s.start+s.stop)//2
    if sys.argv[1]=='index': print(s.id,s.stage,s.action,n)
    if 'before' in sys.argv and not (D/(s.id+'.jpg')).exists():
        (D/(s.id+'.jpg')).write_bytes((HERE/'out/frames'/f'{n:05}.jpg').read_bytes())
if sys.argv[1]=='render':
 from filmkit import render
 from multiprocessing import get_context
 import json
 shots=core.registry().shots
 jobs=[i for i,s in enumerate(shots) if s.id in sys.argv[2:]]
 keys=HERE/'out/shotkeys.json'
 data=json.loads(keys.read_text())
 core.render_frame(shots[jobs[0]].start,shots[jobs[0]],qa_preview=True)
 src=render.source_hash()
 for i in jobs:
    s=shots[i]
    sid,key=render.preview_key(i)
    with get_context("fork").Pool(2) as pool:
        pool.map(render.batch,[(sid,a,min(a+12,s.stop)) for a in range(s.start,s.stop,12)],chunksize=1)
    from io import BytesIO
    n=(s.start+s.stop)//2
    buf=BytesIO()
    core.render_frame(n,s).save(buf,format="JPEG",quality=FM.current().cfg["render"]["quality"],subsampling=0)
    assert buf.getvalue()==(HERE/"out/frames"/f"{n:05}.jpg").read_bytes(),sid
    data['shots'][sid]=dict(fields=render.shot_fields(s),src=src,key=key)
    render._save(keys,data)
    print(sid,s.start,s.stop,flush=True)
