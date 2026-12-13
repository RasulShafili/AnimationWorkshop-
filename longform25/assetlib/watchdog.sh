#!/bin/bash
# stop the astra job if weekly Codex usage passes 76 %
while [ ! -f astra2.status ]; do
  f=$(ls -t ~/.codex/sessions/*/*/*/*.jsonl | head -1)
  w=$(grep -o '"secondary":{"used_percent":[0-9.]*' "$f" | tail -1 | grep -o '[0-9.]*$')
  if [ -n "$w" ] && [ "${w%.*}" -ge 76 ]; then pkill -f "gpt-6.3-astra"; echo "killed at weekly $w%" > astra2.status; fi
  sleep 60
done
