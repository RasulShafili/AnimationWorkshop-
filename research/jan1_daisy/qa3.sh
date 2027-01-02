#!/bin/bash
cd /home/rasul/Desktop/Animations; export FK_WORKERS=3 OPENBLAS_NUM_THREADS=1
longform25/pipeline/fk longform25/daisy qa --changed --no-fail > longform25/daisy/qa3.log 2>&1; echo "EXIT $? $(date +%H:%M)" >> longform25/daisy/qa3.log
