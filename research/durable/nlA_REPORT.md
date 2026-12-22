# nlA • No Look chapters 1 and 2
Ready for lead review in longform25/nolook/shots_c01.py and shots_c02.py.
12 opening shots and 26 setup shots cover the 34 storyboard rows.
Added inserts for the tear, Omar's reaction, the dog and Rosie putting on her mask.
Progress and decisions are in research/durable/nlA.md. No shared kit or set edits.

## Use from the workspace root
    cd longform25/nolook
    ulimit -v 1500000; export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
    ../pipeline/fk . qa --shots c01 c02 --stride 1 --workers 1

## How I checked
Ran filmkit QA in shot groups at stride 1, serializing jobs in /tmp for the one-Python limit.
All 38 shots passed their stride-1 batches with the waivers below. fk . qa --pending --stride 1 was empty.
The loaded chapters have 3250 frames. All 38 shot IDs are checked in the progress file.
python3 /tmp/nlawatch.py replayed 549 frames in seven flight beats with q.no_watchers. Zero warnings.
Early previews isolated c01/c02 while another chapter had incomplete syntax.
Used python3 /tmp/nla.py with shot prefixes and strip mode for four-frame JPG sheets with spoken words
and eight neighbouring frames of fast beats. Reviewed all shots and revised problem frames.
No rendered frame directory was needed. The review scripts and scratch images are temporary.
Used /tmp/nladlg.py and /tmp/nlar.py for in-memory .6x and 1.4x dialogue tests.
Omar, Rosie and Ben passed both lengths at stride 1 after limiting camera drift on Rosie.
Tests stretch word timings and shot duration. They don't generate a new speech envelope.
Flight checks use Frame plus visual review. The masked overhead carry uses the kit grip solver directly.
Waivers in the chapters cover Rosie's balancing arm, prone cake impact, overlapping ages
during the scar dissolve and the camera leaving the siblings for the poster.

## Limits and weaker shots
c01_n2 rises about 1.7 m to clear the cake topper before moving across to the stand.
c01_n4 the pudding spoon is small. c02_o1 trades facial detail for the height of the school.
c02_n3 the timed camera LED and faces show why flight stops. Ben stays grounded for these witnesses.
c02_n4 uses a staged reverse of 26 seated children. I did not match each child's back to their face.
c02_n7 the children are small overhead to keep the empty swing in view.
The timeline files changed during work and TEMP_VOICES.txt disappeared. I did not verify voice identity.
No timeline generation, full render, audio, assembly, package or upload. Recheck against the locked edit.
