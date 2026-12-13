#!/bin/bash
# usage: run_job.sh <job> <flag>   — runs codex_<job>.txt until out/<flag> exists; waits out usage limits and resumes.
cd /home/rasul/Desktop/Animations/longform25/backpack
JOB=$1; FLAG=out/$2; n=0
while [ ! -f "$FLAG" ] && [ $n -lt 20 ]; do
  n=$((n+1)); LOG=codex_${JOB}_try$n.log
  if [ $n -eq 1 ]; then cp codex_$JOB.txt /tmp/claude-1000/prompt_$JOB.txt
  else { echo "CONTINUE (attempt $n): your previous run of this job stopped early (usage limit or crash). Read ONLY the last 60 lines of codex_${JOB}_try$((n-1)).log (tail -60) and out/report files to see where you were; do not re-read old logs or redo finished work, keep all finished work, and complete the job below."; cat codex_$JOB.txt; } > /tmp/claude-1000/prompt_$JOB.txt; fi
  systemd-inhibit --what=sleep:idle --why="backpack $JOB" codex exec -C /home/rasul/Desktop/Animations -c sandbox_mode='"workspace-write"' -c approval_policy='"never"' - < /tmp/claude-1000/prompt_$JOB.txt > $LOG 2>&1
  [ -f "$FLAG" ] && break
  if grep -q "usage limit" $LOG; then
    T=$(grep -o "try again at [0-9:]* [AP]M" $LOG | tail -1 | sed 's/try again at //')
    if [ -n "$T" ]; then W=$(( $(date -d "$T" +%s) - $(date +%s) + 120 )); [ $W -lt 0 ] && W=$((W+86400)); [ $W -gt 30000 ] && W=1800
    else W=1800; fi
    echo "$(date +%H:%M) limit, sleeping $W s" >> run_$JOB.status; END=$(( $(date +%s) + W )); while [ $(date +%s) -lt $END ]; do sleep 30; done
  else sleep 60; fi
done
echo "$(date +%H:%M) end, flag=$( [ -f $FLAG ] && echo yes || echo no )" >> run_$JOB.status
