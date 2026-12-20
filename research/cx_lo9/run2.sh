#!/bin/bash
cd /home/rasul/Desktop/Animations
codex exec -c sandbox_mode='"workspace-write"' resume 01a293f2-9e86-7160-a622-3eccfc236643 -o research/cx_lo9/report2.txt "$(cat research/cx_lo9/fix2.txt)" < /dev/null > research/cx_lo9/codex2.log 2>&1
