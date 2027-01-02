# Daisy c08 handoff

Chapter source is longform25/daisy/shots_c08.py. Filmkit discovers it automatically.
Progress and decisions are in research/durable/dy8.md. No shared files changed.
29 shots from the school pull-out through the end-screen hold.

Three-line example from the workspace root
```bash
ulimit -v 1500000
export FK_WORKERS=1
longform25/pipeline/fk longform25/daisy qa --shots c08 --stride 1 --workers 1
```

Checks
- python3 longform25/pipeline/dupshots.py longform25/daisy showed no c08 repeats.
- Reviewed three frames per shot with lines in /tmp/dy8f*.jpg and six adjacent
  frames around fast beats in /tmp/dy8strip*.jpg using draft.boot and core.render_frame.
- Inspected the ten plus nine gallery, HAND, flower, case, shoe, dialogue and final hold.
- Used filmkit QA by shot in serial batches via /tmp/dy8check.py with jobs.run inline.
  No global pending-list or other chapter checks. Temporary output lives in /tmp.
- Written exceptions cover frozen background leads during the girl's HAND and
  cropped background classmates in the pencil track and reaction close-up.

Review priorities
- n9 shows six front-row breaks, then 29 offers framing the girl. The pencils
  read small during the track. The offers are a stylized foreground montage.
- n9 ends on the girl. Crow touching the flower and the case carry into n10
  so the offers have time to register. The last shot holds after the hand rises.
- Snap timing checked against words and SOUND.md only. Verify with final audio.
- No film render, playback, audio work, packaging or end-screen overlay test.

All 29 shots covered at stride 1 in batches, no outstanding hits after the
documented exceptions. The four 23:10 lead notes are addressed in the chapter.
Twelve pupils walk behind the flower carriers. Dot indicates a displayed
drawing from the nineteen cases. The pencil tips sit under the
hands, then each classmate in the front row raises two separated halves.
