#!/bin/bash
cd /home/rasul/Desktop/Animations/longform25/assetlib
codex exec -m gpt-6.3-astra -c model_reasoning_effort='"ultra"' -C /home/rasul/Desktop/Animations -c sandbox_mode='"workspace-write"' -c approval_policy='"never"' - < codex_astra_truck.txt > astra_try2.log 2>&1
echo "exit $?" > astra2.status
