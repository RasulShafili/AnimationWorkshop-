#!/bin/bash
cd ~/Desktop/Animations
until [ -f research/.done_hvfin2 ]; do sleep 5; done
longform25/pipeline/fk longform25/giants finish --full-qa > research/gifin2.log 2>&1 < /dev/null; echo "exit $?" > research/.done_gifin2
