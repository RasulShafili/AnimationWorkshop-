# Kettle Lake School

Import `bg_placesA as P` before resolving keys. In raw Filmkit queue `P.live(s, **options)` once per Scene before flush. The chapter kit calls it automatically. Supply `live=dict(...)` to S or PAIR. Keep the shot push or drift. All marks below are plate pixels at 2400 × 1350. Seats give x, hip y, floor y. Look up `P.camera(key, view)`, `P.marks(key)`, `P.walk(key)` or `P.bake(key)`. Live furniture and actors are absent from a bare bake. All five have wide, medium, close and low.

## bg_cafe
- Day for c01, `+sun` for c04, `+grey` for c05. Extra views round and hatch. Close looks at the long-table pair, low at the round pedestal.
- Stand center/hero (1310,1190), aisle (1310,1100), left (218,1310), right (2060,1310), step (1510,1080), otis (1490,1140), hatch (835,680). Disable the crowd to approach the hatch.
- Long ben_seat (410,1072,1190), greta_seat (856,1072,1190). Round round_l (1755,978,1080), round_r (2185,978,1080). Put dishes at y 960 or 923 after fronts 1243 or 1128 respectively. Use table with eat=False for dialogue.
- Live mood eat/freeze/laugh/look/clap, target or look = x or (x,y). Keep targets steady for caching, rounded to 32 px. crowd=False clears three banks. Four story seats default vacant. fill=True or a list adds extras, empty overrides fill. tables=True, 'long', 'round' or False controls story tables AND chairs. SIDE supplies its own pair with tables=False.
- Example `P.live(s,mood='freeze',target=(633,835),fill=('round_r',))` then `s.seat('BEN','table','ben_seat',eat=False)` and `s.seat('GRETA','table','greta_seat',eat=False)`.

## bg_hall
- Day has locker 204 missing its door. `+intact` restores it. Extra views locker and high.
- Stand entry_l (1000,1280), entry_r (1400,1280), front (1200,1260) while closed. Once open use left/hero (978,1120), center (1200,1120), right (1400,1120).
- With crowd off use locker (580,880), door (1925,870), far (1200,834). No seats.
- Live open 0..1 parts 24 kids back row first, look = x, crowd=False clears them. Animate open from a chapter cue.
- Example `P.live(s,open=.5)` then `s.on('BEN','idle','entry_l')` and `s.on('GRETA','idle','entry_r',d=-1)`.

## bg_boiler
- c02_n2 `+0` IS ANYBODY HERE?, c02_n3 `+1` adds YES, c06_n3 `+2` adds NOT ANY MORE, c08_n6 `+3` adds tiny is anybody here? Extra views wall, tiny and fire.
- Stand hero/left (960,1150), center (1300,1150), right (1650,1150), wall (1640,945), hide (692,970) behind boiler edge, fire (430,1210).
- Seats crate (913,970,1070), crate_r (1250,970,1070). Use sit. Chalk centres x 1694, y 281,443,613,811. Bold DejaVu Sans Mono matches PAID.
- Live fire=1 animates the glow, fire=0 leaves a dark porthole. Boiler passes in front of hide at 1049.
- Example `P.live(s,fire=.7)` then `s.seat('BEN','sit','crate')`.

## bg_class
- Day faces the pupils. `+board` reverses the room. Extra view board. Both have left/hero (988,1240), right (1412,1240).
- Day front/center (1200,1232), teacher (698,1181), aisle1 (850,992), aisle2 (1200,916), aisle3 (1550,992), back (1200,859), door (1730,863), window (475,963). Board angle front/center (1200,1181), board (1257,878), board_left (1030,874), teacher (737,872), aisle (830,1017), aisle_r (1570,1017), door (1737,866).
- Seat names r1c1 through r3c4. Row x lists and hip/floor pairs are [666,1022,1378,1734] 941/1000, [762,1054,1346,1638] 873/921, [828,1076,1324,1572] 825/866. Use sofa facing front. Board angle has two rows facing away [532,977,1423,1868] 1036/1110 and [675,1025,1375,1725] 934/992.
- Live lesson writes a short expression on +board. Default blank.
- Example `P.live(s,lesson='36 ÷ 4 = ?')` then `s.on('GRETA','idle','right',d=-1)`.

## bg_gym
- Day court for c03_n1. Medium frames the court, close the front pair.
- Stand left (1005,1064), front (1200,1064), right (1395,1064), hero/center (1200,895), twin_l (1065,837), twin_r (1335,837), hero_from (619,895), hero_to (1781,895), friend (422,947), kids_l (851,796), kids_r (1642,796), far (1200,740), door (1790,720).
- Bleachers bleach1 (2222,805,859), bleach2 (2081,769,815). Use sofa.
- Live team=True adds six onlookers, default False. Stage the ball handoff with the shot actors.
- Example `P.live(s,team=True)` then `s.on('BEN','idle','left')` and `s.on('GRETA','idle','right',d=-1)`.
