#!/bin/bash
cd /home/rasul/Desktop/Animations
until [ $(date +%H%M) -ge 0212 ] && [ $(date +%H%M) -lt 1200 ]; do sleep 120; done
tools/relay.sh research/job_backlog.txt backlog hesab2
