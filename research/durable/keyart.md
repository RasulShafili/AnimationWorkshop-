# keyart: progress (longform25/lib_keyart)

Order = most valuable first; each unit = code + look + test before the next.
- [x] 1 ka_native.py: C kernels compiled on first use (gcc), numpy fallback
- [x] 2 ka_art.py: chroma key without fringe, registration of variants, eye/mouth patches, disk cache
- [x] 3 ka_engine.py: Scene (plate, camera, depth parallax, living warp, sprites, light, shadow, sway, grade)
- [ ] 4 ka_act.py: twos, blink, lips from word timing, gaits, squash/smear
- [ ] 5 ka_fx.py: embers, rain, dust, snow, speed/impact lines, flames, glow, transitions, signs, bubble
- [ ] 6 ka_filmkit.py + test_film: key-art shots next to library shots in one filmkit film
- [ ] 7 ka_tool.py: art.toml -> Codex job, check, retry list, image budget
- [ ] 8 ka_recipes.py + README + contact sheet
- [ ] 9 test_keyart.py, speed/memory numbers, keyart_REPORT.md

## Decisions
- No OpenCV on this machine: kernels in C inside ka_native.py (gcc, ~1 s once, cache/), numpy fallback 10-20x slower.
- A variant that differs in a small area = patch (eyes / mouth combine freely, line drift elsewhere never shows).
- Outline pixels take their colour from inside the figure: no green fringe (looked at on white and near-black).
- Engine reports k.notes: cropped limb edge inside the frame (prototype s4 had it), camera at the plate's end.
- One python at a time (job rule): parallel work inside a process = threads.
- CPU per 1080p frame (loaded machine): 0.24-0.26 s normal, 0.38 s with swirl flow + smear; 350 MB.
- LEAD 12:44: stopped, the owner stays with the present look. Restart with tools/relay.sh research/durable/job_keyart.txt du_keyart <account>.
