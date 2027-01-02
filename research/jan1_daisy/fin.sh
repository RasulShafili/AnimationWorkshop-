#!/bin/bash
cd /home/rasul/Desktop/Animations; export FK_WORKERS=4 OPENBLAS_NUM_THREADS=1
longform25/pipeline/fk longform25/daisy audio > longform25/daisy/finish.log 2>&1
longform25/pipeline/fk longform25/daisy finish >> longform25/daisy/finish.log 2>&1; echo "EXIT $? $(date +%H:%M)" >> longform25/daisy/finish.log
