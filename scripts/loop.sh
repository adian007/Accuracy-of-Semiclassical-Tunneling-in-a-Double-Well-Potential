#!/usr/bin/env bash
set -euo pipefail; cd "$(dirname "$0")/.."
MAX=${1:-40}; TOOL=${TOOL:-claude}; export OMP_NUM_THREADS=4; mkdir -p state/logs
for i in $(seq -w 1 "$MAX"); do
  [[ -f state/STOP || -f state/DONE ]] && break
  line=$(grep -m1 -E '^- \[ \] T[0-9]+ \| role=' state/backlog.md || true)   # deps check: see loop.ps1
  id=$(sed -E 's/^- \[ \] (T[0-9]+).*/\1/' <<<"$line"); role=$(sed -E 's/.*role=([a-z]+).*/\1/' <<<"$line")
  [[ -z "$line" || $((10#$i % 5)) -eq 0 ]] && { id=PLAN; role=planner; }
  pre=$(git rev-parse HEAD); pf=state/logs/iter_$i.prompt.txt
  { printf 'ROLE: %s\nTASK: %s\nITERATION: %s\n\n' "$role" "$id" "$i"; cat AGENTS.md "agents/$role.md"; } > "$pf"
  if [[ $TOOL == claude ]]; then
    timeout 45m claude -p --output-format json --max-turns 60 --max-budget-usd 2.5 --permission-mode dontAsk \
      --allowedTools "Read,Edit,Write,Glob,Grep,Bash(uv run *),Bash(git status*),Bash(git diff*),Bash(git log*)" \
      < "$pf" > "state/logs/iter_$i.$role.json" || true
  else timeout 45m codex exec --sandbox workspace-write --json - < "$pf" > "state/logs/iter_$i.$role.jsonl" || true; fi
  if ! uv run python scripts/check_protected.py; then git reset --hard "$pre"; continue; fi
  if uv run pytest -m "not slow" -q > "state/logs/iter_$i.pytest.txt" 2>&1; then tag=green; else tag=red; fi
  git add -A && git commit -qm "iter $i $role $id [$tag]" || true
done
