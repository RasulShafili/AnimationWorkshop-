#!/bin/bash
cd /home/rasul/Desktop/Animations
mkdir -p longform25/lib_anime
until [ "$(date +%H%M)" -ge 2115 ]; do sleep 120; done
systemd-run --user --scope -p MemoryHigh=1200M -p MemoryMax=2000M --unit=rel_libA -q tools/relay.sh research/job_libA.txt libA hesab2
