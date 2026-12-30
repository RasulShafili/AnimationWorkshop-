#!/bin/bash
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
longform25/pipeline/fk longform25/lend finish --workers 5 --full-qa > $L/l1.log 2>&1; echo exit $? > $L/l1.done
