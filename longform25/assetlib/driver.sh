#!/bin/bash
# runs jobs/*.txt one by one with Codex gpt-6.3-astra; respects Codex limits; logs to driver.log
A=/home/rasul/Desktop/Animations/longform25/assetlib
cd $A
lim(){ f=$(ls -t ~/.codex/sessions/*/*/*/*.jsonl | head -1)
  P=$(grep -o '"primary":{"used_percent":[0-9.]*' "$f" | tail -1 | grep -o '[0-9.]*$'); P=${P%.*}
  W=$(grep -o '"secondary":{"used_percent":[0-9.]*' "$f" | tail -1 | grep -o '[0-9.]*$'); W=${W%.*}
  R=$(grep -o '"primary":{[^}]*"resets_at":[0-9]*' "$f" | tail -1 | grep -o '[0-9]*$')
  [ -n "$R" ] && [ "$R" -lt "$(date +%s)" ] && P=0; }
log(){ echo "$(date +%H:%M) $*" | tee -a driver.log; }
while true; do
  job=$(ls jobs/ | grep -v '^_' | sort | head -1); [ -z "$job" ] && { log "ALL DONE"; break; }
  name=${job%.txt}
  lim; log "next $name  (5h ${P}%, week ${W}%)"
  if [ "${W:-0}" -ge 97 ]; then log "STOP weekly limit ${W}%"; break; fi
  while [ "${P:-0}" -ge 88 ]; do now=$(date +%s); s=$(( ${R:-$now} - now + 120 )); [ $s -lt 300 ] && s=300
    log "WAIT 5h window ${P}% for ${s}s"; sleep $s; lim; done
  eff=medium; case $name in 12_*) eff=high;; esac
  { cat jobs/_common.txt; echo; cat jobs/$job; } > done_jobs/$name.prompt
  timeout 3h codex exec -m gpt-6.3-astra -c model_reasoning_effort="\"$eff\"" -C /home/rasul/Desktop/Animations \
     -c sandbox_mode='"workspace-write"' -c approval_policy='"never"' - < done_jobs/$name.prompt > done_jobs/$name.log 2>&1
  ex=$?
  if [ -f review/$name.done ]; then log "JOBDONE $name exit $ex"; else log "JOBFAIL $name exit $ex"; tail -3 done_jobs/$name.log >> driver.log; fi
  mv jobs/$job done_jobs/$job
done
