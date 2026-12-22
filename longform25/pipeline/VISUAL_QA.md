# VISUAL_QA: what only eyes can check (motion QA must be clean first)

`fk <film> sheet` → out/sheets/*.jpg: 6 shots per page, 4 frames per shot, the words spoken in that shot under it.
Read every page once, then open full frames of the shots you doubt. Write: `shot | frames | what is wrong | fix`.
Frame numbers = rankzero, where the error was found before it was fixed (texts in research/rz_findings_*.txt).

## Story against picture (read the words, then look)
1. Does the picture show what the words say, at that moment? (3548 calendar said something else than the line; 7184 "everybody
   laughs" over blank faces)
2. Is a prop recognisable at first sight, and only once? (4019 a cape like a lunchbox; 5044 two ladders)
3. Is the joke or key action big and clear? (4470 a sneeze as tiny pills; 6970 a puff as a grey smudge)
4. Does the state of the world stay? Doors, notes, trays, maps, crowds, light. (8608 map without its pins; 11490 a note already
   written; 16156 the tray vanishes; 12488 full stands empty in one frame; 13876 the tornado is gone)
5. Does nobody do a thing twice? (5405 Ben leaves twice; 10810 Rosie comes in 3 frames after leaving)
6. Is the time believable? (14485 four metres above the grass for nine seconds)
7. Do the story's own rules hold? (4962 inside or outside the 3 m circle; 13455 power lost outside it)

## Body and contact
8. Do arms leave the shoulders, legs the hips? (389 legs out of the side of the torso; 4622 an arm like a sling)
9. Do hands hold the thing at its edge or handle, not lie on its front? (4019; 15956 the band hangs under the fist)
10. Does a gesture read? (2500 a finger on the lips looked like holding the nose)
11. Do hugs keep faces free? (16280 an arm over nose and mouth)
12. Do things start where they come from? (12840 wind beside the mouth; 5383 bars out of the panel; 7795 the ball's tail over him)

## Layers and picture
13. Is nobody painted over things nearer to us, and no crowd over a screen? (11656 crowd on the stage screen; 9380 lamp post)
14. Do things behind a head not look like horns, a crown or a hat? (2920 trophy)
15. Does nobody and nothing cross a name or sign while it must be read? (1000 flier over the academy's name; 9690 a letter hidden)
16. Do doors have thickness, a frame, and light behind them? (11239 mirrored name, door vanishes edge-on; 13008 a door over Ben)
17. Do lights look like light: even warm windows, soft pools? (8033 star flares; 7550 the pool stays when the ball leaves)
18. Do smoke, clouds and fire have a clear shape, not see-through circles or a hard disc? (1215, 7795, 12441, 14380)
19. Are groups loose, with different poses? No straight rows, no repeated people. (6445, 11656)
20. Does a sleeve or arm go on past the edge of the frame? (8675 a sleeve ends in mid-air)
21. Is there something on every floor and field that should be busy? (437 an empty stadium under the hero)
22. Do people at tables sit ON their seat, legs under the table? Is text painted into a set (boards, signs) whole and correctly
    spelled? (no check sees either; no example frame)

## Found by the machine (do not search for these, only judge the hits)
feet sliding, walking on the spot, seats, elbows, arm over face, held props, jumps in height or place at a cut, somebody missing after a cut,
the same extra twice, bubble or tail on a face, tail at the back of a head, shoes on a sofa front, text wider than its sign, effect outside
its circle or cut flat, frozen painted crowd, empty start or end, frozen/black/silent video.
Codes: pipeline/filmkit/checks.py and "Motion QA (auto)" in the cartoon-longform skill.
