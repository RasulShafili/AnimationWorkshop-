# Heavier storyboard handoff

Ready for chapter authors in longform25/heavier
- storyboard.md has 225 ordered shots for all 106 lines, continuity, one needle sweep, the tell and its reversal, and exact row numbers by set.
- library_map.md gives individual stage variants, row numbers and voice IDs, live names and remaining KIT work.
- research/durable/hvboard.md records progress. No film code, sound, timeline or render changed.

Use the line ID to find the recorded words. Within c07_n13, cut to the shoes on “shoes”.
Three-line example for that shot with s already on the resolved stage

    import hv_gorge as G
    stage = G.resolve("gorge:snow+shoes")
    def action(s): G.live(s, slide=min(1, s.u/.8))

Checks run with FK_WORKERS=2 and ulimit -v 1500000
- Read with cat, grep, head, tail and sed. Used Python wave and JSON to compare vo16, out/global.json and out/words.json.
- Inspected both thumbnail compositions together in a reduced JPG. Compared board against the script and current stage guides.
- python3 research/backlog/storyboard_check.py longform25/heavier passed. 0 failures, 2.4 s median, 5.8 s longest estimate.
- Python checked both indexes, resolved 31 variants via SL.marks and checked 57 moves, 4 pairs, 16 object names, 6 effects, 6 cast names and P/G symbols.
- Real timeline was 595.02 s. About 36 shot starts plus within-shot reveals in first 75 s. Gate durations are estimates.
- Teen pass found a static lecture and a dead pause. Omar now closes the notebook against his chest, flags stop on the echo. Split the long hug at the wobble.

Decisions and gaps
- Ben flattens his own strapped doors before Omar reaches him despite the earlier guide. Omar’s left arm is cast from c04_n7. His right hand joins last.
- Saturday note needs outward handwriting on window. P.meal note=True placed it on table when inspected.
- KIT still needs graphite tracking, portable doors, handwriting, cast decoration, cello, goose snapshot, close contact animation, sound and other flagged details.
- No chapter code or frames supplied for this writing task. No fk motion QA, sheet or playback. Verify grip continuity, masking, day snow exclusion, actual word cuts and thumbnail match on rendered shots.
