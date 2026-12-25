#!/bin/bash
cd ~/Desktop/Animations
until [ -f research/.done_gifin ]; do sleep 5; done
longform25/pipeline/fk longform25/midnight finish --full-qa > research/mnfin2.log 2>&1 < /dev/null; echo "exit $?" > research/.done_mnfin2
