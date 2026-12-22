# nlqC report: independent QA and fix round, c05 + c06 of longform25/nolook
34 shots changed and re-rendered in out/frames (19 in c05, 15 in c06). Full texts of the findings: nlqC_findings.md.
| # | shot | finding | state | frames looked at after the fix |
|---|---|---|---|---|
| 1 | c05 n1_02 r1 n3_03 n3_04 r2 n4_03 n7 n8_02 | mask sat like a belt buckle on Rosie's hips | fixed: both hands at her chest (one hand when the other is busy) | 8130-8349, 8449, 8968-9169; n1_02, r1 preview only |
| 2 | c05_n8_03 | boy in the green jacket became a girl | fixed: he laughs first | 9228, 9288 |
| 3 | c05_r2 | third equal two-shot, bubble over microphone | fixed: camera goes in to Rosie on "Close your eyes" | 8186, 8240, 8349 |
| 4 | c05 stage | microphone above her head | fixed, lower stand (`mic_h`) | 8130-8449 |
| 5 | c05_n1_01 | band was a short strip | fixed: edge to edge | preview only |
| 6 | c05_n6_03 | jump from Max to a wide open eye | fixed: shut lid fills the picture, opens on "one" | 8920, 8932, 8936, 8967 |
| 7 | c05_n5_03 | empty curtain at the emotional peak | fixed: over the rows | 8710, 8784 |
| 8 | c05_n7_01 | hair at the picture edge, dust like popcorn | fixed. NOT fixed: he lies stiff, head over the edge of the lid | 8968, 9025 |
| 9 | c05_n10_02 | Rosie came out of the lockers | fixed: she is already walking on the floor | 9583, 9600, 9644 |
| 10 | c05_n8_01 | cloth on the portrait rolled up by itself | fixed: stays | 9139 |
| 11, 13 | c05 n6_02 n9_01 | Max's fright ticks on other people's faces | fixed; his face now turns pale in steps on "very pale" | 8919, 9289, 9438 |
| 12 | c05_n7_02 | he rose in the air before 400 open eyes | fixed: head never goes up | strip of 9 (preview), 9026, 9081 |
| - | c05_n9_01 | new: Max jumped 40 px when he got up | fixed: he turns first | strip of 9 (preview) |
| 14 | c06 o1 b2 o2 | folded umbrella had other colours than the open one | fixed | 10356, 10477, 10540 |
| 15 | c06 r1 n6 | mask on Ben's lap without hands; nod too small | fixed | 10896-11047 |
| 16 | c06_b1 | tail over the microphone | fixed by the lower stand; the tip still ends close to it | 9982, 10085 |
| 17 | c06_n3_01 | same picture as b1 | fixed: close-up | 10086, 10171 |
| 18 | c06_n4_01 | nobody in the hall clapped | fixed: clapping hands in front | 10231, 10264, 10281 |
| 19 | c06_n4_02 | puddings fell out of the air | fixed: her hand puts them down | strip of 9 (preview), 10282, 10355 |
| 20 | c06 n5_01 n5_02 | rain under the umbrella | fixed; rain falls behind them now | 10598-10783 |
| 21 | c06_n8_03 | Rosie floated through the burner; "won a ride" not shown | fixed: WINNER ticket, camera opens to Mom | 11463, 11510, 11560 |
| 22 | c06_n9_02 | dent not readable | fixed: print of the mask, three needles | 11675, 11722 |
| 23 | c06 n7_01 n7_02 | two dull, equal nights | fixed: hand on the glass; second night dark, hood up | 11048-11158 |
| 24 | c06 o1 b2 | child at the lockers stands grinning | NOT fixed (minor) | 10356, 10477 |

## Checks
- Official `fk . qa --shots`, stride 2, final code: Q91LINE
- Stride 1 only with the fast tool nlC_run.sh (painted pupils not drawn): 0 hits on the c05 shots n4_03-n9_02 and r2 and on all changed c06 shots except n8_03, n9_02 (stride 2). So my shots still stand in out/qa_pending.txt.
- New waivers with reason: c05 POP (Max pale copies), LOOKALIKE (green jacket), HEAD_EDGE c05_r2; c06 HEAD_EDGE c06_n8_03.
## How to use what is new (old defaults kept)
    Frame(s, live=dict(extra=dict(mic_h=.86)))          # hall:+mic, height of the microphone stand
    Frame(s, live=dict(extra=dict(dry=[(x, y), ...])))  # street:rain, polygon without rain
    f.on("ROSIE", after=two_hands(), over=lambda p: chest())   # shots_c05: mask in both hands; also fingers(), soft_dust()
    python3 ../../research/durable/nlqC_tools/fsheet.py /tmp/a c05     # sheets of 9 from out/frames; --at OUT.jpg f1 f2 ...
## Lead, please note
- I edited nl_places_hall.py (`mic_h`) and nl_places_street.py (`dry`). Without the parameter they draw as before (by reading the code; other chapters not re-rendered). `render` may still call other hall / street shots stale. My dry run to see that did not finish in 60 s.
- The microphone in the far view of the hall (c05_n3_01, n9_02, c06_n2_02) is still the high one: c03 uses that set, so I left it. Visible if you look for it at the cut 9981/9982.
## Not verified
- No playback at real speed, no sound. Sound cues for c05_n6_03 (tink .25 s after "one"), c06_n4_02 (plates) and c06_n8_03 (no jump any more) may need a check.
- Shots I did not change were looked at in 4 frames each only.
## Still weak
- c05_n7: see 8. c05_n4_03 is still a plain two-shot. Front row of the hall: all sit in the same pose.
- c06_n8_03: burner close above Rosie's head. c06_n5_02: Omar's breath is small.
