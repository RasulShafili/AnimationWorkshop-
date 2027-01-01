# sq1 • scared c07_n17_a4 and a5
Ready in longform25/scared/shots_c07.py. Only the shared hillside callback and its local helpers changed.
Four staggered rows of 31, 25, 20 and 16 people use 24 reusable TOWN/KIDS back views at two resolutions.
Depth tint, shoulders, hair, hats, moving sleeves, spoons and stones replace the ovals.
Foreground stones meet the rail. Both clocks, camera, cuts and echo rings are unchanged.

Use the existing shots as registered. To check them from the project root
    export FK_WORKERS=2
    ulimit -v 1500000
    longform25/pipeline/fk longform25/scared qa --workers 1 --stride 1 --shots c07_n17_04 c07_n17_05 --out /tmp/sq1qa

Ran that command. Exit 0, 205 frames including boundary checks, 0 hits, no new waivers.
Ran single-process Python with draft.core.render_frame and PIL for review JPGs under /tmp.
Compared original 24168 with the new crowd. Inspected /tmp/sq1{4,5}{sheet,strip}.jpg individually.
Checked layering, raised arms, rail contact and timing in three stills and six adjacent frames per shot.
Final full-size samples took 0.283–0.831 s for a4 and 0.405–0.536 s for a5 in one process.
The earlier draft exceeded 1 s on cold start. Load varies. No guarantee for unsampled frames.
Cached extras and their hand-drawn arms are checked visually, not tracked individually as live QA rigs.
Some tools are occluded in the wide crowd. No film render, playback or audio check.
Progress in research/durable/sq1.md. No other film files edited.
