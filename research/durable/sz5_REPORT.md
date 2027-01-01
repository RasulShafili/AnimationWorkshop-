# sz5 — scared c07
Ready for Claude. Addressed all 14 c07 findings in svC_REPORT. No film render.
28 changed registry IDs in research/durable/sz5_changed.txt, in timeline order.

## Three-line check from the workspace root
    ulimit -v 1500000; export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2
    mapfile -t shots < research/durable/sz5_changed.txt
    longform25/pipeline/fk longform25/scared qa --workers 1 --stride 1 --out /tmp/sz5check --shots "${shots[@]}"

## Files and decisions
longform25/scared/shots_c07.py
- n1–3 and n8 keep the orange cups around Juno’s neck. Drum and trumpet follow the aligned words. Background rows recoil, glance and turn.
- n4 and n11 camera travel ends before old plot 7. Ivy’s n5–b2 door is teal 11 throughout.
- n9 doors stay open. Each house loses light as it tilts.
- n11 shows the 3:19 plate above a swinging bell. n12 teacher counts raised hands in sequence.
- n13 eyelids droop and head dips. n15 backs face the audience and the crowd looks down at the square.
- n16–17 flat stone, contact shadow, road impact close-up, visible rail strikes and echoes.
- n19 road behind both feet. Wider reunion shows the older boy bending to Milo’s height. Milo stays planted to match the existing hug and m2.
longform25/scared/sc_placesA.py adds opt-in dim_hall. No change by default.
longform25/scared/sc_people.py adds hug approach, default 1 for the existing pose.
research/durable/sz5.md records progress. sz5_changed.txt and this report complete the handoff.

## Checks and limits
Ran Python with draft.core.render_frame in one process. Looked at each changed shot large, three spread samples and six neighboring frames. Temporary JPEGs in /tmp/sz5<action without c07_>.jpg.
Used ffmpeg for still crops. Used fk qa as above in batches with separate /tmp/sz5qa outputs.
Stride 1 passed on 28 shots covering 2,625 changed frames plus adjacent cut checks. Zero remaining hits or frame errors.
Final clean batches k, l, c, d, m, g, j, o and final n12 recheck n. Verified IDs and JPEG dimensions against the registry.
One new waiver, EMPTY_EDGE c07_n17_03. The final second is a hand-drawn close-up of cuff, fist and stone. No full-body rig is present. Checked contact visually.
No audio playback, final encode or full-film QA. Used fresh preview sheets because stored render frames predate the repairs.
