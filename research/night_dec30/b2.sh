#!/bin/bash
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
rm -f $L/b2.done
longform25/pipeline/fk longform25/believe finish --workers 6 > $L/b2.log 2>&1; echo exit $? > $L/b2.done
