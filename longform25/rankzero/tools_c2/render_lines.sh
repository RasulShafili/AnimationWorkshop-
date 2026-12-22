#!/bin/bash
# rzC2: like render_all.sh, but the render lock is taken line by line, so the other helper gets its turn in between.
cd "$(dirname "$0")/.."; ulimit -v 1500000; log=out/c2_render2.log; : > $log
for id in "$@"; do flock out/.render.lock python3 tools_c2/render.py $id >> $log 2>&1; done
grep -c "^c0" $log; grep "FAIL\|Error" $log | cut -c1-300; echo finished >> $log
