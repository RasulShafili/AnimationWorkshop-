#!/bin/bash
# v2 chain: each job, then a review gate (out/.ok_<job> by Claude, or auto after 90 min), finally package + poweroff.
cd /home/rasul/Desktop/Animations/longform25/youtuber
gate() { s=$(date +%s); while [ ! -f out/.ok_$1 ] && [ $(( $(date +%s)-s )) -lt 5400 ]; do sleep 30; done; echo "$(date +%H:%M) gate $1 passed" >> chain.status; }
for J in v2a3 v2b v2c; do
  [ -f out/.${J}_done ] || ./run_job.sh $J .${J}_done
  echo "$(date +%H:%M) $J finished" >> chain.status
  gate $J
done
[ -f out/.finish2_done ] || ./run_job.sh finish2 .finish2_done
if [ -f out/.finish2_done ] && [ -f "out/package_v2/What If You Were Reborn as a Famous YouTuber's Baby.mp4" ]; then
  D=/home/rasul/Desktop/YouTube_uzun_videolar/youtuber; mkdir -p "$D/v1_old"
  for f in "$D"/*.mp4 "$D"/*.txt; do [ -e "$f" ] && mv "$f" "$D/v1_old/"; done
  cp out/package_v2/* "$D"/
  echo "$(date +%H:%M) package copied" >> chain.status
fi
gate final
echo "$(date +%H:%M) poweroff" >> chain.status
systemctl poweroff
