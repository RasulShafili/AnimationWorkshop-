#!/bin/bash
# Keeps the owner's Chrome fast while film jobs run (owner request 2026-12-19/20).
# - every Chrome scope gets MemoryLow (its RAM is protected from reclaim)
# - film job scopes (cx*, rel_*) share ~3.2 GB of MemoryHigh between them (throttle into swap, never a hard kill)
CHROME_LOW=${CHROME_LOW:-2500M}; JOBS_TOTAL_MB=${JOBS_TOTAL_MB:-3000}
while true; do
  for u in $(systemctl --user list-units --type=scope --state=active --no-legend | awk '{print $1}' | grep -i chrome); do
    [ "$(systemctl --user show $u -p MemoryLow --value)" = "$(numfmt --from=iec $CHROME_LOW)" ] || systemctl --user set-property --runtime $u MemoryLow=$CHROME_LOW
  done
  J=$(systemctl --user list-units --type=scope --state=active --no-legend | awk '{print $1}' | grep -E '^(cx|rel_)')
  n=$(echo "$J" | grep -c .)
  # owner 2026-12-20: when Chrome is closed the jobs may use more RAM
  if pgrep -x chrome >/dev/null; then BUDGET=$JOBS_TOTAL_MB; else BUDGET=${JOBS_NOCHROME_MB:-5000}; fi
  if [ "$n" -gt 0 ]; then
    # idle waiters use ~10 MB; share the budget between the jobs that actually use memory
    busy=0; for u in $J; do c=$(systemctl --user show $u -p MemoryCurrent --value); [ "${c:-0}" -gt 80000000 ] 2>/dev/null && busy=$((busy+1)); done
    [ $busy -lt 1 ] && busy=1
    hi=$((BUDGET / busy)); [ $hi -lt 1000 ] && hi=1000
    for u in $J; do systemctl --user set-property --runtime $u MemoryHigh=${hi}M MemoryMax=infinity 2>/dev/null; done
  fi
  sleep 30
done
