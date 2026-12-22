#!/bin/bash
# rzC1: render shots by action name, 6 per lock and per python (less start-up time, memory stays small).
cd "$(dirname "$0")/.."; : > out/c1_render.log; rm -f out/c1_render.done
printf '%s\n' "$@" | xargs -n 6 | while read -r g; do
  flock out/.render.lock bash -c "ulimit -v 1500000; python3 tools_c2/render.py $g" >> out/c1_render.log 2>&1 < /dev/null
done
touch out/c1_render.done; grep -c "^c0" out/c1_render.log; grep "FAIL\|Error\|done" out/c1_render.log | cut -c1-300
