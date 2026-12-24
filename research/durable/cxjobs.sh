#!/bin/bash
# start codex jobs: jobrun.sh name...
cd ~/Desktop/Animations
for n in "$@"; do [ -s research/durable/job_$n.txt ] || { echo "NO JOB FILE for $n, not started" >&2; continue; }; rm -f research/.done_$n; systemd-run --user --unit=cx_$n --slice=film.slice -p MemoryMax=2G --working-directory=$PWD --setenv=PATH="$PATH" systemd-inhibit --what=sleep:idle bash tools/cxrelay.sh $PWD/research/durable/job_$n.txt $n 2>&1; done
