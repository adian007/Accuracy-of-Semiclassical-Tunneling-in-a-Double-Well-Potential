# AGENTS.md — rules for every agent (Claude Code, Codex, others)
Project: accuracy of semiclassical tunnel-splitting formulas for the symmetric quartic double well.
Read first: docs/problem_statement.md, docs/conventions.md, docs/milestones.md, state/backlog.md, state/claims.md.

## Iteration contract (one task per run)
1. Your role is given at the top of the prompt. Obey agents/<role>.md.
2. Do exactly ONE backlog task (the task id is given). Do not start others.
3. Before finishing: run `uv run pytest -m "not slow" -q` and paste the summary line into your iteration log.
4. Write state/iterations/iter_<NNNN>.md from the template. Update backlog status and the claims ledger.
5. Do not run git commit/push/reset/checkout/switch/rebase. The runner commits.

## Hard prohibitions
- NEVER edit tests/golden/**, tests/test_oracles.py, docs/conventions.md §1–§4, scripts/**, state/protected.sha256,
  or .github/**. The runner hash-checks them and reverts the whole iteration if any change.
- NEVER report a number you did not produce in this run with a committed script. Every number in the docs/paper
  must have a claim id (C###) whose row lists the command, the output artifact path and the producing commit.
- NEVER weaken a tolerance, skip/xfail a test, or special-case inputs to make a test pass. If a test looks wrong,
  open a question in state/open_questions.md and stop.
- NEVER mark your own claim "verified" or "accepted". Only the Verifier sets verified; only the Referee sets accepted/rejected.
- Use ONLY the conventions in docs/conventions.md (default: Zinn-Justin units ħ=m=ω=1, coupling g, S0=1/(6g)).
- Quote literature numbers only from docs/literature.md entries, with the equation number.
- No new dependencies without a decision entry in state/decisions.md.

## Environment
Windows + PowerShell or WSL2. Python 3.12 via uv. Use pathlib, never hard-coded "\\" or "/" paths.
CPU only (no CUDA). Set OMP_NUM_THREADS=4 for reproducibility. Long runs (>10 min) need a `slow` pytest marker.
Outputs: results/processed/<name>.json with metadata {git_commit, timestamp_utc, python, numpy, mpmath, params, method}.
