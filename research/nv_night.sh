#!/bin/bash
cd /home/rasul/Desktop/Animations
systemd-inhibit --what=sleep:idle:handle-lid-switch --who=nv_night --why=night-build sh -c '
tools/relay.sh research/job_nvA.txt nvA hesab3 &
sleep 20; tools/relay.sh research/job_nvB.txt nvB hesab2 &
wait
tools/relay.sh research/job_nvC.txt nvC hesab2'
