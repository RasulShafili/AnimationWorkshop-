# Heavier c03–04 review for Claude
Edited shots_c03.py, shots_c04.py, research/durable/hvqB.md, hvqB_findings.md and this report.
Uses current hv_kit.Frame.arm_around and hv_places. No shared code edits.
Example from longform25/heavier
    ulimit -v 1500000; export FK_WORKERS=1 OPENBLAS_NUM_THREADS=1
    ../pipeline/fk . stale --shots c03 c04 --workers 1
    ../pipeline/fk . qa --shots c03 c04 --stride 1 --workers 1
Review used filmkit.core.registry, sheet.spoken and PIL in /tmp for paired JPGs.
Checked first, thirds and last of 65 shots, adjacent c02/c05 frames and short motion strips.
Numbers match hvqB_findings.md. Ranges identify sampled shots, not continuous viewing.
1 fixed 3241–3252 regenerated from finished c02. No stale red slate.
2 fixed 3987–4222 dent absent until Brock recoils.
3 fixed 3797–3857 needle overshoots and settles, digital readout stays at 700.
4 fixed 3585–3680,3858–3905 shared fingers visible on pencil.
5 fixed 4657–4848 envelope tucked in pouch, spoon stays on table.
6 fixed 4923–4990 closer grip chain. Outer granny holds the next granny.
7 fixed 5302–5408 Omar stands and points.
8 fixed 5691–5828 driver smaller, Ben centred, ground responds at his doors.
9 fixed 5958–6055 held 98 frames from “elephants”. FROZEN waived only here for lead's stillness.
10 fixed 6588–6644 staggered arcs and angles. Overlap remains as the players pile into the hedge.
11 fixed 6645–7149 hand on far shoulder, laugh ends 6904 vs 6919, plea holds both faces. Shoulder wrap fades into view over a few frames.
12 fixed 7732–8089 larger wide-eyed Rosie, matching head through beam pan.
13 fixed 8090–8162 Ben starts a reply and closes his mouth, tears visible.
14 not fixed 8269–8322 intentional time cut from parked doors to sleeping outside. No separate exit.
15 fixed 6290–6358 tight rope-hand insert, x100 readable even at 240 px.
16 fixed 4388–4458 tightened the silent two-shot. Expression still restrained.
Ran ../pipeline/fk . render --no-overview --shots with full changed IDs, FK_WORKERS=1.
Refreshed incoming sweeps, changed shared windows and pencil inserts. Inspected rerenders and neighbouring frames.
No audio check, assembly, package or upload. THUNK timing assessed visually only.
Stride 1 by shot groups covered all 38+27 shots. Zero outstanding hits with chapter waivers.
Final fk . qa --pending --stride 1 --workers 1 returned empty. fk . stale --shots c03 c04 --workers 1 checked four frames each, 0 stale or missing.
Viewed fk . sheet --shots c03_n12_03 c04_n5_01 in out/sheets/c03_n12_03.jpg.
Full-resolution inspection sampled busy frames, not every crowded shot. Motion strips sampled fast beats, not every movement.
