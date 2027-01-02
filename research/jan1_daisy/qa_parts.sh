#!/bin/bash
cd /home/rasul/Desktop/Animations; export OPENBLAS_NUM_THREADS=1 FK_WORKERS=2
O=research/jan1_daisy/qa; mkdir -p $O
for g in "$@"; do timeout 900 longform25/pipeline/fk longform25/daisy qa --no-fail --shots $g > $O/$g.txt 2>&1; echo "EXIT $? $(date +%H:%M)" >> $O/$g.txt; done
echo done >> $O/ALL
