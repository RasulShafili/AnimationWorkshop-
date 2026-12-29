#!/bin/bash
# starts jobs in order, at most MAX helpers at once. "name@file" waits until the file exists. Same list may be extended in queue.txt while it runs.
cd ~/Desktop/Animations; Q=research/night_dec30/queue.txt; MAX=${MAX:-8}
while true; do
  [ -f research/night_dec30/queue.stop ] && exit
  n=$(systemctl --user list-units 'cx_*' --state=running --no-legend | wc -l)
  free=$(free -m | awk '/Mem/{print $7}')
  if [ "$n" -lt "$MAX" ] && [ "$free" -gt 1500 ]; then
    while read -r e; do
      j=${e%@*}; w=${e#*@}; [ "$w" = "$e" ] && w=""
      [ -z "$j" ] && continue
      grep -qx "$j" research/night_dec30/queue.started 2>/dev/null && continue
      ok=1; for x in ${w//,/ }; do [ -e "$x" ] || ok=0; done; [ $ok = 1 ] || continue
      # a seat must be free
      busy=$(ls research/.cxbusy_* 2>/dev/null | wc -l); [ "$busy" -ge 7 ] && break
      echo "$j" >> research/night_dec30/queue.started; echo "$(date +%H:%M) start $j (helpers $n, free $free MB)" >> research/night_dec30/queue.log
      bash research/durable/cxjobs.sh "$j" >/dev/null 2>&1; sleep 4; break
    done < $Q
  fi
  sleep 15
done
