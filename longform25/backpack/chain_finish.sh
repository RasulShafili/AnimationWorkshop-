#!/bin/bash
cd /home/rasul/Desktop/Animations/longform25/backpack
./run_job.sh fixB3 .fixB3_done
[ -f out/.fixB3_done ] && ./run_job.sh finish .finish_done
