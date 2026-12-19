---
name: ram-share-chrome
description: Owner studies in Chrome while jobs run — background jobs must leave ~3 GB RAM free and slow down instead of being killed
metadata:
  type: feedback
---
Owner 2026-12-19: "share the RAM so I can take lessons in Chrome and the processes don't end on their own" (7 GB machine, a 6 GB python was OOM-killed that day).
**Why:** Chrome lessons + Codex/render jobs together hit OOM; the owner wants both to keep running.
**How to apply:** run Codex/render jobs as `systemd-run --user --scope -p MemoryHigh=2800M -p MemoryMax=4000M --unit=<name> …` (MemoryHigh throttles/swaps instead of killing; ~3 GB stays for Chrome), every python with `ulimit -v 2500000`, render workers ≤ 2 (1 when Chrome is open), one heavy job at a time. Live change: `systemctl --user set-property --runtime <unit>.scope MemoryHigh=… MemoryMax=…`.
