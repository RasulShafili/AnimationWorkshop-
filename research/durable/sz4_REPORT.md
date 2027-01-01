# sz4 · scared chapter 6
Ready for lead review. All nine c06 findings in svB_REPORT addressed in longform25/scared/shots_c06.py.
No shared files changed. Progress in research/durable/sz4.md. Registry IDs in research/durable/sz4_changed.txt.

- n1_02–04 clips both stones and shoe behind boards and rebounds outside.
- j1_01, j2_01 and n3_01 keep headphones at the neck. Milo lights the path ahead.
- n2_01 opens on the cleared sash mid-climb. Hero tugs hoodie down over pyjamas.
- n2_01–02 show door trim before the wardrobe slides and torchlight appears.
- n4_03–04 use the pump switch throughout. New cut on “Signed” starts at frame 15146.
- n6_03 uses different residents, bed orientations, quilts, colours and wall furnishings.
- j3_01 separates hands across shoulder and upper arm. Both remain visible.
- n10_01 gathers survivors on intact Orchard Street. Only 12 and distant 7 are missing there.
- m2_03 cuts from wall to upward knocks on the bed. Flashbacks retain earlier nightwear.

Run from repo root
    export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    ulimit -v 1500000
    longform25/pipeline/fk longform25/scared qa --workers 1 --stride 1 --out /tmp/sz4check --shots $(cat research/durable/sz4_changed.txt)

Checks performed
- Used Python draft.core.render_frame in one process for large stills, 3 samples and 6 adjacent frames per changed shot.
- Used fk qa as above in two batches. Exit 0 both, 643 + 817 frames, 14 shots, zero hits. Existing waivers unchanged.
- Inspected Filmkit sheet.main pages from fresh temporary draft stills in /tmp/sz4sheets against the visual checks.
- Used shell inspection, Python edits and ffmpeg for JPG previews. No film render or playback.

Limits
- Sash clearing happens across the cut. The climb starts with Juno already straddling the sill.
- No continuous playback, audio sync check, full-film QA or review of other chapters. Lead needs fresh frames for both n4 shots.
