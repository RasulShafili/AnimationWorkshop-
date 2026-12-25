#!/bin/bash
cd ~/Desktop/Animations
until [ -f research/.done_mnfin2 ]; do sleep 5; done
longform25/pipeline/fk longform25/heavier finish --full-qa > research/hvfin2.log 2>&1 < /dev/null; echo "exit $?" > research/.done_hvfin2
