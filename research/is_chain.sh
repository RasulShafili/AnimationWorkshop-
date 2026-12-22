#!/bin/bash
cd /home/rasul/Desktop/Animations
until [ -f research/.done_isK ] && [ -f research/.done_isB ]; do sleep 60; done
systemd-run --user --scope -p MemoryHigh=1500M -p MemoryMax=2500M --unit=rel_isC1 -q tools/relay.sh research/job_isC1.txt isC1 hesab3 &
sleep 60
systemd-run --user --scope -p MemoryHigh=1500M -p MemoryMax=2500M --unit=cx_isC2 -q tools/cxrelay.sh research/job_isC2.txt isC2 &
wait
until [ -f research/.done_isC1 ] && [ -f research/.done_isC2 ]; do sleep 60; done
systemd-run --user --scope -p MemoryHigh=2500M -p MemoryMax=3500M --unit=cx_isD -q tools/cxrelay.sh research/job_isD.txt isD
touch research/.is_chain_done
