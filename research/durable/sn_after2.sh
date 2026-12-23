#!/bin/bash
# sayno chain, part 2: when all chapters are built -> sound + independent QA with crossed accounts
cd /home/rasul/Desktop/Animations
w(){ until [ -f research/.done_$1 ]; do sleep 20; done; }
L="bash research/durable/nl_launch.sh"
w snbuild
$L snqA cx; sleep 5; $L snqC hesab2; $L snqD hesab3; w snqA; $L snqB cx; sleep 5; w snqB; $L snS cx
w snqC; w snqD; w snS
date > research/.done_snall
