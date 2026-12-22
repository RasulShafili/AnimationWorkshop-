#!/bin/bash
# when_open.sh <job> <account>: start the job only when that account is open (keeps the other account free for the film)
cd /home/rasul/Desktop/Animations
while [ -f research/limit_$2.txt ] && [ "$(date +%s)" -lt "$(cat research/limit_$2.txt)" ]; do sleep 30; done
exec tools/relay.sh research/durable/job_$1.txt du_$1 $2
