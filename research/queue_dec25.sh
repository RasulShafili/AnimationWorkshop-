#!/bin/bash
# after strongmom: midnight, heavier, giants one after another
cd ~/Desktop/Animations
until [ -f research/.done_smfin4 ]; do sleep 5; done
for p in midnight:mnfin heavier:hvfin giants:gifin; do
  f=${p%%:*}; n=${p##*:}
  longform25/pipeline/fk longform25/$f finish --full-qa > research/$n.log 2>&1 < /dev/null; echo "exit $?" > research/.done_$n
done
