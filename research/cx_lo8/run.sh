#!/bin/bash
cd /home/rasul/Desktop/Animations
codex exec -m gpt-6.3-astra -C /home/rasul/Desktop/Animations -s workspace-write -o research/cx_lo8/report.txt "$(cat research/cx_lo8/task.txt)" < /dev/null > research/cx_lo8/codex.log 2>&1
