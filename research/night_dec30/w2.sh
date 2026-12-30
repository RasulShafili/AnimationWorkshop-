#!/bin/bash
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
longform25/pipeline/fk longform25/weakest finish --workers 4 --full-qa > $L/w2.log 2>&1; echo exit $? > $L/w2.done
