# Gull Rock chapters 4–6
Edited longform25/gullrock/shots_c04.py, shots_c05.py and shots_c06.py only in film source.
Progress and report in research/durable/grfD.md and grfD_REPORT.md.
The 101 shots use the existing chapter registrations. No shared code or voice changes.

Example from workspace root
```sh
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
ulimit -v 1500000
longform25/pipeline/fk longform25/gullrock sheet --shots c04_ c05_ c06_ -n 3
```

- c04 mail sack, fingertip push, twirled and pocket laces, loose wet shoes, six resets, Arthur bubble.
- c05 count to 027, stern Holt and removed unapproved eye shine.
- c06 grounded repair with hammer, pan already visible in darkness, expressions, tram, towel, toast hands and chewing stop.
- Kept existing shot boundaries and line cues. Used line words for step, fix and tea.
- Ran serial draft.job, fk qa --shots by chapter --stride 1, fk render --shots by chapter --workers 1 and fk sheet -n 3.
- Reviewed draft and rendered sheets for all shots plus seven adjacent frames for selected fast actions. No new waivers.
- The pocket lace is small in c04_n6_06. The tram memory shows the approach only. Ben and Rosie share the final close two-shot.
- The swan reverses direction abruptly in c04_n10_01 as in the existing shot. Left that cut intact.
- No real-time playback, sound review, assembly, package or upload. No review of other chapters.
- Rendered 7,961 distinct frames (2,981 + 2,503 + 2,477). Rerendered and rechecked four Finch shots after refining the pocket.
- Final post-render QA with --workers 1 --stride 1 returned zero hits for 37 + 32 + 32 shots. Counts include two boundary samples per chapter.
- Used chapter filters because the global pending list includes other helpers. git diff --check passed for the three chapter files.
