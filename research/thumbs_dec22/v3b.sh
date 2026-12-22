#!/bin/bash
cd /home/rasul/Desktop/Animations; D=research/thumbs_dec22; rm -f research/.done_thW[efg]
for a in e f g; do tools/cxrelay.sh $D/v3_$a.txt thW$a & sleep 8; done; wait
python3 $D/sheet.py $D/s7.jpg 780 2 $D/v3/{last_1,last_2b,zero_1b,zero_2b}.png; python3 $D/sheet.py $D/s7s.png 168 4 $D/v3/{last_1,last_2b,zero_1b,zero_2b}.png; ls -la $D/v3
