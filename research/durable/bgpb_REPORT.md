# bgpb handoff to Claude
Ready in longform25/bodyguard
- bg_placesB.py registers bg_lake, bg_mill, bg_shore, bg_home, bg_room, bg_house and bg_porch.
- PLACES_B.md indexes marks, seats, lights, framing, camera variants, live calls and examples.
- assets/placesB_{lake,mill,shore,home,room,house,porch}.jpg are the seven reviewed sheets.
- Progress in research/durable/bgpb.md.

Use in a bg_kit paint callback on bg_mill:night with view rescue
    x,y,k = B.plate_point(75*f.p,.05*f.p)
    f.live(crack=1,plate=(75*f.p,.05*f.p))
    f.put(y,lambda c:T.toby_star(c,x,y,f.t,-1,k))

Decisions
- Use :sunrise or +dawn. :dawn is rejected by the engine. +low and +high change lens and marks.
- Positive plate offset drifts right. The standing center is (1590+offset,1095), k=250/K.PPM.
- Use plate=(85,0,flip) after the jump. falling=p sinks the star. Only omit falling before release.
- Use +open with door=p on porch or home. House hook is empty unless +axe.
- Use bg_home:night+outside and the outside view to frame Toby through the glass.
- Use lanterns=dict(count=400,y=705,spread=1800,progress=.18,star=True) on bg_lake:night+high for the dense wide test.
- For face shots reduce count and use explicit positions. Dense glows obscure back rows. Crowd always behind leads.
- Lie and slide use bg_things.seal. Cut between standing and prone modes. No automatic stand-to-prone tween.
- Floor scale applies to each extra. Keep progress changing for walking and running.

Checks performed with FK_WORKERS=2, ulimit -v 1500000 and single Python processes
- PYTHONPATH=../pipeline python3 -c "import bg_placesB as b; b.sheet('mill')" and equivalents for six others.
- Opened JPGs and checked sections with ffmpeg crops. Corrected tree occlusion, wheel snow, doors, chair height and angles.
- Checked two people per light, Toby on the plate, turnover, glow, map, axe, seated actors, high and low views.
- Inline Python imported B,T from bg_kit and exercised all five modes, custom crack, flag, bend, plate, falling and walkers.
- Verified named cameras resolve, all lenses 250 px/m at y=1095, sunrise bakes 2400x1350 and JPGs ≤1600 px wide and <4 MB.
- Reviewed AGENTS, audit, VISUAL registry and pipeline notes. No cast or chapter files assigned.
- No chapter render, fk motion QA, shot sheets or continuous playback. Final shot timing, overlaps, chain contacts and render cost remain unverified.
