#!/bin/bash
cd ~/Desktop/Animations; L=research/night_dec30
export PATH=$PWD/$L/bin:$PATH
longform25/pipeline/fk longform25/wrongkid finish --workers 3 > $L/r11.log 2>&1; echo exit $? > $L/r11.done
