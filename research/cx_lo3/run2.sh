#!/bin/bash
cd /home/rasul/Desktop/Animations
codex exec -c sandbox_mode='"workspace-write"' resume --last -o research/cx_lo3/report2.txt "$(cat research/cx_lo3/fix2.txt)" < /dev/null > research/cx_lo3/codex2.log 2>&1
