#!/bin/bash
# isC1: render + motion QA c01..c04 one after another (one python at a time, 7 GB machine)
cd "$(dirname "$0")/.."
ulimit -v 1500000
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for ch in "$@"; do
  python3 tools_c1/render_qa.py $ch ${ch}_ > out/c1/$ch.stdout 2>&1
done
echo done > out/c1/ALL_DONE
