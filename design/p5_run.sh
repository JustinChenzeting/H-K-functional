#!/bin/zsh
# usage: p4_run.sh ROLE MSG_FILE [SESSION_ID]   (no SESSION_ID = new session). R gets web access.
role=$1; msg=$2; sid=$3
cd "/Users/jj/Documents/Python/Computational MS/hk-universal-functional"
if [[ -e logs/P5_${role}.capped ]]; then echo "CAPPED $role $(date '+%F %T')" >> logs/status.log; exit 3; fi
pre=(); cfg=()
if [[ "$role" == "R" || "$role" == "IN" ]]; then pre=(--search); cfg=(-c sandbox_workspace_write.network_access=true); fi
n=$(ls logs/P5_${role}_stderr*.log 2>/dev/null | wc -l | tr -d ' ')
echo "P5 START $role run$n $(date '+%F %T') msg=$msg sid=${sid:-new}" >> logs/status.log
if [[ -z "$sid" ]]; then
  codex $pre exec -m gpt-6.2-astra -c model_reasoning_effort="xhigh" --sandbox workspace-write $cfg \
    -c approval_policy="never" --skip-git-repo-check -C "$PWD" -o "logs/P5_${role}_last.md" \
    - <"$msg" >"logs/P5_${role}_stdout$n.log" 2>"logs/P5_${role}_stderr$n.log" &
else
  codex $pre exec -m gpt-6.2-astra -c model_reasoning_effort="xhigh" --sandbox workspace-write $cfg \
    -c approval_policy="never" --skip-git-repo-check -o "logs/P5_${role}_last.md" resume "$sid" - <"$msg" \
    >"logs/P5_${role}_stdout$n.log" 2>"logs/P5_${role}_stderr$n.log" &
fi
pid=$!; echo $pid > logs/P5_${role}.pid
wait $pid; rc=$?
echo "P5 EXIT $role run$n rc=$rc $(date '+%F %T')" >> logs/status.log
exit $rc
