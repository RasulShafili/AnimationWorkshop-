#!/bin/bash
# Codex hit its 5-hour limit at 16:31 (resets 18:51). Resume the three loser jobs one after another.
cd /home/rasul/Desktop/Animations
while [ "$(date +%H%M)" -lt 1853 ]; do sleep 60; done
while systemctl --user is-active --quiet cxlo7.scope; do sleep 30; done
M="Your previous run was cut off by the usage limit. Continue exactly where you stopped (check NOTES.md and the files you already changed), finish the task, and write the final report."
systemd-run --user --scope -p MemoryHigh=1500M --unit=cxlo8b -q codex exec -c sandbox_mode='"workspace-write"' resume 01a29365-e646-7522-b5ac-0f2c26450102 -o research/cx_lo8/report.txt "$M" < /dev/null > research/cx_lo8/codex_b.log 2>&1
systemd-run --user --scope -p MemoryHigh=1500M --unit=cxlo9b -q codex exec -m gpt-6.3-astra -C /home/rasul/Desktop/Animations -s workspace-write -o research/cx_lo9/report.txt "$(cat research/cx_lo9/task.txt)" < /dev/null > research/cx_lo9/codex_b.log 2>&1
systemd-run --user --scope -p MemoryHigh=1500M --unit=cxlo7b -q codex exec -c sandbox_mode='"workspace-write"' resume 01a29364-5c73-7583-8429-9050ef94fe45 -o research/cx_lo7/report.txt "$M Note: Ben now has muscular stages (cx_lo8) and an automatic fight outfit in the ring (cx_lo9); re-check your c07/c08 shots with them." < /dev/null > research/cx_lo7/codex_b.log 2>&1
touch research/.cx_resume_done
