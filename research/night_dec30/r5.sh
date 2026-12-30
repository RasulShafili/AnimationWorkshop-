#!/bin/bash
# wrongkid: all chapters but c07, after tensec is finished
cd ~/Desktop/Animations; L=research/night_dec30
until [ -e $L/r4.done ]; do sleep 5; done
longform25/pipeline/fk longform25/wrongkid render --shots c01_ c02_ c03_ c04_ c05_ c06_ c08_ --workers 4 > $L/r5.log 2>&1; echo exit $? > $L/r5.done
