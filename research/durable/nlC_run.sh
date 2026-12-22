#!/bin/bash
cd /home/rasul/Desktop/Animations/longform25/nolook; ulimit -v ${LIM:-1500000}
export PYTHONPATH=../pipeline:. OPENBLAS_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 FK_WORKERS=1 ONLY=${ONLY:-c05,c06}
timeout 280 python3 ../../research/durable/nlC_run.py "$@" 2>&1 | tail -${TAIL:-15}
