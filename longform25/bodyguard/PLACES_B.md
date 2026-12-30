# Kettle Lake and homes

Import bg_placesB once per worker. bg_kit already imports it as B. Call f.live once inside the paint function or supply S(...,live=dict(...)) for automatic dispatch. Use f.p for progress. All coordinates below are pixels on a 2400 × 1350 plate. Named views are camera crops. Keep the kit push or a drift.

## Index

Every key has wide, medium, close, low and high. Common stand marks are left/hero (910,1095), center (1200,1095), right (1490,1095). Every key supports day (default), :sunrise (pink dawn, also +dawn), :dusk and :night. Use :sunrise+high when combining. Filmkit rejects :dawn. Outdoor +low and +high change the perspective and floor scale. Use the matching named view. For these angles, use named marks or B.row(y,B.angles[angle]) for actors. Supply regular coordinates to live effects. At y=1095 every lens has 250 px/m.

### bg_mill
- Ice views also include rescue and boots. Town left, wheel middle, school right. Steam automatic.
- Ice marks are town (315,665), school (2110,665), mill (1110,635), far (1200,580), flag (1250,1030), lip (1370,1095), plate (1590,1095).
- All four lights, +low or +high. Dark turquoise is thin ice. The only open water surrounds the plate.
- Live flags, crowd, lanterns, bend, crack, plate, falling. See controls below.
- c07_n10 example in paint for bg_mill:night, rescue
```python
x,y,k = B.plate_point(75*f.p,.05*f.p)
f.live(crack=1,plate=(75*f.p,.05*f.p))
f.put(y,lambda c:T.toby_star(c,x,y,f.t,-1,k))
```

### bg_lake
- Same views and ice marks as bg_mill. Open lake with town and school.
- Four lights and both perspective variants.
- Live controls match the mill apart from steam.
- c03_n5 example uses the high view of bg_lake:dusk+high.
- `f.live(crowd=dict(count=16,spread=1500,progress=f.p,y=690),flags=[(540,780),(1250,1030)])`

### bg_shore
- Ice views. Use medium or close beside the trunk. Use wide to see the parade.
- tree (690,1095), hide (450,1020). The trunk occludes hide. Move right to reveal Greta. Keep foreground actors at y≥1050.
- Four lights, +low and +high. The ice marks refer to the distant lake.
- Live lanterns or crowd behind the tree. Use x≥700 to clear the trunk.
- c07_n1 example `f.live(lanterns=dict(count=20,x=700,spread=1040,progress=f.p))`

### bg_home
- Extra views window and outside. window (785,1020), door (1850,990), bench seat (785,938) on floor 1030.
- Four lights. +open gives an empty doorway. +outside looks in through glass with falling snow.
- Live door=0..1 on +open only. For +outside put Toby at (785,1095) and use outside view.
- c03_n8 example `f.live(door=f.p)` on bg_home:dusk+open.
- c06_n1 example `f.sit('TOBY','bench')` indoors. His feet dangle.

### bg_room
- Extra view flag. bed (840,1050), flag (860,1020). Red flag base (855,640).
- Four lights. Use +bare before c03_n6 or after c08_n2.
- Shared bed seat (840,962), floor 1050. Pillow left.
- Static flag and furniture. No live parameters needed.
- c06_n11 example `S('bg_room:night','flag',lambda f:None)`

### bg_house
- Extra views map and window. stove (380,1060), map (1000,1040), window (1910,1020), hook (1400,1010).
- Four lights, empty hook by default. +axe hangs the axe. Map centered (985,527), window (1600,340) to (2220,750).
- chair_l (790,974), chair_r (1310,974), floor 1040. Use `f.sit('GRANDPA','chair_r','sit',d=-1)`.
- Stove glow automatic. Lanterns use the same lake coordinates clipped inside the window.
- c06_n11 example `f.live(lanterns=dict(count=80,spread=1350,progress=f.p,star=True))`

### bg_porch
- Use medium for the door, wide for the lake. door (1010,1010), step (1030,1140).
- Four lights, +low and +high. Closed by default. +open exposes the interior.
- Live door=0..1 on +open. Left hinge (879,503).
- Place Grandpa at door and Ben on step. The porch ends at x=1540.
- c06_n7 example `f.live(door=min(1,2*f.p))` on bg_porch:night+open.

## Live controls

- lanterns=(count,spread,progress) adds real walkers and hand lights. crowd=(count,spread,progress,mode) omits lights. Either accepts a dict with count, spread in px, progress 0..1, mode, x (180), y (600), people (sequence of cast names), star (Toby leads with the last light) or positions=[(x,y),...]. Explicit coordinates replace automatic placement and travel. Pass updated positions each frame for custom paths. Default pool mixes TOWN and KIDS.
- walk moves 600 px right. stand and lie hold. run and slide move 600 px left. Allow enough space for bodies when prone. Supply progress for travel. Far extras use floor scale. Group layers go behind leads. Use separate shots for going prone. Leave lights on the ice with `f.put(y,lambda c:B.lantern(c,x,y-.15*B.ppm(y),B.ppm(y)))` on the normal lens.
- flags=[(x,y),...] plants shared 60 cm flags. bend=0..1 sinks the crowd with the ice. For a lead use B.bend_y(x,y,b). crack=0..1 draws B.PATH or crack=(points,progress) for custom points, for example through Toby’s boots before separation.
- plate=(offset,tilt[,flip]) uses right drift 0..85 px, tilt in radians (keep within ±.08 with Toby), flip 0..1 after the jump. Surface B.plate_point(offset,tilt,dx=0) returns (x,y,K scale). Center (1590+offset,1095), scale 250/K.PPM. At center height the gap is 30..115 px, under 0.5 m. Use falling=0..1 for the sinking star. Omit falling entirely before the drop.
- For direct Cairo use B.lanterns(c,...), B.crowd(c,...), B.crack(c,path,progress), B.bend(c,p), B.plate(c,x,tilt), B.falling(c,p), B.flags(c,spots,t). These operate in standard lens coordinates.
- Rebuild one sheet from bodyguard with `ulimit -v 1500000; PYTHONPATH=../pipeline python3 -c "import bg_placesB as B; B.sheet('mill')"`. Top two rows are day, dawn, dusk, night. Later rows show angles or prop and seat tests.
