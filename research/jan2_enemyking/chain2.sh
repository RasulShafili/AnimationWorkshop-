#!/bin/bash
# builders done -> reviewer -> repair
cd /home/rasul/Desktop/Animations || exit 1
L=research/jan2_enemyking/chain2.log
w(){ until [ -e research/.done_$1 ]; do sleep 30; done; }
line(){ r=$1; x=$2; shift 2; for b in "$@"; do w $b; done
  echo "$(date +%H:%M) $* done, start $r" >> $L; bash research/durable/cxjobs.sh $r >> $L 2>&1; w $r
  echo "$(date +%H:%M) $r done, start $x" >> $L; bash research/durable/cxjobs.sh $x >> $L 2>&1; w $x; echo "$(date +%H:%M) $x done" >> $L; }
line evA exA ek1 ek2 ek3 & line evB exB ek4 ek6 & line evC exC ek7 ek8 ek9 & wait
echo "$(date +%H:%M) CHAIN2 DONE" >> $L
