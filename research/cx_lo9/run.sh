#!/bin/bash
cd /home/rasul/Desktop/Animations
while systemctl --user is-active --quiet cxlo8.scope; do sleep 30; done
codex exec -m gpt-6.3-astra -C /home/rasul/Desktop/Animations -s workspace-write -o research/cx_lo9/report.txt "$(cat research/cx_lo9/task.txt)" < /dev/null > research/cx_lo9/codex.log 2>&1
