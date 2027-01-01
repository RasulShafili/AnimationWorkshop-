# PLACES_B: the everyday rooms (sc_placesB.py)
Import once: `import sc_placesB as B`. Everything stands in metres under one camera per view, people get the right size from `SL.ppm`. Numbers = pixels of the 2400 x 1350 plate (x, feet y).
```python
import sc_placesB as B
def c02_alone(s):                                   # stage "sc_canteen"
    B.live(s, mood="polite", plate="far3")           # crowd, moving parts; s.put in depth order
    s.seat("BEN", "sofa", "far3", over=dict(emo="smile"))
```
- Views: `B.views[key][view] = (centre x, centre y, width)`. Key = `sc_name:tod+variant`. Without a Scene: `B.parts(stage, t, **live)` = [(floor y, fn(c))].
- Crowd: `B.SCHOOL` = 24 different pupils (KIDS of sc_people), cached pictures. `B.pupil(c, i, x, y, px_per_m, mood, t, d, sit, who)` draws one; `who=` takes any name, so TOWN people work too. Moods: polite, flat, normal, laugh, whisper, scared.
- Sitters: front seats want the move "sofa", seats facing left / right want "sit" or "table", back seats `wear=dict(view="back")`.
- Third parallax plane: `B.foreground(c, stage, dx, dy, k, side="l"|"r")` in 1920 x 1080 picture space, painted last; move dx 1.5 to 2 times the plate.
- Night is cool teal, dusk grey-violet, sunrise honey; people are not tinted by the plate.
- Look: assets/placesB_NAME.jpg, all near objects: assets/placesB_near.jpg. Redraw: `python3 sc_placesB_test.py NAME` (or `NAME:0,2` large to /tmp).

## sc_canteen
- Views: wide, medium, close, pair, crowd, flat, window, table, own. Times: day (also dusk / night / sunrise by key). Cameras: +high (c04_n9 from above), +low.
- Stand: center 1200,1218 ben 1609,1218 left 580,1165 right 2290,1248 behind 1401,802 behind_r 1608,802 door 282,771 window 1619,752 counter 2116,809 crowd 170,927 own 515,1119.
- Seats (x, seat y / floor y): far1 1049,782/845 far2 1236,782/845 far3 1423,782/845 far4 1609,782/845 far5 1796,782/845 near1 986,942/1033 near2 1251,942/1033 near3 1516,942/1033 near4 1782,942/1033 near5 2047,942/1033 end_l 830,847/922 end_r 2092,847/922 own_seat 666,950/1041.
- Live: mood=polite|flat|normal|laugh|scared|none, table=True or 12 names (None = empty chair), plate="far3" (fries, fries_left=14..0), window_open=0..1, own=True (his own yellow chair), row=[24 names for the flat wall], gone={numbers}.
- Use: he sits on far3, Juno on far4. c04_n8: mood="flat", row=["DRIVER","BARBER","TEACHER",*B.SCHOOL[3:]]. c08_n5: mood="normal", table=True, own=True and Ben with s.seat("BEN","sit","own_seat"). Teacher at mark window, window_open=1.

## sc_class
- Views: wide, medium, close, pair, crowd, desk. Times: day, dusk. Cameras: +low.
- Stand: center 1529,1237 teacher 823,1070 right 2179,1168 left 421,1194 door 1856,747 board 1665,780 aisle 1667,906 crowd 365,906.
- Seats (x, seat y / floor y): ben 1312,867/947 juno 1514,867/947 k1 354,746/804 k2 482,746/804 k3 611,746/804 k4 739,746/804 k5 506,699/749 k6 617,699/749 k7 727,699/749 k8 837,699/749.
- Live: mood, crowd=False, grade="A"|"D" (paper on his desk).
- Use: seats ben and juno are at his double desk; k1..k8 = the desks in the corner.

## sc_pitch
- Views: wide, medium, close, keeper, high. Times: day, dusk, night, sunrise. Cameras: +behind (through the net towards him: best for the joke), +low.
- Stand: center 604,989 ben 604,989 ball 813,1005 keeper 1655,733 keeper_mid 1398,787 goal 1382,759 juno 393,911 far 789,620 run 1116,806.
- Seats (x, seat y / floor y): none.
- Live: lift=0..1 (keeper lifts the net), roll=0..1 (ball), mood="polite" (pupils at the fence).
- Use: B.net_hand(stage, lift) = picture point for the keeper's round hand (A.touch). Marks of +behind are other points with the same names.

