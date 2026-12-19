#!/bin/bash
cd /home/rasul/Desktop/Animations
while systemctl --user is-active --quiet cxcp2.scope; do sleep 30; done
systemd-run --user --scope -p MemoryMax=4500M --unit=cxcp3 bash -c 'cd ~/Desktop/Animations && codex exec -c sandbox_mode="\"workspace-write\"" resume --last -o research/cx_cp2/report_moves.txt "$(cat research/cx_cp2/fix_moves.txt)" < /dev/null > research/cx_cp2/codex_moves.log 2>&1'
touch research/cx_cp2/.done_moves
