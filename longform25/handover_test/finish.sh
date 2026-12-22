#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")"
export PYTHONDONTWRITEBYTECODE=1
scope=(systemd-run --user --scope -p MemoryHigh=2.5G -p MemoryMax=3.5G)
"${scope[@]}" bash run.sh render --workers 1 "$@" 2>&1 | tee out/render.log | tail -15
"${scope[@]}" bash run.sh qa --workers 1 --stride 1 | tail -15
python3 - <<'PY'
import json
report=json.load(open('out/motionqa.json'))
m=report['meta']
assert not report['hits'] and not m['render_errors'] and m['frames']==900 and m['shots']==9, m
PY
../pipeline/fk . audio
"${scope[@]}" bash run.sh assemble
"${scope[@]}" bash qc.sh
