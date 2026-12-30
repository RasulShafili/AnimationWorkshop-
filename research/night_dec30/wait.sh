#!/bin/bash
# wait.sh N name... : returns when at least N of the named jobs are done (or 55 min)
cd ~/Desktop/Animations; need=$1; shift
for i in $(seq 1 330); do c=0; for n in "$@"; do [ -e research/.done_$n ] && c=$((c+1)); done; [ $c -ge $need ] && break; sleep 10; done
date +%H:%M; for n in "$@"; do [ -e research/.done_$n ] && echo "done $n"; done
exit 0
