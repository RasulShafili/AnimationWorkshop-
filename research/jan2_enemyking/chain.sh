#!/bin/bash
# enemyking: preparation jobs, then the builders. cxrelay waits by itself for a seat with quota.
cd /home/rasul/Desktop/Animations || exit 1
L=research/jan2_enemyking/chain.log
w(){ until [ -e research/.done_$1 ]; do sleep 30; done; echo "$(date +%H:%M) $1 done" >> $L; }
go(){ for j in "$@"; do bash research/durable/cxjobs.sh $j >> $L 2>&1; echo "$(date +%H:%M) start $j" >> $L; sleep 20; done; }
until [ $(date +%s) -ge $(date -d "2027-01-02 00:53" +%s) ]; do sleep 30; done
go ekkt ekct
until [ $(date +%s) -ge $(date -d "2027-01-02 03:09" +%s) ]; do sleep 30; done
go ekpa ekth ekpb
w ekkt; w ekct; w ekpa; w ekth; w ekpb
go ek1 ek7 ek4 ek8 ekS
w ek1; go ek2 ek6; w ek4; go ek3 ek9
for j in ek2 ek3 ek4 ek6 ek7 ek8 ek9 ekS; do w $j; done
echo "$(date +%H:%M) CHAIN DONE" >> $L
