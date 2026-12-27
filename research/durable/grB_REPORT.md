# grB • Gull Rock c03 and c06
71 storyboard cuts in longform25/gullrock/shots_c03.py (39) and shots_c06.py (32).
Progress in research/durable/grB.md. No shared kit or other film edits.

From the workspace root
    ulimit -v 1500000; export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
    longform25/pipeline/fk longform25/gullrock qa --shots c03 c06 --stride 1 --workers 1
    free -m; longform25/pipeline/fk longform25/gullrock render --shots c03 c06 --workers 1

Checked the single-process draft, three frames per shot against spoken words, and adjacent motion strips.
Stride-one checks plus targeted reruns cleared all findings. Two floor waivers in c03
cover Rosie clipped inside the upstairs window and the officer seated in the raised police car.
c06_r1 uses the recorded mouth envelope without bubbles over three cuts.
The dialogue lock requires a whole line in each bubble shot.
The yellow corner follows gr_LEAD rather than the rental-stub storyboard idea.
The render shell returned 143 while fk continued. A short r3/r4 test overlapped it
before I confirmed the live shot lock. No second render worker launched.

Weak spots for lead review
- c03_n1 and n2 use a darkened swan reveal, simplified boarding and stylized cranks.
- c03_n3 shows Mom through the sill and Ben beside BANK, without a true reflection.
- c03_n5 and n8 show the cars already up. No snail or animated wheel.
- c03_n9 runners launch late. c03_n11 cuts from the offered print to Kevin then Tina.
  The queue is short. No last envelope. Both prints use the shared Kevin image.
- c06_n3/r1 pan gestures stay on Rosie. c06_n5 omits the childhood photograph.
- c06_n6 and n7 simplify the toast and towel transfers. Fingers do not follow every slide.
- c06_n8 uses the glowing shared jar instead of jam on a knife.
- No audio, assembly, packaging, publication or continuous playback review.

Delivery checks
- fk rendered 5,264 JPEGs. I lowered the horse to clear both speech tails,
  retested and rerendered c06_r3 and c06_r4 (263 frames).
- fk sheet --shots c03 c06 -n 3 produced 12 pages. I inspected all 71 rows.
- Registry fields matched all 71 stored entries. No missing frames. Largest frame 739,453 bytes.
- Final fk qa --shots c03 c06 --workers 1 --stride 1 --out /tmp/grBqa exited 0.
  5,268 frames including cut neighbors, zero hits with two documented floor exceptions.
- Used chapter filters because the shared pending list includes other builders' shots.
- Other builders may change adjacent cuts or shared drawings after these checks.
