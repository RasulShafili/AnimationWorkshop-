#!/bin/bash
cd /home/rasul/Desktop/Animations; D=research/thumbs_dec22; rm -f research/.done_thP?
for a in a b c d; do tools/cxrelay.sh $D/r5_$a.txt thP$a & sleep 8; done; wait
python3 $D/sheet.py $D/s3.jpg 760 2 $D/final/{last_A,zero_A,last_B,zero_B,last_C,zero_C}.png
python3 $D/sheet.py $D/s3s.png 168 3 $D/final/{last_A,last_B,last_C,zero_A,zero_B,zero_C}.png
file $D/final/*.png; ls -la $D/final
