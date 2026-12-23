#!/bin/bash
# ends when 90 words files exist or no new file in media/ words/ meta/ for 15 minutes
while :; do
  n=$(ls words/*.json 2>/dev/null | wc -l); [ $n -ge 90 ] && { echo "enough words: $n"; exit; }
  last=$(stat -c %Y words media meta media/* words/* meta/* 2>/dev/null | sort -n | tail -1); age=$(( $(date +%s) - last ))
  [ $age -ge 900 ] && { echo "no new file for $age s; words $n media $(ls media/*.json | wc -l) meta $(ls meta/*.json | wc -l)"; exit; }
  sleep 60
done
