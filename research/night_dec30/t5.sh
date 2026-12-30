#!/bin/bash
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
longform25/pipeline/fk longform25/believe timeline real > $L/t5.log 2>&1; echo exit $? > $L/t5.done
