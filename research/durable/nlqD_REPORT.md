# nlqD report: visual QA and fixes, c07 + c08 of longform25/nolook

Looked at: 4 frames of all 66 shots beside the line, last + first frame at every cut,
neighbouring frames of the fast moves. 32 shots changed and rendered again in out/frames; the other 34 are as nlD left them.

## Findings (numbers = nlqD_findings.md)
| # | shot | what was wrong | now | frames looked at after |
|---|---|---|---|---|
| 1 | c07 n10_02 n11_01-03 n12_01 n16_04, c08 n2_01-02 | Dad's face looked like the baby's bare belly | fixed: baby sits in his neck, legs over his shoulders | 14052-14148, 14232-14516, 15430, 15660-15788 |
| 2 | c07_n2_01 | "ladder too short", no ladder visible | fixed: camera climbs the ladder, it ends, gap, Rosie | 12067-12127 |
| 3 | c07_n4_01 | flap looked like hands on hips | fixed: big wing beats | 12556-12617 |
| 4 | c07_n15_01 | rope arm jumped over her face | fixed | 15108-15159 |
| 5 | c08_n4_01 | plate upright in the air, never put down | fixed: garden table, he puts it down | 16138-16221 |
| 6 | c07_n1_02 | burner on Rosie's head like a hat | fixed, she is smaller | 11974, 11995 |
| 7 | c07_n2_02 | Ben ran into the officer, tail at the hat | fixed: tail at the radio | 12128-12188 |
| 8 | c07_n12_02 | rocket slow and small | fixed: closer, faster, air streaks | 14552-14610 |
| 9 | c07_n13_01 | dull repeat of n1_03 | fixed: Ben comes up unseen, push in to her eyes, runs on into n13_02 | 14611-14754 |
| 10 | c07_b2 | tail through his hand | fixed: bubble over his hair | 14858-14921 |
| 11 | c07_n14_01 | Rosie small at the edge | fixed: thread breaks, camera goes down to her | 14922-14992 |
| 12 | c07_n15_02 | tiny, left the picture | fixed: closer, falls towards the moon side | 15160-15220 |
| 13 | c08_n2_03 | flap of the crowd hardly visible | fixed: starts close, opens to the hill | 15789-15840 |
| 14 | c08_n5_02 | blank masks, four equal cats | fixed: drawn eyes, 4 furs | 16438-16513 |
| 15 | c08_n6_02 | grass like sticks, cut heads | fixed | 16673-16720 |
| 16 | c08_r1 | tail over Ben, bubble on the moon | fixed; the pine is still only a tip | 16721-16816 |
| 17 | c07_n11_01 | dull baby close-up | fixed: a moth, the eyes follow it | 14148-14231 |
| 18 | c07_n16_02 | 8 frames with nobody | shorter: about 2 frames | 15296-15332 |
| 19-22 | c08 n3, c07 n2_03 n9_02, c08_n4_02 | timer 3x too fast, joke small; star for a thread; head at the edge; plate cut | fixed | 16137, 14940, 13979, 16222 |

## For the lead (3 lines)
    f.on("DAD", ..., child="back", look=.6)              # child=True is still the old drawing
    q.cat(c, x, y, m, True, col="8d8a98", eyes=True)     # fur colour, Rosie's drawn eyes on the mask
    bubble_at(s, -70, -225)                              # in a dialogue action: pins the bubble over the head, off arms and faces
SOUND: c07_n2_03 and c07_n14_01 no longer show the "tink" star: use a rope tick there, keep the tink for eyes that open.

## Motion QA (stride 1)
0 hits on all 32 changed shots (and c07_n13_02-03, c08_n3_02, n6_01, b1 beside them). The other shots were not run again: their code did not change.
Waived with a reason in shots_c07.py: HEAD_EDGE n2_01, n13_01, n14_01 and EMPTY_EDGE n14_01 (the camera travels on purpose).

## Still weak
- c07_n9_01: closed eyes cannot be seen from that height; it only reads as a dark, quiet hill.
- c07_n6_01: Max's sleeve is a plain thick tube; the handover itself reads.
- c08_n2_01: Mister Alder lifts one arm only, partly outside the picture.
- c08_n3_01/03: a black video stays a plain picture.

- Microphone: in his hand in c07_n3_02 (cold-open repeat), on the stand in b1, in his hand again in n5_03. Not changed.

## Not verified
- No sound, no playback at real speed. Not every single frame was looked at, only the ones listed.
- nl_kit.py changed (additive): the render keys of other chapters may show as stale; their pictures do not use the new code.
- No audio, assemble, package or commit (as ordered).
