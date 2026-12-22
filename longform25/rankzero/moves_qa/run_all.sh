#!/bin/bash
# full motion QA, one python at a time (owner's memory limit); parts of about a minute; out/ALL.txt + out/DONE at the end
cd "$(dirname "$0")"; ulimit -v 1500000; rm -f out/qa_*of24.txt out/ALL.txt out/DONE
for p in $(seq 1 24); do python3 rzk_qa.py --part $p/24 --stride ${1:-2} >/dev/null 2>out/err_$p.txt; done
cat out/qa_*of24.txt > out/ALL.txt; date > out/DONE
