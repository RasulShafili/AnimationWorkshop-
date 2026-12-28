# Gull Rock c13 | grfI → Claude
Source changes confined to longform25/gullrock/shots_c13.py. Filmkit discovers it automatically.
Handoff and per-shot checklist in research/durable/grfI.md. Existing words and line cues retained.

From the workspace root
    export FK_WORKERS=1; ulimit -v 1500000
    longform25/pipeline/fk longform25/gullrock qa --shots c13 --stride 1 --workers 1
    longform25/pipeline/fk longform25/gullrock sheet --shots c13 -n 3

- n1 sun and 14 boats, waving passengers, blankets, steam and wet stack. Elsie fixes the scarf.
- n2 knob turn and reverse step, lamp, two cups and light across Arthur.
- n4 outside figure including shoes and palms. n5 Boris and page separated from mic.
- n7 toothed launch key and nail, towline ends follow both wave transforms.
- n8 moving wooden sash, thumbs, jam, tap and sill. n9 warm kitchen, steaming coffee, butter knife.
- n10 central chair and plate for Ben, Rosie stays right, doorway and slow push with final hold.
- Serial draft.py adaptation, 3 frames per shot beside line, plus eight consecutive frames at 12 motion samples.
- fk qa --shots c13 --stride 1 --workers 1 returned 0 hits across 2933 frames including neighbour.
- After final rope adjustment, n7_05 alone rechecked at stride 1, 55 frames, 0 hits.
- Exceptions in chapter include boat seating, outer-ear tail, street beyond tram and original window/DOOR checks.

Limitations
- Elsie's tail points near her ear, Arthur's above his cap. Both leave eyes clear.
- Wet drops and soup steam are small at fleet scale. Tram is the witness view, no reverse exterior.
- Sash briefly passes in front of Ben's eyes while rising. Tap partly masks the leg from inside.
- The edit cuts directly from window to breakfast. No continuous descent, coffee refill or road reverse.
- No full playback, audio checks, assembly, packaging or upload.

Delivery
- fk render --shots c13 --workers 1 --no-overview stopped with exit 143 after 19 completed shots.
  Finished 13 remaining shots separately. Re-rendered eight after refining drops, lamp and shoe.
- Viewed all six out/sheets/c13*.jpg pages from fk sheet -n 3. Shoe now visible left of tap.
- Final post-render QA in six c13-only batches, all zero hits. No c13 IDs left pending.
  Used --shots because the shared --pending list includes other helpers' chapters.
- Initial fk stale --all stopped with exit 143. Cached retry reported no missing frames.
  Direct uncached filmkit render._stale_one on three samples per shot passed across all 32.
  All 2932 output frames present. No shared drawing or voice files edited.
