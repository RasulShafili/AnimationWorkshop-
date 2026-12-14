---
name: asset-library-status
description: Asset library state 2026-12-14 — ~80 assets + interact.py approved by owner; seated-pose fix job 16 pending; how to resume the Codex queue
metadata:
  type: project
---
Location: ~/Desktop/Animations/longform25/assetlib. Built 2026-12-14 with Codex gpt-6.3-astra (medium; box truck = ultra).
- Owner APPROVED (2026-12-14, "yaxşıdır" after viewing gallery.html): box truck v1 + jobs 01–12 (vehicles, street, shops, living, kitchen,
  bedroom, school, props, nature, animals) + interact.py (lie_in_bed, open_door, hold, drive). Registry: APPROVED.md.
- DONE 2026-12-14 15:34 (Claude checked a+p: full torso OK; sofa edge-sitting → 18_fixsofa queued). WAS: job 16_fixsit (jobs/16_fixsit.txt) — seated characters look shorter, torso shrinks ([[owner-error-seated-torso]]). Queued; driver.sh
  runs it when the Codex 5 h window frees (~15:15 2026-12-14). Then QA sheets review/13_interact_a,b,i,p at full size, show owner.
- Queue system: put a job .txt in assetlib/jobs/, run `setsid nohup ./driver.sh >/dev/null 2>&1 < /dev/null &` (stops at weekly 97 %, waits on 5 h ≥ 88 %),
  log driver.log, sheets review/<job>_*.png, gallery `python3 gen_gallery.py` → gallery.html (xdg-open). QA log review/QA_claude.md.
  QA each job with a subagent (full-size, owner error lists) → write a fix job.
- Codex weekly limit 93 % on 2026-12-14, resets Sat 2026-12-19 15:14. Next after reset: cast motion library (walk/run/jump/sit-stand both
  facings) + gestures/emotions check (step 2–3 of the cast upgrade the owner agreed to).
Related: [[quality-program]], [[codex-helper]].

Lesson: driver.sh `sleep` does not count laptop suspend time → after a suspend, kill the sleep child (ps --ppid) once the 5 h window has reset.
