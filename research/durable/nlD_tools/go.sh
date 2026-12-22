#!/bin/bash
# go.sh OUT n shots...
S=/home/rasul/Desktop/Animations/longform25/nolook; cd /tmp/nld/nolook
for b in cast sets shots audio_cfg motionqa_cfg; do rm -f $b.py; cp $S/$b.py $b.py; done
cd /tmp/nld; ulimit -v 1500000; export OPENBLAS_NUM_THREADS=1 PYTHONPATH=/tmp/nld/nolook PYTHONDONTWRITEBYTECODE=1
timeout 75 python3 pv.py "$@" 2>&1 | tail -25
