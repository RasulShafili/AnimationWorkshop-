#!/bin/bash
cd /home/rasul/Desktop/Animations
tools/relay.sh research/job_laA.txt laA hesab2 &
sleep 20; tools/relay.sh research/job_laB.txt laB hesab3 &
wait
tools/relay.sh research/job_laC.txt laC hesab2
