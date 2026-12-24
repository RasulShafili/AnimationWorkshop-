# Strongmom cues

Import sm_memes as G. Pass Cairo c or Scene, anchor x,y, normalized t=(absolute film seconds minus start)/length, optional scale s. Draw inside the cue only. Both endpoints clear, five frames in and out at 30 fps. For filmkit overlay save c, call c.scale(.8,.8) for these 2400×1350 coordinates, then restore. World props already use 2400. Replace suggested anchors with tracked marks. Keep UI outside faces and bubble bounds throughout. Times from out/words.json, preserve cuts. Silent eggs can share the scenery. Lead's exact app and boss copy takes precedence over six words.

| ID and shot | Call | Word, seconds / length | Placement and action | Sound |
|---|---|---|---|---|
| M1 c01_n3_01 | G.M1(c,1650,600,t) | jump 11.66 / 1.40 | Keep Ben left, freeze expression 0.60 s after entrance. Clear fridge. | error ping |
| M2 c01_n4_01 | z=G.M2(c,hx,hy,t) | mom 21.42 / 1.80 | Multiply camera zoom around reflected eye, keep pupil in frame. Release on cut. | three low hits at 21.42, 22.00, 22.50 |
| M3 c02_n2_04 | G.M3(c,hx,ey,t,eye_span/276) | Grandma 54.68 / 1.10 | Track glasses bridge, preserve tea rim and mouth. | glass slide |
| M4 c02_b1_01 | G.M4(c,hx,hy,t) | Did 62.88 / 1.70 | Centre on Ben. Leave ±470 clear, bubble above diagrams. | chalk |
| M5 c02_n7_01–02 | G.M5(c,560,315,t) | For 91.87 / 1.80 | Carry clock across cut. Whisper at 92.77, clear phone and lips. | stopwatch click on freeze |
| M6 c03_o1_01 | G.M6(c,1750,860,t) | Again 103.97 / 1.65 | Keep grin left, bubble high. | ding |
| M7 c03_n3_01–03 | G.M7(c,1740,350,t,n=i) | fridge 119.86, piano 121.40, car 123.52 / 1.12 each | i=1,2,3. Keep off broom and lifted edges. Trim to cut. | combo pops |
| M8 c03_n8_03 | G.M8(c,60,650,t) | hundred 162.15 / 1.80 | Use +empty and phones only on left. Reserve x=40–1160 y=220–1080, all heads right. For stock crowd use G.M8(c,60,325,t,.74) above heads, reserve y=15–635. | quiet phone ticks |
| M9 c04_n5_02 | G.M9(c,bx,by,t) | calls 197.63 / 1.65 | Before Ben at chest, leave 650 above anchor, clear salute. | original level-up jingle |
| M10 c04_n6_02 | G.M10(c,1560,892,t,.91) | Then 209.49 / 1.48 | On sofa back below shoulders. Man turns over shoulder to empty dents with dreamy lids, pauses, points back. Keep dents clear. | soft spring |
| M11 c04_n7_02 | G.M11(c,640,420,t) | So 216.09 / 1.60 | Left of passenger, clear supporting hands and shoes. | app ding |
| M12 c08_n3_01, c08_n4_01–04 | G.M12(c,1200,175,t,hit=i) | turn 495.07 / 1.70, towel 506.85 / 1.16, hot 508.05 / 1.15, old 510.23 / 1.42, then 513.69 + .22 / 1.80 | i=0 through 4. Separate pulses, no bar during Mom's reply. Keep heads, lid and bubble below y=340. Burst at click 514.51. | boss hit, three dry taps, burst |

## Background props

All silent. Paint after the supporting object and before fingers, hair or foreground people. Scales for handheld props assume a close insert. Match to the actual hands. For objects already present at a cut hold t=.5 across that cut.

| ID and shot | Call | Word, seconds / length | Placement | Sound |
|---|---|---|---|---|
| E1 c01_n3_01 | G.E1(c,363,768-lift,t,.7) | You 11.52 / 1.40 | Lower fridge door, right of handle, below notes. | silent |
| E2 c02_n2_04 | G.E2(c,px,py,t) | So 54.42 / 1.32 | Front page centred between hands. Drop below tea and glasses before M3 settles. | silent |
| E3 c03_n5_02 | G.E3(c,bx,by,t,.78) | Thirty 136.06 / 1.35 | Bather's book, clear of pail and whale silhouette. | silent |
| E4 c04_n1_02 | G.E4(c,px,py,t,.87) | there's 165.47 / 1.35 | Both palms under scale at x±130s, y. Goose rides pan outside face line. | silent |
| E5 c04_n4_02 | G.E5(c,rail_x,rail_y,t,.53) | nine 185.81 / 1.55 | Track boat hook. Avoid number and Mom's grip. | silent |
| E6 c05_n1_01 | G.E6(c,538,847,t,.23) | Friday 237.84 / 1.65 | Red awning above market crowd. Keep clear of 412. | silent |
| E7 every sm_square shot starting c01_n5 | G.E7(c,1140-55*shift,1080,t,lean=k) | clock 32.22 / 1.80 initial reveal, then hold through last square cut | Only where roof is visible. Clear dial, see below. | silent |
| E8 c08_n9_01 | G.E8(c,px,py,t,.84) | So 547.34 / 1.70 | Bottom centre in Omar's hands. Leave gate latch and chin clear. | silent |

E7 uses P.clocktower coordinates. Use actual shift (default 0 before move, 1 afterwards), k=lean for open/cranes, 0 otherwise. Queue just after depth 800. For continuity use t=.5 from the first visible frame through the last, with k driving balance. No pigeon in midair on +under, +back or +face crops. At full lean the finial reaches world y≈0. Allow 45 world px of matching sky above the plate if framing the bird there. E7_hold proof uses a solid sky extension for inspection only.

M2 returns a multiplier only. The caller owns the camera pivot. For a screen anchor (hx,hy) adjust camera centre to keep that eye stationary during all three jumps. M1 freeze belongs to the face rig. M10 belongs on the moving sofa if it leaves the room mark.
