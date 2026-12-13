#!/bin/bash
cd /home/rasul/Desktop/Animations/longform25/backpack
while pgrep -f "pipeline/voices.py" >/dev/null || pgrep -f chatterbox >/dev/null; do sleep 30; done
echo "$(date +%H:%M) voices done, starting sets3d2" >> chain_s3.status
./run_job.sh sets3d2 .sets3d_done
