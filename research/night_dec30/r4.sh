#!/bin/bash
# after all chapters are drawn: full QA, sound, film (safe to start again)
cd ~/Desktop/Animations; L=research/night_dec30
until [ -e $L/r3.done ]; do sleep 5; done
export PATH=$PWD/$L/bin:$PATH
longform25/pipeline/fk longform25/tensec finish --workers 4 --full-qa > $L/r4.log 2>&1; echo exit $? > $L/r4.done
