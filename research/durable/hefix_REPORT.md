# Healer round 1 fixes

Ready for chapter integration in longform25/healer.
Changed he_outside.py, he_outside_test.py, he_people.py, he_things.py, CAST.md, PLACES_B.md.
Created assets/hefix_{aid,bank,hands,sky,yawn,valley,out,roof}.jpg and
assets/cast_{gold,bounce,rosie510,rosie670}.jpg. Regenerated assets/placesB_bank.jpg.
Progress in research/durable/hefix.md.

Example for he_bank:dusk with local shot progress p in 0..1
    import he_outside as B
    camera = B.hand_camera(8*p)
    B.live(s,join=1,wave=p/3)

Use layout=1 for aid groups. Cut to layout=0 to join the chain.
Use wide he_bank_sky:dusk for overhead, keeping wave continuous across the cut.
c07_n12 real words give gold 486.58, down 489.86, candles 492.48 for wave 0, 1/3, 1.
The first third goes through ten rigs. Other runners use simplified drawings.
Sky is a separate drawn projection. It omits the fleet and wreck.
The named leads do not attach automatically. Use runners=False for their inserts.
TOUCH keeps its API. Call he_things.reflected(c,t,*rigs) on visible faces after drawing.
The roof keeps the sofa marks. Rosie ages use normal scale.

Ran PYTHONPATH=../pipeline python3 he_outside_test.py bank, passed.
Checked all nine foreground grip pairs at four times. Separation below 0.01 px.
Ran SL.check on he_out_roof and he_bank_sky, no errors.
Ran local Cairo previews via /tmp/helook.py, /tmp/heinsert.py and /tmp/herosie.py.
Inspected wide bank, aid, aerial, close hands, yawn, valley, hospital, roof,
four touch recipients, face bounce and Rosie comparisons at large size.
fk longform25/healer qa --pending --stride 1 returned 0 with no pending shots.
fk longform25/healer sheet failed on c01_b1 missing from lines.py.
Chapter integration, continuous playback, audio sync and film-level motion remain unverified.
No shot or voice files edited.
