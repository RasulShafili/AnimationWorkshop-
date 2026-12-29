#!/bin/bash
# Run a job file on whichever helper account has quota until a run ends without a usage limit.
# usage: tools/relay.sh <job.txt> <name> [first_account]
cd /home/rasul/Desktop/Animations
J=$1; N=$2; # hesab2/hesab3 plans ended 2026-12-24; add them to ALL again when they are renewed
ALL="hesab4"; FIRST=${3:-hesab4}; ORDER=$(echo "$FIRST $ALL" | tr " " "\n" | awk '!s[$0]++' | tr "\n" " ")
log() { echo "$(date +%H:%M) $*" >> research/relay_$N.log; }
next_ok() { local f=research/limit_$1.txt; [ ! -f $f ] && return 0; [ "$(date +%s)" -ge "$(cat $f)" ]; }
for i in $(seq 1 30); do
  acc=""
  while [ -z "$acc" ]; do for a in $ORDER; do next_ok $a && { acc=$a; break; }; done; [ -z "$acc" ] && sleep 60; done
  L=research/job_${N}_$i.log; log "run $i on $acc"
  if [ $i -gt 1 ]; then sed '1i NOTE: this is a CONTINUATION of an interrupted run. Read your progress checklist first (the file named in the job, or "## Build progress" in the film NOTES.md); skip done items; keep updating it.' $J > research/job_${N}_cont.txt; T=research/job_${N}_cont.txt; else T=$J; fi
  env CLAUDE_CONFIG_DIR=$HOME/.claude-$acc claude -p --model ${HELPER_MODEL:-claude-opus-5-6} --no-chrome --strict-mcp-config --permission-mode acceptEdits \
     --allowedTools 'Bash Read Grep Glob Write Edit' < $T > $L 2>&1
  if grep -qiE "failed to authenticate|please run /login|oauth token|invalid api key" $L && [ $(wc -c < $L) -lt 3000 ]; then
    echo $(( $(date +%s) + 604800 )) > research/limit_$acc.txt; log "$acc LOGIN LOST, skipped (owner must log in; then rm research/limit_$acc.txt)"
  elif grep -qiE "plan has ended|payment is past due" $L && [ $(wc -c < $L) -lt 3000 ]; then
    echo $(( $(date +%s) + 604800 )) > research/limit_$acc.txt; log "$acc PLAN ENDED, skipped (after renewal: tools/limit_reset.sh $acc)"
  elif grep -qi "hit your\|usage limit" $L; then
    t=$(grep -o "resets [0-9:apm]*" $L | head -1 | cut -d' ' -f2)
    ts=$(date -d "$t" +%s 2>/dev/null || echo $(( $(date +%s) + 3600 ))); [ $ts -lt $(date +%s) ] && ts=$((ts+86400))
    echo $((ts+120)) > research/limit_$acc.txt; log "$acc limited until $t"
  else log "run $i finished"; touch research/.done_$N; exit 0; fi
done
log "gave up after 30 runs"; touch research/.done_$N
