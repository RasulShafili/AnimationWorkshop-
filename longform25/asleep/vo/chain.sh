#!/bin/bash
cd /home/rasul/Desktop/Animations/longform25
while kill -0 6243 2>/dev/null; do sleep 30; done
for i in c02_n1 c05_n2 c05_n3 c07_n4 c09_n2 c10_n3 c12_n1; do rm -f asleep/vo/$i.wav asleep/vo16/$i.wav; done
python3 - <<'P'
import json,os
f="asleep/vo/check.json"
if os.path.exists(f):
    d=json.load(open(f))
    for i in "c02_n1 c05_n2 c05_n3 c07_n4 c09_n2 c10_n3 c12_n1".split(): d.pop(i,None)
    json.dump(d,open(f,"w"),indent=1)
P
python3 pipeline/voices.py asleep all > asleep/vo/run2.out 2>&1
echo CHAIN_DONE >> asleep/vo/queue.log
