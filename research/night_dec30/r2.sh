#!/bin/bash
# after r1: render c05 c06 c08 of tensec; then c07 when tfix2 is done
cd ~/Desktop/Animations; L=research/night_dec30
until [ -e $L/r1.done ]; do sleep 5; done
longform25/pipeline/fk longform25/tensec render --shots c05_ c06_ c08_ --workers 4 > $L/r2.log 2>&1; echo exit $? > $L/r2.done
until [ -e research/.done_tfix2 ] && [ -e $L/c07.ok ]; do sleep 5; done
longform25/pipeline/fk longform25/tensec render --shots c07_ --workers 4 > $L/r3.log 2>&1; echo exit $? > $L/r3.done
