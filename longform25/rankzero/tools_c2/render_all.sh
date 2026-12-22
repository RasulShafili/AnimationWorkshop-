#!/bin/bash
# rzC2: render the given lines (id prefixes) one after another, a fresh python for each: memory never adds up (ulimit 1.5 GB).
cd "$(dirname "$0")/.."; ulimit -v 1500000; : > out/c2_render.log
for id in "$@"; do python3 tools_c2/render.py $id >> out/c2_render.log 2>&1; done
grep -c "^c0" out/c2_render.log; grep "FAIL\|Error" out/c2_render.log | cut -c1-300
