drB — Saltby c03/c04, rendered and checked
Files longform25/drawn/shots_c03.py and shots_c04.py. Log research/durable/drB.md.
35 + 21 actions for all 55 rows. Split c04_n10 on “with wet” to show Omar then the shoes.
No edits to shared helpers, audio, script, timing or other chapters.

From workspace root
export FK_WORKERS=2 OPENBLAS_NUM_THREADS=1; ulimit -v 1500000
longform25/pipeline/fk longform25/drawn qa --shots c03 c04 --stride 1 --workers 1
longform25/pipeline/fk longform25/drawn sheet --shots c03 c04 -n 3

All c03/c04 global line words matched out/words.json. Cuts use aligned phrases and filmkit picture lock.
No SOUND.md or SOUND_PLAN.md found. No audio check, assembly, upload or full film render.
Used serial /tmp/drB.py for 3-frame drafts, /tmp/drBstrip.py for six-frame strips of 24 actions.
Reviewed all rough shots and affected revisions. First stride 1 pass found 17 hits. Reran affected shots.
Waivers in chapter files for calendar/poster panel association, broom stride tracking and exterior crowd.
c03_n11 uses night as boarded. Cast default day produces an expected warning.

Weak shots and simplifications
c03_n1 bike reveal goes from calendar and PAGE into pursuit without a separate street peel.
c03_n3 packet vanishes on bite with crumbs. Tug is short. Sandwich is oversized.
c03_n4 blanket settles over pony without hand contact. Rosie stands. No matched Ben yawn.
c03_n5 kit contents shown as tray and poke. No checklist or actual bite.
c03_n6 simplified rainy visit and biscuit without aides, door business or chain reflection.
c03_n7 kink is visible in broom stroke. No distinct face sneeze. No photographer at bridge.
c03_n9 no clapping audience. c03_n10 clock and whale page replace boat studies.
c03_n11 boat and whale share the harbour motion. No fisherman pat. Shared chimney puffs are round.
c04_n1 last ticket in hand without stamp press. Roof launch uses scale and lift from PAGE.
c04_n4 tide gauge carries the pull. c04_n5 boat on surge without reflected midnight clock.
c04_n6 mat and chairs carry the flood without anniversary photo. Cat sits at counter.
c04_n9 crowd small in window. Portrait tightened to exclude the ticket.

Delivery
fk render --shots c03 c04 --workers 1 completed 4614/4614 JPEG frames.
Inspected ten fk sheets, three frames per shot. Raised phone and tightened portrait.
Rerendered c03_n10_01 and c04_n9_02, regenerated sheets and reviewed both changes.
Post-render scoped QA was interrupted (143). Retried with explicit pending IDs to avoid other builders’ chapters.
c04_n10_01 passed with the portrait. Remaining 55 passed in 11 five-shot batches, stride 1, zero unwaived hits.
No continuous playback check. The shared kit and other chapters may still change.
