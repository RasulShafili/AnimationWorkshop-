#!/bin/bash
cd /home/rasul/Desktop/Animations; D=research/thumbs_dec22
for a in L1 L2 R1 R2; do tools/cxrelay.sh $D/r3_$a.txt thI$a & sleep 8; done; wait
ls -la $D/img; for a in L1 L2 R1 R2; do echo "== $a"; tail -8 research/cx_thI${a}_report.txt; done
