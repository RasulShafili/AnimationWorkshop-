Drawn v4 • drcast handoff
Ready in longform25/drawn
dr_ink.py, dr_people.py, dr_things.py and CAST.md. Import dr_people before speaker lookup.
storyboard_v3.md is the original board, compared with cmp before rewriting storyboard.md.
NOTES.md edits by drcast limited to the hook table. Progress in research/durable/drcast.md.
assets/cast_{ink,people,pictures,seat,hook,actions,extras}.jpg reviewed individually.
Example with an existing Cairo context and a running animation clock
    import dr_people as P, dr_ink as I, dr_things as T
    P.draw(c, "BEN", 670, 940, 300, t, ch=7)
    I.cradle(c, 1230, 960, 193, t, P.rosie, lift=.55)
Checks run with FK_WORKERS=2, ulimit -v 1500000 and one Python at a time.
python3 research/backlog/storyboard_check.py longform25/drawn gave 0 FAIL.
210 shots, 109 ids, 14 sets, estimated median 2.7 s and longest 5.1 s.
Estimated 18 changes before 0:35. Inspected three PAGE crops at 320 px each.
Inline Python/Cairo checks rendered 48 pose samples, 15 subjects at four times,
peel, tear, descent, cradle, door contact with art_live, and the example above.
Compared pixel hashes for change, inspected JPGs, checked size limits and git diff --check.
Decisions
The mic is held by the cat by default. For an offscreen reporter pass mic=False.
HOST follows the female voice note. Omar uses a brown kit case. Rosie wears yellow outdoors.
The black mark is a transfer after the dragon eats the original. No birthday replay.
Limits
longform25/pipeline/fk longform25/drawn qa --pending --stride 1 returned 0 with no pending shots.
longform25/pipeline/fk longform25/drawn sheet exited 1 because out/global.json is absent.
There is no rendered chapter QA or final voice timing. No timeline, voice or shot files changed.
Shot builders still supply scene blocking, dialogue mouths, contact cues and camera moves.
Use the shared harbour and town layers once. No full-film continuity or sync verification yet.
