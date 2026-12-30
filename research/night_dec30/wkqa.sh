#!/bin/bash
# motion QA of wrongkid c01-c06, c08 (stride 2), three at a time
cd ~/Desktop/Animations; L=research/night_dec30/wkqa; mkdir -p $L; rm -f $L/*
printf '%s\n' c01_ c02_ c03_ c04_ c05_ c06_ c08_ | xargs -P 3 -I{} sh -c "longform25/pipeline/fk longform25/wrongkid qa --workers 1 --stride 2 --out $L/{} --shots {} > $L/{}.log 2>&1"
echo done > $L/all.done
