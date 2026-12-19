#!/bin/bash
cd /home/rasul/Desktop/Animations
until [ -f research/.done_laC ]; do sleep 120; done
tools/relay.sh research/job_laD.txt laD hesab3
