#!/bin/bash
cd /home/rasul/Desktop/Animations; export FK_WORKERS=4 OPENBLAS_NUM_THREADS=1
for c in c01_ c02_ c03_ c04_ c05_ c06_ c07_ c08_; do longform25/pipeline/fk longform25/enemyking qa --no-fail --stride 2 --shots $c > research/jan2_enemyking/qa_$c.txt 2>&1; done
echo DONE > research/jan2_enemyking/qa_done.txt
