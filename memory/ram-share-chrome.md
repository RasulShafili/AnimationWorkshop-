---
name: ram-share-chrome
description: Owner studies in Chrome while jobs run — background jobs must leave ~3 GB RAM free and slow down instead of being killed
metadata:
  type: feedback
---
Owner 2026-12-19: "share the RAM so I can take lessons in Chrome and the processes don't end on their own" (7 GB machine, a 6 GB python was OOM-killed that day).
**Why:** Chrome lessons + Codex/render jobs together hit OOM; the owner wants both to keep running.
**How to apply:** run Codex/render jobs as `systemd-run --user --scope -p MemoryHigh=2800M -p MemoryMax=4000M --unit=<name> …` (MemoryHigh throttles/swaps instead of killing; ~3 GB stays for Chrome), every python with `ulimit -v 2500000`, render workers ≤ 2 (1 when Chrome is open), one heavy job at a time. Live change: `systemctl --user set-property --runtime <unit>.scope MemoryHigh=… MemoryMax=…`.

**2026-12-20 upgrade:** run `setsid nohup bash tools/memguard.sh &` (Animations). Every 30 s it gives each Chrome scope MemoryLow=2500M, so its RAM is protected, and splits MemoryHigh=3000M across the busy cx*/rel_* job scopes with MemoryMax=infinity, so jobs are throttled into the 4 GB swap and never hard-killed. systemd-oomd kills a user cgroup that stays above 50 % memory pressure for 20 s, so keep the total job load low. Never use `pkill -f` with a pattern that also appears in my own command line: it kills my shell (exit 144). Kill by PID instead.
On 2026-12-20 the owner said he does not use Chrome during these jobs. memguard now gives the jobs 5000M when no Chrome process is running, and 3000M while Chrome is open.
