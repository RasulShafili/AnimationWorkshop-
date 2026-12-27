# grfixB handoff
Ready in longform25/gullrock. Existing calls still work.
1. Yard splash had pointed spires. A rounded crest now rolls out, breaks, spreads and drains.
2. A disc showed through storm clouds and the standalone clock read seven. Wet skies now hide the disc. The yard uses cast.state with storm night bounded to 23:40–00:10. Standalone storm defaults to 23:40. clock=10 means 00:10.
3. Hands hovered over frontal masonry. Side palms meet the right edge as shoes skid. Rear hands spread high on stones. push_wall defaults to side and accepts view='back'. backs defaults to back and accepts view='side', including many=True on +long.
4. Ben's sleeves crossed his face and he stayed outside the boat. He now kicks, pushes at two stern points, flies facing forward and returns to the seat in hull coordinates.
5. Tiny neutral mouths now widen when projected head diameter exceeds 300 px. Frame wide_neutral=True or False forces the choice. Speaking mouths and expressions retain their drawing.

Three independent action examples using import gr_kit as q
    with q.Frame(s, clock=1420, wide_neutral=True) as f: q.push_wall(f, view='side')
    with q.Frame(s) as f: q.backs(f, many=True, view='back')
    with q.Frame(s) as f: q.race(f, p)

Changed gr_prison.py, gr_storm.py, gr_town.py, gr_kit.py.
Refreshed assets/kit_{stone,tide,chain,flight,flight_26,flight_79,flight_95}.jpg.
Progress and report in research/durable/grfixB*.md.
Ran python3 gr_kit.py stone tide chain flight thought watch in batches and --check on the first five. 63 preview frames, zero findings. Also checked alternate wall views and extra race samples during development.
Ran temporary Cairo and filmkit tests under /tmp/grB. Inspected ten consecutive wave frames plus collapse and drain, storm clock, wall views and skid endpoints, launch, kick, landing and neutral face comparisons. Clock assertions passed for c09_n11, c10_n5 and c11_n9.
Ran git diff --check on assigned Python files. Clean.
Ran longform25/pipeline/fk longform25/gullrock qa --pending --stride 1. Exit 0, no pending frames.
Ran fk sheet --shots c10_n5 c07_n2. Both pages showed missing frames. Rendered and inspected three direct samples per shot for c07_n2, c07_n5 and c10_n5 instead, 30 images total.
Not verified end to end. No complete chapter render or full stride-one chapter pass. Weather overrides smoke tested, not every combination inspected.
Lead note. c10_n4 and c10_n5 have their own rear pose in shots_c10.py. Kit changes do not replace custom chapter drawings. No chapter edits or waivers.
