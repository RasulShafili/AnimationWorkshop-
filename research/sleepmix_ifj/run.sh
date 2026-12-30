#!/bin/bash
cd /home/rasul/Desktop/Animations/research/sleepmix_ifj
xargs -0 -n3 -P5 bash -c 'bash seg.sh "$0" "$1" "$2" a' < list0; echo AUDIO DONE $(date +%T)
xargs -0 -n3 -P2 bash -c 'bash seg.sh "$0" "$1" "$2" v' < list0; echo VIDEO DONE $(date +%T); touch segs.done
