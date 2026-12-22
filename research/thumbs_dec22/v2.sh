#!/bin/bash
cd /home/rasul/Desktop/Animations; D=research/thumbs_dec22; rm -f research/.done_thV?
for a in a b c d; do tools/cxrelay.sh $D/v2_$a.txt thV$a & sleep 8; done; wait
python3 $D/sheet.py $D/s4.jpg 780 2 $D/v2/{last_1,last_2,zero_1,zero_2}.png; ls -la $D/v2
