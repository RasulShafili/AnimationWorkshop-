#!/bin/bash
until grep -q EXIT /home/rasul/Desktop/Animations/longform25/enemyking/timeline.log; do sleep 10; done; tail -n 5 /home/rasul/Desktop/Animations/longform25/enemyking/timeline.log; date
