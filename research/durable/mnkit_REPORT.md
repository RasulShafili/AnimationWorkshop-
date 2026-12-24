# Midnight shared kit

Ready in longform25/midnight
- mn_kit.py, cast.py, sets.py, shots.py, motionqa_cfg.py and KIT.md.
- mn_places.py has optional +withpull and +nobox hall flags. Standard plates retain both chairs and the box.
- assets/kit_*.jpg includes the two runtime atlases kit_days.jpg and kit_photos.jpg. Keep those two with the source.
- Ten executable examples in KIT.md cover the scripts from a normal Frame to the two promises.

Three-line chapter example after importing mn_kit as q
    def clasp(s):
        with q.Frame(s) as f:
            f.handshake((1200,1190))

Decisions
- The measured recording and research/durable/mn_LEAD.md call for 14.45 seconds from Ten to zero.
- Default q.countdown(t) follows the words at 397.25, 398.35, 408.65, 409.75 and 410.67. Zero is 411.70.
- The requested ten-second cut is available with real=True. q.countdown_audio() returns a replacement voice array.
- Use either clock consistently for crowd, wrist, panel and ticks. No audio files or timeline changed.
- q.thumbnail_left/right draw the source PNG halves. q.promise_left/right are live rig interpretations, with the story costumes.
- Camera stays centred at PROMISE_CAM. Actual scenes still need chapter-specific actions, poses and sound cues.

Checks run with FK_WORKERS=2, ulimit -v 1500000, one Python process at a time
- python3 sets.py and python3 mn_kit.py photos gallery faces pairs props signatures frames extras examples.
- Final verification baked 31 unique set keys, resolved lead clothing for all 219 storyboard rows and checked 12 JPG sizes and widths.
- Inspected all review sheets using ffmpeg. Corrected cuff, mouth, ear, snow, ball contacts, posture and framing.
- python3 mn_kit.py motion ran motionqa.analyse at stride 1 for ten independent 90-frame fixtures. Zero hits, no waivers.
- Handshake contact asserted on both facings. Tested all count cues, 301 ten-second boundaries and six negative continuity cases.
- fk . qa --pending --stride 1 returned 0 with an empty queue. fk sheet --shots kit_ had no registered kit shots.
- Reviewed kit_examples.jpg against VISUAL_QA.md and owner_errors/REGISTRY.md instead.

Remaining checks
- No final chapter renders existed. Check actual cuts, props against hand motion, scene-to-scene continuity and bubbles again.
- Audio replacement length and peaks checked, not auditioned or mixed. LOCK returns the click time only.
- Audience reactions use the supplied cached 80-person poses. The alternate count mix uses layered recorded numbers, no new voices.
- mn_state compares metadata and supplied overrides. It cannot infer a wrong prop from arbitrary chapter Cairo drawing.
