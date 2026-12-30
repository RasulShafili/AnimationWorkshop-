#!/bin/bash
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
rm -f $L/w4.done $L/l2.done
longform25/pipeline/fk longform25/weakest finish --workers 5 > $L/w4.log 2>&1; echo exit $? > $L/w4.done
longform25/pipeline/fk longform25/lend finish --workers 5 > $L/l2.log 2>&1; echo exit $? > $L/l2.done
