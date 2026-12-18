#!/bin/bash
cd /home/rasul/Desktop/Animations
tools/relay.sh research/job_nvV2a.txt nvV2a hesab2 &
sleep 20; tools/relay.sh research/job_nvV2b.txt nvV2b hesab3 &
wait
tools/relay.sh research/job_nvV2c.txt nvV2c hesab2
