#!/bin/bash
# after_cx.sh <next> <done names...>: starts job <next> on a Codex seat when all named jobs are done
cd /home/rasul/Desktop/Animations; n=$1; shift
for d in "$@"; do while [ ! -f research/.done_du_$d ]; do sleep 60; done; done
exec tools/cxrelay.sh research/durable/job_$n.txt du_$n
