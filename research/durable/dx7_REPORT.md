# dx7 · Daisy · c07 from n15 and all of c08

Film edits in longform25/daisy/shots_c07b.py and shots_c08.py. Log in research/durable/dx7.md.
No shared changes, timeline edits, audio work, film render or publication.
The film registers the shots automatically. Example from the workspace root
```sh
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1
ulimit -v 1500000; python3 longform25/pipeline/dupshots.py longform25/daisy
ulimit -v 1500000; longform25/pipeline/fk longform25/daisy qa --workers 1 --stride 1 --shots c07_n25 c08_n9
```

- Crow exits the car, spectators stand behind the rail and the memory uses separate positions.
- Kept the HAND view, changed the second plea to scared eyes, combined its two words.
- Spider moves on the left, palms follow the chain, the ring has rivets and both shoes fit.
- Remy signals on the left, pockets the spare, tucks his legs and clears the sill. Dust continues into the hug.
- Same people part for Plum. She walks diagonally. One hand lifts the lid. Kept the approved soup and fitted words.
- c08 keeps 16 moving/gesturing pupils, adds a resident and shows the handoff followed by an empty counter.
- Reframed the dragon tour. Crow glances, breathes and bends. The new girl's sleeve has a clear path.
- First snap in both hands, staggered breaks in two rows, varied inward offers, desk case then lettering close-up.

Checked three samples per action with lines via draft.py job / core.render_frame, plus 38 eight-frame strips.
Review files and isolated QA logs in /tmp/dx7 on this machine. No finished film playback or sound timing check.
dupshots.py reported 374 shots, 0 repeats.
Caveats for the lead
- The pocket tuck is quick. Full class signals in n22 and second-row breaks in n9 are small in the wide shots.
- The time cut after the pencil handoff shows the cleared desk and departing pupils. Individual hat handoffs are omitted.
- New waivers cover Crow moving on the raised car seat, both riders carried by the ball, and the resident masked by the door.
- Existing documented waivers for the cab, match cut, suspended riders and classroom background crops/hold remain.
- A QA shell returned 143 while its batch continued. My retry and stills briefly overlapped it. I waited for its final log before resuming.

Final status: 66 c07b and 29 c08 actions passed fk qa --shots in stride-1 batches after repairs and documented waivers.
Zero assigned IDs remain in qa_pending.txt. The last shell also returned 143, but the completed QA log shows 196 frames and zero hits.
