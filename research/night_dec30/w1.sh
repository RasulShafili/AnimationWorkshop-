#!/bin/bash
# weakest: render all chapters (safe to start again)
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
longform25/pipeline/fk longform25/weakest render --workers 5 > $L/w1.log 2>&1; echo exit $? > $L/w1.done
