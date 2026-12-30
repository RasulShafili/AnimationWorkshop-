#!/bin/bash
# wrongkid: chapter 7, then full QA, sound, film (safe to start again)
cd ~/Desktop/Animations; L=research/night_dec30
until [ -e $L/r5.done ]; do sleep 5; done
export PATH=$PWD/$L/bin:$PATH
longform25/pipeline/fk longform25/wrongkid finish --workers 4 --full-qa > $L/r6.log 2>&1; echo exit $? > $L/r6.done
