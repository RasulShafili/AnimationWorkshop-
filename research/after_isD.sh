#!/bin/bash
cd /home/rasul/Desktop/Animations
until [ -f research/.done_isD ]; do sleep 120; done
touch research/.is_chain_done
tools/cxrelay.sh research/cx_handover_task.txt handover
