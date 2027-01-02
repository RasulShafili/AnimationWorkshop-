# dx6b · Daisy chapter 6
Changed longform25/daisy/shots_c06.py only in the film. No kit or c07a changes.
Progress and decisions in research/durable/dx6b.md.
- p4 ties Plum’s half to the menu. n2 and n3 use her palm under the shaft through the turn.
- n10 tips a loaded scoop from the hand. The pieces slide to its lip before falling.
- Counter dialogue and saved seat include the menu and pencil. Tight shots use a foreground board corner.
- n9 keeps a gap between the hands and angles Crow’s gaze down. n6 carries the raised arm into the pullback.
- n8 adds a clock-tower school, river, roads, parks and bridges to the land purchase map.
- p2 and b1 already built to the full line in one bubble. Preserved both.
## Example from workspace root
    export FK_WORKERS=2
    ulimit -v 1500000
    python3 longform25/pipeline/dupshots.py longform25/daisy
## Checks and limits
Ran fk longform25/daisy qa --shots <c06 prefixes> --stride 1 --workers 1 in four batches with a temporary serial dispatcher.
First pass EDGE_CUT at n2_01 corrected by reducing the pan. Final batches 12 + 8 + 12 + 9 shots, zero hits and zero errors.
Kept existing GROW and angled-letter waivers. Added none. dupshots found 0 repeats across 374 shots.
Used python3 /tmp/dx6b.py with filmkit core.render_frame for serial draft JPGs. Used ffmpeg for still-sheet layout.
Inspected all 41 shots at three fractions before and after repair, plus 22 eight-frame strips.
Used fresh drafts because fk sheet reads existing film frames. No film render, playback, audio or assembly.
Weakest views are n9_02 where the case is small in the wide hold and n10_03 where the pin reaches the top edge.
n8 age swaps remain visible cuts behind narrow posts. Final playback and audio sync remain for the lead.
