#!/bin/bash
# start helper jobs: cxjobs.sh name...   (tools/pick_agent.py decides: Codex seats or the Claude account hesab4)
cd ~/Desktop/Animations
for n in "$@"; do
  J=$PWD/research/durable/job_$n.txt
  [ -s $J ] || { echo "NO JOB FILE for $n, not started" >&2; continue; }
  rm -f research/.done_$n; run="bash tools/cxrelay.sh $J $n"
  if [ "$(python3 -I tools/pick_agent.py kind $J)" = hesab4 ]; then
    echo $n > research/.cxbusy_hesab4; run="trap 'rm -f research/.cxbusy_hesab4' EXIT; bash tools/relay.sh $J $n"; fi
  systemd-run --user --unit=cx_$n --slice=film.slice -p MemoryMax=2G --working-directory=$PWD --setenv=PATH="$PATH" systemd-inhibit --what=sleep:idle bash -c "$run" 2>&1
done
