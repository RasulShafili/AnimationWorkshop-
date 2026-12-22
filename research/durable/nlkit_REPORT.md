No Look chapter kit | 2026-12-22
Ready in longform25/nolook. Read KIT.md for ten executable beats, eight continuity rows, cues and camera use.
Three-line example inside a chapter that imports Frame and cut
def memory(s):
    with Frame(s) as f: f.fly("carry",(944,812),(1510,734),ground=1080,who="LBEN",passenger="LROSIE")
CUTS.append(("c02_n7",[cut("garden:night","memory",(1200,650,1.64),"full")]))

Files
cast.py registers roles, fixed townspeople, shoes, line order and chapter state.
nl_kit.py provides Frame, flight, costumes, baby, objects, inserts, checks, repeats and a single-process test runner.
sets.py resolves storyboard keys before beat construction and supports live helper layers.
KIT.md and assets/kit_{cast,held,props,flight,stage,examples}.jpg are the reference and reviewed sheets.
Progress in research/durable/nlkit.md. No script, audio, shared engine, chapter or finished film edits.

Commands from longform25/nolook with ulimit -v 1500000, PYTHONPATH=../pipeline:., OPENBLAS_NUM_THREADS=1
python3 nl_kit.py sets — 28/28 unique storyboard keys baked RGB 2400x1350. No temporary stand-ins on last run.
Library routes included corridor/hallway, cafeteria, school_roof/rooftop+empty, rosie_room/kids_room and ben_room/bedroom.
The last bake included custom bus, class2, Max room, street, garden, Alder, roofs, hall and all three festival sets.
python3 nl_kit.py examples — ten rendered with filmkit and simulated line clocks. Reviewed the sheet and close crops.
python3 nl_kit.py qa — exit 0 for 600 frames at stride 1, independently per example. No waivers.
Also ran temporary /tmp/nlk* Python checks for cast, props, contacts, cues, watcher warnings, repeats and filmkit sheets.
Reviewed four samples per example on two filmkit sheets, then checked revised poses and updated sets.
Compared both stage shots at 0 and .7 seconds between c01 and c07 with different drift and duration. Pixels matched.
Confirmed lens warning before Max switches off, silence after, and warnings for baby, cat, mini lens and hall peek.
../pipeline/fk . qa --pending --stride 1 returned 0 with nothing pending.
../pipeline/fk . sheet stopped because out/global.json is absent. No production sheet or full-film QA sign-off.
The unassigned skeleton shots_c01.py still uses c01_b1, absent in lines.py at inspection.

Limits
Use Frame for all actors. Register hand-painted observers and optics via f.watch. Facing is a horizontal estimate.
Check reflections, occlusion, crane and phone angles, background eyes and independently animated heads by eye.
Dad and baby are front-facing. The crutch assumes standing. Max switches at .45 s of c07_m2 unless overridden.
Sound placement, final timing, chapter integration and cross-cut checks remain with the lead.
Recheck after helper changes. The set test checks dimensions, marks and routing, not every set's art.
