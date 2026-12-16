#!/bin/bash
cd "$(dirname "$0")"
for s in render_hd.py naudio_hd.py assemble_hd.py; do
  python3 $s 2>&1 | tail -4
  r=${PIPESTATUS[0]}; echo "[$s] $r"
  [ $r -ne 0 ] && exit $r
done
python3 short_hd.py 2>&1 | tail -2; echo "[short] ${PIPESTATUS[0]}"
touch out/.build_done
