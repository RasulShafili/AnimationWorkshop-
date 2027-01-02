# enemyking: binding notes of the lead (2 Jan 03:15). They beat storyboard.md, BIBLE.md, CAST.md and KIT.md.
Script changed at 03:08 after the critic: 8 lines are new (c01_n8, c06_n1, c07_n1, n4, n8, n14, k2, c08_n1). lines.py, storyboard.md and BIBLE.md are up to date; out/words.json is rebuilt at about 03:12. Always take words from lines.py.
1. THE STRING IN THE RIVER. Rufus keeps ONE END TIED round his waist and throws the other. You tie a LOOP with the clover knot and HOLD it in your left fist. It is NOT tied to your wrist (n22: you could let go, and you don't). Do not use wrist=True in c07b. When Rufus "opens his hand" (n21), the string still runs to his waist: show that clearly.
2. GEOGRAPHY c07. White bank LEFT, red bank RIGHT, always. You stand exactly on the line in the MIDDLE, steamrollers behind you on the white half, Rufus at the far red end. Only the middle post stays when the others break. Nobody falls through the planks in n8: only a leg, two friends pull him back.
3. RUFUS has a full dark beard and moustache since 03:12 (hair 'ben+beard'), as on the thumbnail. His mouth is small under it: when he speaks, show his head big and keep the mouth open wide enough to see. RUFUS_YOUNG has no beard.
4. NO FOUR-POINTED STARS, crosses or plus signs on coats, flags, crowns or doors (the kit stand-ins had a star on the chest: do not copy it). Bed stars have five points.
5. RUBBER_ARM: ekct measured it in kit SHOE at tie=.5 (Rufus, Ben, Mum) and in the side CHAIN at crawl=0 (Rufus, Ruby, Baker, Teacher). Put the kneeling person .416 H behind the shoe and line the grip up with the last ankles. Run motion QA on every SHOE and CHAIN shot.
6. CHAIN with 30 people in one line is tiny (people 20 px high). Use it only for one second of pull-out. Otherwise show 3 to 6 people big, running out of the frame on both sides, and track along them.
7. Crowds: not all in helmets and not all looking the same way. In the towns and in c08 most people are bareheaded (helmet=False).
8. Hands are round balls everywhere. Hero = you: blue hoodie, never named in any picture or text.
9. No chess look anywhere: no squares, no checkered floors, flags or cloths, no horse heads, no towers as pieces.
10. (03:32) The storm river was brown and looked like sand: it is now dark blue-green (ek_placesA LIGHT['storm'], ek_things _river). Do not paint brown water anywhere; mud only on the bank (c07_n24).
11. Night shots: faces must not go grey. Give the face warm light (lantern, window, moon rim): skin stays clearly skin.
12. Bridge: SHOE uses ek_bridge_low. People on ek_bridge_last are small: crop close for every face. ek_things steamroller is for inserts, ek_placesA rollers for the bridge: never both in one cut pair with different looks (green boiler, red roof, gold bands).
## c01 (lead looked at it 04:12: very strong, keep)
- [ ] (2) c01_n6_02: the dark shape in front of three mouths reads like beards on women. If it is a helmet pressed to the mouth, show its rim and strap, or show open mouths with both hands on the cheeks.
- [ ] (2) c01_o1/b1: bubbles lose the start of the sentence ("take you?", "shoes?"). Keep the whole short sentence in one bubble.
### all chapters (04:38)
- [ ] (2) BUBBLES: a spoken sentence of up to eight words stays whole in ONE bubble (two lines). Now many end as a lonely rest: "now.", "right.", "for?", "he say?", "shoes?", "take you?". Use bubble_groups; for two sentences change the bubble only at the full stop.
### c04 / c05 (04:38: story reads very well, keep)
- [ ] (3) c04_n1 to c04_r4: about 14 shots in a row stand in front of the same bare planks seen from above. Vary the background: at least half of them from the low camera (ek_bridge_low / _whitelow / _redlow: rail, river, both towns, rain in the air), one over Ruby's shoulder, one over yours, the key shot with the empty white-painted row out of focus behind it.
- [ ] (2) c05_n7, n8: same planks again: low camera for the king's face and the half-raised hand.
### c06 (04:38: the night scene is beautiful, keep)
- [ ] (1) c06_n6 to k4: the string lies over the closed coat; he opens the coat for it (or holds it aside) and closes it after k3.
### c03 (04:45)
- [ ] (2) c03_n1 to n5: ten shots on the same planks from above. Half of them from the low cameras (sky, both towns, flags).
### c07 (04:45: clear, big, keep the order of the shots)
- [ ] (3) n8 to n22: behind the people there is mostly empty water of one colour. In at least every second shot put a bank with its town, the storm sky, the last bridge pieces, the mill or floating planks behind them (lower camera).
- [ ] (3) n19_03, n19_04, n20_01, n22_02 are the same picture of Mum and you four times. Make one of them your face alone (huge, eyes going left, then right), one over Rufus' shoulder along the string to you, one low at water height.
- [ ] (2) n12_04, n19_02: people from above become dots; stop the pull-out while ten people are still readable.
- [ ] (2) n25_04: brown patch over Rufus' mouth and beard: mud only on forehead and cheek, mouth clean and visible.
### c08 (04:45)
- [ ] (3) The garland on the new bridge (red and white flowers on green) looks like Christmas: make it yellow, orange and blue flowers and small cloth flags, no green branch.
- [ ] (2) c08_n7_01, n7_02, n9_01: big faces, and people walking past behind her.
### done by the lead at 04:55 (keep, do not undo)
- ek_kit.phrases: sentences up to eight words stay whole; BUBBLE_AT also takes one angle ('c04_r3_a1'). Garland is summer bunting now.
- Low camera versions: c04 (me_low, her_low, both_low), c03 (L: n1_02, n2_02, n4), c05 (low: n7_01, n7_03, n8_01, n8_03). The points above about planks in c03, c04, c05 and about bubbles are DONE.
- Still open: c01_n6_02, c06 string over the coat, all c07 and c08 points.
- 2 Jan 15:25 lead: ek_kit.lace_overlay draws the chapter transition in screen pixels now (exA point 1 DONE, looked at c04-c08 boundaries: full cover). After render2 run `render` again so the first and last shot of c04-c08 get it.
