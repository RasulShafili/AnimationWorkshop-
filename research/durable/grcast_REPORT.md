Gull Rock cast handoff

Ready in longform25/gullrock
gr_people.py, gr_things.py, CAST.md and 14 assets/cast_*.jpg sheets.
Import before scene setup. Use PYTHONPATH=../pipeline in the film directory.

import gr_people as G, gr_things as T
r = G.K.draw(c, 'ARTHUR', 810, 960, G.pose('ARTHUR', t, 1, 'holding'), t, 1)
T.scarf_wear(c, r, 2)

The four reserved library names keep their rigs. Other names use K.add.
G.LINE starts Arthur, Tina, Finch, Boris and ends Ben. 207 seeded extras.
One state parameter controls dry, morning cuffs, wet and muddy details.
Choose versions and scarf turns at shot level. Carry page for Boris or pan for Rosie.
Use T.tina_kevin for c12. It places Kevin before the foreground arm.
The inserts include their own hand or hands. Crop sleeves at frame edges.

Commands run under ulimit -v 1500000, FK_WORKERS=2
python3 -m py_compile gr_people.py gr_things.py
python3 /tmp/grcast_test.py, /tmp/grspec.py, /tmp/grboard.py, /tmp/grhands.py,
 /tmp/granimals.py, /tmp/grprops.py and /tmp/grcarry.py separately
Inline Python checked 212 distinct IDs and names, all named weather variants,
11 animation steps and six clicker numbers, JPG validity, size and width.
Reviewed cast, emotions, crowd, costume changes, scarf, digits, wiping, props,
animal poses, grips and Tina's arm in both directions. Corrected overlaps.

Remaining integration checks
longform25/pipeline/fk longform25/gullrock qa --pending --stride 1 exited 0 with no shots.
longform25/pipeline/fk longform25/gullrock sheet failed importing missing cast.
No film-level motion, camera, spoken timing or final set occlusion verified.
The hall draft in gr_prison.py generates BEN and TINA twice. My insert replaces
the extra names with BEA and TESSA. Use one painter for the hall and close shots.
The hall also paints its own scarf. Avoid doubling it.
The lead owns module wiring and shot selection. No other helper's files changed.
