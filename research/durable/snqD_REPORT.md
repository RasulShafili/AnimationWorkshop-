# snqD: visual QA + fix round, sayno c07 and c08 (2026-12-23)
Ready: all 71 shots looked at (4 frames beside the words), 27 findings (snqD_findings.md), 46 shots redrawn and rendered.
Motion QA stride 1: 0 hits at the end for every shot of c07 and c08 (run in groups; shots changed later were run again).
Stale check (2 frames a shot): 0 stale. No c07/c08 entry in out/qa_pending.txt. No audio, assemble or package.

| # | Shot | Result |
|---|---|---|
| 1 | c07_n3_03 lamp fog over Ben | fixed |
| 2 | c07_n6_02 armband cut flat | fixed, calmer water |
| 3 | c07_n7_01/02 book from the wrong side | fixed: from the right, over Omar, on top of his head, into the boat |
| 4, 22 | c07_n8_02, c08_n6_01 finger | fixed: points at the empty field |
| 5 | c07_n12_02 scream | fixed: wide mouth (hands at the cheeks crossed her mouth, left out) |
| 6 | c07_n13_02 to o4 second "NO. 7", man behind heads | fixed: boats 3, 5, 12 near the wall; Ben's bow in the wave shot |
| 7 | c07_n14 to n16_01 no reaching hand | fixed: arm out, open hand with fingers |
| 8 | c08_n9_01 milk | fixed: new insert, two real hands |
| 9 | c08_n2_03 bag | fixed: blind up a little, her hand, whole bag |
| 10 | c07_r2, r1 | fixed: closer, mouth held 1.4 s, rain off the hood, tail ends at the hood |
| 11 | c07_n10_01 (dull) | fixed: her face fills the picture, one corner of the smile falls |
| 12 | c07_n12_01 | fixed: closer, faces of the front rows readable |
| 13 | c07_n9_02, n11 book missing | fixed |
| 14 | c07 tyre on Ben's head | fixed: boat .6 m to the right (BX, DX) |
| 15 | c07_o2 | fixed: shouted "No!", then normal mouth |
| 16 | c07 last armband while floating | fixed, drawn at his shoulder |
| 17 | c07_n2_02 waving hand | improved: off the glasses, still over the neighbour's hair |
| 18 | c08_n1_02 | fixed: hug pair; mum kneels, the boy's face is half hidden |
| 19 | c08_n3_01/02 (dull) | fixed: class arms up, his shake and drop; big tin |
| 20 | c08_n4_01 | fixed: calendar on the wall, tower 11 to 1 |
| 21 | c08_b1 (dull) | fixed: SUMMER DANCE banner on cords, closer |
| 23 | c08_n5 to r1 frame | fixed: whole on the fridge door |
| 24 | c08_n2_02 blind | improved: Ben faces Mrs. Bell; the blind is still beside him, not before his nose |
| 25 | c07_o1 | closer; n1_02, n4_02, n5_02 keep the same framing |
| 26 | c07_b1 page over the eye | fixed |
| 27 | c07_n6_01 cut splash at the left edge | NOT fixed: first_picture is shared with c01 |

## Shared files (additive, old defaults)
- sn_harbour.py: boat(name="NO. 7"); helpers=(seconds, far, shift) or a number as before. Helper boats now carry their own numbers (only c07 uses them).
- sn_kit.py: page(finger=(row, "answer")) points at the answer field.
- Other chapters use these files too. I did not run stale for c01 to c06.
- New WAIVE: c08_gift CUT_GONE (Mrs. Bell is behind the closed blind). c07_lips keeps the HEAD_EDGE waiver of the old fist insert.
- Renamed action c07_fists to c07_lips: sound cues come from action names, so check that shot in the mix.

## Still weak
- c07_n9_01: her hand disappears behind the hood when she points at her mouth.
- c07_n12_03: running reads mostly by belts, ropes and lamps; the faces are small.
- c07_n15_01/b4: at the end of the wave the open hand leaves the bottom of the picture for some frames.
- c08_n4_02: the zoo has only Omar and Kevin, no visitors.
- Not checked: playback in real time and with sound; I judged stills and strips of 8 frames. Not every fast move got neighbouring frames.

## Use: sheets of any shots (run inside the film folder)
    python3 ../../research/durable/snqD_sheet.py /tmp/a.jpg four c07_n7 c08_n9     # 4 frames + words
    python3 ../../research/durable/snqD_sheet.py /tmp/b.jpg cuts c07_n13           # last frame before, first frames after a cut
    python3 ../../research/durable/snqD_sheet.py /tmp/c.jpg near c08_n1_02@0.9     # 8 frames around a second (also: seq, full)
