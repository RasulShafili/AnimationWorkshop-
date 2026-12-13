#!/bin/bash
cd /home/rasul/Desktop/Animations/longform25/backpack
while [ ! -f out/.fixA2_done ] || [ ! -f out/.sets3d_done ] || [ ! -f out/.ok_pre_B ]; do sleep 60; done
echo "$(date +%H:%M) starting buildB" >> chain_B.status
./run_job.sh buildB .buildB_done
