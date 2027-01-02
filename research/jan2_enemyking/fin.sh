#!/bin/bash
cd /home/rasul/Desktop/Animations; export FK_WORKERS=4 OPENBLAS_NUM_THREADS=1
L=longform25/enemyking/finish.log
until grep -q EXIT longform25/enemyking/render3.log && [ -e research/jan2_enemyking/qa_done.txt ]; do sleep 5; done
longform25/pipeline/fk longform25/enemyking finish > $L 2>&1; echo "EXIT $? $(date +%H:%M)" >> $L
