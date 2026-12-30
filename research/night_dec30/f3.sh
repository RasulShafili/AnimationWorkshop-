#!/bin/bash
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
rm -f $L/s3.done; : > $L/s3.log
until [ -f $L/l2.done ]; do sleep 5; done
for f in tensec wrongkid; do echo "#### $f" >> $L/s3.log
for c in audio assemble master; do echo "== $c" >> $L/s3.log; longform25/pipeline/fk longform25/$f $c >> $L/s3.log 2>&1; done; done
echo done > $L/s3.done
