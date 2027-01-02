#!/bin/bash
# builder done -> reviewer -> repair, one line per chapter group
cd /home/rasul/Desktop/Animations || exit 1
L=research/jan1_daisy/chain.log
line(){ # builder reviewer repair
  until [ -e research/.done_$1 ]; do sleep 30; done
  echo "$(date +%H:%M) $1 done, start $2" >> $L; bash research/durable/cxjobs.sh $2 >> $L 2>&1
  until [ -e research/.done_$2 ]; do sleep 30; done
  echo "$(date +%H:%M) $2 done, start $3" >> $L; bash research/durable/cxjobs.sh $3 >> $L 2>&1
  until [ -e research/.done_$3 ]; do sleep 30; done
  echo "$(date +%H:%M) $3 done" >> $L
}
line dy8 dvC dx7 & line dy2 dvA dx1 & line dy4 dvB dx3 & wait
echo "$(date +%H:%M) CHAIN DONE" >> $L
