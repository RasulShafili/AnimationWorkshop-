#!/bin/bash
# rzC1: render the given lines (id prefixes); the shared lock is taken line by line, a fresh python each time.
cd "$(dirname "$0")/.."; : > out/c1_render.log; rm -f out/c1_render.done
for id in "$@"; do
  flock out/.render.lock bash -c "ulimit -v 1500000; python3 tools_c2/render.py $id" >> out/c1_render.log 2>&1
done
touch out/c1_render.done; tail -1 out/c1_render.log; grep -c "^c0" out/c1_render.log; grep "FAIL\|Error" out/c1_render.log | cut -c1-300
