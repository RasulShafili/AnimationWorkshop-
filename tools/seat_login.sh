#!/bin/bash
# Log one ChatGPT Business seat into its own Codex home: tools/seat_login.sh <N>
N=${1:?seat nomresi yaz, mes: tools/seat_login.sh 1}
H=$HOME/.codex-seat$N; mkdir -p $H
[ -f $HOME/.codex/config.toml ] && [ ! -f $H/config.toml ] && cp $HOME/.codex/config.toml $H/
echo "== seat$N: linki INCOGNITO pencerede ac, o hesabla daxil ol, kodu yaz, Business workspace-i sec =="
CODEX_HOME=$H codex login --device-auth && CODEX_HOME=$H codex login status
