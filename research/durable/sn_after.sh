#!/bin/bash
# sayno chain: builders start when kit, harbour, places and extra are done
cd /home/rasul/Desktop/Animations
w(){ until [ -f research/.done_$1 ]; do sleep 20; done; }
L="bash research/durable/nl_launch.sh"
w snplaces; $L snextra cx
w snharbour; w snkit; w snextra
$L snA hesab2; $L snB hesab3; $L snC cx; sleep 5; $L snD cx
w snA; w snB; w snC; w snD
date > research/.done_snbuild
