#!/bin/sh
cd /home/rasul/Desktop/Animations/longform25/mayor
while [ ! -f out/.shots3_done ]; do sleep 30; done
systemd-inhibit --what=sleep:idle --why="mayor film" sh -c "codex exec -c sandbox_mode='\"workspace-write\"' -c approval_policy='\"never\"' resume 01a25eb4-9c47-7c63-86e6-8ff4e8bae042 - < codex_finish.txt > codex_finish.log 2>&1"
touch out/.finish_done