## sc_bus
- Views: wide, medium, close, last, ben. Times: day, dusk, sunrise, night. Cameras: +driver (driver from the side, he faces right).
- Stand: center 1200,1199 aisle 1200,1048 mid 1200,827 back 1200,713 driver_talk 1587,1199 entry 1715,1167.
- Seats (x, seat y / floor y): r1a 840,973/1083 r1b 1005,973/1083 r1c 1395,973/1083 r1d 1560,973/1083 r2a 925,838/922 r2b 1051,838/922 r2c 1349,838/922 r2d 1475,838/922 r3a 978,754/822 r3b 1080,754/822 r3c 1320,754/822 r3d 1422,754/822 r4a 1013,697/754 r4b 1099,697/754 r4c 1301,697/754 r4d 1387,697/754 r5a 1039,656/705 r5b 1113,656/705 r5c 1287,656/705 r5d 1361,656/705 last1 1054,623/666 last2 1113,623/666 last3 1171,623/666 last4 1230,623/666 last5 1289,623/666 last6 1348,623/666 driver 1018,864/1016.
- Live: go=3.2 (speed m/s, 0 = stands), humming=0..1, mood, full=True with free=("r1b",), crowd=False; +driver: wheel=angle.
- Use: 20 empty seats r1a..r5d, he sits on r1b. B.hum(t, a) = (dx, dy) px for the whole picture. B.wheel_hands() = two points for the driver's hands. Driver: s.seat("DRIVER","sit","driver").

## sc_barber
- Views: wide, medium, close, door, hair. Times: day, dusk. Cameras: none.
- Stand: center 1473,1094 barber 856,1026 barber_r 1528,1026 door 1901,807 wait 1964,1035 looker1 423,1073 looker2 1851,1053 looker3 2171,1073.
- Seats (x, seat y / floor y): chair 1200,850/1009 wait1 497,773/847 wait2 647,773/847.
- Live: turn=angle of the chair (0 front, 1.57 right, 3.14 to the mirror), door=0..1, hair=0..1 (one burst), seconds="9" (stop-watch).
- Use: B.chair_view(turn) gives (move, d, view) for the sitter on seat chair. Chair goes on turning after the door bangs: turn=4*t.

## sc_fish
- Views: wide, medium, close, pair, fish, seller. Times: day, dusk. Cameras: none.
- Stand: center 966,1170 ben 966,1170 juno 1339,1183 seller 1505,859 hide 1502,855 seller_l 997,859 left 362,1123 right 2217,1146 entry 416,868 far 711,720.
- Seats (x, seat y / floor y): none.
- Live: bigfish=0..1 (held before the man at mark hide), wave=9*t (it waves back), crowd=6 or names, mood.
- Use: B.fish_hands(stage, bigfish) = two points for his hands. Mayor in c08: mark seller, no bigfish. B.fish(c,x,y,length,colour) draws one fish.

## sc_bedroom
- Views: wide, medium, close, bed, toes, door, window, gap, string. Times: dusk = evening, night, sunrise = morning, day. Cameras: +wardrobe (wardrobe before the door), +barricaded (and bed, 5 boards, one gap with light), +gap (wardrobe moved a little), +low.
- Stand: center 1418,1173 bedside 1330,1122 milo 1655,1058 door 1637,816 window 1145,832 left 304,1160 right 2066,1134 floor 1588,1089 hall 1562,744.
- Seats (x, seat y / floor y): bed 1085,921/1039 bed_foot 1184,921/1039 bed2 1395,843/943.
- Live: string=0..1 (toe -> floor -> Milo's bed), nails=0..5 (without +barricaded), quilt=True (over the sleeper), milo=True (asleep in his room), peek=0..1 (Milo in the gap, +gap), party=0..1 (lantern light in the gap).
- Use: sleeper: M.draw(c,"sleep","BEN",t=t,**B.bed_pose(stage)) at floor line B.cam_of(stage).zy(B.BED["z"]-.5), then live(quilt=True). B.string_path(stage) = points for a following camera. Cuts of c05_n5: normal, +wardrobe, +barricaded (the boards are in the plate); single nails: normal room with nails=1..5.

## sc_kitchen
- Views: wide, medium, close, sink, window, table, pair. Times: day, sunrise = morning, dusk = evening, night. Cameras: +low.
- Stand: center 1238,1147 sink 1010,895 ben 378,1068 door 385,912 right 2037,1216 left 577,1160 table 1569,850 window 1225,895.
- Seats (x, seat y / floor y): chair_ben 1477,897/988 chair_milo 2074,897/988 chair_back 1699,834/912.
- Live: water=True (stop it on the line), steam=True, cereal=True (bowl at Milo's place).
- Use: MOM at mark sink (turns away to the window), he in the door at mark ben. View window = washing and leaves, completely still on purpose (c02_n8).
