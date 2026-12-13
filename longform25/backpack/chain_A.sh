#!/bin/bash
cd /home/rasul/Desktop/Animations/longform25/backpack
while [ ! -f out/.sbfix2_done ]; do sleep 30; done
echo "$(date +%H:%M) starting buildA" >> chain_A.status
./run_job.sh buildA .buildA_done
