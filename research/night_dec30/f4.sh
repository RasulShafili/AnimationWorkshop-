#!/bin/bash
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
rm -f $L/l3.done
until [ -f $L/s3.done ]; do sleep 5; done
longform25/pipeline/fk longform25/lend finish --workers 4 > $L/l3.log 2>&1; echo exit $? > $L/l3.done
