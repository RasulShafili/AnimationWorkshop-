#!/bin/bash
# tensec: lake scene fixed, build the film again
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
longform25/pipeline/fk longform25/tensec finish --workers 2 > $L/r7.log 2>&1; echo exit $? > $L/r7.done
