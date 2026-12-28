Gull Rock c09 and c10 | grE
Ready in longform25/gullrock/shots_c09.py and shots_c10.py. No shared source edits.
31 + 33 storyboard actions. Filmkit splits c09_n5 and c10_n5 into two shots each.
3,145 + 3,460 frames at 30 fps in out/frames, 21135 through 27739.
The lamp uses the recorded “isn’t”. Both parts of the fall share one line clock.
The camera faces Ben's back so both hands land on the stone.
Multishot speeches use word-timed balloons and Ben's recorded mouth envelope.
Sunday kitchen is a dry morning memory. Water, wheel and swan use the boat clock.

Usage from workspace root
ulimit -v 1500000; export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
longform25/pipeline/fk longform25/gullrock qa --shots c09 c10 --stride 1 --workers 1
longform25/pipeline/fk longform25/gullrock render --shots c09 c10 --workers 1

Checked by eye
Single-process three-frame drafts with spoken words for each shot, then fk sheet -n 3 after render.
12-frame c10_n5 and lighthouse strips. 8 consecutive samples for fast movement.
After render I corrected and reviewed firefighter helmets, landing, door grip, helm and bucket run.
Exceptions documented in chapter WAIVE and AIR for the bed, cell thresholds, climbing, boat decks,
camera reversals, kitchen flashback, cabin scale and matching striped uniforms.
Progress and QA history in research/durable/grE.md. No audio, assembly, package or publication.

Limits for lead review
c09_n1 has the open case and addressed letter. No sock insert.
c09_n7 uses a small distant crew. c09_n10 uses five grilles to suggest the larger gallery.
Ben faces Arthur between the door and window with feet in the room. Sill action resumes at n11.
c10_n1 shows one more removal and the full yard. No separate door stack.
c10_n4–5 uses a rear ground view, with the slab thickness exposed as it tips.
c10_b3 keeps the sea behind Ben. Clock only visible in the wider yard angles.
c10_n7 uses a representative row for the silent look. The Finch space is already open.
c10_n9 shows passengers above deck and doors under tow. No literal 80-person boarding shot.
c10_o1 has sandwiches without wrapping. I did not review continuous playback or mixed audio.

Final post-render verification
fk qa --shots by line groups --stride 1 --workers 1 passed 32 + 34 shots with zero hits.
No c09/c10 pending. All 6,605 JPEG headers read at 1920x1080, largest 604,222 bytes.
All 66 shot keys present. fk sheet --shots c09 c10 -n 3 refreshed after patch renders.
No full-film check or stale comparison against subsequent shared-library changes.
