#!/bin/bash
cd /home/rasul/Desktop/Animations; export FK_WORKERS=4 OPENBLAS_NUM_THREADS=1
longform25/pipeline/fk longform25/enemyking render > longform25/enemyking/render1.log 2>&1; echo "EXIT $? $(date +%H:%M)" >> longform25/enemyking/render1.log
