#!/bin/bash
cd /home/rasul/Desktop/Animations
F=longform25/loser
n_lines=$(python3 -c "import runpy;print(len(runpy.run_path('$F/lines.py')['L']))")
until [ "$(ls $F/vo16/*.wav 2>/dev/null | wc -l)" -ge "$n_lines" ] && ! pgrep -f "[v]oices_eleven.py" >/dev/null; do sleep 60; done
[ -f $F/out/words.json ] || (cd longform25 && PYTHONPATH=pipeline ../tools/whisper-venv/bin/python -m filmkit loser timeline real > loser/out/timeline.log 2>&1)
until [ -f research/.done_loA ] && [ -f research/.done_loB ] && ! systemctl --user is-active --quiet cxlo2.scope && ! systemctl --user is-active --quiet cxlo3.scope; do sleep 60; done
systemd-run --user --scope -p MemoryHigh=1500M -p MemoryMax=2500M --unit=rel_loC1 -q tools/relay.sh research/job_loC1.txt loC1 hesab2 &
sleep 30
systemd-run --user --scope -p MemoryHigh=1500M -p MemoryMax=2500M --unit=rel_loC2 -q tools/relay.sh research/job_loC2.txt loC2 hesab3 &
wait
while systemctl --user is-active --quiet cxlo5.scope; do sleep 60; done
systemd-run --user --scope -p MemoryHigh=2500M -p MemoryMax=3500M --unit=rel_loD -q tools/relay.sh research/job_loD.txt loD hesab2
touch research/.lo_chain_done
