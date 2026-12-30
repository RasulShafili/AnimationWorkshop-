#!/bin/bash
cd ~/Desktop/Animations; L=research/night_dec30
longform25/pipeline/fk longform25/lend timeline real > $L/t4.log 2>&1; echo exit $? > $L/t4.done
