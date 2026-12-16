#!/bin/bash
# run build2 on the first free helper: hesab3 after its package job, else hesab2 after 05:21
cd /home/rasul/Desktop/Animations
while true; do
  if [ -f research/.done_package ]; then acc=hesab3; break; fi
  if [ "$(date +%H%M)" -ge 0521 ] && [ "$(date +%H%M)" -lt 1200 ]; then acc=hesab2; break; fi
  sleep 30
done
echo "$acc $(date +%H:%M)" > research/heavy2_account.txt
tools/helper_claude.sh $acc research/job_heavy_build2.txt research/job_heavy_build2.log research/.done_heavy_build2
