# mnfix2 handoff
Shared files in longform25/midnight: mn_kit.py, mn_places.py, KIT.md, PLACES.md.
Review JPGs in assets: kit_offers, kit_inserts, kit_reverse, kit_bed, kit_whisper, kit_mirrored, kit_insert_shots.
Progress and decisions in research/durable/mnfix2.md. No chapter or engine edits.

## Example (three separate shots)
    q.point(c,1200,850,4.1,angle=-.18)
    q.bed_arm(c,x,790,back=False,screen=screen)
    q.P.hall_reverse_bg(c,"night")

## Use and scope
Kit translates legacy Ben r offers to anatomical right (l). Keep the existing r targets.
c01_n4_01/02, c06_n4_02, c07_n9_01/02, c07_b3_01, c08_n2_02.
c01_n4_02's local clasp already draws the left watch. It must stay on the resting wrist.
P.show selects cached audience plates at depth 810 behind Ben automatically.
c05_n3_02, c05_n5_01, c05_n6_01, c07_b1_02, c07_b2_01, c07_n6_01,
c07_n8_01, c07_n10_03, c07_n11_01, c07_n13_01.
Omar whisper overlay in c07_n13_02 and c07_o4_01. mnqD controls ear reach and removes the box.
Checked release into laughter and c07_n14_01. Lid now folds back in c02_n8_01/02, c02_o1_02.

## Chapter-local insert audit
No kit finger function existed. Prop-only pen and watch remain usable on rigs.
Reviewers now call kit inserts in c02_o1_02, c02_n10_02, c04_n1_03, c04_b1_01,
c04_n2_01, c04_n4_01/02, c05_n2_03, c05_n4_01, c05_o2_01, c05_n7_02,
c06_n1_02, c06_n3_02, c06_n6_03, c06_n8_01/02/03, c08_n8_03.
Local hand art includes c01_n4_04 tally, c02_r1_02 Rosie, c02_n10_03 hover, c05_n1_03 thumbs.
Through-frame wrists in c03_n4_01, c03_n8_01, c04_n5_01, c05_n1_01 can keep the dial-only call.
Live bed calls checked in c08_o1_01, c08_n9_01, c08_b2_01, c08_n10_02/03.

## Checks and limitations
Ran ulimit -v 1500000, FK_WORKERS=2, Python core.render_frame and inspected the JPGs one by one.
Compared midnight_a.png, checked both facings in memory, and ran fk . sheet --shots on six cuts.
Saved c01_n4_01/02 frames were stale at review. See kit_offers.jpg for current art.
Refresh changed shots before assembly. No full film render, playback, voice or upload by this helper.
Ran fk longform25/midnight qa --pending --stride 1 with an in-process serial jobs.run adapter in /tmp.
109 shots, 9207 frames. Three HANDS_LOW findings in c06_n4_02 and c08_n2_02.
mnqC raised day two. I raised the hand approaching the handshake and kept left wrist clear.
Retested c01_n4_02, c06_n4_02, c08_n2_02 at stride 1, 231 frames clean.
Retested all five offer cuts at stride 1, 392 frames clean. Latest pending 2 shots, 121 frames clean.
No new waivers. Reviewers were still editing. No final all-chapter QA claim.
watch_hand is tested on the standalone sheet only. c02_n10_03 still used local art at last read.
