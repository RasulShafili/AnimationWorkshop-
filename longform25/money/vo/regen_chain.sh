#!/bin/sh
while kill -0 67627 2>/dev/null; do sleep 60; done
cd /home/rasul/Desktop/Animations/longform25/money
for i in c01_n1 c16_n1 c16_n4 c02_n1; do mv vo/$i.wav vo/alt/${i}_oldtext.wav 2>/dev/null; done
cd .. && python3 pipeline/voices.py money all > money/vo/regen.log 2>&1
touch money/vo/.voices_done
