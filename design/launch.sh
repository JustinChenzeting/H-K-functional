#!/bin/zsh
# usage: launch.sh ROLE BRIEF_FILE [net]
role=$1; brief=$2; net=$3
cd "/Users/jj/Documents/Python/Computational MS/hk-universal-functional"
pre=(); cfg=()
if [[ "$net" == "net" ]]; then pre=(--search); cfg=(-c sandbox_workspace_write.network_access=true); fi
echo "START $role $(date '+%F %T') brief=$brief" >> logs/status.log
codex $pre exec -m gpt-6.2-astra -c model_reasoning_effort="xhigh" --sandbox workspace-write $cfg \
  -c approval_policy="never" --skip-git-repo-check -C "$PWD" -o "logs/${role}_last.md" \
  "$(cat $brief)" </dev/null >"logs/${role}_stdout.log" 2>"logs/${role}_stderr.log"
rc=$?
echo "EXIT $role rc=$rc $(date '+%F %T')" >> logs/status.log
exit $rc
