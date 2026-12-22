#!/bin/bash
# 3 rounds in thread.md: R1 own ideas, R2 reply/criticise others, R3 final top-5. Agents: hesab2, hesab3, codex (2 seats).
cd /home/rasul/Desktop/Animations
B=research/brainstorm; T=$B/thread.md
[ -f $T ] || echo "# Thread" > $T
ask_claude() { env CLAUDE_CONFIG_DIR=$HOME/.claude-$1 claude -p --no-chrome --strict-mcp-config --allowedTools "Read Grep Glob" < $2 2>&1; }
ask_codex() { rm -f $B/cx_ans.txt; env CODEX_HOME=$HOME/.codex-$1 codex exec -m gpt-6.3-astra -C /home/rasul/Desktop/Animations -s read-only -o $B/cx_ans.txt "$(cat $2)" < /dev/null > $B/cx_log.txt 2>&1; cat $B/cx_ans.txt; }
for R in 1 2 3; do
  case $R in
   1) Q="ROUND 1: Read research/brainstorm/BRIEF.md (you may also read research/outliers_2026-12-21.txt and longform25/*/lines.py). Give your OWN ideas: max 10 numbered, each with why and how to measure it. Max 350 words." ;;
   2) Q="ROUND 2: Read research/brainstorm/BRIEF.md and the whole research/brainstorm/thread.md. Reply to the OTHER agents by name: what you agree with, what is wrong or risky and why, and what is missing. Max 300 words." ;;
   3) Q="ROUND 3 (final): Read BRIEF.md and thread.md. Give your final TOP 5 actions for the next 14 days, in order, each with a concrete first step and a success number. Max 200 words." ;;
  esac
  for A in "claude:hesab2:Claude-hesab2" "claude:hesab3:Claude-hesab3" "codex:seat1:Codex-1" "codex:seat2:Codex-2" "codex:seat3:Codex-3" "codex:seat4:Codex-4" "codex:seat5:Codex-5" "codex:seat6:Codex-6"; do
    IFS=: read kind acc name <<< "$A"
    printf 'You are %s, one agent in a brainstorm between AI agents about growing a YouTube channel. Do not edit any file; just answer in English.\n%s\n' "$name" "$Q" > $B/q.txt
    if [ $kind = claude ]; then ans=$(ask_claude $acc $B/q.txt); else ans=$(ask_codex $acc $B/q.txt); fi
    if [ -z "$ans" ] || echo "$ans" | head -3 | grep -qiE "hit your .*limit|usage limit|rate limit|not logged|error:"; then echo "$(date +%H:%M) R$R $name skipped: $(echo "$ans"|head -1)" >> $B/run.log; continue; fi
    printf '\n## Round %s — %s\n%s\n' "$R" "$name" "$ans" >> $T
    echo "$(date +%H:%M) R$R $name ok" >> $B/run.log
  done
done
touch $B/.done
