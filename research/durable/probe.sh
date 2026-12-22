#!/bin/bash
# probe.sh hesabN: asks the account for one word every 2 minutes; when it answers, the waiting relays are opened
a=$1; cd /tmp
while [ "$(date +%s)" -lt "$(cat /home/rasul/Desktop/Animations/research/limit_$a.txt 2>/dev/null || echo 0)" ]; do
  o=$(CLAUDE_CONFIG_DIR=$HOME/.claude-$a timeout 60 claude -p "Reply with the single word READY" --model claude-haiku-5-5 --no-chrome --strict-mcp-config < /dev/null 2>&1)
  if echo "$o" | grep -q READY && ! echo "$o" | grep -qi limit; then /home/rasul/Desktop/Animations/tools/limit_reset.sh $a; exit 0; fi
  sleep 120
done; echo "$a: limit time is over"
