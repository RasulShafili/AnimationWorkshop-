# enemyking • c07a, c07b and c08 • visual review for Claude
Reviewed 134 shots (50 + 51 + 33), four samples with timed words and eight consecutive centre frames per shot, plus selected enlargements. Global frames at 30 fps. Weight 3 must fix, 2 conspicuous, 1 polish.
## Three-line example for checking a repair from the workspace root
    export FK_WORKERS=2
    ulimit -v 1500000
    ffmpeg -v error -i longform25/enemyking/out/frames/24090.jpg -vf scale=1280:-2 -frames:v 1 /tmp/evC-release.jpg
## Findings by weight
- 3 | c07_n4_03 f18495 → c07_n5_01 f18552 | Empty spans disintegrate on both sides of Ben before eight runners appear on a continuous deck. Start the runners in the wide shot and keep their escape lanes intact until they clear each falling section.
- 3 | c07_n19_01 f23320 → c07_n19_02 f23472 | Both chains float on open water before the planks return at f23473, and the loop at Ben’s fist is gone. Draw both broken plank ends under the prone bodies and carry the clover loop through the overhead move.
- 3 | c07_n21_03 f24090 and c07_n22_04 f24446 | Rufus lifts one fist but the released cord still crosses the other fist and kinks below the first. Drop it clear of both hands and straighten the loaded line from Ben to the waist knot.
- 3 | c07_n22_03 f24223–24352 | The decisive refusal repeats the same loop around a round hand for 4.3 seconds with a zoom and no visible tightening. Animate the thumb closing over the return strand, pinch the loop and snap the slack out towards Rufus.
- 3 | c07_n19_04 f23645 | “They both pull” barely changes the elbows or Mum’s position in the same two-shot as f23570. Show both teams recoil in opposite directions in one low wide shot and pull Ben’s elbows straight before his shocked close-up.
- 2 | c07_n1_06 f17742 | There is still deck behind Rufus on “nowhere left to step back.” Put the rear boot heel on the lip with open water immediately behind it.
- 2 | c07_n4_03 f18495 | The red foreground railing hides nearly all of Ben at the surviving post. Break the nearest rail section away before the camera reaches the centre line.
- 2 | c07_n8_04 f19735 | Only the near rescuer visibly grips the trapped man while the helmeted helper’s arms disappear behind him. Offset the helper and draw his hand over the far shoulder throughout the lift.
- 2 | c07_n9_01 f19852 → c07_n10_02 f20187 | The coat becomes a neat parcel at the adviser’s feet and disappears while his scroll changes hands. Show the coat slumping onto the boards, retain it behind him and lock the scroll to one hand.
- 2 | c07_n12_04 f21169 | The final pull-out reduces the red chain to a thin stripe. Cap the zoom at ten readable people and pan along the remaining line.
- 2 | c07_n13_01 f21273 | Rufus reaches only over solid boards with his elbow still bent. Slide his shoulder to the edge and straighten the reaching arm beyond the last plank towards Ben.
- 2 | c07_n14_01 f21426 | The string unwinds itself across a cropped shirt with no visible hand. Follow Rufus’s fingers peeling off turns while keeping the anchored knot in view.
- 2 | c07_k2_01 f21747 | “And hold on!” jumps from above Rufus to the bottom edge across the rope. Reserve one upper-left bubble position for both phrases and ease the camera back enough to hold it.
- 2 | c07_n15_01 f21910 | Two loose tails cross the hands in addition to the line to Rufus. Draw one continuous standing part and pass just one free end through the bight.
- 2 | c07_n23_01 f24574 → c07_n24_02 f24990 | The waist string vanishes on landing and Rufus suddenly has Ben’s shoes in his hands. Leave the loosened cord coiled between them with its end still at Rufus’s waist until he removes it.
- 2 | c07_n26_02 f25634 | Mum jumps from standing well away to kneeling with both hands already at the boot, and the knot stays tiny. Start her step and descent in the preceding shot and cut close on the boot for the third loop.
- 2 | c08_b1_01 f28051 | The shoe insert switches from pale longitudinal bridge decking to dark horizontal floorboards. Match the new bridge wood, seams and light under the shoe.
- 2 | c08_n4_01 f26700 | Identical houses fill the frame like wallpaper during the homecoming. Move past a foreground family unlocking its red door with the restored rows on the hill behind.
- 1 | c07_m3_01 f25801 | “You’ll trip.” stays bright over the chapter wipe after Mum disappears. Fade the bubble with her before the clover covers the scene.
- 1 | c08_n9_02 f28283 | The girl’s second open lace has become a clover off camera. Add a quick second-shoe finish before she lifts her hat.
## Three cheapest shots against refs_watch/ifnation/hd_eLr.mp4 at 00:30
The reference uses a tight silhouette, directional shading and a readable contact shadow even from above.
1. c07_n19_02 f23472 reduces the entire rescue to one striped cord on a flat field.
2. c07_n12_04 f21169 gives the plank rectangle more visual weight than the people.
3. c08_n4_01 f26700 repeats one house silhouette without a foreground subject.
## Scope and handoff
Ready for repair triage. White left and red right in the rescue, both crown falls, Ben’s helmet removal, the three plates and the final three-loop shoe insert read clearly. No overt chess, prayer hands, religious cross or four-point star spotted in samples.
Used saved JPEGs and draft.py’s single-frame render path for gaps, including quarter-size previews. Rechecked c08_n6_01 through n9_01 from source because frames predated edits. Walkers are present in the newer n7 and n9 drafts. Keep those changes and refresh the renders.
No film edits. No continuous playback, audio check, full stride-1 motion QA or final rerender verification. Centre bursts can miss short faults elsewhere. The saved motion QA log covered only 24 shots at stride 2.
