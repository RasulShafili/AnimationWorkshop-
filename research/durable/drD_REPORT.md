WhatIfVille • drawn • drD
Built longform25/drawn/shots_c07.py and shots_c08.py. Progress in research/durable/drD.md.
No shared code, script, audio, config or other film edits.
38 storm shots and 17 epilogue shots. All 54 rows covered. The last row has two word-cued views and one cap roll.
Filmkit discovers the two CUTS lists. Cues use line words and shot fractions.
From the workspace root, use these three lines.
    ulimit -v 1500000; export FK_WORKERS=2
    longform25/pipeline/fk longform25/drawn qa --shots c07 c08 --stride 1 --workers 1
    longform25/pipeline/fk longform25/drawn sheet --shots c07 c08 -n 3
Checked real voice timing via per-line fk qa at stride 1. No WAIVE entries.
AIR marks Ben on ladder rungs, Rosie in palms and her pupil reflection.
Ran fk render --shots c07 c08 --workers 1 --no-overview after free -m.
Filmkit logged 4784/4784 frames and render done. No other chapters rendered by drD.
Inspected all draft sheets, seven adjacent frames for 30 moving actions and all ten rendered sheets.
Caveats for the lead
c07_n3/n4 reuse the book instead of separate festival posters. The second dragon is comic and smaller.
c07_n8–n9 use a low-water shoe insert and change the ladder angle on the cut to the climb.
c07_n13 shows the cradle. I did not animate a separate palm-to-nose touch.
c08_n2 uses bright light. The faint ring and lamp grip are small in the wide.
c08_n4 cuts from the step to a seated pose. Ben keeps both tickets in hand.
c08_n6 shows the taped result on the table. The tape is small and the transfer is covered.
No SOUND.md or SOUND_PLAN.md available. Followed the board. No audio or assembled playback checked.
Post-render fk qa --shots c07 c08 --stride 1 --workers 1 returned 0 hits. No assigned shots pending.
PIL opened and verified all 4784 JPEG headers. Largest frame 540783 bytes. No full-film pass.
