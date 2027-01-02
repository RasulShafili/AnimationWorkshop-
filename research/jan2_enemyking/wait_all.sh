#!/bin/bash
cd /home/rasul/Desktop/Animations
until [ -e research/.done_ek9 ] && [ -e research/.done_ek3 ]; do sleep 30; done; date; for r in ek3 ek9 ekS; do echo "== $r"; head -c 1500 research/durable/${r}_REPORT.md; done; cat research/jan2_enemyking/chain2.log | grep -v Running
