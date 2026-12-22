#!/bin/bash
cd /home/rasul/Desktop/Animations
until [ -f research/.is_chain_done ]; do sleep 120; done
tools/cxrelay.sh research/cx_handover_task.txt handover
