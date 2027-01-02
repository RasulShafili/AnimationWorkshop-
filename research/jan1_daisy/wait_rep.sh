#!/bin/bash
cd /home/rasul/Desktop/Animations
until [ -e research/.done_dx1 ] && [ -e research/.done_dx3 ] && [ -e research/.done_dx7 ] && [ -e research/.done_dx6b ]; do sleep 30; done
for r in dx1 dx3 dx7; do echo "== $r"; head -c 2500 research/durable/${r}_REPORT.md; done; date
