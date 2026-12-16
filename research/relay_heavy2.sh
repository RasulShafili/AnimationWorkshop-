#!/bin/bash
# Keep running job_heavy_build2 on whichever helper account has quota until a run finishes without hitting a limit.
cd /home/rasul/Desktop/Animations
J=research/job_heavy_build2.txt
log() { echo "$(date +%H:%M) $*" >> research/relay_heavy2.log; }
next_ok() { # account usable if its last limit time has passed
  local f=research/limit_$1.txt; [ ! -f $f ] && return 0
  [ "$(date +%s)" -ge "$(cat $f)" ]
}
for i in $(seq 1 12); do
  acc=""
  while [ -z "$acc" ]; do
    for a in hesab2 hesab3; do next_ok $a && { acc=$a; break; }; done
    [ -z "$acc" ] && sleep 60
  done
  L=research/job_heavy_build2_$i.log
  log "run $i on $acc"
  sed '1i NOTE: this is a CONTINUATION. Read longform25/heavyhouse/NOTES.md progress checklist first; skip done items; keep updating the checklist.' $J > research/job_heavy_build2_cont.txt
  env CLAUDE_CONFIG_DIR=$HOME/.claude-$acc systemd-inhibit --what=sleep:idle claude -p --no-chrome --permission-mode acceptEdits \
     --allowedTools 'Bash Read Grep Glob Write Edit' < research/job_heavy_build2_cont.txt > $L 2>&1
  if grep -q "hit your" $L; then
    t=$(grep -o "resets [0-9:apm]*" $L | head -1 | cut -d' ' -f2)
    ts=$(date -d "$t" +%s 2>/dev/null || echo $(( $(date +%s) + 3600 ))); [ $ts -lt $(date +%s) ] && ts=$((ts+86400))
    echo $((ts+120)) > research/limit_$acc.txt; log "$acc limited until $t"
  else
    log "run $i finished"; touch research/.done_heavy_build2_full; exit 0
  fi
done
