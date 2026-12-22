#!/bin/bash
cd /home/rasul/Desktop/Animations; D=research/thumbs_dec22; rm -f research/.done_thF? research/.done_thJ?
for a in a b c d; do tools/cxrelay.sh $D/r4_$a.txt thF$a & sleep 8; done; wait
python3 $D/blind.py || exit 1
tools/relay.sh $D/jury_A.txt thJA hesab2 & tools/relay.sh $D/jury_B.txt thJB hesab3 &
tools/cxrelay.sh $D/jury_C.txt thJC & sleep 8; tools/cxrelay.sh $D/jury_D.txt thJD & wait
python3 $D/sheet.py $D/s2.jpg 760 2 $D/img/{L1c,L1b,L2b,L3b,R1a,R1b,R2b,R3b}.png
cat /tmp/claude-1000/s/328959817349/scratchpad/key.json; cat $D/jury/V_?.md
