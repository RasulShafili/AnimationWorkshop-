#!/bin/bash
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
rm -f $L/w5.done
longform25/pipeline/fk longform25/weakest finish --workers 4 > $L/w5.log 2>&1; echo exit $? > $L/w5.done
