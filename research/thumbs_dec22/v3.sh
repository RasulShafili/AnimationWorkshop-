#!/bin/bash
cd /home/rasul/Desktop/Animations; D=research/thumbs_dec22; rm -f research/.done_thW?
for a in a b c d; do tools/cxrelay.sh $D/v3_$a.txt thW$a & sleep 8; done; wait
python3 $D/sheet.py $D/s6.jpg 780 2 $D/v3/{last_1,last_1_black,last_2,zero_1,zero_2}.png; ls -la $D/v3
