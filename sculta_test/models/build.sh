#!/bin/bash
# build one .sculta file -> ../out/<name>.glb + .png, no network
cd "$(dirname "$0")"; R=$(realpath ..)
bwrap --ro-bind / / --dev /dev --proc /proc --bind $R $R --unshare-net node ../tool/node_modules/sculta-3d/bin/sculta.mjs eval --strict --scene --out ../out/$1.glb --render ../out/$1.png < $1.sculta
