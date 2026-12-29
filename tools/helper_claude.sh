#!/bin/bash
# Run a task file on an extra Claude account without opening Chrome.
# usage: tools/helper_claude.sh hesab2|hesab3|hesab4 task.txt log.txt [done_flag]
acc=$1; task=$2; log=$3; flag=$4
cd /home/rasul/Desktop/Animations
nohup systemd-inhibit --what=sleep:idle sh -c "env CLAUDE_CONFIG_DIR=$HOME/.claude-$acc claude -p --model ${HELPER_MODEL:-claude-opus-5-6} --no-chrome --strict-mcp-config \
  --permission-mode acceptEdits --allowedTools 'Bash Read Grep Glob Write Edit' < '$task' > '$log' 2>&1; ${flag:+touch '$flag'}" \
  >/dev/null 2>&1 < /dev/null &
