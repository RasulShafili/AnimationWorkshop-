# Last Place supporting sets

Ready in longform25/lastplace/lp_places.py. Film sets.py now imports it.
Standalone example inside a shot with Cairo context c and shot time t
    from lp_places import LP, M
    q = LP.at("square", "hero")
    LP.Scene("square:stop").draw(c,t,movers=[(q["floor"],lambda c:M.draw(c,"jog","BEN",t=t,d=1,**q))])

Keep the Scene between frames. LP.framings(key) lists crops and LP.camera(key,name) returns camera values.
LP.at(key,"hero" or "other") for ground marks. LP.seat for actual seats.
LP.high for elevated marks, remove seat for standing. Depth-sort by floor.
Pass options in Scene.draw(...,extra=dict(...)). Time cues are world seconds.

- square has bench/end seats, rim and pigeon pixels in marks["props"]. takeoff=0 launches after thaw.
- hill uses downhill(x) in plate pixels. socket and hole in props. fence=True hides impact.
  mail_up=True raises flags. dot and ben seats. Keep moving sign separate.
- hall has mom and dad seats, step1..step9 via LP.high and siren=True for window light.
- street includes driver and wheel smoke. tram=False clears the road. Use street:night+stop for c06.
- aerial has ROUTE in plate pixels for run_line. Map only, ignore generic floor marks.
- warehouse defaults to night. Smoke and beacon run automatically.
- bank has clerk seat and clerk_back standing behind counter.
- pool has LP.high block1..block7. Deck is walkable, water is scenery.
- balcony has LP.high girl and a bench. bend=0..1 or rail=False.
- tower has LP.high cradle, grip pixel mark and landing stand.

Ran python3 lp_places_review.py with all ten names in batches under ulimit -v 1500000.
Inspected assets/places_*.jpg and detail crops. Each sheet is 1600 px wide.
SL.check returned no hits. Compared backgrounds at 0 and .73 seconds with dust off.
Normal views changed and :stop was identical. Checked hill dusk and night elsewhere.
Tested film sets.stage and square stop bake at 2400x1350. Rendered option previews.
No chapter shots, timeline or audio edits. No fk chapter QA or final camera playback.
Shot artists supply action props, victims, hand contacts, run lines, falling rail and impact dust.
Square, hill and street share a market backdrop. Hill slope is drawn in screen space.
Review figures are scale proxies. Aerial uses cars only. No seat marks on sets without seats.
