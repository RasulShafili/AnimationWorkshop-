# timecoin — "What If Time Became Money?"
Started 2026-12-07. Owner picked idea #3 (time = currency) from 5 fresh ideas. Research: In Time recaps 8.4M / 3.9M, WatchData 735k,
Unveiled 11k (530 s) — no cartoon what-if long video on it. Our own plot (not In Time): kids are the richest, body follows the ring.
Script v1 in lines.py: 56 lines, 1,447 words (≈ 8:10–8:40; seeiq 1,597 words = 8:54). AWAITING OWNER APPROVAL.
Next phase (after approval, new session): `pipeline/newfilm.sh seeiq timecoin` (keeps lines.py) → voices.py timecoin all (background)
→ timeline.py fake → sets (kitchen, corner shop, school gate, grandma flat, Minute Bank lobby + vault hourglass + roof, hospital,
June's string wall, world montage) → shots → QA → render → audio → package.
Visual device for thumbnail: glowing gold wrist ring with years; old man ↔ young man transformation.

## Build phase (2026-12-07, session 1 continued) — owner said "ok başla"
- Script APPROVED. Fix after approval: c01_n4/c01_n5 now say "young man… fifty seven years… three weeks ago he was thirteen"
  (he already gave Rose 10 years before the climax). **Their voices were queued with the OLD text → after the queue ends:
  delete vo/c01_n4.wav vo/c01_n5.wav (+vo16) and regenerate them, then check.**
- Engine: `newfilm.sh seeiq timecoin`; kitbase.py = seeiq kit (IQ tags unused); qsets.py kept. rlib.py additions: wrist ring drawn
  inside `_arm` on the LEFT arm (`RING[0]` global, reset to 1 every frame in core.F; c02 shots before the news set it 0;
  p["ring"]/extra["ring"]=0 hides it), face `age` (wrinkles 0..1), `beard`/`beard_k`; draw_char returns lean/hip too.
- kit.py: cast with age variants (MILO/MILO23/MILO_SUIT/MILO_OLD, AMIR/AMIR15/AMIR_DELIV, JUNE, ROSE/ROSE_YOUNG, HALE_OLD/HALE,
  GIRL9/GIRL39, CARBOY/CARBOY_OLD, NEWS, DOCTOR, GUARD), `morph()` (age change in gold shimmer), `wrist_insert()` (full-frame
  forearm + readout; sleeve colour = whose arm), `ring_readout`, `transfer()` gold stream, `tap_gate`, `money_dust`, `hourglass`,
  `master_gate` (plates at chest height: yf−252), sports_car(glass=), limo, pizza_box, phone/console boxes.
- tsets.py sets: corner_shop, grandma_flat (+MID armchair; `rose_chair()` in sh_b), bank_lobby, vault, tower_roof, tower_dusk,
  june_room (string wall), school_front, dust_street, limo_street.
- Shots: sh_a (c01–c03, 37), sh_b (c04–c06, 28), sh_c (c07–c09, 35), sh_d (c10–c11, 35) = 135 shots on the FAKE timeline.
  One self-QA pass on 640-px sheets per file, ~25 fixes (sitting in air, Amir on the car roof → window hole, pizza boxes over a face,
  wallet/cane floating, anchor legs under desk, arms across faces at the gate → plates lowered, split-panel chairs, swapped sleeves).
- Known leftovers to check on the real timeline: b09_shop 8.5 s / b04_tv 7.8 s long (split?), c26 June leaves frame on the push-in,
  f13 baby-wrist insert crude, Rose in armchair sits slightly in front of the cushion, crowd overlap in a13/e03.
STATUS end of session: voices 12/56 (background `pipeline/voices.py timecoin all`, ~6 min/line, `vo/queue.log`).
Next phase: wait for voices → redo c01_n4/c01_n5 → `python3 timeline.py` (real) → `python3 pipeline/qa.py timecoin` (subagent QA,
strict 640 px) → fixes → audio.py cues for timecoin (rewrite from seeiq: whooshes on transfers, shimmer on morphs, beeps → soft chime on
gates, wind on the roof, crack + burst at the hourglass) → render → assemble → package (title/description/chapters, srt, Gemini thumb prompt).
