#!/bin/bash
# poweroff after the asset run: when driver ends, wait for Claude's final QA (qa_finished) max 90 min, then shut down
A=/home/rasul/Desktop/Animations/longform25/assetlib; cd $A
while pgrep -f driver.sh >/dev/null || [ -n "$(ls jobs | grep -v '^_')" ]; do sleep 60; done
for i in $(seq 90); do [ -f qa_finished ] && break; pgrep -f "gpt-6.3-astra" >/dev/null && i=0; sleep 60; done
echo "$(date +%H:%M) POWEROFF" >> driver.log; sleep 5
systemctl poweroff
