- [x] Read owner rules, film, prior QA and library
- [x] Inspect c07 and c08, dialogue, boundaries and full frames
- [x] Number and prioritize findings
- [x] Fix, render, inspect and test c07
- [x] Fix, render, inspect and test c08
- [x] Verify cuts, report remaining risks

## LEAD FINDINGS, second batch (MUST; added after the job started, read before the fixes)
L6 Run motion QA at stride 1 for c07 and c08 (the builder used 2 to 4) and re-judge every WAIVE entry: remove those that hide a real error.
L7 One trolley in the whole film: same model, colour and kit in n1, n11, n12, o1 (kit moved aside for passengers is fine).
L8 The "very large man" must read as a man at once: short hair, beard or moustache, broad body. Same person in every shot, also as the one carried and in c08.
L9 The medal text FOR MY SLOW BROTHER on the finish camera board must be readable in one wide and one close shot; it is the last twist of the film.
L10 c08_n2: Dad and Mom look at each other; the second chair and tea as in the storyboard. c08_n4b: natural waves. c07_n10: the carried person must still be there after the cut.
L11 Look at the cuts c06 -> c07 and the final frame of the film.
Lead L6–11 recovered from job_lqD.txt. Review index /tmp/lqd/list, two shots per JPG.
- Review 1–15 in lqD_findings.md. Original sheets 0–34 in /tmp/lqd.
- Carry uses X429, matched hot dog bite. Rest passenger X41, spare seat. Cart mesh states added, existing states unchanged. lp_duo.stand optional cull skips unseen row masks.
- In progress: /tmp/lqd/render (filmkit.render.draw_shot serial + locked keys/pending) group a, /tmp/lqd/log. Check rest/cart previews before group b. One python at a time.
- Renderer shell 17919 exited 143 but its children continued (overlap detected, paused second queue). Wait for c07_n15_02 in /tmp/lqd/log. Resume via /tmp/lqd/serial. c07_r1_01 rerender after removing clipped Ben, c07_n5_03 done.
- c07 n5/n6 glass reflects anonymous moving legs while Ben cowers. Raised n6_02 opening camera needs new render. Whole desired list /tmp/lqd/seven.
- First group finished. Reread sheets 7–9,12–16. n10_01 first frame crops hair, camera adjusted, rerender. n10_02/03 done. QA q30 0, q33 head edge Omar fixed in code, q36 cache issue. Rerun q30–36.
- Rendered 18 c07 shots and rechecked sheets including n10/11/12, n15 and o1. Stride one collection in /tmp/lqd/qa7log, one process per 3 shots. Resume bash /tmp/lqd/parts 0 48 then python3 /tmp/lqd/gate g7 c07 (PYTHONPATH=../pipeline). c08 proposed changes staged /tmp/lqd/eight.

L12 (added 15:20) Pigeon eye covers the whole head: use eye=True on lp_kit.pigeon and extra=dict(eye=True) on the square stage in c08. Hill in c08_n3: extra=dict(flags_behind=True), else mailbox flags are painted over people. Look at c08_n3, n5, r1, n6, n7 after it.
- [x] c07 Motion QA 49 shots, 3830 frames, zero after correcting elbows, c1 Rosie, r1b balloon, n6 aisle. Existing waivers reduced. g7.raw records unwaived findings. Re-rendering 6 (/tmp/lqd/fix, relog, render7.done). Run gate g7 c07 again to clear pending.
- [x] c07 final render and review 20 shots including last corrections. QA gate confirmed again after renders. Six original waivers/categories removed or narrowed. /tmp/lqd/g7.json
- c08 applied and previewed two passes. 13 selected shots /tmp/lqd/elist. Medal lens, hot-dog witness, night windows and tea, radio rail and stands, waves, front lap and talking pair. QA /tmp/lqd/qa8log before render.
- [x] c08 stride one 21 shots / 1636 frames, zero after adjusting X353 start and lifting balloon at 17249. Review g8.raw. Removed unused waivers, recoloured X356. Rendering /tmp/lqd/elist serial. Wait for /tmp/lqd/r8.done.
- [x] Finish L12. r8.done confirmed. Separate .eye markers for rerenders.
- L12 test showed floating flags. Draw whole raised flags at back. L3 takes precedence over storyboard hold, stop Rosie's feet on release. Relay hand_slap already jogs.
- L12 n3, n5 first renders complete. n6 interrupted shell exit 143, wait for .eye. n3_02/03 need .pole. n7 changes ready.
- [x] 11 L12 shots rendered and inspected. Pole correction rerendered. Sheets check24–34, bird crop 17160, end 17407. QA refresh n3,n5 complete.
- [x] Refreshed all L12 records. g8 gate 21 shots / 1636 frames, zero. Both chapters reviewed and report complete.
