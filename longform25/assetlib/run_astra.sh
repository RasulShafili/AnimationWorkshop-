#!/bin/bash
cd /home/rasul/Desktop/Animations/longform25/assetlib
while kill -0 $(cat ../luck/run_fixD.pid) 2>/dev/null; do sleep 60; done
codex exec -m gpt-6.3-astra -C /home/rasul/Desktop/Animations -c sandbox_mode='"workspace-write"' -c approval_policy='"never"' - < codex_astra_truck.txt > astra_try1.log 2>&1
echo "exit $?" >> astra.status
