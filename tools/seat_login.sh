#!/bin/bash
# Log one ChatGPT Business seat into its own Codex home: tools/seat_login.sh <N>
# (workspace blocks device-code login, so this uses the browser login and opens it in an incognito Chrome window)
N=${1:?seat nomresi yaz, mes: tools/seat_login.sh 2}
H=$HOME/.codex-seat$N; mkdir -p $H
[ -f $HOME/.codex/config.toml ] && [ ! -f $H/config.toml ] && cp $HOME/.codex/config.toml $H/
L=$H/login.log
CODEX_HOME=$H BROWSER=true codex login > $L 2>&1 < /dev/null &
P=$!
for i in $(seq 20); do U=$(grep -o 'https://auth.openai.com/oauth/authorize[^ ]*' $L | head -1); [ -n "$U" ] && break; sleep 1; done
setsid google-chrome --incognito "$U" >/dev/null 2>&1 &
echo "seat$N: Chrome-da gizli pencere acildi — hesabla daxil ol, Business workspace-i sec, Davam et."
wait $P; CODEX_HOME=$H codex login status
