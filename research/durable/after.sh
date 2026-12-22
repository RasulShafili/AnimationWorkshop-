#!/bin/bash
# usage: after.sh <next> <account> <done names...>: starts job <next> when all named jobs are done
cd /home/rasul/Desktop/Animations; n=$1; acc=$2; shift 2
for d in "$@"; do while [ ! -f research/.done_du_$d ]; do sleep 60; done; done
exec tools/relay.sh research/durable/job_$n.txt du_$n $acc
