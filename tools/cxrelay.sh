#!/bin/bash
# Run a Codex job on whichever ChatGPT Business seat has quota, until a run ends without a usage limit.
# Seats = Codex homes ~/.codex (default login) + ~/.codex-seat1 … ~/.codex-seatN (each logged in once with
#   CODEX_HOME=~/.codex-seatN codex login --device-auth).
# usage: tools/cxrelay.sh <task.txt> <name>      → log research/cxrelay_<name>.log, flag research/.done_<name>
# Each run writes research/cx_<name>_<i>.log and the final answer to research/cx_<name>_report.txt.
cd /home/rasul/Desktop/Animations
J=$1; N=$2
log() { echo "$(date +%H:%M) $*" >> research/cxrelay_$N.log; }
seats() { for d in $HOME/.codex $HOME/.codex-seat*; do [ -f $d/auth.json ] && echo $d; done; }
key() { basename $1; }
next_ok() { local f=research/cxlimit_$(key $1).txt; [ ! -f $f ] && return 0; [ "$(date +%s)" -ge "$(cat $f)" ]; }
for i in $(seq 1 20); do
  home=""
  while [ -z "$home" ]; do
    for s in $(seats); do next_ok $s && ! [ -f research/.cxbusy_$(key $s) ] && { home=$s; break; }; done
    [ -z "$home" ] && sleep 60
  done
  k=$(key $home); echo $N > research/.cxbusy_$k
  L=research/cx_${N}_$i.log; log "run $i on $k"
  if [ $i -gt 1 ] || [ -s research/durable/$N.md ]; then
    T="NOTE: this is a CONTINUATION of a run that was cut off (usage limit or the PC was switched off). Read the progress notes in research/durable/$N.md and the film NOTES.md and look at the files the task names to see what is already done; skip done work; finish the rest.

$(cat $J)"
  else T="$(cat $J)"; fi
  env CODEX_HOME=$home codex exec -m gpt-6.3-astra -C /home/rasul/Desktop/Animations -s workspace-write \
      -o research/cx_${N}_report.txt "$T" < /dev/null > $L 2>&1
  rm -f research/.cxbusy_$k
  if grep -q "ERROR: You.ve hit your usage limit" $L; then
    t=$(grep -oE "try again at [^.]*[AP]M" $L | tail -1 | sed -E 's/try again at //; s/([0-9])(st|nd|rd|th),/\1,/')
    [ -z "$t" ] && t="+1 hour"   # dated messages ("Dec 28th, 2026 2:00 AM") are read too
    ts=$(date -d "$t" +%s 2>/dev/null || echo $(( $(date +%s) + 3600 ))); [ $ts -lt $(date +%s) ] && ts=$((ts+86400))
    echo $((ts+120)) > research/cxlimit_$k.txt; log "$k limited until $t"
  elif grep -q "^ERROR: Your workspace is out of credits" $L; then
    echo $(( $(date +%s) + 21600 )) > research/cxlimit_$k.txt; log "$k out of credits, skipped for 6 h"
  else log "run $i finished"; touch research/.done_$N; exit 0; fi
done
log "gave up after 20 runs"; touch research/.done_$N
