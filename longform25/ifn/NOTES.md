# ifn — engine for the IFNation-style house format (start here after /clear)

Read first: `.claude/skills/story-longform/SKILL.md` (look, motion, story recipe, audio, thumbnails), then
`refs_watch/ifnation/STORY_STUDY.md` §10 (SCRIPT RECIPE v1 + 20-item checklist) before writing any script, and
`refs_watch/ifnation/MOTION_STUDY_eLr.md` "Rules for our engine" before animating. Pipeline/voices/QA: `cartoon-longform`.

## State 2026-12-08
- `ifnlib.py`: character (standing, turning via eyes, lean, sit + LAP, emotions smile/happy/sad/cry/shock/angry,
  mouth, blink, hair/hat set), speech bubble with word reveal, power_disc + sparkles, vignette, push_cam.
- Calibration: `test_track.py`, `test_night.py`, `test_clip.py` (outputs in out/). Re-run after ifnlib changes.
- NOT built yet (build per film as needed): walk cycle with world scroll, side-view/profile poses, crowd layers,
  in-world graphics (news lower-third, phone chat, view counter, calendar, scoreboard, newspaper, notebook),
  ageing sizes, mouth/blink drivers from voice env, parallax camera, subscribe pop-up, set kit in this look.
- The longform25 pipeline (newfilm.sh, voices.py, timeline, qa.py, audio, assemble) was built for the old rlib look;
  a new film should copy the pipeline from the newest project (strength) and swap rlib drawing for ifnlib.

## Owner decisions to ask at the start of the first film
1. Hero's fixed hoodie colour (not yellow — that is IFNation's).
2. Length: 12–14 min (recommended first) or 18–20.
3. Topic: candidates in STORY_STUDY §10 (Grandma Woke Up 12 / Dog Talks Only to You / Invisible to Your Own Family /
   Pause Everyone Except Your Best Friend); check `ls ~/Desktop/YouTube_uzun_videolar` first.

## Order for the first film (one session per phase, update this file at the end of each)
script (recipe + checklist) → owner OK → voices in background → engine additions + sets → shots → QA sheets
(subagent) → render → audio (bed 12–19 dB under voice, ducking) → assemble → package + thumbnail prompt.

## Engine sprint 2026-12-10 (steps 1–5 DONE, v1) — see story-longform SKILL §5b
acting.py · sets_kit.py (Codex, 2 rounds) · camera.py · emotion.py · autoqa.py · demo out/sprint_demo.mp4 (QA clean).
Known limits: smile+open mouth reads as surprise; c15 kneel is side-view; car_interior is OK but busy;
storyboard sets are wide crops (closer angles come from camera.py in the build).
Engine is CLOSED after owner sign-off: only bug fixes; new places go into sets_kit.
- 2026-12-10 bug fix: ifnlib brow tilt for neutral/smile/happy was NOT mirrored (one brow up, one down → irritated/sceptical
  look, owner noticed in the demo). Now mirrored -.07. Backup ifn/ifnlib_pre_brow_fix.py.
- 2026-12-10 arm fix (owner: arms_crossed/clap/demo arms broken, hand looked behind the back): ifnlib auto elbow
  (low by gravity / out when above shoulder), far hand on torso drawn in front, `arms_back` flag for overhead;
  acting: crossed/hug_self/clap/nervous elbows out, shame = arms hang at sides, hammer raise behind head.
  Backup ifn/ifnlib_pre_arm_fix.py. All 30 poses + demo + storyboard re-rendered, QA clean.
