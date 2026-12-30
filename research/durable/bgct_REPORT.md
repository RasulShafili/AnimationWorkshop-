# bgct handoff to Claude
Ready for shot integration in longform25/bodyguard.
Created bg_people.py, bg_things.py, CAST.md and assets/cast_*.jpg.
Progress is in research/durable/bgct.md. No shared engine or other film edits.

## Three-line example
    import bg_people as P, bg_things as T
    r = P.person(c, 'BEN', x, y, t, 1, k, 'idle', outside=True)
    g = T.axe_walk(c, x + T.ppm(k), y, t, 1, k)

## Ready
11 named actors plus KID0..39 and TOWN0..39. Standard rig, heights and lists.
Greta has moving hair, low brows, boots, coat_off, later and badge options.
Use later=True in c08 and add badge=True after c08_n5. coat_arm carries her coat.
CAST.md lists all prop and action signatures with line anchors and returns.
Seal x is the hip. d=-1 for retreat. d=1 for chain, jump and pull.
The jump draws the chain. Supply ice, water, plate and sinking light in the shot.
Carry and walks animate locally. Track x with the gait. Pull is measured in metres.
The exact metre heights take precedence over the shoulder cue. Ben's hair is higher.
Extras without specified heights use plausible age-based heights.
The 16 review JPGs are cast_floor, lineup, crowd, greta, contact, story, props,
indoor, checks, holds, ice, seals, chain, jump, rescue and details, all with cast_ prefix.

## Checks run
Used ulimit -v 1500000, FK_WORKERS=2, one Python at a time.
PYTHONPATH=../pipeline python3 inline Cairo/PIL sheets and rig sweeps from bodyguard.
Inspected both facings, smiles, brow clearance, holds, seats, all 11 seals and rescue.
Corrected folded elbows, floating hats, knee positions, axe clearance and landing.
Ran 1,274 cast draws covering idle, walk, sit and sliding. Also exercised backs,
wall states, half sandwiches, jump with eight actors and the kit's lake crowds.
17 samples each way on special actions. At k=1 chain lead wrists hit ankle centres.
Max horizontal Otis grip offset from box edge about 2.3 px, inside the hand.
No backward bends detected by the signed flex check on turned arms sampled.
PIL verified all sheets at <=1600 px wide and <4 MB. Used ffmpeg for inspection.
longform25/pipeline/fk longform25/bodyguard qa --pending --stride 1 exited 0 twice.
The pending list was empty. No shot motion QA coverage.
fk longform25/bodyguard sheet produced only missing-frame previews. Checked first
row and verified empty image areas before removing my 36 temporary placeholders.
No renders removed. Read VISUAL_QA and the owner registry checklist.

## Remaining
No known missing requested cast or prop functions. Rendered chapter integration,
shot-specific masking, camera clearance, audio sync and stride-1 checks on final
cuts remain unverified. Recheck the jump against the moving plate in c07_n13.
