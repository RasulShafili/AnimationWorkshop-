#!/bin/bash
cd /home/rasul/Desktop/Animations
until [ -e research/.done_ekpa ] && [ -e research/.done_ekpb ] && [ -e research/.done_ekth ]; do sleep 30; done
for r in ekpa ekpb ekth; do echo "== $r"; head -c 2500 research/durable/${r}_REPORT.md; done; date
