#!/bin/bash
# 5-hour windows of all seats are new at 05:01: let the waiting jobs use them ("out of credits" had set 6 h)
cd ~/Desktop/Animations; for f in research/cxlimit_.codex*.txt; do echo $(date +%s) > $f; done; echo "$(date +%H:%M) seat limits cleared" >> research/night_dec30/queue.log
