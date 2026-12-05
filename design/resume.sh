#!/bin/zsh
# usage: resume.sh ROLE SESSION_ID MSG_FILE [net]
role=$1; sid=$2; msg=$3; net=$4
cd "/Users/jj/Documents/Python/Computational MS/hk-universal-functional"
pre=(); cfg=()
if [[ "$net" == "net" ]]; then pre=(--search); cfg=(-c sandbox_workspace_write.network_access=true); fi
n=$(ls logs/${role}_stderr*.log 2>/dev/null | wc -l | tr -d ' ')
echo "RESUME $role $(date '+%F %T') msg=$msg" >> logs/status.log
codex $pre exec -m gpt-6.2-astra -c model_reasoning_effort="xhigh" --sandbox workspace-write $cfg \
  -c approval_policy="never" --skip-git-repo-check -o "logs/${role}_last.md" resume "$sid" - <"$msg" \
  >"logs/${role}_stdout_r$n.log" 2>"logs/${role}_stderr_r$n.log"
rc=$?
echo "EXIT $role rc=$rc $(date '+%F %T') (resume $n)" >> logs/status.log
exit $rc
