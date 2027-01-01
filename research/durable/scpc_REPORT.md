# scpc handoff for Claude

Ready in longform25/scared/sc_placesC.py with the five-line entries in PLACES_C.md.
The six full-width JPEG review sheets are assets/placesC_{square,hill,pump,cut,hall,lake}.jpg.
Import through sc_kit. The kit queues live automatically.

    from sc_kit import S
    def paint(f): f.on('BEN', 'center', 'sleepwalk', d=-1, hoodie=True)
    shot = S('sc_square:night+motion', 'high', paint, live=dict(sink=lambda f:f.p))

This example poses him in place. Use f.walk for the actual crossing.
- c07_n14 has five courses of tilted paving with salt edges. Keep the escape on y1095 going right.
- c07_n18 uses +dust and rings. The leaning tower, stalls and lanterns remain visible.
- c07_n9 uses the hill with 304 roofs. Bus and crowd default off for +lake.
- c06_n4 uses sc_things for the note, mine map, photo and stick. Use its inserts for full-screen detail.
- c06_n6 has the sleeper built in. The surface walk strip is y410..461.
- c05_n3 has 44 physical seats with r3L0 empty. Reserve other seats via empty=('r3L0','r3R0').
- c03_n7 uses sc_lake+ledge. The torch option only draws reflected light.

Checks performed under ulimit -v 1500000 and FK_WORKERS=2, one Python at a time.
Ran PYTHONPATH=longform25/pipeline python3 longform25/scared/sc_placesC.py NAME for each name.
Reviewed all six Scene.flush sheets and the square at 320 pixels per panel via ffmpeg.
Checked 45 stand marks inside walk polygons, 44 camera bounds, 46 seat floors and all JPEG dimensions and sizes.
Sampled sc_kit F.live with +motion at .04 and .62 progress for each set. Pixel buffers differed for all six.
longform25/pipeline/fk longform25/scared qa --pending --stride 1 returned success with an empty queue.

Limits
No chapter shots rendered or reviewed. No pending shots meant no per-frame Motion QA coverage or film sheet.
Views are framings of the same perspective. The lead controls tracking and parallax in shot code.
Crowds suggest town scale. Some background extras overlap. Add featured musicians and knocking actors in the shots.
The choreography between sampled frames and final render speed are unverified.
