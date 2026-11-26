@AGENTS.md

## Claude Code specifics
- Subagents in .claude/agents/ may mirror agents/*.md; the files in agents/ are authoritative.
- In headless runs you have no human: if blocked, write state/open_questions.md and end the turn.
